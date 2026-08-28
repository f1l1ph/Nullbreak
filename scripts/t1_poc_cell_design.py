#!/usr/bin/env python3
"""T1 PoC measurement-cell design calculator (CPU-only, no Docker, no SCUFF).

Supports `data/research/agent_reports/coordinator/2026-08-29-poc-measurement-design.md`.

Question: what would it take to MEASURE the L1a champion's corrugation
enhancement, and is it measurable at all?

Inputs (ground truth, all read from disk or reproduced from frozen numbers):
  data/t1_cmaes/run-001/winner_g8.json   champion params + eta_ny16 = 84.5408
  scripts/t1_cmaes.py                    GAP_NM = 50, LOD = 1.0, MATERIAL = Au
  foundry.profile_mesh.trapezoid         the L1a profile family
  scripts/lifshitz_ref.py                eps_au (Drude wp=1.37e16, g=5.32e13)

Everything here is PFA-level (material-aware proximity-force) plus exact
flat-plate Lifshitz.  It is a DESIGN calculator: it sizes an experiment and
prices its systematics.  It does NOT produce a Casimir result -- every
beyond-PFA number quoted in the report is the frozen SCUFF measurement
eta_ny16 = 84.5408, never anything computed here.

    --check   6 pins against frozen repo numbers (~15 s)
    --all     full design sweep, JSON on stdout
"""
import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

from lifshitz_ref import EPS, lifshitz_E_per_A                    # noqa: E402
from lifshitz_multilayer import lifshitz_nlayer_E_per_A           # noqa: E402
from foundry.profile_mesh import trapezoid                        # noqa: E402
from scipy.interpolate import CubicSpline                         # noqa: E402

GAP_NM, LOD = 50.0, 1.0
EPS0 = 8.8541878128e-12
E_YOUNG_AU = 79e9

W = json.loads((REPO / "data/t1_cmaes/run-001/winner_g8.json").read_text())
HOD = W["params"]["hod"]
FDUTY = W["params"]["f"]
ALPHA = W["params"]["alpha_deg"]
RNM = W["params"]["r_nm"]
ETA_NY16 = W["eta_ny16"]

eps_au = EPS["Au"]

# --- flat-Au Lifshitz interpolant (log-log cubic spline; pinned in --check) --
_S_GRID = np.exp(np.linspace(math.log(0.8), math.log(20000.0), 300))
_E_GRID = np.array([lifshitz_E_per_A(s * 1e-9, eps_au) for s in _S_GRID])
_SPL = CubicSpline(np.log(_S_GRID), np.log(-_E_GRID))


def Ef(s_nm: float) -> float:
    """Flat Au|Au Casimir energy per unit area, J/m^2 (negative)."""
    return -math.exp(float(_SPL(math.log(s_nm))))


def Pf(s_nm: float, rel: float = 1e-3) -> float:
    """Flat-plate Casimir pressure (negative = attractive), Pa."""
    h = s_nm * rel
    return -(Ef(s_nm + h) - Ef(s_nm - h)) / (2 * h * 1e-9)


def p_exp(s_nm: float, rel: float = 1e-2) -> float:
    """Local exponent p of |E_flat| ~ s^-p."""
    a, b = s_nm * (1 - rel), s_nm * (1 + rel)
    return -(math.log(-Ef(b)) - math.log(-Ef(a))) / (math.log(b) - math.log(a))


# ----------------------------------------------------------------- geometry --
def profile_xy(hod=HOD, f=FDUTY, alpha=ALPHA, r=RNM, scale=1.0):
    """(dy, z_mid) of one period in nm, scaled by `scale`. Raises ValueError."""
    pr = trapezoid(hod, LOD, f, alpha, r, GAP_NM)
    y, z = pr.dense(8192)
    y, z = y * GAP_NM * scale, z * GAP_NM * scale
    return np.diff(y), 0.5 * (z[1:] + z[:-1]), pr


