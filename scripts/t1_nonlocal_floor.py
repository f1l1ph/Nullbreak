#!/usr/bin/env python3
"""N3 — the nonlocal Lifshitz floor: where does the s^-2.2 growth actually die?

Spec: .claude/TASK_QUEUE.md Q-4 + data/research/agent_reports/theorist/
2026-08-05-new-physics.md §N3. Drops the self-imposed 5 nm fab floor and asks
what *physics* stops the |E_flat,Au(s)| ~ s^-2.2 growth below it.

Model: Kliewer-Fuchs specular-reflection model (SRM) with hydrodynamic-Drude
longitudinal response, closed-form reflection coefficients implemented in
scripts/lifshitz_ref.py (srm_r_coeffs / lifshitz_E_per_A_srm). TE stays local
(nonlocality is a longitudinal-plasmon effect in this model); the TM channel
is screened above the Thomas-Fermi-like wavevector q_s ~ wp/beta.

Two baselines are carried throughout:
  * DRUDE  — the repo-standard eps_au (wp=1.37e16, g=5.32e13). This is what
    every STATE ceiling number and the ±8-9% reflection-plane band use, so it
    is the one the validation gate runs against.
  * KK     — Drude + 3-oscillator interband background from the (uncommitted,
    Task-A) primary-source KK fit in scripts/t1_au_eps_ixi.py; constants are
    copied here with provenance so this script stays self-contained. The
    interband electrons are bound -> local; only the free-carrier part is
    given the hydrodynamic eps_L.

VALIDATION GATE (frozen in the queue entry): at s = 5 nm the SRM correction,
expressed as an equivalent rigid reflection-plane shift, must land inside the
±0.1 nm proxy band of scripts/t1_reflection_plane_systematic.py (whose ±8-9%
ratios this script independently recomputes) — or one of the two is wrong.

Sub-nm rows are DIAGNOSTIC ONLY: below ~1 nm electron tunneling shorts the
gap and at ~0.3 nm atomic granularity ends the continuum picture; the model
knows neither. They are computed solely to locate the mathematical knee of
the SRM curve.

Usage:
    python scripts/t1_nonlocal_floor.py            # full tables + JSON
    python scripts/t1_nonlocal_floor.py --check    # fast self-checks + gate
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import (  # noqa: E402
    BETA_AU, C, EPS, V_F_AU, eps_au, lifshitz_E_per_A, lifshitz_E_per_A_srm,
    srm_r_coeffs, srm_zp_quad)

# Repo-standard Drude parameters (lifshitz_ref.eps_au — the STATE baseline)
WP_DRUDE, G_DRUDE = 1.37e16, 5.32e13

# Primary-source KK fit, copied from scripts/t1_au_eps_ixi.py (Task-A,
# uncommitted as of 2026-08-06): Drude (Ordal-fitted) + 3 interband
# oscillators. Max error vs the KK curve 1.95% (0.32% above 1e15 rad/s).
WP_KK, G_KK = 8.75394 / 6.582119569e-16, 0.0393149 / 6.582119569e-16
AU_C = (4.67923, 2.25174, 0.230655)
AU_W = (6.44947e15, 2.64847e16, 1.11510e17)   # rad/s


def eps_b_kk(xi):
    """Bound-electron (interband) background of the KK fit — local."""
    xi = np.asarray(xi, dtype=float)
    out = np.ones_like(xi)
    for c, w in zip(AU_C, AU_W):
        out = out + c / (1.0 + (xi / w)**2)
    return out


def eps_au_kk(xi):
    """Full local KK-fit eps(i xi): Drude + interband background."""
    xi = np.asarray(xi, dtype=float)
    return eps_b_kk(xi) + WP_KK**2 / (xi * (xi + G_KK))


# Gap ladders (nm). PHYSICAL: down to the tunneling edge. DIAGNOSTIC: below
# it, continuum-model territory only, used to locate the SRM knee.
GAPS_PHYS = [50.0, 25.0, 10.0, 7.0, 5.0, 4.0, 3.0, 2.5, 2.0, 1.5, 1.25, 1.0]
GAPS_DIAG = [0.7, 0.5, 0.3, 0.2, 0.15, 0.1]
S_FLOOR_NM = 5.0
OUT_DEFAULT = ROOT / "data" / "artifacts" / "t1_nonlocal_floor.json"
BAND_JSON = ROOT / "data" / "artifacts" / "t1_reflection_plane_systematic.json"


def E_local(s_nm: float) -> float:
    return abs(lifshitz_E_per_A(s_nm * 1e-9, eps_au))


def E_srm(s_nm: float, beta: float = BETA_AU) -> float:
    return abs(lifshitz_E_per_A_srm(s_nm * 1e-9, wp=WP_DRUDE, g=G_DRUDE,
                                    beta=beta))


def E_local_kk(s_nm: float) -> float:
    return abs(lifshitz_E_per_A(s_nm * 1e-9, eps_au_kk))


def E_srm_kk(s_nm: float, beta: float = BETA_AU) -> float:
    return abs(lifshitz_E_per_A_srm(s_nm * 1e-9, wp=WP_KK, g=G_KK,
                                    beta=beta, eps_b_fn=eps_b_kk))


# --- Electron tunneling: gap-shorting correction (the TRUE physics floor) --
# Model class: the quantum-corrected model of plasmonics (Esteban, Nordlander
# & Aizpurua, Nat. Commun. 3, 825 (2012)) applied to the Lifshitz gap — the
# vacuum barrier acquires a free-carrier response from electrons that tunnel
# across it, represented as a homogeneous Drude "junction medium"
#
#     eps_gap(i xi, s) = 1 + wp^2 * tau(s) / (xi (xi + gamma_t))
#
# with tau(s) the barrier transmission. Primary: tau = exp(-2 kappa_t s),
# the WKB transmission through a rectangular barrier of height W (the Au
# work function), kappa_t = sqrt(2 m_e W)/hbar (Simmons, JAP 34, 1793
# (1963)). Aggressive bracket: tau = exp(-kappa_t s), the midgap density of
# the two overlapping evanescent tails (more shorting, earlier saturation).
# tau -> 1 as s -> 0 recovers a metal-filled gap (E -> 0: contact), which is
# the model's honest failure mode — real contact is metallic cohesion at
# -2*gamma_Au ~ -3 J/m^2, chemistry this fluctuation model cannot see.
#
# The medium combines with the SRM surfaces in the impedance language: the
# metal's z_p and kappa_1 are ambient-independent surface properties
# (recovered exactly from srm_r_coeffs' vacuum r's), and
#
#     r_TM = (kappa3/eps3 - z_p)/(kappa3/eps3 + z_p),
#     r_TE = (kappa3 - kappa1)/(kappa3 + kappa1),   propagator e^{-2 kappa3 s}
#
# with kappa3 = sqrt(k^2 + eps3 xi^2/c^2). eps3 = 1 collapses to the
# vacuum-gap SRM path bit-exactly (pinned by test).
M_E, E_CH, HBAR_SI = 9.109e-31, 1.602e-19, 1.0546e-34
W_AU_EV = 5.10                       # Au work function, eV


def kappa_tunnel(W_eV: float = W_AU_EV) -> float:
    """WKB decay constant sqrt(2 m W)/hbar, 1/m."""
    return np.sqrt(2.0 * M_E * W_eV * E_CH) / HBAR_SI


def tau_tunnel(s_m: float, W_eV: float = W_AU_EV, mode: str = "wkb") -> float:
    """Barrier transmission: 'wkb' = exp(-2 kappa s) (primary),
    'midgap' = exp(-kappa s) (aggressive upper bracket)."""
    kt = kappa_tunnel(W_eV)
    return float(np.exp(-(2.0 if mode == "wkb" else 1.0) * kt * s_m))


def lifshitz_E_per_A_srm_gap(d: float, tau: float, wp=WP_DRUDE, g=G_DRUDE,
                             beta=BETA_AU, eps_b_fn=None, gamma_t=G_DRUDE,
                             variant: str = "conductance") -> float:
    """|E|/A (J/m^2, returned negative) for two identical SRM half-spaces
    separated by the tunneling Drude junction medium with transmission tau.

    Two standard parametrizations, both with the same DC conductance
    sigma_DC = eps0 wp^2 tau / gamma_t and both recovering the plate metal
    at tau=1 (contact, E -> 0) and vacuum at tau=0:
      'conductance' — QCM-faithful: full carrier density, barrier acts as
        resistance, eps3 = 1 + wp^2/(xi (xi + gamma_t/tau)). Its diffusive
        1/xi tail extends up to gamma_t/tau, so it shorts the mid-xi band
        hardest — the pessimistic (max-suppression) member.
      'density' — reduced density, metallic scattering:
        eps3 = 1 + wp^2 tau/(xi (xi + gamma_t)) — the optimistic member.
    """
    def integrand(logxi, logk):
        xi, k = np.exp(logxi), np.exp(logk)
        rTM_v, rTE_v = srm_r_coeffs(xi, k, wp=wp, g=g, beta=beta,
                                    eps_b_fn=eps_b_fn)
        k0 = xi / C
        kap = np.sqrt(k**2 + k0**2)
        zp = kap * (1.0 - rTM_v) / (1.0 + rTM_v)      # ambient-independent
        kap1 = kap * (1.0 - rTE_v) / (1.0 + rTE_v)
        if tau == 0.0:
            e3 = 1.0
        elif variant == "conductance":
            e3 = 1.0 + wp**2 / (xi * (xi + gamma_t / tau))
        else:
            e3 = 1.0 + wp**2 * tau / (xi * (xi + gamma_t))
        kap3 = np.sqrt(k**2 + e3 * k0**2)
        rTM = (kap3 / e3 - zp) / (kap3 / e3 + zp)
        rTE = (kap3 - kap1) / (kap3 + kap1)
        x = np.exp(-2 * kap3 * d)
        return (np.log1p(-rTM**2 * x) + np.log1p(-rTE**2 * x)) * k * k * xi

    lx = np.linspace(np.log(1e11), np.log(1e19), 400)
    lk = np.linspace(np.log(1e4), np.log(1e12), 400)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    from scipy import integrate as _int
    inner = _int.trapezoid(integrand(XX, KK), lk, axis=1)
    from lifshitz_ref import HBAR
    return HBAR / (4 * np.pi**2) * _int.trapezoid(inner, lx)


def E_srm_tun(s_nm: float, W_eV: float = W_AU_EV, mode: str = "wkb",
              variant: str = "conductance", kk: bool = False,
              gamma_t: float = G_DRUDE) -> float:
    """|E| with SRM + tunneling junction medium, Drude or KK baseline."""
    tau = tau_tunnel(s_nm * 1e-9, W_eV, mode)
    if kk:
        return abs(lifshitz_E_per_A_srm_gap(s_nm * 1e-9, tau, wp=WP_KK,
                                            g=G_KK, eps_b_fn=eps_b_kk,
                                            gamma_t=gamma_t, variant=variant))
    return abs(lifshitz_E_per_A_srm_gap(s_nm * 1e-9, tau, gamma_t=gamma_t,
                                        variant=variant))


def equivalent_shift_nm(s_nm: float, e_nonlocal: float) -> float:
    """Per-surface rigid shift delta with E_local(s + 2*delta) = e_nonlocal.

    This is the exact currency of t1_reflection_plane_systematic.py (rigid
    shift == gap relabelling s_eff = s + 2*shift), so the gate is a direct
    number-to-number comparison."""
    f = lambda d_nm: E_local(s_nm + 2 * d_nm) - e_nonlocal
    return optimize.brentq(f, 0.0, 1.0, xtol=1e-4)


def running_exponent(s_nm: np.ndarray, e: np.ndarray) -> np.ndarray:
    """p(s) = -d ln|E| / d ln s by central differences on the ladder."""
    ln_s, ln_e = np.log(s_nm), np.log(e)
    return -np.gradient(ln_e, ln_s)


def self_checks(verbose: bool = True) -> bool:
    """(1) beta=0 == local Fresnel bit-exactly on the shared quadrature;
    (2) closed-form z_p == direct q_z quadrature; (3) |r| <= 1 (passivity)."""
    a = lifshitz_E_per_A_srm(5e-9, wp=WP_DRUDE, g=G_DRUDE, beta=0.0)
    b = lifshitz_E_per_A(5e-9, eps_au)
    ok1 = abs(a - b) / abs(b) < 1e-12

    worst = 0.0
    for xi, k in [(1e12, 1e6), (1e14, 1e8), (3e16, 1e8), (3e16, 5e8),
                  (1e17, 2e9), (1e15, 1e10), (1e18, 1e7)]:
        rTM, _ = srm_r_coeffs(xi, k)
        kap = np.sqrt(k**2 + (xi / C)**2)
        zp_cf = kap * (1 - rTM) / (1 + rTM)
        worst = max(worst, abs(zp_cf - srm_zp_quad(xi, k)) / srm_zp_quad(xi, k))
    ok2 = worst < 5e-4

    xi = np.logspace(11, 19, 60)[:, None]
    k = np.logspace(4, 12, 60)[None, :]
    rTM, rTE = srm_r_coeffs(xi, k)
    ok3 = bool(np.all(np.abs(rTM) <= 1.0) and np.all(np.abs(rTE) <= 1.0))

    if verbose:
        print(f"self-check  beta=0 vs local @5nm: rel "
              f"{abs(a - b) / abs(b):.2e} -> {'PASS' if ok1 else 'FAIL'}")
        print(f"self-check  closed-form z_p vs q_z quadrature: worst "
              f"{worst:.2e} -> {'PASS' if ok2 else 'FAIL'}")
        print(f"self-check  passivity |r|<=1 on 60x60 grid: "
              f"{'PASS' if ok3 else 'FAIL'}")
    return ok1 and ok2 and ok3


def validation_gate(verbose: bool = True) -> dict:
    """At 5 nm: recompute the rigid ±0.1 nm band, cross-check it against the
    committed JSON, and require the SRM correction to land inside it."""
    base = E_local(S_FLOOR_NM)
    band = {sh: E_local(S_FLOOR_NM + 2 * sh) / base for sh in (0.1, -0.1)}
    lo, hi = band[0.1], band[-0.1]      # +shift weakens, -shift strengthens

    committed = None
    if BAND_JSON.exists():
        j = json.loads(BAND_JSON.read_text())
        sh = j["E_flat_Au"]["5"]["shifts"]
        committed = {"+0.1": sh["+0.1"]["ratio"], "-0.1": sh["-0.1"]["ratio"]}
        band_ok = (abs(committed["+0.1"] - lo) < 1e-6
                   and abs(committed["-0.1"] - hi) < 1e-6)
    else:
        band_ok = True   # nothing to cross-check against

    e_srm = E_srm(S_FLOOR_NM)
    ratio = e_srm / base
    delta = equivalent_shift_nm(S_FLOOR_NM, e_srm)
    inside = lo <= ratio <= hi and 0.0 <= delta <= 0.1
    ok = band_ok and inside

    if verbose:
        print(f"gate  rigid ±0.1 nm band @5 nm (recomputed): "
              f"[{lo:.4f}, {hi:.4f}] "
              f"({(lo - 1) * 100:+.1f}% / {(hi - 1) * 100:+.1f}%)")
        if committed:
            print(f"gate  committed JSON band:                  "
                  f"[{committed['+0.1']:.4f}, {committed['-0.1']:.4f}] "
                  f"-> {'MATCH' if band_ok else 'MISMATCH'}")
        print(f"gate  SRM @5 nm: ratio {ratio:.4f} ({(ratio - 1) * 100:+.1f}%), "
              f"equivalent shift {delta:+.4f} nm/surface")
        print(f"gate  SRM inside the ±0.1 nm band: "
              f"{'PASS' if inside else 'FAIL'}")
    return {"band_recomputed": [float(lo), float(hi)],
            "band_committed": committed, "band_match": bool(band_ok),
            "srm_ratio_5nm": float(ratio), "equivalent_shift_nm": float(delta),
            "inside_band": bool(inside), "pass": bool(ok)}


GAPS_TUN = [1.5, 1.25, 1.0, 0.85, 0.7, 0.6, 0.5, 0.45, 0.4, 0.35,
            0.3, 0.25, 0.2, 0.15, 0.1]
OUT_TUN = ROOT / "data" / "artifacts" / "t1_tunneling_floor.json"
TWO_GAMMA_AU = (2.4, 3.0)   # 2*surface energy of Au, J/m^2 (DFT..poly-exp)


def _knee(gaps: np.ndarray, e: np.ndarray, cross: np.ndarray):
    """(s_peak, E_peak) where growth dies: the maximum of |E(s)| over rows
    not flagged as adhesion-crossover, refined by a parabola in log-log;
    None if |E| is still rising at the smallest clean gap."""
    ok = ~cross
    g, ee = gaps[ok], e[ok]
    i = int(np.argmax(ee))
    if i == len(ee) - 1:            # still rising at the clean end
        return None, None
    if i == 0:
        return float(g[0]), float(ee[0])
    x, y = np.log(g[i - 1:i + 2]), np.log(ee[i - 1:i + 2])
    a, b, c = np.polyfit(x, y, 2)
    xv = -b / (2 * a)
    return float(np.exp(xv)), float(np.exp(a * xv**2 + b * xv + c))


def tunneling_analysis(write_json: bool = True) -> dict:
    """N3b: SRM + tunneling gap-shorting — pin the true physics floor."""
    gaps = np.array(GAPS_TUN)
    base5 = E_local(S_FLOOR_NM)
    e_srm = np.array([E_srm(s) for s in gaps])

    variants = {
        "cond_wkb": dict(mode="wkb", variant="conductance"),
        "dens_wkb": dict(mode="wkb", variant="density"),
        "cond_mid": dict(mode="midgap", variant="conductance"),
    }
    curves, out_v = {}, {}
    for name, kw in variants.items():
        e = np.array([E_srm_tun(s, **kw) for s in gaps])
        supp = e / e_srm
        # adhesion-crossover flag: once the suppression curve has passed its
        # minimum (junction self-attraction dominating), the fluctuation
        # model is out of validity — exclude from knee/peak logic
        imin = int(np.argmin(supp))
        cross = np.arange(len(gaps)) > imin
        p = running_exponent(gaps, e)
        s_peak, e_peak = _knee(gaps, e, cross)
        curves[name] = (e, supp, p, cross)
        out_v[name] = {"E": e.tolist(), "suppression": supp.tolist(),
                       "p": p.tolist(),
                       "crossover_below_nm": float(gaps[imin]),
                       "s_peak_nm": s_peak, "E_peak": e_peak,
                       "gain_peak": (e_peak / base5) if e_peak else None}

    print("\n=== N3b: |E_flat,Au(s)| with SRM + tunneling gap-shorting "
          "(Drude baseline; supp = ratio to SRM-only) ===")
    hdr = (f"{'s_nm':>6} {'E_SRM':>11}"
           + "".join(f"{n + ' supp':>15}{'p':>7}" for n in variants))
    print(hdr)
    for i, s in enumerate(gaps):
        row = f"{s:6.2f} {e_srm[i]:11.4e}"
        for name in variants:
            e, supp, p, cross = curves[name]
            tag = "*" if cross[i] else " "
            row += f"{supp[i]:14.4f}{tag}{p[i]:7.2f}"
        print(row)
    print("  (* = adhesion-crossover regime: junction self-attraction "
          "dominates, fluctuation model invalid)")

    for name, v in out_v.items():
        if v["s_peak_nm"]:
            print(f"  {name}: growth DIES at s* = {v['s_peak_nm']:.2f} nm, "
                  f"E_peak = {v['E_peak']:.3e} J/m^2 = "
                  f"x{v['gain_peak']:.0f} vs the 5 nm ceiling")
        else:
            print(f"  {name}: growth does NOT die above the crossover "
                  f"({v['crossover_below_nm']:g} nm)")

    # barrier-height sensitivity (image-force lowering -> W_eff < 5.1 eV)
    print("\n=== barrier sensitivity, conductance/WKB (supp at s) ===")
    wsens = {}
    print(f"{'s_nm':>6}" + "".join(f"{f'W={w} eV':>12}" for w in (5.1, 3.5, 2.0)))
    for s in [0.7, 0.5, 0.4, 0.3]:
        row = {f"{w:g}": E_srm_tun(s, W_eV=w) / E_srm(s) for w in (5.1, 3.5, 2.0)}
        wsens[f"{s:g}"] = row
        print(f"{s:6.2f}" + "".join(f"{row[f'{w:g}']:12.4f}" for w in (5.1, 3.5, 2.0)))
    print("  (lower barrier -> knee moves OUT toward ~0.5-0.65 nm; "
          "kappa scales as sqrt(W))")

    # KK baseline spot-check
    e5kk = E_local_kk(S_FLOOR_NM)
    print("\n=== KK baseline, conductance/WKB ===")
    kkrows = {}
    for s in [1.0, 0.7, 0.5, 0.4, 0.3]:
        e = E_srm_tun(s, kk=True)
        kkrows[f"{s:g}"] = {"E": e, "gain_vs_kk5nm": e / e5kk}
        print(f"  s={s:4} nm: E = {e:.4e} J/m^2, x{e / e5kk:.1f} vs KK 5 nm "
              f"ceiling ({e5kk:.4e})")

    # certifiable-tier gains (tunneling charged, every variant)
    print("\n=== gains vs the 5 nm ceiling with tunneling charged ===")
    tiers = {}
    for s in [1.5, 1.0, 0.7, 0.5]:
        i = list(gaps).index(s)
        worst = min(curves[n][0][i] for n in variants)
        tiers[f"{s:g}"] = worst / base5
        print(f"  s={s:4} nm: worst-variant gain x{worst / base5:.1f}")

    emax = max(v["E_peak"] for v in out_v.values() if v["E_peak"])
    print(f"\nadhesion anchor: peak fluctuation |E| = {emax:.2e} J/m^2 = "
          f"{emax / TWO_GAMMA_AU[1] * 100:.1f}% of 2*gamma_Au "
          f"(~{TWO_GAMMA_AU[0]}-{TWO_GAMMA_AU[1]} J/m^2) — contact cohesion "
          f"dwarfs the Casimir channel but is chemistry, not gap energy")

    result = {
        "spec": "TASK_QUEUE Q-7 / N3b tunneling floor",
        "model": "QCM-style Drude junction medium (Esteban et al. 2012) x "
                 "SRM surfaces; tau_wkb=exp(-2 kappa s), kappa=sqrt(2mW)/hbar",
        "kappa_t_per_m": kappa_tunnel(), "W_eV": W_AU_EV,
        "gaps_nm": gaps.tolist(), "E_srm_only": e_srm.tolist(),
        "variants": out_v, "barrier_sensitivity": wsens,
        "kk_conductance_wkb": kkrows, "worst_variant_gains": tiers,
        "two_gamma_au_J_per_m2": TWO_GAMMA_AU,
    }
    if write_json:
        OUT_TUN.parent.mkdir(parents=True, exist_ok=True)
        OUT_TUN.write_text(json.dumps(result, indent=2) + "\n")
        print(f"\nwrote {OUT_TUN}")
    return result


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="self-checks + validation gate only (fast)")
    ap.add_argument("--tunneling", action="store_true",
                    help="N3b tunneling-floor analysis (writes "
                         f"{OUT_TUN})")
    ap.add_argument("--json", nargs="?", const=str(OUT_DEFAULT), default=None,
                    metavar="PATH", help=f"write JSON (default {OUT_DEFAULT})")
    args = ap.parse_args()

    if args.tunneling:
        ok = self_checks()
        if not ok:
            raise SystemExit("self-checks FAILED")
        tunneling_analysis()
        return 0

    ok = self_checks()
    gate = validation_gate()
    if args.check:
        return 0 if (ok and gate["pass"]) else 1
    if not (ok and gate["pass"]):
        raise SystemExit("self-check or validation gate FAILED — "
                         "refusing to report numbers")

    gaps = np.array(GAPS_PHYS + GAPS_DIAG)
    e_loc = np.array([E_local(s) for s in gaps])
    e_srm = np.array([E_srm(s) for s in gaps])
    e_lkk = np.array([E_local_kk(s) for s in gaps])
    e_skk = np.array([E_srm_kk(s) for s in gaps])
    p_loc, p_srm = running_exponent(gaps, e_loc), running_exponent(gaps, e_srm)
    p_skk = running_exponent(gaps, e_skk)

    print("\n=== |E_flat,Au(s)| local vs nonlocal (J/m^2; DIAG = below the "
          "tunneling/granularity floor, model-diagnostic only) ===")
    print(f"{'s_nm':>6} {'E_local':>12} {'E_SRM':>12} {'ratio':>7} "
          f"{'p_loc':>6} {'p_SRM':>6}   {'E_loc_KK':>12} {'E_SRM_KK':>12} "
          f"{'ratio':>7} {'p_SRM_KK':>8}")
    for i, s in enumerate(gaps):
        tag = "  DIAG" if s < 1.0 else ""
        print(f"{s:6.2f} {e_loc[i]:12.4e} {e_srm[i]:12.4e} "
              f"{e_srm[i] / e_loc[i]:7.4f} {p_loc[i]:6.3f} {p_srm[i]:6.3f}   "
              f"{e_lkk[i]:12.4e} {e_skk[i]:12.4e} {e_skk[i] / e_lkk[i]:7.4f} "
              f"{p_skk[i]:8.3f}{tag}")

    # Where does the growth die? Knee = running exponent through zero;
    # half-dead = exponent at half its 5-50 nm local value.
    p_ref = p_loc[gaps >= 5.0].mean()
    onset = {}
    for thr, name in [(0.9, "ratio_0.90"), (0.5, "ratio_0.50")]:
        r = e_srm / e_loc
        idx = np.where(r < thr)[0]
        onset[name] = float(np.interp(np.log(thr), np.log(r[idx[0] - 1:
                            idx[0] + 1][::-1]), np.log(gaps[idx[0] - 1:
                            idx[0] + 1][::-1]))) if len(idx) else None
    onset = {k: (np.exp(v) if v is not None else None)
             for k, v in onset.items()}
    half = np.where(p_srm < p_ref / 2)[0]
    knee = np.where(p_srm <= 0.0)[0]
    s_half = float(gaps[half[0]]) if len(half) else None
    s_knee = float(gaps[knee[0]]) if len(knee) else None
    print(f"\nlocal reference exponent (5-50 nm): {p_ref:.3f}")
    print(f"SRM correction reaches 10% at s ~ {onset['ratio_0.90']:.2f} nm; "
          f"50% at s ~ "
          + (f"{onset['ratio_0.50']:.2f} nm" if onset["ratio_0.50"]
             else "(not reached)"))
    print(f"growth half-dead (p_SRM < {p_ref / 2:.2f}) at s ~ "
          + (f"{s_half:g} nm" if s_half else "(not reached on ladder)"))
    print(f"growth knee (p_SRM <= 0, true saturation) at s ~ "
          + (f"{s_knee:g} nm" if s_knee else "(not reached on ladder)"))
    print(f"[analytic scale: q_s^-1 = beta/wp = "
          f"{BETA_AU / WP_DRUDE * 1e9:.3f} nm/surface]")

    # Equivalent rigid shift per surface, physical gaps only
    print("\n=== SRM as an equivalent rigid reflection-plane shift ===")
    shifts = {}
    for s in [10.0, 5.0, 3.0, 2.0, 1.5, 1.0]:
        d = equivalent_shift_nm(s, E_srm(s))
        shifts[f"{s:g}"] = d
        print(f"  s={s:5.1f} nm: delta_eff = {d:+.4f} nm/surface")
    print("  (all positive = plane recedes into the metal = weaker binding; "
          "the HDM has no spill-out, so this sign is a model property, not "
          "a measurement — the ±band stays two-sided)")

    # What moving the floor buys, nonlocality on
    print("\n=== Floor-lowering gains vs |E_local(5 nm)| ===")
    base5 = E_local(S_FLOOR_NM)
    gains = {}
    print(f"{'s_nm':>6} {'local x':>9} {'SRM x':>9} {'SRM_KK x':>9}")
    for s in [5.0, 4.0, 3.0, 2.5, 2.0, 1.5, 1.0]:
        i = list(gaps).index(s)
        gains[f"{s:g}"] = {"local": e_loc[i] / base5, "srm": e_srm[i] / base5,
                           "srm_kk": e_skk[i] / (e_lkk[list(gaps).index(5.0)])}
        print(f"{s:6.1f} {e_loc[i] / base5:9.2f} {e_srm[i] / base5:9.2f} "
              f"{gains[f'{s:g}']['srm_kk']:9.2f}")

    # beta sensitivity
    print("\n=== beta sensitivity (ratio SRM/local) ===")
    betas = {"sqrt(1/3)vF": np.sqrt(1 / 3) * V_F_AU,
             "sqrt(3/5)vF": BETA_AU, "1.0 vF": V_F_AU}
    sens = {}
    print(f"{'s_nm':>6}" + "".join(f"{n:>14}" for n in betas))
    for s in [5.0, 2.0, 1.0]:
        row = {n: E_srm(s, beta=b) / E_local(s) for n, b in betas.items()}
        sens[f"{s:g}"] = row
        print(f"{s:6.1f}" + "".join(f"{row[n]:14.4f}" for n in betas))

    result = {
        "spec": "TASK_QUEUE Q-4 / theorist 2026-08-05 §N3",
        "model": "Kliewer-Fuchs SRM + hydrodynamic Drude, closed-form r's "
                 "(lifshitz_ref.srm_r_coeffs); TE local; beta=sqrt(3/5)*vF",
        "drude": {"wp": WP_DRUDE, "g": G_DRUDE, "beta": BETA_AU,
                  "v_F": V_F_AU},
        "kk_fit": {"wp": WP_KK, "g": G_KK, "C": AU_C, "W": AU_W,
                   "provenance": "scripts/t1_au_eps_ixi.py (Task-A, "
                                 "uncommitted 2026-08-06)"},
        "self_checks_pass": ok,
        "validation_gate": gate,
        "gaps_nm": gaps.tolist(),
        "diagnostic_below_nm": 1.0,
        "E_local": e_loc.tolist(), "E_srm": e_srm.tolist(),
        "E_local_kk": e_lkk.tolist(), "E_srm_kk": e_skk.tolist(),
        "p_local": p_loc.tolist(), "p_srm": p_srm.tolist(),
        "p_srm_kk": p_skk.tolist(),
        "onset": {"ratio_0.90_nm": onset["ratio_0.90"],
                  "ratio_0.50_nm": onset["ratio_0.50"],
                  "half_dead_nm": s_half, "knee_nm": s_knee},
        "equivalent_shift_nm": shifts,
        "gains_vs_local5nm": gains,
        "beta_sensitivity": sens,
    }
    if args.json:
        p = Path(args.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(result, indent=2) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
