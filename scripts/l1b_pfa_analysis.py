#!/usr/bin/env python3
"""T1-15: constrained PFA-optimal Fourier profiles — the L1b design math.

Computes, at the L1a coordinate (Au, 50 nm, lam/d = 1, mean-plane
convention), the maximum achievable PFA integral

    eta_pfa[zeta] = mean_t 1/(1 - zeta(t))^3,   zeta = z/d

over the L1b family zeta(t) = sum_{k<=K} a_k cos(2 pi k t + phi_k),
phi_1 = 0, under the HONEST fab constraints:

  C1   max zeta <= 0.9                (min local gap 5 nm at d = 50 nm)
  C2   spectral cutoff K <= 5 (lam/K >= 10 nm) + max |dz/dy| <= 12
       (the alpha~85-deg slope tier the batch measured cleanly at epr2)
       — the design-doc L1b constraint set. NOTE a strict 5 nm
       radius-of-curvature floor would forbid even the MEASURED
       sinusoids (hod-1.0 crest radius at lam=50 nm is 2.5 nm), so
       "min feature 5 nm" in this family has always meant etched
       corner features, not smooth-profile curvature; the strict-
       curvature variant is reported as sensitivity only.

Also computed for the design doc:
  - the same optimum WITHOUT C2' (spectral-only), to show what the
    curvature floor costs;
  - the best FEASIBLE trapezoid eta_pfa at hod = 1.8 (fillet-fit scan)
    — the L1a family's hard ceiling, which the running CMA is pressing
    against (its infeasibility penalties cluster exactly there);
  - the K<=5 Fourier projection of the L1a interim best (warm start);
  - a c(eta_pfa) regression from the five measured lod-1 shape rows
    (c = eta_measured/eta_pfa), giving a PRE-REGISTERED predicted
    measured eta (with honest scatter band) for the L1b optimum;
  - mesh cost of the optimal profile through the actual mesher.

Deterministic (seeded multistart). Writes data/t1_surrogate/l1b-prereg.json
(frozen; never overwritten). Pure CPU — no Docker.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))
from foundry import profile_mesh as pm                      # noqa: E402
from foundry.profile_mesh import fourier, trapezoid         # noqa: E402

GAP_NM, LOD = 50.0, 1.0
LAM_NM = LOD * GAP_NM
Z_MAX = 1.0 - pm.MIN_FEATURE_NM / GAP_NM        # 0.9 (C1)
R_MIN_NM = pm.MIN_FEATURE_NM                    # strict-fab sensitivity only
MAX_SLOPE = 12.0                                # C2 slope bound (a~85 tier)
K_MAX = 5
NT = 2048
OUT = REPO / "data" / "t1_surrogate" / "l1b-prereg.json"

# the five measured lod-1 shape rows (feasibility batch, 2026-07-18):
# (eta_pfa frozen, eta measured) — the c(eta_pfa) calibration set
SHAPE_ROWS = [
    ("F5-sawtooth", 1.5425, 1.5470),
    ("F3-trap-f0.3", 2.0503, 2.2698),
    ("F1-sinusoid", 2.3094, 2.2178),
    ("F2-trap-f0.5", 3.5910, 3.1388),
    ("F4-trap-f0.7", 5.1318, 3.9186),
]
# L1a interim best (run-001 evals.jsonl, 2026-07-21, PROVISIONAL)
L1A_BEST = {"hod": 1.7686, "f": 0.3899, "alpha_deg": 84.053, "r_nm": 5.075,
            "eta_measured": 36.715}

T = np.linspace(0.0, 1.0, NT, endpoint=False)


def zeta_of(params, K):
    """params = [a_1..a_K, phi_2..phi_K] (phi_1 = 0)."""
    a = params[:K]
    phi = np.concatenate([[0.0], params[K:]])
    return sum(a[k] * np.cos(2 * np.pi * (k + 1) * T + phi[k])
               for k in range(K))


def eta_pfa_of(zeta):
    return float(np.mean(1.0 / (1.0 - np.clip(zeta, None, Z_MAX + 0.05)) ** 3))


def min_curvature_radius_nm(zeta):
    """Min radius of curvature of the PHYSICAL profile z(y), nm."""
    y_nm = T * LAM_NM
    z_nm = zeta * GAP_NM
    dz = np.gradient(z_nm, y_nm)
    d2z = np.gradient(dz, y_nm)
    kappa = np.abs(d2z) / (1.0 + dz ** 2) ** 1.5
    return float(1.0 / max(kappa.max(), 1e-12))


def max_slope_of(zeta):
    return float(np.abs(np.gradient(zeta * GAP_NM, T * LAM_NM)).max())


def objective(params, K, constraint):
    z = zeta_of(params, K)
    pen = 0.0
    over = z.max() - Z_MAX
    if over > 0:
        pen += 1e4 * over ** 2
    if constraint == "slope":
        sl = max_slope_of(z)
        if sl > MAX_SLOPE:
            pen += 10.0 * (sl / MAX_SLOPE - 1.0) ** 2
    elif constraint == "curvature":
        r = min_curvature_radius_nm(z)
        if r < R_MIN_NM:
            pen += 10.0 * (R_MIN_NM / max(r, 1e-3) - 1.0) ** 2
    return -eta_pfa_of(z) + pen


def optimize_K(K, constraint="slope", n_starts=24, seed=7, prev=None):
    """``prev`` = the K-1 optimum; chain-seeding guarantees the reported
    optima are monotone in K (nested families), which random multistart
    alone failed to deliver in 9 dimensions."""
    rng = np.random.default_rng(seed)
    best = None
    starts = list(range(n_starts + (2 if prev else 0)))
    for s in starts:
        if s == 0:  # square-wave Fourier coefficients as a warm start
            a0 = np.array([Z_MAX * 4 / np.pi / (k + 1) * np.sin((k + 1)
                           * np.pi / 2) if (k + 1) % 2 else 0.0
                           for k in range(K)]) * 0.6
            x0 = np.concatenate([a0, np.zeros(max(0, K - 1))])
        elif prev and s <= 2:   # chain seeds: K-1 optimum zero-padded
            a0 = np.array(prev["a"] + [0.0])
            p0 = np.array(prev["phi"][1:] + [0.0])
            if s == 2:
                a0 = a0 + rng.normal(0, 0.02, K)
            x0 = np.concatenate([a0, p0])
        else:
            x0 = np.concatenate([rng.uniform(-0.5, 0.5, K),
                                 rng.uniform(-np.pi, np.pi, max(0, K - 1))])
        res = minimize(objective, x0, args=(K, constraint),
                       method="Nelder-Mead",
                       options={"maxiter": 6000, "xatol": 1e-6,
                                "fatol": 1e-9})
        x = np.array(res.x, dtype=float)
        z = zeta_of(x, K)
        # project back inside the feasible set: uniform amplitude rescale
        # (the optimum rides the C1 boundary; penalties leave it a hair
        # over, so scale rather than reject)
        scale = 1.0
        if z.max() > Z_MAX:
            scale = min(scale, Z_MAX / z.max())
        if constraint == "slope" and max_slope_of(z) > MAX_SLOPE:
            scale = min(scale, MAX_SLOPE / max_slope_of(z))
        x[:K] *= scale
        z = zeta_of(x, K)
        if constraint == "curvature" \
                and min_curvature_radius_nm(z) < R_MIN_NM * 0.98:
            continue
        if best is None or eta_pfa_of(z) > best["eta_pfa"]:
            best = {"K": K, "eta_pfa": eta_pfa_of(z),
                    "a": [round(float(v), 6) for v in x[:K]],
                    "phi": [0.0] + [round(float(v), 6) for v in x[K:]],
                    "max_zeta": float(z.max()), "min_zeta": float(z.min()),
                    "max_slope": max_slope_of(z),
                    "min_curv_radius_nm": min_curvature_radius_nm(z),
                    "constraint": constraint}
    return best


def best_feasible_trapezoid_pfa(hod=1.8):
    """Scan the L1a family at the depth boundary for its PFA ceiling
    (fillet-fit feasibility is the binding constraint)."""
    best = None
    for f in np.arange(0.20, 0.81, 0.02):
        for alpha in (80.0, 84.0, 86.0, 88.0, 89.5):
            try:
                t = trapezoid(hod, LOD, float(f), alpha, 5.0, GAP_NM)
            except ValueError:
                continue
            ep = t.eta_pfa()
            if best is None or ep > best["eta_pfa"]:
                best = {"hod": hod, "f": round(float(f), 2),
                        "alpha_deg": alpha, "r_nm": 5.0,
                        "eta_pfa": ep}
    return best


def c_regression():
    """log c = A + b log eta_pfa on the five measured lod-1 shape rows."""
    x = np.log([r[1] for r in SHAPE_ROWS])
    c = np.array([r[2] / r[1] for r in SHAPE_ROWS])
    y = np.log(c)
    b, A = np.polyfit(x, y, 1)
    resid = y - (A + b * x)
    return {"A": float(A), "b": float(b),
            "resid_std_log": float(np.std(resid, ddof=2)),
            "points": [{"row": r[0], "eta_pfa": r[1], "eta": r[2],
                        "c": round(r[2] / r[1], 4)} for r in SHAPE_ROWS]}


def project_l1a_best():
    """K<=5 Fourier projection of the L1a interim best trapezoid."""
    t = trapezoid(L1A_BEST["hod"], LOD, L1A_BEST["f"],
                  L1A_BEST["alpha_deg"], L1A_BEST["r_nm"], GAP_NM)
    y, z = t.dense()
    zi = np.interp(T, y, z)
    coef = np.fft.rfft(zi) / NT
    a, phi = [], []
    for k in range(1, K_MAX + 1):
        a.append(2 * np.abs(coef[k]))
        phi.append(float(np.angle(coef[k])))
    # gauge: rotate so phi_1 = 0
    shift = phi[0]
    phi = [((p - (k + 1) * shift + np.pi) % (2 * np.pi) - np.pi)
           for k, p in enumerate(phi)]
    zp = sum(a[k] * np.cos(2 * np.pi * (k + 1) * T + phi[k])
             for k in range(K_MAX))
    return {"a": [round(float(v), 5) for v in a],
            "phi": [round(float(v), 5) for v in phi],
            "eta_pfa_full": t.eta_pfa(),
            "eta_pfa_projected": eta_pfa_of(zp),
            "max_zeta_projected": float(zp.max()),
            "note": "projection may violate C1/C2' — warm start only"}


def mesh_cost(best):
    coeffs = [(a, p) for a, p in zip(best["a"], best["phi"])]
    prof = fourier(coeffs, LOD, gap_nm=GAP_NM)
    _txt, meta = pm.profile_geo(prof, GAP_NM, 2, 8, elems_per_r=2)
    return {"panels_total_est": meta["panels_total_est"],
            "within_budget": meta["within_budget"],
            "cost_est_s": meta["cost_est_s"],
            "hod_effective": prof.hod,
            "max_slope": prof.max_slope()}


def main() -> int:
    print("constrained PFA-optimal Fourier profiles "
          f"(z_max={Z_MAX}, r_min={R_MIN_NM} nm, lam={LAM_NM:.0f} nm)")
    per_K, best, prev = [], None, None
    for K in range(1, K_MAX + 1):
        r = optimize_K(K, constraint="slope", prev=prev)
        prev = r
        per_K.append(r)
        print(f"  K={K}: eta_pfa={r['eta_pfa']:8.3f}  max_z={r['max_zeta']:.3f} "
              f"slope={r['max_slope']:5.2f} r_curv={r['min_curv_radius_nm']:5.2f}nm")
        if best is None or r["eta_pfa"] > best["eta_pfa"]:
            best = r
    uncon = optimize_K(K_MAX, constraint="none")
    strict = optimize_K(K_MAX, constraint="curvature")
    print(f"  K={K_MAX} bandwidth-only:  eta_pfa={uncon['eta_pfa']:.3f} "
          f"(slope {uncon['max_slope']:.1f})")
    print(f"  K={K_MAX} strict-curv 5nm: "
          + (f"eta_pfa={strict['eta_pfa']:.3f}" if strict else "INFEASIBLE"))
    trap = best_feasible_trapezoid_pfa()
    print(f"  best FEASIBLE trapezoid at hod=1.8: eta_pfa={trap['eta_pfa']:.3f} "
          f"(f={trap['f']}, a={trap['alpha_deg']})")
    sin18 = float(np.mean(1.0 / (1.0 - 0.9 * np.sin(2 * np.pi * T)) ** 3))
    print(f"  sinusoid hod=1.8 reference: eta_pfa={sin18:.3f}")
    reg = c_regression()
    c_pred = float(np.exp(reg["A"]) * best["eta_pfa"] ** reg["b"])
    band = float(np.exp(2 * reg["resid_std_log"]))
    eta_pred = c_pred * best["eta_pfa"]
    print(f"  c-regression: c = {np.exp(reg['A']):.3f} * eta_pfa^{reg['b']:.3f} "
          f"(x/÷ {band:.3f} at 2σ)")
    print(f"  PRE-REGISTERED prediction for the L1b optimum: "
          f"eta = {eta_pred:.2f} in [{eta_pred / band:.2f}, {eta_pred * band:.2f}]")
    proj = project_l1a_best()
    cost = mesh_cost(best)
    print(f"  L1a-best projection: eta_pfa {proj['eta_pfa_full']:.2f} -> "
          f"{proj['eta_pfa_projected']:.2f} (K<=5 truncation)")
    print(f"  mesh: panels~{cost['panels_total_est']} "
          f"cost~{cost['cost_est_s']:.0f}s budget_ok={cost['within_budget']}")

    trap_c = float(np.exp(reg["A"]) * trap["eta_pfa"] ** reg["b"])
    trap_eta = trap_c * trap["eta_pfa"]
    print(f"  c-law at the trapezoid ceiling ({trap['eta_pfa']:.0f}): "
          f"c={trap_c:.3f} -> eta~{trap_eta:.0f} "
          f"[{trap_eta / band:.0f}, {trap_eta * band:.0f}] (x130 extrapolation "
          "— hypothesis only, graded by the CMA's own deep evals)")
    payload = {
        "coordinate": {"material": "Au", "gap_nm": GAP_NM, "lam_over_d": LOD,
                       "ny": 8, "nwave": 2, "elems_per_r": 2,
                       "convention": "mean-plane"},
        "constraints": {"z_max": Z_MAX, "max_slope": MAX_SLOPE,
                        "K_max": K_MAX,
                        "note": "design-doc L1b set (spectral + slope); "
                                "a strict 5 nm curvature floor would "
                                "forbid the already-measured sinusoids — "
                                "reported as sensitivity only"},
        "per_K_optima": per_K,
        "best": best,
        "bandwidth_only_K5": uncon,
        "strict_curvature_K5": strict,
        "trapezoid_ceiling_hod1.8": trap,
        "sinusoid_hod1.8_eta_pfa": sin18,
        "c_regression": reg,
        "prediction_fourier_optimum": {
            "eta_pfa": best["eta_pfa"], "c_pred": c_pred,
            "eta_pred": eta_pred,
            "band_2sigma": [eta_pred / band, eta_pred * band],
            "caveat": "c-law extrapolated ~30x beyond its fitted domain "
                      "(max eta_pfa 5.13); scatter band does NOT include "
                      "extrapolation error. Consistency point: measured "
                      "c=0.457 at eta_pfa=89.3 (lod 0.5 sinusoid) vs law "
                      "0.369 — the law under-predicts c there by 24%, "
                      "i.e. it is conservative in the deep regime."},
        "prediction_trapezoid_depth_boundary": {
            "eta_pfa_ceiling": trap["eta_pfa"],
            "c_pred": trap_c, "eta_pred": trap_eta,
            "band_2sigma": [trap_eta / band, trap_eta * band],
            "basis": "the SAME c-law applied to the L1a family ceiling — "
                     "testable for FREE from the running CMA's deep "
                     "evals; this, not a Fourier search, is the "
                     "actionable prediction",
            "caveat": "~130x extrapolation; treat as a hypothesis the "
                      "CMA data will grade, never as a claim"},
        "l1a_best_projection_warm_start": proj,
        "l1a_best_interim": L1A_BEST,
        "mesh_cost": cost,
        "frozen_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    if OUT.exists():
        print(f"{OUT.name} already exists — frozen preregs are never "
              "overwritten; delete deliberately if superseding")
        return 1
    OUT.write_text(json.dumps(payload, indent=1) + "\n")
    print(f"wrote {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
