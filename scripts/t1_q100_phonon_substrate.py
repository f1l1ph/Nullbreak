#!/usr/bin/env python3
"""Q-100 — phonon-engineered cryogenic substrate / embedding matrix (2026-09-01).

Hypothesis (TASK_QUEUE Q-100, roadmap P8): if the 0.7 nm Ir/vacuum stack were
embedded in a cryogenic matrix (liquid He, solid Ne, solid Ar) instead of
vacuum, could the acoustic-phonon dispersion of the matrix couple into the
Casimir integrand and move the effective gap response?  Falsifier: does the
effective eps(i xi) / E_flat differ from the vacuum baseline by > 0.05 orders
at 0.7 nm?

Machinery: scripts/lifshitz_multilayer.py, extended today with
  * eps_gap  — a non-vacuum medium filling the gap (the literal "embedded"
               reading of the hypothesis), and
  * DebyeSubstrate — eps(i xi; T) = 1 + Clausius-Mossotti electronic term
               + Debye-DOS acoustic-phonon term with effective charge Z* and
               anharmonic linewidth Gamma(T); T = 4 K default.
Geometry (flat-pair comparator, same convention as Q-82/Q-90/Q-95):
  Ir half-space | gap s | Ir film t | substrate X,  t in {t*, 2, 5 nm}
  X in {vacuum, He_liq, He_sol, Ne_sol, Ar_sol, Ir}.
Baselines (frozen, LOCAL, T = 0):
  |E_flat,Ir(5 nm)|   = 4.129250e-4 J/m^2  (Q-9 record — NOT a 0.7 nm number)
  |E_flat,Ir(0.7 nm)| = 2.77750e-2  J/m^2  (0.7 nm LOCAL comparator)
Reported per row: Delta_X = E_X - E_vac-substrate, Delta_base = E_Ir-sub -
E_vac-sub (the maximal known substrate reach), ratio Delta_X/Delta_base, and
orders = log10(|E_X|/|E_vac-sub|) — the falsifier quantity.

Usage:  --check   gates G0-G10 (~10 s)
        --run [--json PATH]   full table
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from lifshitz_multilayer import (                                  # noqa: E402
    C, EV, HBAR, KB, RARE_GAS_SOLIDS, DebyeSubstrate, debye_phonon_eps_closed,
    lifshitz_nlayer_E_per_A as NL, make_substrate)
from lifshitz_ref import eps_ir                                    # noqa: E402

NX = NK = 64
NX_HI = NK_HI = 128
S_REC = 0.7e-9
S_5 = 5e-9
T_STAR_NM = 0.5202843282806653          # N8 record t*
THICKS_NM = (T_STAR_NM, 2.0, 5.0)
E_IR_5NM_RECORD = 4.129250e-4
E_IR_07NM_LOCAL = 2.77750e-2
GATE_ORDERS = 0.05
XI_PROBES_EV = (1.0, 7.58, 35.0)         # band edge / frozen median / edge

VAC = (lambda x: np.ones_like(np.asarray(x, dtype=float)))
SUBS = ("He_liq", "He_sol", "Ne_sol", "Ar_sol")


def E(s, layers, sub, gap=None, n_xi=NX, n_k=NK):
    return NL(s, eps_ir, layers, sub, n_xi=n_xi, n_k=n_k, eps_gap=gap)


def orders(e, e_ref):
    return math.log10(abs(e) / abs(e_ref))


def film(t_nm):
    return [(eps_ir, t_nm * 1e-9)]


def phonon_only(sub):
    """Substrate with the electronic part stripped: eps = 1 + chi_ph."""
    return lambda x: 1.0 + sub.chi_phonon(x)


# --------------------------------------------------------------------- gates
def check(verbose=True):
    t0 = time.time()
    ok_all = True

    def gate(name, cond, msg):
        nonlocal ok_all
        ok_all &= bool(cond)
        if verbose:
            print(f"[{'PASS' if cond else 'FAIL'}] {name}: {msg}")

    e5 = E(S_5, [], eps_ir)
    e07 = E(S_REC, [], eps_ir)
    gate("G0a empty stack @5 nm == 4.129250e-4 (<=1e-4 rel)",
         abs(abs(e5) / E_IR_5NM_RECORD - 1) < 1e-4, f"{abs(e5):.6e}")
    gate("G0b empty stack @0.7 nm == 2.77750e-2 (<=1e-4 rel)",
         abs(abs(e07) / E_IR_07NM_LOCAL - 1) < 1e-4, f"{abs(e07):.6e}")

    e07g = E(S_REC, [], eps_ir, gap=VAC)
    gate("G1 eps_gap=1 callable == vacuum path BIT-IDENTICAL",
         e07g == e07, f"{e07g - e07:.1e}")

    # G2: PEC | non-dispersive medium eps_m | PEC  ->  -pi^2 hbar (c/sqrt eps_m)/(720 d^3)
    pec = (lambda x: 1e12 * np.ones_like(np.asarray(x, dtype=float)))
    d = 20e-9
    for em in (1.0, 2.0, 4.0):
        medium = (lambda x, em=em: em * np.ones_like(np.asarray(x, dtype=float)))
        e_num = NL(d, pec, [], pec, n_xi=NX_HI, n_k=NK_HI, eps_gap=medium)
        e_cf = -math.pi ** 2 * HBAR * (C / math.sqrt(em)) / (720 * d ** 3)
        gate(f"G2 PEC|eps_m={em:g}|PEC closed form (<=2e-3 rel)",
             abs(e_num / e_cf - 1) < 2e-3, f"num {e_num:.5e} cf {e_cf:.5e}")

    # G3: Herglotz on every substrate model (real, >=1, monotone non-increasing)
    xi = np.logspace(10, 20, 4001)
    for nm in SUBS:
        for el in ("resonance", "fsum"):
            for zs in (0.0, 1.0):
                for g0 in (0.0, 0.1):
                    sub = make_substrate(nm, electronic=el, z_star=zs, gamma0_frac=g0)
                    v = sub(xi)
                    herg = (np.all(np.isreal(v)) and np.all(v >= 1.0 - 1e-12)
                            and np.all(np.diff(v) <= 1e-12 * v[:-1]))
                    gate(f"G3 Herglotz {nm}/{el}/Z*={zs:g}/g0={g0:g}", herg,
                         f"eps(0)={v[0]:.4f} eps(1e20)={v[-1]:.6f}")

    # G4: closed-form Debye chi vs numerical quadrature at tiny damping
    sub = make_substrate("Ne_sol", z_star=1.0, gamma0_frac=1e-9)
    xq = np.array([1e11, 1e12, 1e13, 1e14, 1e16])
    num = sub.chi_phonon(xq)
    cf = debye_phonon_eps_closed(xq, sub.omega_p2_ion, sub.omega_d)
    gate("G4 Debye closed form == quadrature (<=1e-6 rel)",
         np.max(np.abs(num / cf - 1)) < 1e-6, f"max rel {np.max(np.abs(num / cf - 1)):.1e}")
    cf0 = float(debye_phonon_eps_closed(1e6, sub.omega_p2_ion, sub.omega_d))
    gate("G4b chi_ph(xi->0) == 3 Omega_p^2/w_D^2 (<=1e-5 rel)",
         abs(cf0 / (3 * sub.omega_p2_ion / sub.omega_d ** 2) - 1) < 1e-5,
         f"{cf0:.4f}")

    # G5: static electronic eps vs literature (liquid He 1.0552 Donnelly-Barenghi 1998)
    he = make_substrate("He_liq")
    gate("G5 liquid-He CM eps_static within 0.5 % of 1.0552",
         abs(he.eps_static_el / 1.0552 - 1) < 5e-3, f"{he.eps_static_el:.4f}")

    # G6: 20 nm Ir film on vacuum substrate == bulk Ir|Ir (<=1e-4 rel)
    e20 = E(S_REC, film(20.0), VAC)
    gate("G6 20 nm film on vacuum == bulk @0.7 nm (<=1e-4 rel)",
         abs(e20 / e07 - 1) < 1e-4, f"rel {e20 / e07 - 1:.1e}")

    # G7: quadrature stability on the headline row
    ne = make_substrate("Ne_sol")
    a = orders(E(S_REC, film(T_STAR_NM), ne), E(S_REC, film(T_STAR_NM), VAC))
    b = orders(E(S_REC, film(T_STAR_NM), ne, n_xi=NX_HI, n_k=NK_HI),
               E(S_REC, film(T_STAR_NM), VAC, n_xi=NX_HI, n_k=NK_HI))
    gate("G7 quadrature 64->128 headline orders (<=1e-5)", abs(a - b) < 1e-5,
         f"{a:.6f} vs {b:.6f}")

    # G8: Z* = 0 -> phonon channel identically zero (bit-identical energy)
    e_ph0 = E(S_REC, film(T_STAR_NM), phonon_only(make_substrate("Ne_sol")))
    e_vac = E(S_REC, film(T_STAR_NM), VAC)
    gate("G8 Z*=0 phonon-only substrate == vacuum BIT-IDENTICAL",
         e_ph0 == e_vac, f"{e_ph0 - e_vac:.1e}")

    # G9: sign — every real substrate lies between vacuum and Ir substrate
    e_ir = E(S_REC, film(T_STAR_NM), eps_ir)
    ok9 = True
    for nm in SUBS:
        ex = E(S_REC, film(T_STAR_NM), make_substrate(nm))
        ok9 &= (abs(e_vac) <= abs(ex) <= abs(e_ir))
    gate("G9 |E_vac| <= |E_X| <= |E_Ir-sub| for all X at t*", ok9,
         f"vac {abs(e_vac):.6e} Ir {abs(e_ir):.6e}")

    # G10: temperature enters only via Gamma(T): 4 K vs 300 K with Z*=1, g0=0.1
    r4 = E(S_REC, film(T_STAR_NM), make_substrate("Ne_sol", z_star=1.0, gamma0_frac=0.1, T=4.0))
    r300 = E(S_REC, film(T_STAR_NM), make_substrate("Ne_sol", z_star=1.0, gamma0_frac=0.1, T=300.0))
    gate("G10 T 4 K -> 300 K (Z*=1, damped) moves <=1e-6 orders",
         abs(orders(r4, r300)) < 1e-6, f"{orders(r4, r300):.2e} orders")

    print(f"{'ALL GATES PASS' if ok_all else 'GATE FAILURE'} ({time.time() - t0:.1f} s)")
    return ok_all


# ----------------------------------------------------------------------- run
def run(json_out=None):
    t0 = time.time()
    out = {"date": "2026-09-01", "task": "Q-100", "s_nm": 0.7, "T_K": 4.0,
           "quadrature": {"n_xi": NX, "n_k": NK},
           "frozen": {"E_ir_5nm_record": E_IR_5NM_RECORD,
                      "E_ir_07nm_local": E_IR_07NM_LOCAL},
           "gate_orders": GATE_ORDERS}
    e_bulk = {"0.7": E(S_REC, [], eps_ir), "5": E(S_5, [], eps_ir)}
    out["bulk_IrIr"] = {k: abs(v) for k, v in e_bulk.items()}

    # ---- substrate spectra at the probes ---------------------------------
    spec = {}
    for nm in SUBS:
        for el in ("resonance", "fsum"):
            sub = make_substrate(nm, electronic=el)
            spec[f"{nm}/{el}"] = {
                "eps_static": sub.eps_static_el, "omega0_eV": sub.omega_0 / EV,
                "theta_D_K": sub.theta_d, "omega_D_meV": 1e3 * sub.omega_d / EV,
                "eps_minus_1": {f"{p}eV": float(sub(p * EV) - 1) for p in XI_PROBES_EV}}
        subz = make_substrate(nm, z_star=1.0)
        spec[f"{nm}/phonon_Z*=1"] = {
            "Omega_p_ion_meV": 1e3 * math.sqrt(subz.omega_p2_ion) / EV,
            "chi_ph": {f"{p}eV": float(subz.chi_phonon(p * EV)) for p in XI_PROBES_EV},
            "chi_ph_static": float(3 * subz.omega_p2_ion / subz.omega_d ** 2),
            "kappa_th_boundary_1mm_W_mK": float(subz.kappa_th()),
            "kappa_opt_at_omega_D_over_2": float(np.squeeze(subz.kappa_opt(0.5 * subz.omega_d)))}
    spec["Ir"] = {"eps_minus_1": {f"{p}eV": float(eps_ir(p * EV) - 1) for p in XI_PROBES_EV}}
    out["spectra"] = spec

    # ---- Arm A: substrate below the Ir film, physical (Z* = 0) ------------
    rows = []
    for s_nm, s in (("0.7", S_REC), ("5", S_5)):
        for t_nm in THICKS_NM:
            e_vac = E(s, film(t_nm), VAC)
            e_ir = E(s, film(t_nm), eps_ir)
            d_base = e_ir - e_vac
            for nm in SUBS:
                for el in ("resonance", "fsum"):
                    ex = E(s, film(t_nm), make_substrate(nm, electronic=el))
                    rows.append({
                        "arm": "A_substrate", "s_nm": float(s_nm), "t_nm": t_nm,
                        "sub": nm, "electronic": el, "Z_star": 0.0,
                        "E": abs(ex), "E_vac_sub": abs(e_vac), "E_ir_sub": abs(e_ir),
                        "delta": ex - e_vac, "delta_base": d_base,
                        "ratio": (ex - e_vac) / d_base,
                        "orders_vs_vac_sub": orders(ex, e_vac),
                        "orders_vs_ir_sub": orders(ex, e_ir),
                        "orders_vs_frozen": orders(ex, e_bulk[s_nm])})
    out["arm_A"] = rows

    # ---- Arm B: phonon dial (Z*, Theta_D, T, damping), phonon-only + full ---
    rowsB = []
    e_vac = E(S_REC, film(T_STAR_NM), VAC)
    for nm in ("He_sol", "Ne_sol", "Ar_sol"):
        for zs in (0.1, 1.0, 3.0):
            for th in (26.0, 75.0, 92.0, 120.0):
                for T in (4.0, 300.0):
                    kw = dict(RARE_GAS_SOLIDS[nm]); kw["theta_d"] = th
                    sub = DebyeSubstrate(name=nm, T=T, z_star=zs, gamma0_frac=0.05, **kw)
                    e_po = E(S_REC, film(T_STAR_NM), phonon_only(sub))
                    e_full = E(S_REC, film(T_STAR_NM), sub)
                    rowsB.append({"arm": "B_phonon_dial", "sub": nm, "Z_star": zs,
                                  "theta_D_K": th, "T_K": T,
                                  "chi_ph_static": float(sub.chi_phonon(1.0)),
                                  "chi_ph_7.58eV": float(sub.chi_phonon(7.58 * EV)),
                                  "orders_phonon_only": orders(e_po, e_vac),
                                  "orders_full": orders(e_full, e_vac)})
    out["arm_B"] = rowsB

    # ---- Arm C: the literal hypothesis — gap FILLED with the matrix --------
    rowsC = []
    for s_nm, s in (("0.7", S_REC), ("5", S_5)):
        for nm in SUBS:
            sub = make_substrate(nm)
            e_half = E(s, [], eps_ir, gap=sub)                     # Ir|X|Ir half-spaces
            e_emb = E(s, film(T_STAR_NM), sub, gap=sub)            # fully embedded film
            e_emb_vac = E(s, film(T_STAR_NM), VAC)
            rowsC.append({"arm": "C_gap_filled", "s_nm": float(s_nm), "medium": nm,
                          "eps_static": sub.eps_static_el,
                          "E_halfspaces": abs(e_half),
                          "orders_halfspaces_vs_frozen": orders(e_half, e_bulk[s_nm]),
                          "E_embedded_tstar": abs(e_emb),
                          "orders_embedded_vs_film_in_vacuum": orders(e_emb, e_emb_vac)})
        # nondispersive-eps check of the scaling: E ~ eps_m^{-1/2} in the PEC limit
    out["arm_C"] = rowsC

    # ---- headline ------------------------------------------------------------
    A07 = [r for r in rows if r["s_nm"] == 0.7]
    worst = max(A07, key=lambda r: abs(r["orders_vs_vac_sub"]))
    worstB = max(rowsB, key=lambda r: abs(r["orders_phonon_only"]))
    out["headline"] = {
        "max_abs_orders_arm_A_0.7nm": abs(worst["orders_vs_vac_sub"]),
        "worst_row_A": worst,
        "max_abs_orders_phonon_only_arm_B": abs(worstB["orders_phonon_only"]),
        "worst_row_B": worstB,
        "falsifier_fires": abs(worst["orders_vs_vac_sub"]) > GATE_ORDERS,
        "verdict": ("OPEN" if abs(worst["orders_vs_vac_sub"]) > GATE_ORDERS else "CLOSED"),
        "runtime_s": time.time() - t0}

    # ---- print -------------------------------------------------------------
    print(f"bulk Ir|Ir  0.7 nm {out['bulk_IrIr']['0.7']:.6e}   5 nm {out['bulk_IrIr']['5']:.6e}")
    print("\nArm A — substrate below Ir film (Z* = 0, physical), T = 4 K")
    print(f"{'s':>4} {'t':>7} {'sub':>7} {'el':>9} {'|E|':>12} {'|E_vac|':>12} "
          f"{'ratio':>9} {'ord_vac':>9} {'ord_Ir':>9} {'ord_frz':>9}")
    for r in rows:
        print(f"{r['s_nm']:>4} {r['t_nm']:>7.4f} {r['sub']:>7} {r['electronic']:>9} "
              f"{r['E']:>12.6e} {r['E_vac_sub']:>12.6e} {r['ratio']:>9.5f} "
              f"{r['orders_vs_vac_sub']:>+9.5f} {r['orders_vs_ir_sub']:>+9.5f} "
              f"{r['orders_vs_frozen']:>+9.5f}")
    print("\nArm B — phonon dial at t*, 0.7 nm (orders vs vacuum substrate)")
    for r in rowsB:
        if r["T_K"] == 4.0 and r["theta_D_K"] in (26.0, 120.0):
            print(f"  {r['sub']:>6} Z*={r['Z_star']:<4g} Θ_D={r['theta_D_K']:>5g} K "
                  f"chi(0)={r['chi_ph_static']:9.3e} chi(7.58eV)={r['chi_ph_7.58eV']:9.3e} "
                  f"phonon-only {r['orders_phonon_only']:+.2e}  full {r['orders_full']:+.5f}")
    print("\nArm C — gap FILLED with the matrix (literal embedding)")
    for r in rowsC:
        print(f"  s={r['s_nm']:>3} {r['medium']:>6} eps0={r['eps_static']:.4f} "
              f"half-spaces {r['orders_halfspaces_vs_frozen']:+.5f} orders vs frozen; "
              f"embedded t* {r['orders_embedded_vs_film_in_vacuum']:+.5f} vs film-in-vacuum")
    h = out["headline"]
    print(f"\nHEADLINE: max |orders| arm A @0.7 nm = {h['max_abs_orders_arm_A_0.7nm']:.5f} "
          f"({worst['sub']}/{worst['electronic']}, t={worst['t_nm']:.4f} nm); "
          f"phonon-only max = {h['max_abs_orders_phonon_only_arm_B']:.2e}; "
          f"gate {GATE_ORDERS} -> {h['verdict']}  ({h['runtime_s']:.1f} s)")
    if json_out:
        Path(json_out).parent.mkdir(parents=True, exist_ok=True)
        Path(json_out).write_text(json.dumps(out, indent=1, default=float))
        print(f"wrote {json_out}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    if a.check:
        return 0 if check() else 1
    if a.run:
        run(a.json)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
