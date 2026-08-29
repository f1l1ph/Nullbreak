#!/usr/bin/env python3
"""Q-70 -- oxide/nitride passivation layers on the T1 Ir floor plates.

Prices a 1-3 nm dielectric passivation coat (IrO2, Al2O3, HfO2, TiO2) on
each face of the record cell's Ir films, on the exact N8/Q-37 record path
(s = 0.7 nm, t* = 0.5203 nm), using the SAME two-sided multilayer TMM the
record uses (t1_floor_volumetric.lifshitz_twosided_gap) -- the geometry and
conventions of Q-51/Q-69's e_add_coated, with the coat's eps(i xi) passed
directly instead of an areal susceptibility.

eps(i xi) provenance (three grades, marked per material):
  MEASURED     IrO2 -- Kim et al. arXiv:cond-mat/0607027 Table I
               (Drude-Lorentz, 3.7 meV-20 eV, KK), imported verbatim from
               scripts/t1_ir_oxidation_floor.py (Q-57 pins P2/P3 cover it).
  CANONICAL-NP Al2O3 -- Bergstrom, Adv. Colloid Interface Sci. 70, 125
               (1997) two-oscillator Ninham-Parsegian representation:
               C_IR = 7.03 @ 1.0e14 rad/s, C_UV = 2.072 @ 2.0e16 rad/s
               (internally consistent: 1+C_UV = n^2 = 1.753^2,
               1+C_UV+C_IR = eps0 = 10.1).
  CONSTRUCTED  TiO2, HfO2 -- no single published eps(i xi) table found
               (Q-70 lit audit); two-oscillator N-P built from measured
               anchors (n_vis, eps_static, Wemple-DiDomenico E0 / band
               structure), omega_UV BRACKETED and both endpoints priced.
               Same documented-gap-filling class as Q-57's IrO2 Drude.

Model-free ceiling: an extra layer of Ir ITSELF (eps_layer = eps_ir).  For
any passive coat with eps(i xi) <= eps_Ir(i xi) pointwise (pin P7 verifies
all four oxides + generous endpoints), the Ir coat bounds it from above
(empirical monotonicity of |E| in layer eps -- Q-57 P8 precedent, checked
on every row here).  The Ir coat itself is t*-suboptimal by construction
(du/dt < 0 above t*), so the WHOLE coating family is closed, not just the
four sampled materials.

Gate (pre-registered, TASK Q-70): FIRES on < +0.05 orders enhancement over
bare Ir at s = 0.7 nm (lever closed); HOLD if > +0.05.  Signed delta
reported honestly -- the physical expectation is NEGATIVE (dielectric on
metal softens reflectivity AND dilutes the period).

F1-F4: static T = 0 equilibrium Casimir only; no sampling time, no QI
quantity; thermodynamically-stable surface layers only (no Ir-N arm: no
ambient-stable iridium nitride exists -- see report).

Usage:
    python scripts/t1_q70_oxide_passivation.py --check     # pin battery
    python scripts/t1_q70_oxide_passivation.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from t1_floor_volumetric import (                              # noqa: E402
    E_CH, HBAR, NM, VAC, e_add, eps_ir, lifshitz_twosided_gap, u_of)
from t1_ir_oxidation_floor import (                            # noqa: E402
    OX_EPS_INF, OX_LOR, eps_ox as eps_iro2_factory)

EV = E_CH / HBAR                     # rad/s per eV (repo constants)

# --- record path (N8 / Q-37, identical to Q-51/Q-69) ----------------------
S_REC_NM, T_REC_NM = 0.7, 0.5203
U_REC = 1.4559003e7                  # J/m^3, committed record
ORDERS_REC = 12.636

OUT_JSON = ROOT / "data" / "artifacts" / "q70" / "oxide_passivation.json"

# =========================================================================
# eps(i xi) models
# =========================================================================
EPS_IRO2 = eps_iro2_factory()        # Q-57 model of record (measured, Kim)


def eps_np(c_ir, w_ir_rads, c_uv, w_uv_rads):
    """Two-oscillator Ninham-Parsegian eps(i xi), xi in rad/s."""
    def eps(xi):
        xi = np.asarray(xi, float)
        return (1.0 + c_ir / (1.0 + (xi / w_ir_rads) ** 2)
                + c_uv / (1.0 + (xi / w_uv_rads) ** 2))
    return eps


# Al2O3 -- Bergstrom 1997 (canonical; quoted via OSTI 756099 Table 2)
ALO_C_IR, ALO_W_IR = 7.03, 1.0e14
ALO_C_UV, ALO_W_UV = 2.072, 2.0e16
EPS_ALO = eps_np(ALO_C_IR, ALO_W_IR, ALO_C_UV, ALO_W_UV)

# TiO2 (rutile, orientation-averaged) -- CONSTRUCTED:
#   n ~ 2.7 avg (DeVore, JOSA 41, 416 (1951): n_o 2.61 / n_e 2.90 @ 590 nm)
#     -> C_UV = n^2 - 1 = 6.2
#   eps_static ~ 114 avg (Parker, PR 124, 1719 (1961): 86 perp / 170 par)
#     -> C_IR = eps0 - n^2 = 106.8 @ 1.0e14 rad/s (phonon band; value is
#        irrelevant above ~0.5 eV and the 0.7 nm source band is 1-35 eV)
#   omega_UV nominal = Wemple-DiDomenico E0 = 5.24 eV (WD, PRB 3, 1338
#     (1971)); bracket [3.6, 6.6] eV (absorption edge .. classic N-P value)
TIO_C_UV = 6.2
TIO_W_UV_EV, TIO_W_UV_BRACKET_EV = 5.24, (3.6, 6.6)
EPS_TIO = eps_np(106.8, 1.0e14, TIO_C_UV, TIO_W_UV_EV * EV)

# HfO2 (thin film) -- CONSTRUCTED:
#   n ~ 2.0 @ 633 nm (ALD/sputtered films 1.9-2.1) -> C_UV = 3.0
#   eps_static ~ 17 (monoclinic/amorphous 16-19) -> C_IR = 13 @ 6e13 rad/s
#   omega_UV nominal 7.5 eV (gap 5.7 eV, main VUV absorption 7-9.5 eV);
#   bracket [5.7, 9.5] eV
HFO_C_UV = 3.0
HFO_W_UV_EV, HFO_W_UV_BRACKET_EV = 7.5, (5.7, 9.5)
EPS_HFO = eps_np(13.0, 6.0e13, HFO_C_UV, HFO_W_UV_EV * EV)

MATERIALS = [
    ("IrO2 (Kim, measured)", EPS_IRO2, "measured"),
    ("Al2O3 (Bergstrom NP)", EPS_ALO, "canonical-NP"),
    ("HfO2 (constructed NP)", EPS_HFO, "constructed"),
    ("TiO2 (constructed NP)", EPS_TIO, "constructed"),
]

# generous bracket endpoints (larger eps side) for the constructed models
EPS_TIO_HI = eps_np(106.8, 1.0e14, TIO_C_UV, TIO_W_UV_BRACKET_EV[1] * EV)
EPS_TIO_LO = eps_np(106.8, 1.0e14, TIO_C_UV, TIO_W_UV_BRACKET_EV[0] * EV)
EPS_HFO_HI = eps_np(13.0, 6.0e13, HFO_C_UV, HFO_W_UV_BRACKET_EV[1] * EV)
EPS_HFO_LO = eps_np(13.0, 6.0e13, HFO_C_UV, HFO_W_UV_BRACKET_EV[0] * EV)


# =========================================================================
# stack machinery
# =========================================================================
def e_add_ox(s_nm, t_nm, eps_layer, tox_nm, m=24, n=64):
    """Per-period E/A of [ (ox | Ir(t) | ox) | vac(s) ]_infinite.

    Same two-sided TMM and 'bring one more plate in from infinity'
    convention as t1_floor_volumetric.e_add / t1_graphene_ir.e_add_coated;
    the coat's eps(i xi) enters directly (no chi_A slab map needed)."""
    film = [(eps_layer, tox_nm * NM), (eps_ir, t_nm * NM),
            (eps_layer, tox_nm * NM)]
    lower = []
    for _ in range(m):
        lower += film + [(VAC, s_nm * NM)]
    return lifshitz_twosided_gap(s_nm * NM, VAC, film, VAC,
                                 lower, eps_ir, n_xi=n, n_k=n)


