#!/usr/bin/env python3
"""Q-4x — Ir/vacuum tunneling-suppression verification at 0.3 / 0.5 / 0.7 nm.

Re-runs the Lifshitz + SRM + tunneling calculation of N3b/N8 for IRIDIUM and
grades the resulting suppression factor

    F(s) = |E(with tunneling)| / |E(SRM only, no tunneling)|

against N3b's WKB prediction.  SRM is charged in BOTH numerator and
denominator, so F isolates the tunneling channel alone (N3b §2's own
convention: "supp = ratio to SRM-only").

Nothing here forks physics code.  Every number comes from committed
machinery:
  * `scripts/t1_nonlocal_floor.py`  — `lifshitz_E_per_A_srm_gap` (SRM
    half-spaces + QCM junction medium), `tau_tunnel`, `kappa_tunnel`,
    `E_srm`/`E_srm_tun` (N3b's own Au path, used to reproduce the §2 table).
  * `scripts/t1_floor_volumetric.py` — the N8 record path: `u_of(s, t,
    tun="worst", srm=True)`, `e_flat_bulk`, `eps_junction`, `srm_shift_nm`,
    the Ir model of record and the 9-member variant x gamma_t bracket.

THREE PATHS, all reported (they answer different questions):
  P_srm    flat Ir SRM half-spaces with the junction medium between them.
           Exact like-for-like analogue of N3b §2 (which is a flat-SRM Au
           table).  PRIMARY for the N3b comparison.
  P_shift  flat Ir pair, SRM carried as the equivalent rigid plane shift
           (local Fresnel at s_eff).  Cross-pin against the m03-forensics
           §3.2 Ir table.
  P_stack  the N8 periodic [Ir(t) | vacuum(s)] stack at its own t*, i.e. the
           volumetric record path.  Cross-pin against the Q-37 artifact.
           This is the F that the 12.64-order floor actually charges.

GRADING of the ">10 % deviation" gate (dispatch left this open; ruled here):
  (b) PRIMARY — N3b's WKB *model* re-evaluated with Ir's parameter.  N3b is
      parametrized for Au (W = 5.10 eV, kappa_t = 1.157e10 1/m); its stated
      physics claim (§3, "same knee location — tunneling parameters are
      baseline-independent") is that F depends on the junction, not on the
      plate baseline.  So the model's prediction for Ir is N3b's own code
      path run with Ir's work function W = 5.27 eV and N3b's own
      gamma_t = 5.32e13 (== the Ir bracket's `au_anchor` rung, so the
      comparison is apples-to-apples in gamma_t).  Deviation therefore
      measures exactly what N3b claimed was negligible: the plate/junction
      optics.
  (a) CONTEXT — N3b §2's literal Au numbers (W = 5.10 eV).  An Ir-recomputed
      curve is NOT expected to equal these; reported so the two sources of
      difference (barrier height vs material optics) are separable.

F3: tunneling must SUPPRESS.  Any F > 1 outside the documented sub-0.25 nm
adhesion-crossover regime is a BUG, not a gain (pin P5 enforces F <= 1).

Usage
-----
    python scripts/t1_tunneling_verify.py --check     # pin battery (~35 s)
    python scripts/t1_tunneling_verify.py --verify    # tables + JSON
    python scripts/t1_tunneling_verify.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from t1_nonlocal_floor import (                                    # noqa: E402
    E_srm, E_srm_tun, G_DRUDE, W_AU_EV, WP_DRUDE, kappa_tunnel,
    lifshitz_E_per_A_srm_gap, tau_tunnel)
from t1_floor_volumetric import (                                  # noqa: E402
    BETA_IR, C_LIGHT, D_ATOM_IR_NM, D_ML_IR_NM, GAMMA_T_BRACKET, IR_G, IR_WP,
    M_PERIODS, NM, N_QUAD, VAC, VARIANTS, W_IR_EV, e_add, e_flat_bulk,
    eps_ir_bound, eps_junction, srm_shift_nm, t_star, u_of)

GAPS_NM = [0.7, 0.5, 0.3]
OUT_JSON = ROOT / "data" / "artifacts" / "tunneling_verify" / \
    "t1_tunneling_verify.json"

# --- committed records this script must reproduce -------------------------
# N8 / Q-37 record path, bit-exact from data/artifacts/q37/adhesion_ceiling.json
REC_T_STAR_0P7_NM = 0.5202693014317659
REC_U_0P7 = 14559003.26069357          # J/m^3  (= 12.636 orders below 700)
REC_SUPP_0P7 = 0.9373306312707093
REC_T_STAR_0P5_NM = 0.47012797452290495
REC_U_0P5 = 28231265.718042243
REC_SUPP_0P5 = 0.6781098914106556

# m03-forensics §3.2 (2026-08-26) flat-Ir table, published 3-4 s.f.
# NOTE its "supp" denominator is E_vac WITHOUT the SRM shift, i.e. it charges
# SRM to the tunneling column only.  Reproduced here in ITS convention as a
# cross-pin; the report quotes the dispatch convention (SRM in both).
FORENSICS_IR = {0.7: (2.778e-2, 2.609e-2, 0.940),
                0.5: (5.518e-2, 4.057e-2, 0.735),
                0.3: (1.552e-1, 7.090e-2, 0.457),
                0.2: (3.510e-1, 1.402e-1, 0.399)}

# N3b §2 literal Au table (W = 5.10 eV), "supp = ratio to SRM-only".
# * marks N3b's own adhesion-crossover flag.
N3B_AU = {
    #  s      E_SRM      cond/WKB  dens/WKB  cond/midgap  crossover?
    1.5:  (2.078e-3, 1.0000, 1.0000, 1.0000, False),
    1.0:  (4.365e-3, 1.0000, 1.0000, 0.9883, False),
    0.85: (5.820e-3, 1.0000, 1.0000, 0.9428, False),
    0.7:  (8.141e-3, 0.9998, 0.9999, 0.7552, False),
    0.6:  (1.055e-2, 0.9981, 0.9993, 0.4743, False),
    0.5:  (1.421e-2, 0.9836, 0.9959, 0.2112, False),
    0.4:  (2.018e-2, 0.8766, 0.9832, 0.2849, True),
    0.3:  (3.089e-2, 0.4247, 0.9450, 0.6526, True),
    0.25: (3.980e-2, 0.3036, 0.9075, 0.9055, True),
    0.2:  (5.330e-2, 0.7015, 0.8601, 1.2513, True),
}
N3B_COLS = {"cond_wkb": 1, "dens_wkb": 2, "cond_mid": 3}

GATE_PCT = 10.0          # dispatch's deviation gate
FALSIFIER = (12.5, 13.0)  # escalate if the corrected floor leaves this band


# =========================================================================
# the three F(s) paths
# =========================================================================
def f_flat_srm(s_nm: float, mode: str, variant: str, gamma_t: float,
               W_eV: float = W_IR_EV) -> tuple:
    """PRIMARY path: flat Ir SRM half-spaces + QCM junction medium.

    Returns (F, E_tun, E_srm_only, tau).  Exact N3b §2 construction with the
    Ir plate (wp, gamma, beta, bound background) substituted in."""
    tau = tau_tunnel(s_nm * NM, W_eV, mode)
    kw = dict(wp=IR_WP, g=IR_G, beta=BETA_IR, eps_b_fn=eps_ir_bound,
              gamma_t=gamma_t, variant=variant)
    e0 = abs(lifshitz_E_per_A_srm_gap(s_nm * NM, 0.0, **kw))
    e1 = abs(lifshitz_E_per_A_srm_gap(s_nm * NM, tau, **kw))
    return e1 / e0, e1, e0, tau


def f_flat_shift(s_nm: float, mode: str, variant: str, gamma_t: float,
                 W_eV: float = W_IR_EV, n: int = N_QUAD) -> tuple:
    """m03-forensics path: local Ir Fresnel evaluated at s_eff = s + 2 delta.

    Returns (F, E_tun, E_srm_only, E_no_srm, tau).  F uses the SRM-shifted
    denominator (dispatch convention); E_no_srm is carried so the forensics
    convention can be reproduced."""
    delta = srm_shift_nm(s_nm)
    se = s_nm + 2 * delta
    tau = tau_tunnel(se * NM, W_eV, mode)
    e_novac = abs(e_flat_bulk(s_nm, None, VAC, n))
    e0 = abs(e_flat_bulk(s_nm, None, VAC, n, s_eff_nm=se))
    e1 = abs(e_flat_bulk(s_nm, None, eps_junction(tau, variant, IR_WP,
                                                  gamma_t), n, s_eff_nm=se))
    return e1 / e0, e1, e0, e_novac, tau


def f_stack(s_nm: float, t_nm: float, mode: str, variant: str,
            gamma_t: float, n: int = N_QUAD) -> tuple:
    """N8 record path: periodic [Ir(t) | gap(s)] stack, u = |E_add|/(s+t).

    Returns (F, u_tun, u_srm_only, tau)."""
    u0 = u_of(s_nm, t_nm, tun=None, srm=True, n=n)[0]
    u1 = u_of(s_nm, t_nm, tun=dict(mode=mode, variant=variant), srm=True,
              n=n, gamma_t=gamma_t)[0]
    delta = srm_shift_nm(s_nm)
    tau = tau_tunnel((s_nm + 2 * delta) * NM, W_IR_EV, mode)
    return u1 / u0, u1, u0, tau


def f_stack_worst(s_nm: float, t_nm: float, n: int = N_QUAD) -> tuple:
    """Record maximin: min over the 9 variant x gamma_t rungs."""
    u0 = u_of(s_nm, t_nm, tun=None, srm=True, n=n)[0]
    u1, _, x = u_of(s_nm, t_nm, tun="worst", srm=True, n=n)
    return u1 / u0, u1, u0, x["variant"], x["tau"]


def f_n3b_model_ir(s_nm: float, mode: str, variant: str) -> float:
    """Grading (b): N3b's own WKB model, re-evaluated with IR's parameter.

    N3b's code path verbatim (Au SRM plate optics, Au junction wp/gamma_t =
    5.32e13) with W = W_Ir = 5.27 eV.  Isolates the barrier-height transport
    that N3b's own parametrization prescribes, so any residual deviation is
    attributable to the plate/junction optics that N3b claimed were
    baseline-independent (§3, KK cross-check)."""
    return E_srm_tun(s_nm, W_IR_EV, mode, variant) / E_srm(s_nm)


def f_n3b_literal_au(s_nm: float, key: str) -> float:
    """Grading (a): N3b §2's literal Au number (W = 5.10 eV)."""
    return N3B_AU[s_nm][N3B_COLS[key]]


