#!/usr/bin/env python3
"""Q-107 -- demand-side material screen (2026-09-02).

Brief hypothesis: an alloy or engineered material whose eps(i xi) is NOT
optimal for Casimir supply might be "optimised for demand", i.e. improve the
frequency-dependent matching of the Casimir stress tensor to the T2 families'
rho_req at "the dominant T2 frequencies (1-40 eV)", buying a demand-side QI
compliance margin that outweighs its supply penalty.  Falsifier (brief):
net benefit <= 0.5 orders for every candidate.

What this script establishes, in two halves:

PART A -- the demand side is MATERIAL-INDEPENDENT (a theorem, checked
numerically).  The T2 demand triple (rho_req, tau, Delta) of
docs/qi-analysis.md section 3 is a property of the metric; the Ford-Roman
ceiling rho_QI(tau) = -3 hbar / (32 pi^2 c^3 tau^4) contains hbar, c and tau
only.  Neither number has an eps(i xi) argument, so the "demand-side QI
compliance margin gain vs Ir" is identically zero for every material.
The "1-40 eV band where the soliton stresses peak" conflates two different
frequencies: 1-35 eV is where the SUPPLY integral (Lifshitz, imaginary
frequency xi) draws its weight at s = 0.7 nm (83.00 % of |E_flat|, median
7.58 eV -- Q-103 / Q-80 forensics, re-derived here in G1); the demand's own
frequency scale is hbar / tau ~ 5e-8 eV (tau = 1.4e-8 s wall crossing),
nine orders below the optical band.  The T2 stress tensors are classical GR
fields of metre-scale extent with no optical spectrum at all.

PART B -- the supply side, priced anyway so the net has a number.  Every
candidate's LOCAL |E_flat(s)| at s = 0.7 nm (physics floor) and 5 nm (record)
against the frozen Ir anchors, on the identical Lifshitz quadrature:
  * W, Pt, Rh   -- on-disk screen-grade KK spines (t1_material_screen, Q-2)
  * Au (corr)   -- Task-A reference (t1_au_eps_ixi.eps_au_fit), 11 e-/atom
  * Re, Os      -- no wide-band optical data on disk; priced by the Q-101
                   pair of bounds: like-for-like (Ir-shaped spectrum at the
                   candidate's valence-electron density) and the model-free
                   f-sum CEILING (undamped valence gas + Ir core surcharge)
  * Ir0.9Re0.1, Ir0.9W0.1, Ir0.9Os0.1  -- dilute-doped Ir, virtual-crystal
                   mixing of eps - 1 by site fraction, dopant at its CEILING
  * Ir0.5Pt0.5, Ir/Pt/Rh ternary  -- binary/ternary solid solutions with
                   valence >= 9 e-/atom, VCA of measured spines, plus the
                   POINTWISE-MAX envelope over the screened spines, which
                   bounds every VCA mixture of them (monotonicity).
Net benefit := demand gain (0) - supply penalty.  Every net is <= 0; the
absolute supply ceiling of ANY passive material at 0.7 nm is the perfect
mirror, x45.5 = +1.66 orders (roadmap section 7.1), and the demand-to-floor
gap is 32-34 orders (Q-77 / Q-104), untouched by anything here.

No Docker, no SCUFF, no Opus.  Static T = 0 local Lifshitz only.  No QI
claim is made for any Casimir configuration (F3).

Usage:
    python scripts/t1_q107_demand_material_screen.py --check
    python scripts/t1_q107_demand_material_screen.py --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import C, HBAR, eps_ir, lifshitz_E_per_A, pec      # noqa: E402
from t1_kk_core import HBAR_EVS, N_A                                  # noqa: E402
from t1_au_eps_ixi import eps_au_fit                                  # noqa: E402
from t1_material_screen import build_material, make_eps_fn            # noqa: E402
from t1_q101_heusler_ir import (N_VAL_IR, band_forensics, eps_ceiling,  # noqa: E402
                                eps_scaled_ir, Gates)

# ---- frozen anchors -------------------------------------------------------
E_IR_5NM = 4.129250e-4          # J/m^2  |E_flat,Ir(5 nm)|
E_IR_FLOOR_LOCAL = 2.777502e-2  # J/m^2  |E_flat,Ir(0.7 nm)| local
BAND_FRAC, XI_MEDIAN_EV = 0.8300, 7.58      # Q-103 / Q-80 forensics
U_STAR = 1.456e7                # J/m^3  N8 supply floor (Q-104 / roadmap)
A_QI = 3.0 * HBAR / (32.0 * np.pi ** 2 * C ** 3)   # J s^4 m^-3  (qi-analysis 1.2)
GATE_ORDERS = 0.5               # Q-107 falsifier
GAPS_NM = (5.0, 0.7)
SCREEN_5NM_VS_AUCORR = {"W": 0.875, "Pt": 0.871, "Rh": 0.920}   # 2026-08-06 table

# T2 demand triples -- docs/qi-analysis.md section 3 (rho_req J/m^3, Delta m,
# tau0 s nominal wall crossing).  Material-free by construction.
T2_FAMILIES = {
    "lentz_smoothed": dict(rho=2.2105e40, delta=0.424, v_over_c=0.1,
                           rho_qi_doc=9.29e-31, rho_qi_q104=9.291909e-31, orders_doc=70.4),
    "gen_alcubierre": dict(rho=2.2010e39, delta=4.20, v_over_c=0.1,
                           rho_qi_doc=9.68e-35, rho_qi_q104=None, orders_doc=73.4),
}
for _p in T2_FAMILIES.values():          # tau0 = Delta / v, nominal wall crossing
    _p["tau"] = _p["delta"] / (_p["v_over_c"] * C)

# Elemental valence-electron densities (bulk, room T).  n_atom = rho N_A / M.
ELEMENTS = {   # symbol: (density g/cm^3, molar mass g/mol, valence e-/atom)
    "Ir": (22.56, 192.217, 9), "Pt": (21.45, 195.084, 10), "Rh": (12.41, 102.906, 9),
    "Au": (19.30, 196.967, 11), "W": (19.25, 183.84, 6), "Re": (21.02, 186.207, 7),
    "Os": (22.59, 190.23, 8),
}


def n_val(sym: str) -> float:
    rho, m, z = ELEMENTS[sym]
    return rho * 1e3 * N_A / (m * 1e-3) * z          # e-/m^3


# ---- PART A: demand side -----------------------------------------------------
def rho_qi(tau: float, eps_fn=None) -> float:
    """Ford-Roman Lorentzian bound, SI.  `eps_fn` is accepted and IGNORED --
    that is the whole point: the bound has no material argument."""
    return -A_QI / tau ** 4


def demand_rows(candidates: dict) -> dict:
    out = {}
    for fam, p in T2_FAMILIES.items():
        r = {}
        for name, fn in candidates.items():
            rq = rho_qi(p["tau"], fn)
            r[name] = dict(rho_qi=rq, violation_orders=float(np.log10(p["rho"] / abs(rq))),
                           gain_vs_ir_orders=0.0)
        vals = {v["violation_orders"] for v in r.values()}
        out[fam] = dict(rows=r, spread_orders=float(max(vals) - min(vals)),
                        tau=p["tau"], floor_margin_orders=float(np.log10(p["rho"] / U_STAR)),
                        demand_freq_eV=float(HBAR_EVS / p["tau"]))
    return out


# ---- PART B: supply side -----------------------------------------------------
_BASE = {}


def baseline():
    if not _BASE:
        for g in GAPS_NM:
            _BASE[g] = abs(lifshitz_E_per_A(g * 1e-9, eps_ir))
    return _BASE


def price(fn) -> dict:
    b = baseline()
    out = {}
    for g in GAPS_NM:
        e = abs(lifshitz_E_per_A(g * 1e-9, fn))
        out[str(g)] = dict(E=float(e), ratio=float(e / b[g]),
                           d_orders=float(np.log10(e / b[g])))
    return out


def eps_vca(parts):
    """Virtual-crystal mixing of eps - 1 by site fraction: parts = [(x, fn)]."""
    def fn(xi):
        xi = np.asarray(xi, float)
        return 1.0 + sum(x * (np.asarray(f(xi), float) - 1.0) for x, f in parts)
    return fn


def eps_envelope(fns):
    """Pointwise max over spines: bounds every VCA mixture (E is monotone in eps)."""
    def fn(xi):
        return np.max([np.asarray(f(xi), float) for f in fns], axis=0)
    return fn


def screen_spine(mat):
    grid, e2, tail, _seams, _te = build_material(mat)
    return make_eps_fn(grid, e2, tail)


def build_candidates() -> dict:
    w, pt, rh = screen_spine("W"), screen_spine("Pt"), screen_spine("Rh")
    ir_screen = screen_spine("Ir")
    k_re, k_os = n_val("Re") / N_VAL_IR, n_val("Os") / N_VAL_IR
    re_like, os_like = eps_scaled_ir(k_re), eps_scaled_ir(k_os)
    re_ceil, os_ceil = eps_ceiling(n_val("Re")), eps_ceiling(n_val("Os"))
    cands = {
        # name: (eps_fn, valence e-/atom, evidence, family)
        "Ir (anchor)":          (eps_ir, 9.0, "Task-A-grade KK fit", "anchor"),
        "Ir (f-sum CEILING, calibration)": (eps_ceiling(N_VAL_IR), 9.0,
                                 "same ceiling applied to Ir itself (Q-101 1.4)", "calibration"),
        "W":                    (w, 6.0, "screen-grade KK spine (on disk)", "element"),
        "Re (like-for-like)":   (re_like, 7.0, f"Ir shape x kappa={k_re:.4f}", "element-bound"),
        "Re (f-sum CEILING)":   (re_ceil, 7.0, "undamped valence gas + Ir core", "element-ceiling"),
        "Os (like-for-like)":   (os_like, 8.0, f"Ir shape x kappa={k_os:.4f}", "element-bound"),
        "Os (f-sum CEILING)":   (os_ceil, 8.0, "undamped valence gas + Ir core", "element-ceiling"),
        "Pt":                   (pt, 10.0, "screen-grade KK spine (on disk)", "element"),
        "Rh":                   (rh, 9.0, "screen-grade KK spine (on disk)", "element"),
        "Au (corrected)":       (eps_au_fit, 11.0, "Task-A reference KK fit", "element"),
        "Ir0.9Re0.1 (dopant@CEIL)": (eps_vca([(0.9, eps_ir), (0.1, re_ceil)]), 8.8,
                                 "VCA, dopant at its f-sum ceiling", "dilute-doped"),
        "Ir0.9Os0.1 (dopant@CEIL)": (eps_vca([(0.9, eps_ir), (0.1, os_ceil)]), 8.9,
                                 "VCA, dopant at its f-sum ceiling", "dilute-doped"),
        "Ir0.9W0.1 (measured W)":   (eps_vca([(0.9, eps_ir), (0.1, w)]), 8.7,
                                 "VCA of measured spines", "dilute-doped"),
        "Ir0.5Pt0.5 (VCA)":     (eps_vca([(0.5, eps_ir), (0.5, pt)]), 9.5,
                                 "VCA of measured spines", "binary"),
        "Ir0.5Au0.5 (VCA)":     (eps_vca([(0.5, eps_ir), (0.5, eps_au_fit)]), 10.0,
                                 "VCA of measured spines", "binary"),
        "Ir/Pt/Rh ternary (1/3 each)": (eps_vca([(1/3, eps_ir), (1/3, pt), (1/3, rh)]), 9.33,
                                 "VCA of measured spines", "ternary"),
        "ENVELOPE max{Ir,Pt,Rh,Au,W}": (eps_envelope([eps_ir, pt, rh, eps_au_fit, w]), None,
                                 "pointwise max -- bounds ALL VCA alloys of these", "envelope"),
        "PEC (perfect mirror)": (lambda xi: np.full_like(np.asarray(xi, float), 1e30), None,
                                 "theorem ceiling of any passive material", "ceiling"),
    }
    return cands, dict(ir_screen=ir_screen, w=w, pt=pt, rh=rh, k_re=k_re, k_os=k_os)


def run(write_json=False) -> dict:
    cands, aux = build_candidates()
    b = baseline()
    supply = {}
    for name, (fn, z, ev, fam) in cands.items():
        if name.startswith("PEC"):
            pr = {str(g): dict(E=float(abs(pec(g * 1e-9))),
                               ratio=float(abs(pec(g * 1e-9)) / b[g]),
                               d_orders=float(np.log10(abs(pec(g * 1e-9)) / b[g])))
                  for g in GAPS_NM}
        else:
            pr = price(fn)
        pen = -pr["0.7"]["d_orders"]                    # >0 when losing to Ir
        supply[name] = dict(valence=z, evidence=ev, family=fam, price=pr,
                            supply_penalty_orders=float(pen),
                            demand_gain_orders=0.0,
                            net_benefit_orders=float(0.0 - pen))
    demand = demand_rows({k: v[0] for k, v in cands.items() if not k.startswith("PEC")})
    frac, med = band_forensics(0.7e-9)
    res = dict(task="Q-107", date="2026-09-02",
               anchors=dict(E_ir_5nm=b[5.0], E_ir_0p7nm=b[0.7],
                            band_frac_1_35eV=frac, median_xi_eV=med,
                            A_QI=A_QI, u_star=U_STAR,
                            pec_over_ir_0p7=abs(pec(0.7e-9)) / b[0.7]),
               n_val=dict({s: n_val(s) for s in ELEMENTS}, kappa_re=aux["k_re"], kappa_os=aux["k_os"]),
               demand=demand, supply=supply,
               falsifier=dict(threshold_orders=GATE_ORDERS,
                              max_net=max(v["net_benefit_orders"] for k, v in supply.items()
                                          if v["family"] not in ("ceiling", "anchor", "calibration")),
                              fires=all(v["net_benefit_orders"] <= GATE_ORDERS for k, v in supply.items()
                                        if v["family"] not in ("ceiling", "anchor", "calibration"))))
    if write_json:
        out = ROOT / "data" / "artifacts" / "q107" / "t1_q107_demand_material_screen.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(res, indent=1))
        print(f"wrote {out}")
    return res, aux


def report(res):
    print("\n== PART A: demand side (material-free by construction) ==")
    for fam, d in res["demand"].items():
        r0 = next(iter(d["rows"].values()))
        print(f"  {fam}: rho_QI(tau0) = {r0['rho_qi']:.4e} J/m^3, violation {r0['violation_orders']:.2f} orders,"
              f" spread over {len(d['rows'])} materials = {d['spread_orders']:.1e},"
              f" floor margin {d['floor_margin_orders']:.2f}, hbar/tau = {d['demand_freq_eV']:.2e} eV")
    print(f"  supply band at 0.7 nm: 1-35 eV = {100*res['anchors']['band_frac_1_35eV']:.2f} %,"
          f" median {res['anchors']['median_xi_eV']:.2f} eV")
    print("\n== PART B: supply side, LOCAL Lifshitz vs Ir ==")
    print(f"  {'candidate':34s} {'e-/at':>5s} {'d@5nm':>8s} {'d@0.7nm':>8s} {'penalty':>8s} {'net':>8s}")
    for n, v in res["supply"].items():
        z = "" if v["valence"] is None else f"{v['valence']:.1f}"
        print(f"  {n:34s} {z:>5s} {v['price']['5.0']['d_orders']:+8.4f} {v['price']['0.7']['d_orders']:+8.4f}"
              f" {v['supply_penalty_orders']:+8.4f} {v['net_benefit_orders']:+8.4f}")
    f = res["falsifier"]
    print(f"\n  falsifier (net <= {f['threshold_orders']} for all physical candidates): "
          f"{'HOLDS -> hypothesis falsified' if f['fires'] else 'FAILS -> a candidate survives'};"
          f" best physical candidate net = {f['max_net']:+.4f} orders")


def check() -> int:
    res, aux = run()
    a, s, d = res["anchors"], res["supply"], res["demand"]
    G = Gates()
    G("Ir |E_flat(5 nm)| reproduces 4.129250e-4", a["E_ir_5nm"] / E_IR_5NM, 1 - 1e-5, 1 + 1e-5)
    G("Ir |E_flat(0.7 nm)| reproduces 2.777502e-2", a["E_ir_0p7nm"] / E_IR_FLOOR_LOCAL, 1 - 1e-5, 1 + 1e-5)
    G("1-35 eV band weight @0.7 nm = 83.00 %", a["band_frac_1_35eV"], BAND_FRAC - 0.001, BAND_FRAC + 0.001)
    G("median xi @0.7 nm = 7.58 eV", a["median_xi_eV"], XI_MEDIAN_EV - 0.01, XI_MEDIAN_EV + 0.01)
    G("A_QI = 3.7178e-62 (qi-analysis 1.2)", a["A_QI"] / 3.7178e-62, 0.9995, 1.0005)
    for fam, p in T2_FAMILIES.items():
        r0 = next(iter(d[fam]["rows"].values()))
        G(f"{fam} tau0 = Delta/(0.1c) vs doc 3 s.f.", d[fam]["tau"] / {"lentz_smoothed": 1.41e-8, "gen_alcubierre": 1.40e-7}[fam], 0.995, 1.005)
        G(f"{fam} rho_QI(tau0) vs doc", abs(r0["rho_qi"]) / p["rho_qi_doc"], 0.995, 1.005)
        if p["rho_qi_q104"]:
            G(f"{fam} rho_QI(tau0) vs Q-104 9.291909e-31", abs(r0["rho_qi"]) / p["rho_qi_q104"], 1 - 1e-4, 1 + 1e-4)
        G(f"{fam} violation orders vs doc", r0["violation_orders"], p["orders_doc"] - 0.05, p["orders_doc"] + 0.05)
        G(f"{fam} demand spread over materials == 0", d[fam]["spread_orders"], 0.0, 0.0)
        G(f"{fam} floor margin in Q-77 band 32.0-34.3", d[fam]["floor_margin_orders"], 32.0, 34.3)
        G(f"{fam} hbar/tau below 1e-6 eV (not 1-40 eV)", d[fam]["demand_freq_eV"], 0.0, 1e-6)
    au5 = abs(lifshitz_E_per_A(5e-9, eps_au_fit))
    for m in ("W", "Pt", "Rh"):
        G(f"{m} @5 nm vs corrected Au = 2026-08-06 table", s[m]["price"]["5.0"]["E"] / au5,
          SCREEN_5NM_VS_AUCORR[m] - 0.002, SCREEN_5NM_VS_AUCORR[m] + 0.002)
    G("screen-grade Ir spine reproduces fitted Ir @0.7 nm (<0.1 %)",
      abs(lifshitz_E_per_A(0.7e-9, aux["ir_screen"])) / a["E_ir_0p7nm"], 0.999, 1.001)
    G("PEC/Ir @0.7 nm = 45.5 (roadmap 7.1)", a["pec_over_ir_0p7"], 45.3, 45.7)
    G("like-for-like kappa=1 reproduces Ir", price(eps_scaled_ir(1.0))["0.7"]["ratio"], 1 - 1e-9, 1 + 1e-9)
    G("kappa_Re < 1", aux["k_re"], 0.0, 0.9999)
    G("kappa_Os < 1", aux["k_os"], 0.0, 0.9999)
    G("Re CEILING dominates Re like-for-like", s["Re (f-sum CEILING)"]["price"]["0.7"]["E"]
      / s["Re (like-for-like)"]["price"]["0.7"]["E"], 1.0, 1e9)
    for n in ("Ir0.5Pt0.5 (VCA)", "Ir0.5Au0.5 (VCA)", "Ir/Pt/Rh ternary (1/3 each)", "Ir0.9W0.1 (measured W)"):
        G(f"{n} <= envelope", s[n]["price"]["0.7"]["E"] / s["ENVELOPE max{Ir,Pt,Rh,Au,W}"]["price"]["0.7"]["E"],
          0.0, 1.0 + 1e-12)
    G("envelope <= PEC", s["ENVELOPE max{Ir,Pt,Rh,Au,W}"]["price"]["0.7"]["E"] / s["PEC (perfect mirror)"]["price"]["0.7"]["E"],
      0.0, 1.0)
    G("all demand gains == 0", max(abs(v["demand_gain_orders"]) for v in s.values()), 0.0, 0.0)
    G("falsifier: max physical net <= 0.5", res["falsifier"]["max_net"], -10.0, GATE_ORDERS)
    G("falsifier holds (all physical candidates)", float(res["falsifier"]["fires"]), 1.0, 1.0)
    G("Os CEILING < Ir's own CEILING (calibration)", s["Os (f-sum CEILING)"]["price"]["0.7"]["E"]
      / s["Ir (f-sum CEILING, calibration)"]["price"]["0.7"]["E"], 0.0, 1.0)
    G("Ir own CEILING overstates Ir by +0.1266 @0.7 nm (Q-101 1.4)", s["Ir (f-sum CEILING, calibration)"]["price"]["0.7"]["d_orders"], 0.126, 0.127)
    G("Ir own CEILING overstates Ir by +0.1404 @5 nm (Q-101 1.4)", s["Ir (f-sum CEILING, calibration)"]["price"]["5.0"]["d_orders"], 0.140, 0.141)
    G("even PEC net < 1.85 (roadmap P8 theorem cap)", s["PEC (perfect mirror)"]["net_benefit_orders"], -10.0, 1.85)
    G.finish()
    return 1 if G.bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.check:
        return check()
    res, _ = run(write_json=a.json)
    report(res)
    return 0


if __name__ == "__main__":
    sys.exit(main())