def period_nm(s_nm, t_nm, tox_nm):
    return s_nm + t_nm + 2.0 * tox_nm


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol, note=""):
        nonlocal ok
        dev = abs(a / b - 1.0) if b != 0 else abs(a - b)
        good = dev <= rtol
        ok = ok and good
        if verbose:
            print(f"  [{'PASS' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e} (dev {dev:.2e}, tol {rtol:.0e}) {note}")
        return good

    print("=== Q-70 pin battery ===")

    # P0: record reproduction, bit-comparison to the committed number
    u_rec, _, _ = u_of(S_REC_NM, T_REC_NM, tun="worst", srm=True, m=24, n=64)
    gate("P0 u_record (N8/Q-37 path)", u_rec, U_REC, 1e-6)

    # P1: transparent coat (eps = 1) at 1 nm == bare stack at gap s + 2 nm
    # (different xi/k quadrature grids -> quadrature-level tolerance, as
    # Q-51 pin P6)
    a1 = e_add_ox(S_REC_NM, T_REC_NM, VAC, 1.0, 8, 40)
    b1 = e_add(S_REC_NM + 2.0, T_REC_NM, None, VAC, 8, 40)
    gate("P1 transparent 1 nm coat == bare @ s+2", a1, b1, 1e-4)

    # P2: Ir coat identity -- an eps_ir layer is just thicker Ir film;
    # zero-contrast interfaces are exact in the TMM, same grid -> tight
    a2 = e_add_ox(S_REC_NM, T_REC_NM, eps_ir, 1.0, 8, 40)
    b2 = e_add(S_REC_NM, T_REC_NM + 2.0, None, VAC, 8, 40)
    gate("P2 eps_ir coat == thicker film (exact)", a2, b2, 1e-10)

    # P3: eps(i xi) sanity: real, >= 1, monotone non-increasing, -> 1
    xg = np.geomspace(1e13, 1e20, 400)
    for lab, eps, _ in MATERIALS:
        v = np.asarray(eps(xg), float)
        good = (np.all(np.isfinite(v)) and np.all(v >= 1.0 - 1e-12)
                and np.all(np.diff(v) <= 1e-12) and v[-1] < 1.001)
        ok = ok and good
        if verbose:
            print(f"  [{'PASS' if good else 'FAIL'}] P3 {lab}: eps(i xi) "
                  f"real >=1, monotone down, ->1 (eps(1e13)={v[0]:.2f})")

    # P3b: N-P statics reproduce the quoted constants
    gate("P3b Al2O3 eps(0)", float(EPS_ALO(1e10)), 10.1, 2e-3,
         "(Bergstrom 10.1)")
    gate("P3b Al2O3 n^2", 1 + ALO_C_UV, 1.753 ** 2, 1e-2, "(n=1.753)")
    gate("P3b TiO2 eps(0)", float(EPS_TIO(1e10)), 114.0, 2e-3)
    gate("P3b HfO2 eps(0)", float(EPS_HFO(1e10)), 17.0, 2e-3)

    # P4: Kim IrO2 bookkeeping (Q-57 P2): eps_inf + sum (w_p/w)^2 = 31.1,
    # their quoted eps1b(0) = 29 +/- 5
    s_kim = OX_EPS_INF + sum((wp / w) ** 2 for w, wp, g in OX_LOR)
    gate("P4 Kim IrO2 static bookkeeping", s_kim, 31.1, 5e-3,
         "(Kim quote 29+/-5)")

    # P7: eps ordering -- every coat (incl. generous endpoints) <= eps_Ir
    # pointwise, so the Ir coat is a ceiling on the family
    xg2 = np.geomspace(1e13, 1e19, 300)
    ir = np.asarray(eps_ir(xg2), float)
    for lab, eps in [(m[0], m[1]) for m in MATERIALS] + [
            ("TiO2 hi-bracket", EPS_TIO_HI), ("HfO2 hi-bracket", EPS_HFO_HI)]:
        r = float(np.max(np.asarray(eps(xg2), float) / ir))
        good = r <= 1.0
        ok = ok and good
        if verbose:
            print(f"  [{'PASS' if good else 'FAIL'}] P7 {lab} <= eps_Ir "
                  f"everywhere (max ratio {r:.4f})")

    print(f"=== pin battery: {'ALL PASS' if ok else 'FAILURES'} ===")
    return ok