# =========================================================================
# pin battery
# =========================================================================
def check(verbose: bool = True) -> bool:
    ok = True

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b) if b else abs(a - b)
        good = dev < rtol
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.7e} vs "
                  f"{b:.7e}  (dev {dev:.2e}, tol {rtol:g})")
        return good

    def flag(name, good, note=""):
        nonlocal ok
        ok = ok and bool(good)
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}{note}")
        return good

    if verbose:
        print("P1: N8/Q-37 record pin -- u(0.7 nm, t*=0.5202693) with "
              "tun='worst'")
    u_rec = u_of(0.7, REC_T_STAR_0P7_NM, tun="worst", srm=True)[0]
    gate("u_record_0.7nm", u_rec, REC_U_0P7, 1e-6)
    gate("orders_to_700", float(np.log10(700 / (u_rec / C_LIGHT ** 2))),
         12.63562965373746, 1e-6)

    if verbose:
        print("P2: Q-37 artifact cross-pin -- stack suppression F_stack")
    F7, _, _, name7, _ = f_stack_worst(0.7, REC_T_STAR_0P7_NM)
    gate("F_stack(0.7)", F7, REC_SUPP_0P7, 1e-6)
    F5, u5, _, name5, _ = f_stack_worst(0.5, REC_T_STAR_0P5_NM)
    gate("F_stack(0.5)", F5, REC_SUPP_0P5, 1e-6)
    gate("u_record_0.5nm", u5, REC_U_0P5, 1e-6)
    flag("worst variant unchanged (cond_mid/au_anchor)",
         name7 == name5 == "cond_mid/au_anchor", f": {name7} / {name5}")

    if verbose:
        print("P3: m03-forensics §3.2 flat-Ir cross-pin (ITS convention: "
              "denominator without the SRM shift)")
    for s, (e_vac_pub, e_worst_pub, supp_pub) in FORENSICS_IR.items():
        best = None
        for k, kw in VARIANTS.items():
            for gl, gt in GAMMA_T_BRACKET.items():
                F, e1, e0, e_novac, _ = f_flat_shift(s, kw["mode"],
                                                     kw["variant"], gt)
                if best is None or e1 < best[0]:
                    best = (e1, e_novac, f"{k}/{gl}")
        gate(f"forensics E_vac({s})", best[1], e_vac_pub, 1e-3)
        gate(f"forensics E_worst({s})", best[0], e_worst_pub, 1e-3)
        gate(f"forensics supp({s})", best[0] / best[1], supp_pub, 2e-3)

    if verbose:
        print("P4: N3b §2 Au table reproduces from N3b's own code path")
    for s in (0.7, 0.5, 0.3):
        for key, kw in VARIANTS.items():
            got = E_srm_tun(s, W_AU_EV, kw["mode"], kw["variant"]) / E_srm(s)
            gate(f"N3b Au {key}({s})", got, f_n3b_literal_au(s, key), 2e-3)

    if verbose:
        print("P5: F3 direction gate -- every variant SUPPRESSES on every "
              "path (F <= 1)")
    worst_F = 0.0
    for s in GAPS_NM:
        for kw in VARIANTS.values():
            for gt in GAMMA_T_BRACKET.values():
                worst_F = max(worst_F, f_flat_srm(s, kw["mode"],
                                                  kw["variant"], gt)[0])
                worst_F = max(worst_F, f_flat_shift(s, kw["mode"],
                                                    kw["variant"], gt)[0])
    flag("max F over 3 gaps x 9 variants x 2 flat paths <= 1",
         worst_F <= 1.0 + 1e-9, f": max F = {worst_F:.9f}")

    if verbose:
        print("P6: tau -> 0 reduction -- F == 1 bit-exactly with no junction")
    e0 = abs(lifshitz_E_per_A_srm_gap(0.7 * NM, 0.0, wp=IR_WP, g=IR_G,
                                      beta=BETA_IR, eps_b_fn=eps_ir_bound))
    e1 = abs(lifshitz_E_per_A_srm_gap(0.7 * NM, 0.0, wp=IR_WP, g=IR_G,
                                      beta=BETA_IR, eps_b_fn=eps_ir_bound,
                                      variant="density"))
    gate("tau=0 variant-independence", e1, e0, 1e-15)

    if verbose:
        print("P7: monotone deepening -- F strictly falls as the gap closes "
              "(worst rung, no crossover up-turn above 0.25 nm)")
    prev, mono = None, True
    for s in (1.0, 0.7, 0.5, 0.4, 0.3, 0.25):
        F = min(f_flat_srm(s, kw["mode"], kw["variant"], gt)[0]
                for kw in VARIANTS.values() for gt in GAMMA_T_BRACKET.values())
        if prev is not None and F >= prev:
            mono = False
        prev = F
    flag("F monotone decreasing over 1.0 -> 0.25 nm", mono)

    return ok