def E_pfa(d_nm, hod=HOD, f=FDUTY, alpha=ALPHA, r=RNM, scale=1.0):
    """Material-aware PFA energy/area of the (scaled) profile at mean-plane d."""
    dy, zm, _ = profile_xy(hod, f, alpha, r, scale)
    s = d_nm - zm
    if s.min() <= 0.5:
        raise ValueError("profile touches the counter-plate")
    return float(np.sum(dy * np.array([Ef(float(v)) for v in s]))) \
        / (LOD * GAP_NM * scale)


def eta_E(d_nm, **kw):
    """PFA energy ratio (the quantity eta is defined on)."""
    return E_pfa(d_nm, **kw) / Ef(d_nm)


def eta_F(d_nm, rel=2e-3, **kw):
    """PFA pressure ratio (what a mesa force / sphere force-gradient sees)."""
    h = d_nm * rel
    return (E_pfa(d_nm + h, **kw) - E_pfa(d_nm - h, **kw)) \
        / (Ef(d_nm + h) - Ef(d_nm - h))


def geometry(scale=1.0):
    h = HOD * GAP_NM * scale
    lam = LOD * GAP_NM * scale
    w = h / math.tan(math.radians(ALPHA))
    top = FDUTY * lam - w
    b2 = (1 - FDUTY) * lam - w
    return dict(scale=scale, period_nm=lam, depth_nm=h, wall_run_nm=w,
                ridge_top_nm=top, trench_bottom_nm=b2, fillet_nm=RNM * scale,
                s_min_nm=GAP_NM * scale - h / 2, s_max_nm=GAP_NM * scale + h / 2,
                mean_gap_nm=GAP_NM * scale, aspect_ridge=h / top)


# --------------------------------------------------------------------- pins --
PINS = [
    ("P1 eta_pfa_PEC == summary.json eta_pfa_profile", 271.92002174994366, 1e-9),
    ("P2 dispersion factor (STATE 0.183)", 0.183, 3e-3),
    ("P3 diffraction factor (STATE 1.700)", 1.700, 3e-3),
    ("P4 eta_max closest-approach (STATE 158.35)", 158.35, 1e-3),
    ("P5 |E_flat|(5 nm) (STATE 2.073e-4 J/m^2)", 2.073e-4, 1e-3),
    ("P6 |E_flat|(50 nm) (S2 target 1.233e-6 J/m^2)", 1.233e-6, 1e-3),
]


def run_check():
    g = geometry()
    # fresh profile: eta_pfa() must use profile_mesh's own default dense grid,
    # not the 8192-point grid profile_xy() caches (midpoint rule, dev ~1.5e-6)
    pr = trapezoid(HOD, LOD, FDUTY, ALPHA, RNM, GAP_NM)
    vals = [pr.eta_pfa(),
            eta_E(50.0) / pr.eta_pfa(),
            ETA_NY16 / eta_E(50.0),
            Ef(g["s_min_nm"]) / Ef(50.0),
            abs(Ef(5.0)),
            abs(Ef(50.0))]
    ok = True
    for (name, want, tol), got in zip(PINS, vals):
        dev = abs(got / want - 1.0)
        flag = "PASS" if dev <= tol else "FAIL"
        ok &= dev <= tol
        print(f"{flag}  {name:52s} got={got:.6g} want={want:.6g} dev={dev:.2e}")
    # spline fidelity
    worst = max(abs(Ef(s) / lifshitz_E_per_A(s * 1e-9, eps_au) - 1.0)
                for s in [1.3, 5.146, 50.0, 213.0, 1030.0, 4100.0])
    flag = "PASS" if worst < 1e-6 else "FAIL"
    ok &= worst < 1e-6
    print(f"{flag}  P7 spline vs direct Lifshitz                          "
          f"worst dev={worst:.2e}")
    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