# =========================================================================
# eps comparison table
# =========================================================================
def eps_table(json_out=None):
    print("\n=== eps(i xi) vs Ir over the floor source band (1-35 eV) ===")
    rows = []
    print(f"{'xi [eV]':>8} {'Ir':>9} {'IrO2':>8} {'Al2O3':>8} {'HfO2':>8} "
          f"{'TiO2':>8}")
    for ev in (0.5, 1.0, 2.0, 4.0, 7.6, 15.0, 31.2, 100.0):
        x = ev * EV
        row = dict(xi_eV=ev, ir=float(eps_ir(x)), iro2=float(EPS_IRO2(x)),
                   al2o3=float(EPS_ALO(x)), hfo2=float(EPS_HFO(x)),
                   tio2=float(EPS_TIO(x)))
        rows.append(row)
        print(f"{ev:8.1f} {row['ir']:9.3f} {row['iro2']:8.3f} "
              f"{row['al2o3']:8.3f} {row['hfo2']:8.3f} {row['tio2']:8.3f}")
    print("  Ir dominates every coat at every xi in the band (pin P7);")
    print("  a coat can only replace stronger response with weaker one.")
    if json_out is not None:
        json_out["eps_table"] = rows
    return rows


# =========================================================================
# floor arms
# =========================================================================
def floor_arms(m=24, n=64, json_out=None):
    print("\n=== delta-u on the record path (s = 0.7 nm, t* = 0.5203 nm) ===")
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, m, n)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    print(f"  bare baseline: E_add = {e0:.6e} J/m^2, u0 = {u0:.6e} J/m^3")

    arms = []
    for lab, eps, grade in MATERIALS:
        ts = [0.3, 1.0, 2.0, 3.0] if lab.startswith("IrO2") else \
            [1.0, 2.0, 3.0]
        for tox in ts:
            note = " [native-ML scale, sub-task-range]" if tox == 0.3 else ""
            arms.append((f"{lab} {tox:g} nm{note}", eps, tox, grade))
    # brackets (constructed models, generous omega_UV endpoint) at 1 nm
    arms += [
        ("TiO2 omega_UV=6.6 eV hi 1 nm", EPS_TIO_HI, 1.0, "bracket"),
        ("TiO2 omega_UV=3.6 eV lo 1 nm", EPS_TIO_LO, 1.0, "bracket"),
        ("HfO2 omega_UV=9.5 eV hi 1 nm", EPS_HFO_HI, 1.0, "bracket"),
        ("HfO2 omega_UV=5.7 eV lo 1 nm", EPS_HFO_LO, 1.0, "bracket"),
        # model-free ceiling: the strongest possible coat is Ir itself
        ("CEILING Ir-coat 1 nm (sup over eps<=eps_Ir)", eps_ir, 1.0,
         "ceiling"),
        ("CEILING Ir-coat 3 nm", eps_ir, 3.0, "ceiling"),
    ]

    rows = []
    print(f"\n{'arm':<52} {'period':>7} {'E/E0':>7} {'u/u0':>7} "
          f"{'d orders':>9} {'grade':>12}")
    for lab, eps, tox, grade in arms:
        e = e_add_ox(S_REC_NM, T_REC_NM, eps, tox, m, n)
        per = period_nm(S_REC_NM, T_REC_NM, tox)
        u = abs(e) / (per * NM)
        d = float(np.log10(u / u0))
        rows.append(dict(arm=lab, tox_nm=tox, period_nm=per, E_add=e,
                         E_ratio=e / e0, u=u, u_ratio=u / u0, d_orders=d,
                         grade=grade,
                         orders_on_record_path=ORDERS_REC - d))
        print(f"{lab:<52} {per:7.3f} {e / e0:7.4f} {u / u0:7.4f} "
              f"{d:+9.4f} {grade:>12}")

    print("\n  E/E0 > 1 would mean the coat deepens the SAME-GAP energy")
    print("  (reflectivity channel); u/u0 charges the period the coat costs")
    print("  (volumetric currency of the floor).  d orders < 0 = worse.")

    # monotonicity audit (F3-style): every arm must sit at or below bare
    dir_ok = all(r["u_ratio"] <= 1.0 + 1e-9 for r in rows)
    print(f"  direction audit: all arms u <= u0: "
          f"{'YES' if dir_ok else 'NO -- F3 BUG, investigate'}")

    phys = [r for r in rows if r["grade"] in
            ("measured", "canonical-NP", "constructed", "bracket")]
    best = max(phys, key=lambda r: r["d_orders"])
    ceil = max((r for r in rows if r["grade"] == "ceiling"),
               key=lambda r: r["d_orders"])
    gate_fires = best["d_orders"] < 0.05
    print(f"\n  GATE (pre-reg: FIRES on < +0.05 orders): "
          f"{'FIRES' if gate_fires else 'HOLD'}")
    print(f"    best material arm : {best['d_orders']:+.4f} orders "
          f"({best['arm']})")
    print(f"    family ceiling    : {ceil['d_orders']:+.4f} orders "
          f"({ceil['arm']})")
    if json_out is not None:
        json_out["floor"] = dict(u0=u0, e0=e0, arms=rows,
                                 gate_fires=gate_fires,
                                 best_arm=best["arm"],
                                 best_d_orders=best["d_orders"],
                                 ceiling_d_orders=ceil["d_orders"],
                                 direction_audit_pass=dir_ok)
    return gate_fires, rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--eps", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--m", type=int, default=24)
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not any((a.check, a.eps, a.floor, a.all)):
        a.all = True
    out = {"spec": "Q-70 oxide/nitride passivation layers on Ir",
           "work_date": "2026-08-29",
           "record": {"s_nm": S_REC_NM, "t_nm": T_REC_NM, "u_J_m3": U_REC,
                      "orders": ORDERS_REC},
           "materials": {
               "IrO2": "measured -- Kim cond-mat/0607027 via Q-57 eps_ox",
               "Al2O3": {"C_IR": ALO_C_IR, "w_IR_rads": ALO_W_IR,
                         "C_UV": ALO_C_UV, "w_UV_rads": ALO_W_UV,
                         "source": "Bergstrom 1997"},
               "TiO2": {"C_IR": 106.8, "w_IR_rads": 1.0e14,
                        "C_UV": TIO_C_UV, "w_UV_eV": TIO_W_UV_EV,
                        "bracket_eV": TIO_W_UV_BRACKET_EV,
                        "source": "constructed (DeVore/Parker/WD)"},
               "HfO2": {"C_IR": 13.0, "w_IR_rads": 6.0e13,
                        "C_UV": HFO_C_UV, "w_UV_eV": HFO_W_UV_EV,
                        "bracket_eV": HFO_W_UV_BRACKET_EV,
                        "source": "constructed (film ellipsometry anchors)"},
               "Ir-N": "no arm -- no ambient-stable iridium nitride; "
                       "no eps data (lit audit)"}}
    rc = 0
    if a.check or a.all:
        out["check_pass"] = check()
        rc = 0 if out["check_pass"] else 1
        if not out["check_pass"]:
            print("refusing to report numbers")
            return 1
    if a.eps or a.all:
        eps_table(out)
    if a.floor or a.all:
        gate_fires, _ = floor_arms(a.m, a.n, out)
        out["gate_fires"] = gate_fires
    if a.json:
        OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
        OUT_JSON.write_text(json.dumps(out, indent=1, default=float) + "\n")
        print(f"\nartifact -> {OUT_JSON.relative_to(ROOT)}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