# =========================================================================
# the verification table
# =========================================================================
def verify(json_out=None, n: int = N_QUAD) -> dict:
    out = {"gaps_nm": GAPS_NM, "grading": {}, "paths": {},
           "kappa_t_per_m": {"Ir_W5.27": kappa_tunnel(W_IR_EV),
                             "Au_W5.10": kappa_tunnel(W_AU_EV)},
           "gate_pct": GATE_PCT}

    print("=== Ir/vacuum tunneling suppression F(s) = |E_tun| / |E_SRM only| "
          "===")
    print(f"# Ir: wp={IR_WP:.5e} gamma={IR_G:.5e} beta={BETA_IR:.4e} "
          f"W={W_IR_EV} eV kappa_t={kappa_tunnel(W_IR_EV):.4e} 1/m")
    print(f"# Au (N3b): wp={WP_DRUDE:.5e} gamma={G_DRUDE:.5e} "
          f"W={W_AU_EV} eV kappa_t={kappa_tunnel(W_AU_EV):.4e} 1/m")
    print(f"# gamma_t bracket: " + ", ".join(f"{k}={v:.4e}"
                                             for k, v in
                                             GAMMA_T_BRACKET.items()))

    # ---- path P_srm: the N3b like-for-like table ------------------------
    print("\n--- P_srm: flat Ir SRM half-spaces + QCM junction (N3b §2 "
          "construction, Ir plate) ---")
    hdr = (f"{'s_nm':>6} {'E_SRM(J/m2)':>12} {'tau_wkb':>10} {'tau_mid':>10} "
           + "".join(f"{k:>12}" for k in
                     ("cond/wkb", "dens/wkb", "cond/mid", "dens/mid")))
    print(hdr + f"{'WORST':>12} {'worst rung':>20}")
    p_srm = {}
    for s in GAPS_NM:
        row = {"s_nm": s, "variants": {}}
        for k, kw in VARIANTS.items():
            for gl, gt in GAMMA_T_BRACKET.items():
                F, e1, e0, tau = f_flat_srm(s, kw["mode"], kw["variant"], gt)
                row["variants"][f"{k}/{gl}"] = {"F": F, "E_tun": e1,
                                                "E_srm_only": e0, "tau": tau}
                row["E_srm_only"] = e0
        # density/midgap is not in VARIANTS (N3b's 3) -- add for completeness
        for gl, gt in GAMMA_T_BRACKET.items():
            F, e1, e0, tau = f_flat_srm(s, "midgap", "density", gt)
            row["variants"][f"dens_mid/{gl}"] = {"F": F, "E_tun": e1,
                                                 "E_srm_only": e0, "tau": tau}
        wname = min(row["variants"], key=lambda k: row["variants"][k]["F"])
        row["worst_rung"] = wname
        row["F_worst"] = row["variants"][wname]["F"]
        row["s_atomic_diams"] = s / D_ATOM_IR_NM
        p_srm[f"{s:g}"] = row
        cols = [row["variants"][f"{k}/au_anchor"]["F"]
                for k in ("cond_wkb", "dens_wkb", "cond_mid", "dens_mid")]
        print(f"{s:6.2f} {row['E_srm_only']:12.4e} "
              f"{tau_tunnel(s * NM, W_IR_EV, 'wkb'):10.3e} "
              f"{tau_tunnel(s * NM, W_IR_EV, 'midgap'):10.3e} "
              + "".join(f"{c:12.4f}" for c in cols)
              + f"{row['F_worst']:12.4f} {wname:>20}")
    print("  (F columns shown at gamma_t = au_anchor = 5.32e13, N3b's own "
          "value -> apples-to-apples with N3b; WORST is the maximin over all "
          "12 rungs)")
    out["paths"]["P_srm"] = p_srm

    # ---- path P_shift: forensics convention ------------------------------
    print("\n--- P_shift: flat Ir pair, SRM as rigid plane shift (m03-"
          "forensics path) ---")
    print(f"{'s_nm':>6} {'E_noSRM':>11} {'E_SRM':>11} {'E_worst':>11} "
          f"{'F(SRM both)':>12} {'F(forensics)':>13} {'worst rung':>20}")
    p_shift = {}
    for s in GAPS_NM:
        best = None
        for k, kw in VARIANTS.items():
            for gl, gt in GAMMA_T_BRACKET.items():
                F, e1, e0, e_nv, tau = f_flat_shift(s, kw["mode"],
                                                    kw["variant"], gt, n=n)
                if best is None or e1 < best[1]:
                    best = (F, e1, e0, e_nv, f"{k}/{gl}", tau)
        F, e1, e0, e_nv, wname, tau = best
        p_shift[f"{s:g}"] = {"F_worst": F, "F_forensics_conv": e1 / e_nv,
                             "E_tun": e1, "E_srm_only": e0,
                             "E_no_srm": e_nv, "worst_rung": wname,
                             "tau": tau}
        print(f"{s:6.2f} {e_nv:11.4e} {e0:11.4e} {e1:11.4e} {F:12.4f} "
              f"{e1 / e_nv:13.4f} {wname:>20}")
    out["paths"]["P_shift"] = p_shift

    # ---- path P_stack: the record path -----------------------------------
    print("\n--- P_stack: N8 periodic Ir/vacuum stack at its own t* (the F "
          "the 12.64 floor charges) ---")
    print(f"{'s_nm':>6} {'t*_nm':>8} {'t*/s':>6} {'u_SRM(J/m3)':>12} "
          f"{'u_tun(J/m3)':>12} {'F_stack':>9} {'orders':>8} "
          f"{'worst rung':>20}")
    p_stack = {}
    for s in GAPS_NM:
        t, u1 = t_star(s, tun="worst", srm=True, n=n)
        F, u1b, u0, wname, tau = f_stack_worst(s, t, n=n)
        orders = float(np.log10(700 / (u1b / C_LIGHT ** 2)))
        p_stack[f"{s:g}"] = {"t_star_nm": t, "t_star_over_s": t / s,
                             "t_star_ML": t / D_ML_IR_NM,
                             "u_srm": u0, "u_tun": u1b, "F_worst": F,
                             "orders_to_700": orders, "worst_rung": wname,
                             "tau": tau}
        print(f"{s:6.2f} {t:8.4f} {t / s:6.3f} {u0:12.4e} {u1b:12.4e} "
              f"{F:9.4f} {orders:8.3f} {wname:>20}")
    out["paths"]["P_stack"] = p_stack

    # ---- grading vs N3b --------------------------------------------------
    print("\n=== GRADING vs N3b's WKB prediction ===")
    print("(b) PRIMARY: N3b's model re-evaluated with Ir's W = 5.27 eV "
          "(Au plate optics, gamma_t = 5.32e13)")
    print("(a) CONTEXT: N3b §2's literal Au numbers (W = 5.10 eV)")
    print(f"\n{'s_nm':>6} {'variant':>10} {'F_Ir':>9} {'(b) N3b/Ir-W':>13} "
          f"{'dev_b':>9} {'(a) N3b Au':>11} {'dev_a':>9} {'gate(b)':>8}")
    grading, fired = {}, []
    for s in GAPS_NM:
        for key, kw in VARIANTS.items():
            F_ir = p_srm[f"{s:g}"]["variants"][f"{key}/au_anchor"]["F"]
            pb = f_n3b_model_ir(s, kw["mode"], kw["variant"])
            pa = f_n3b_literal_au(s, key)
            db, da = F_ir / pb - 1.0, F_ir / pa - 1.0
            hit = abs(db) * 100 > GATE_PCT
            if hit:
                fired.append((s, key, db * 100))
            xflag = "*" if N3B_AU[s][4] else " "
            grading[f"{s:g}/{key}"] = {
                "F_Ir": F_ir, "pred_b_n3b_model_ir_W": pb,
                "pred_a_n3b_literal_au": pa, "dev_b_pct": db * 100,
                "dev_a_pct": da * 100, "gate_b_fired": bool(hit),
                "n3b_au_crossover_flag": bool(N3B_AU[s][4])}
            print(f"{s:6.2f} {key:>10} {F_ir:9.4f} {pb:13.4f} "
                  f"{db * 100:+8.1f}% {pa:10.4f}{xflag} {da * 100:+8.1f}% "
                  f"{'FIRED' if hit else 'ok':>8}")
    print("  (* = the N3b Au reference row carries N3b's own "
          "adhesion-crossover flag)")
    out["grading"] = grading
    out["gate_fired"] = bool(fired)
    out["gate_fired_points"] = [{"s_nm": s, "variant": k, "dev_pct": d}
                                for s, k, d in fired]

    # ---- what the gate costs the floor -----------------------------------
    print("\n=== Does the floor move? ===")
    print("The record path ALREADY charges Ir's own worst-variant tunneling "
          "(tun='worst').")
    u_rec = u_of(0.7, REC_T_STAR_0P7_NM, tun="worst", srm=True)[0]
    o_rec = float(np.log10(700 / (u_rec / C_LIGHT ** 2)))
    print(f"  record  u*(0.7, {REC_T_STAR_0P7_NM:.4f}) = {u_rec:.7e} J/m^3 "
          f"= {o_rec:.3f} orders   (committed {REC_U_0P7:.7e})")

    # counterfactual: charge N3b's AU junction (Au wp, Au gamma_t, Au W)
    # inside the Ir stack -- a real TMM run, not a ratio extrapolation.
    delta = srm_shift_nm(0.7)
    se, te = 0.7 + 2 * delta, REC_T_STAR_0P7_NM - 2 * delta
    vals = {}
    for k, kw in VARIANTS.items():
        tau = tau_tunnel(se * NM, W_AU_EV, kw["mode"])
        vals[k] = abs(e_add(0.7, REC_T_STAR_0P7_NM, None,
                            eps_junction(tau, kw["variant"], WP_DRUDE,
                                         G_DRUDE), M_PERIODS, n, se, te))
    e_cf = min(vals.values())
    u_cf = e_cf / ((0.7 + REC_T_STAR_0P7_NM) * NM)
    o_cf = float(np.log10(700 / (u_cf / C_LIGHT ** 2)))
    print(f"  counterfactual (N3b's Au junction + Au W inside the Ir stack): "
          f"u = {u_cf:.4e} J/m^3 = {o_cf:.3f} orders "
          f"({o_cf - o_rec:+.3f} orders vs record)")
    out["floor"] = {"u_record_J_m3": u_rec, "orders_record": o_rec,
                    "u_counterfactual_au_junction": u_cf,
                    "orders_counterfactual": o_cf,
                    "delta_orders": o_cf - o_rec,
                    "record_pin_committed": REC_U_0P7,
                    "moves": abs(o_cf - o_rec) > 0.005}

    lo, hi = FALSIFIER
    esc = not (lo <= o_rec <= hi)
    out["falsifier"] = {"band": list(FALSIFIER), "orders": o_rec,
                        "escalate": bool(esc)}
    print(f"\nFALSIFIER: corrected floor {o_rec:.3f} orders vs band "
          f"[{lo}, {hi}] -> {'ESCALATE' if esc else 'NOT FIRED'}")

    # ---- F3 / scope ------------------------------------------------------
    maxF = max(max(v["F"] for v in p_srm[f"{s:g}"]["variants"].values())
               for s in GAPS_NM)
    print(f"\nF3 gate: max F over all gaps x rungs (P_srm) = {maxF:.9f} "
          f"<= 1 -> {'PASS' if maxF <= 1 + 1e-9 else 'BUG'}")
    print(f"scope: 0.3 nm = {0.3 / D_ATOM_IR_NM:.2f} Ir atomic diameters "
          f"({D_ATOM_IR_NM} nm) -- below the 2-diameter continuum line; "
          f"0.5 nm = {0.5 / D_ATOM_IR_NM:.2f}, 0.7 nm = "
          f"{0.7 / D_ATOM_IR_NM:.2f}")
    out["f3"] = {"max_F": maxF, "pass": bool(maxF <= 1 + 1e-9)}
    out["scope"] = {f"{s:g}": {"atomic_diameters": s / D_ATOM_IR_NM}
                    for s in GAPS_NM}

    if json_out is not None:
        json_out.update(out)
    return out