# --------------------------------------------------------------------- main --
def run_all():
    out = {"provenance": {
        "champion": W["params"], "eta_ny16": ETA_NY16,
        "g8_dev": W["g8_dev"], "g8_pass": W["pass"],
        "coordinate": {"material": "Au", "gap_nm": GAP_NM, "lam_over_d": LOD},
        "eps_model": "lifshitz_ref.eps_au (Drude, wp=1.37e16, g=5.32e13) "
                     "-- NOT interband-audited, see report Sec. 9"}}

    out["geometry_design_point"] = geometry(1.0)
    _, _, pr = profile_xy()
    out["design_point"] = dict(
        eta_pfa_PEC=pr.eta_pfa(),
        eta_pfa_material=eta_E(50.0),
        dispersion_factor=eta_E(50.0) / pr.eta_pfa(),
        eta_measured_scuff_ny16=ETA_NY16,
        diffraction_factor_g=ETA_NY16 / eta_E(50.0),
        eta_F_pfa=eta_F(50.0),
        eta_max_closest_approach=Ef(geometry()["s_min_nm"]) / Ef(50.0),
        E_per_A_J_m2=ETA_NY16 * Ef(50.0),
        u_J_m3=ETA_NY16 * Ef(50.0) / 50e-9,
        log10_abs_u=math.log10(abs(ETA_NY16 * Ef(50.0) / 50e-9)))

    # (a) fixed structure, vary the mean gap: does a large-d curve test anything?
    rows = []
    for d in [50, 55, 60, 70, 80, 100, 125, 150, 200, 300, 500, 1000]:
        rows.append(dict(d_nm=d, s_min_nm=d - HOD * GAP_NM / 2,
                         eta_E_pfa=eta_E(d), eta_F_pfa=eta_F(d),
                         eta_max=Ef(d - HOD * GAP_NM / 2) / Ef(d),
                         P_flat_Pa=Pf(d)))
    out["fixed_structure_vs_gap"] = rows

    # (a2) effective-medium (large-d) limit: grating -> homogeneous layer
    fbar = FDUTY
    h = HOD * GAP_NM

    def _mg(x):
        e = np.asarray(eps_au(x), float)
        return 1 + 3 * fbar * (e - 1) / (e + 2 - fbar * (e - 1))

    def _wpar(x):
        return 1 + fbar * (np.asarray(eps_au(x), float) - 1)

    def _wperp(x):
        e = np.asarray(eps_au(x), float)
        return 1 / (fbar / e + (1 - fbar))

    ema = []
    for d in [200, 300, 500, 1000]:
        st = d - h / 2
        row = dict(d_nm=d, s_top_nm=st, eta_pfa=eta_E(d))
        for nm, fn in (("MG", _mg), ("Wiener_hi", _wpar), ("Wiener_lo", _wperp)):
            row["eta_" + nm] = lifshitz_nlayer_E_per_A(
                st * 1e-9, eps_au, [(fn, h * 1e-9)], eps_au) / Ef(d)
        ema.append(row)
    out["ema_large_gap"] = ema

    # (b) geometrically scaled cells
    scaled = []
    for S in [1, 2, 4, 6, 8, 10, 20]:
        g = geometry(S)
        d = GAP_NM * S
        g.update(eta_E_pfa=eta_E(d, scale=S), eta_F_pfa=eta_F(d, scale=S),
                 eta_max=Ef(g["s_min_nm"]) / Ef(d), P_flat_Pa=Pf(d),
                 P_corr_Pa=Pf(d) * eta_F(d, scale=S),
                 p_exp_at_s_min=p_exp(g["s_min_nm"]))
        scaled.append(g)
    out["scaled_cells"] = scaled

    # (c) measurable curve for the two candidate scales
    for S in [4, 8]:
        rows = []
        for mult in [1.0, 1.1, 1.25, 1.5, 2.0, 3.0, 4.0]:
            d = GAP_NM * S * mult
            R = 150e-6
            eF = eta_F(d, scale=S)
            rows.append(dict(
                d_nm=d, s_min_nm=d - HOD * GAP_NM * S / 2,
                eta_E_pfa=eta_E(d, scale=S), eta_F_pfa=eF,
                F_sphere_R150_corr_N=2 * math.pi * R * abs(E_pfa(d, scale=S)),
                F_sphere_R150_flat_N=2 * math.pi * R * abs(Ef(d)),
                dFdz_sphere_R150_corr_N_m=2 * math.pi * R * abs(Pf(d)) * eF,
                dFdz_sphere_R150_flat_N_m=2 * math.pi * R * abs(Pf(d)),
                P_corr_Pa=abs(Pf(d)) * eF))
        out[f"measurable_curve_S{S}"] = rows

    # (d) transducer loads
    tr = []
    for S in [1, 4, 8]:
        d = GAP_NM * S
        eF = eta_F(d, scale=S)
        hh = d * 2e-3
        dPdz = (abs(Pf(d + hh)) * eta_F(d + hh, scale=S)
                - abs(Pf(d - hh)) * eta_F(d - hh, scale=S)) / (2 * hh * 1e-9)
        for side in [30, 100]:
            A = (side * 1e-6) ** 2
            tr.append(dict(S=S, d_nm=d, geom=f"mesa {side}x{side} um",
                           F_N=abs(Pf(d)) * eF * A, k_N_m=abs(dPdz) * A))
        for R in [50, 150, 300]:
            tr.append(dict(S=S, d_nm=d, geom=f"sphere R={R} um",
                           F_N=2 * math.pi * R * 1e-6 * abs(E_pfa(d, scale=S)),
                           k_N_m=2 * math.pi * R * 1e-6 * abs(Pf(d)) * eF))
    out["transducer_loads"] = tr

    # (e) tilt / flatness budget -- the near field is set by s_min, not d
    tilt = []
    for S in [1, 4, 8]:
        smin = geometry(S)["s_min_nm"]
        n = p_exp(smin) + 1.0
        for tgt in [0.01, 0.05]:
            u = math.sqrt(tgt * 6 / (n * (n + 1)))
            dgap = u * smin
            for L_mm in [10.0, 1.0, 0.1, 0.03]:
                th = dgap * 1e-9 / (L_mm * 1e-3)
                tilt.append(dict(S=S, s_min_nm=smin, target_frac=tgt,
                                 pressure_exponent=n, gap_var_nm=dgap,
                                 span_mm=L_mm, theta_rad=th,
                                 theta_arcsec=th * 206265))
    out["tilt_budget"] = tilt

    # (f) electrostatics
    el = []
    for S in [1, 4, 8]:
        d = GAP_NM * S
        Pc = abs(Pf(d)) * eta_F(d, scale=S)      # corrugated cell's own pressure
        Pflat = abs(Pf(d))
        row = dict(S=S, d_nm=d, P_casimir_flat_Pa=Pflat,
                   P_casimir_corr_Pa=Pc)
        for V in [1e-3, 5e-3, 10e-3, 30e-3]:
            Pe = EPS0 * V ** 2 / (2 * (d * 1e-9) ** 2)
            row[f"P_es_{int(V*1e3)}mV_Pa"] = Pe
            row[f"frac_of_flat_{int(V*1e3)}mV"] = Pe / Pflat
        row["V_for_1pct_of_flat_mV"] = 1e3 * math.sqrt(
            0.01 * Pflat * 2 * (d * 1e-9) ** 2 / EPS0)
        el.append(row)
    out["electrostatics"] = el

    # (g) roughness (PFA-level, at the closest-approach facet)
    ro = []
    for S in [1, 4, 8]:
        smin = geometry(S)["s_min_nm"]
        n = p_exp(smin)
        for sig in [0.3, 0.6, 1.0, 1.5, 2.0]:
            ro.append(dict(S=S, s_min_nm=smin, sigma_rms_nm=sig,
                           frac_correction=n * (n + 1) / 2 * (sig / smin) ** 2))
    out["roughness"] = ro

    # (h) mechanics
    me = []
    for S in [1, 4, 8]:
        g = geometry(S)
        sc = (math.pi ** 2 * E_YOUNG_AU / 4) * \
            (g["ridge_top_nm"] / (math.sqrt(12) * g["depth_nm"])) ** 2
        me.append(dict(S=S, s_min_nm=g["s_min_nm"],
                       normal_stress_on_ridge_Pa=abs(Pf(g["s_min_nm"])),
                       euler_stress_MPa=sc / 1e6,
                       lateral_P_across_trench_Pa=abs(Pf(g["trench_bottom_nm"])),
                       mean_P_corr_Pa=abs(Pf(GAP_NM * S)) * eta_F(GAP_NM * S,
                                                                  scale=S),
                       force_on_1cm2_N=abs(Pf(GAP_NM * S))
                       * eta_F(GAP_NM * S, scale=S) * 1e-4))
    out["mechanics"] = me

    # (i) fab tolerance table (errors quoted in the cell's own nm)
    for S in [1, 8]:
        base = eta_E(GAP_NM * S, scale=S)
        lam_s = LOD * GAP_NM * S
        h_s = HOD * GAP_NM * S
        rows = []

        def _add(knob, delta, **kw):
            try:
                e = eta_E(kw.pop("d", GAP_NM * S), scale=S, **kw)
                rows.append(dict(knob=knob, delta=delta, eta=e,
                                 rel=e / base - 1, status="ok"))
            except ValueError as exc:
                rows.append(dict(knob=knob, delta=delta, eta=None, rel=None,
                                 status=str(exc)))

        for dh in [-20, -10, -5, -2, 0, 2, 5, 10, 20]:
            _add("depth h", f"{dh:+g} nm", hod=(h_s + dh) / (GAP_NM * S))
        for dw in [-20, -10, -5, -2, 0, 2, 5, 10, 20]:
            _add("ridge CD", f"{dw:+g} nm", f=FDUTY + dw / lam_s)
        for da in [-4, -2, -1, -0.5, 0, 0.5, 0.775]:
            _add("sidewall alpha", f"{da:+g} deg", alpha=min(ALPHA + da, 89.5))
        rs = [10, 20, 30, 43, 60, 80, 100, 130] if S == 8 else \
             [5.0, 5.372, 6, 7, 8, 10, 12, 16]
        for rp in rs:
            _add("fillet r", f"{rp:g} nm", r=rp / S)
        for dd in [-10, -5, -2, -1, 0, 1, 2, 5, 10]:
            _add("distance zero", f"{dd:+g} nm", d=GAP_NM * S + dd)
        out[f"tolerances_S{S}"] = dict(base_eta=base, period_nm=lam_s,
                                       depth_nm=h_s, rows=rows)

    # (j) sphere-plate lateral sampling
    sp = []
    for S in [4, 8]:
        smin = geometry(S)["s_min_nm"]
        for R_um in [50, 150, 300]:
            R = R_um * 1e-6
            rho = math.sqrt(2 * R * 0.1 * smin * 1e-9)
            sp.append(dict(S=S, R_um=R_um, s_min_nm=smin,
                           rho_10pct_um=rho * 1e6,
                           periods_across=2 * rho / (LOD * GAP_NM * S * 1e-9),
                           sphere_form_error_req_nm=0.05 * smin))
    out["sphere_sampling"] = sp
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", type=str, default=None)
    a = ap.parse_args()
    if a.check:
        return run_check()
    if a.all or a.json:
        res = run_all()
        txt = json.dumps(res, indent=1, default=float)
        if a.json:
            Path(a.json).parent.mkdir(parents=True, exist_ok=True)
            Path(a.json).write_text(txt + "\n")
            print(f"wrote {a.json}")
        else:
            print(txt)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