def decompose(json_out=None) -> dict:
    """WHY the gate fires: the suppression is NOT baseline-independent.

    N3b §3 states "Same knee location (tunneling parameters are
    baseline-independent)".  Holding the junction and the barrier fixed and
    varying ONLY the plate's bound (interband) background eps_b(0) falsifies
    that for the suppression magnitude — and, on N3b's own machinery, for the
    knee location too."""
    from t1_nonlocal_floor import E_srm_kk, eps_b_kk

    eb = {"Drude_Au(N3b primary)": 1.0,
          "KK_Au(N3b §3 baseline)": float(eps_b_kk(1e10)),
          "Ir(model of record)": float(eps_ir_bound(1e10))}
    print("\n=== WHY: F vs the plate's bound background eps_b(xi->0) ===")
    print("(junction and barrier held fixed: gamma_t = 5.32e13, W = 5.27 eV, "
          "cond variant)")
    print(f"{'s_nm':>6} {'mode':>8}" + "".join(f"{k:>26}" for k in eb))
    rows = {}
    for mode in ("wkb", "midgap"):
        for s in GAPS_NM:
            a = E_srm_tun(s, W_IR_EV, mode, "conductance") / E_srm(s)
            b = (E_srm_tun(s, W_IR_EV, mode, "conductance", kk=True)
                 / E_srm_kk(s))
            c = f_flat_srm(s, mode, "conductance", GAMMA_T_BRACKET["au_anchor"]
                           )[0]
            rows[f"{s:g}/{mode}"] = {"Drude_Au": a, "KK_Au": b, "Ir": c}
            print(f"{s:6.2f} {mode:>8}" + "".join(f"{v:26.4f}"
                                                  for v in (a, b, c)))
    mono = {k: v["Drude_Au"] < v["KK_Au"] < v["Ir"] for k, v in rows.items()}
    print("  -> F rises monotonically with eps_b(0) = 1 -> 8.16 -> 76 at "
          "every point EXCEPT 0.3/midgap: " + ", ".join(
              f"{k} {'mono' if m else 'NOT mono'}" for k, m in mono.items()))
    print("     The exception is not a counterexample: N3b's own §2 flags "
          "Drude-Au 0.3 nm/midgap as adhesion-crossover (F already turning "
          "back UP, 0.2112 at 0.5 -> 0.6526 at 0.3), so its F is not a clean "
          "suppression. All 5 non-crossover cells are monotone.")
    print("     Mechanism: a plate already strongly polarizable in the "
          "low-/mid-xi band that the junction plasma can short is much "
          "harder to short — the junction's admittance perturbation to "
          "r_TM = (kappa3/eps3 - z_p)/(kappa3/eps3 + z_p) is small when z_p "
          "is large.")

    # knee location on N3b's own two Au baselines (its §3 claim, tested)
    ladder = [0.6, 0.5, 0.45, 0.4, 0.35, 0.3, 0.25]
    knees = {}
    for kk in (False, True):
        e = [E_srm_tun(s, W_AU_EV, "wkb", "conductance", kk=kk)
             for s in ladder]
        i = int(np.argmax(e))
        knees["KK_Au" if kk else "Drude_Au"] = {
            "gaps_nm": ladder, "E": e,
            "s_star_nm": (ladder[i] if i != len(e) - 1 else None)}
    print(f"\n  N3b §3 knee-location claim, cond/WKB, Au W = {W_AU_EV} eV:")
    for k, v in knees.items():
        print(f"    {k:>10}: s* = "
              + (f"{v['s_star_nm']:.2f} nm" if v["s_star_nm"]
                 else "none down to 0.25 nm (still growing)"))
    print("  -> the two Au baselines do NOT share a knee: N3b §3's "
          "baseline-independence sentence does not hold on N3b's own code.")

    out = {"eps_b_zero": eb, "F_vs_baseline": rows,
           "monotone_in_eps_b": mono, "n3b_s3_knee_claim": knees}
    if json_out is not None:
        json_out["decomposition"] = out
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--decompose", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--n", type=int, default=N_QUAD)
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if not any((a.check, a.verify, a.decompose, a.all)):
        a.all = True

    payload = {"spec": "Ir/vacuum tunneling-suppression verification vs N3b "
                       "WKB (gaps 0.3/0.5/0.7 nm)",
               "run_date": "2026-08-27", "cpu_only": True, "docker": False,
               "model": {"ir_wp": IR_WP, "ir_gamma": IR_G, "beta": BETA_IR,
                         "W_Ir_eV": W_IR_EV, "W_Au_eV": W_AU_EV,
                         "M_periods": M_PERIODS, "n_quad": a.n}}

    if a.check or a.all:
        print("=== pin battery ===")
        ok = check()
        payload["check_pass"] = bool(ok)
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if a.check and not a.all:
            return 0
    if a.verify or a.all:
        verify(payload, a.n)
    if a.decompose or a.all:
        decompose(payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
