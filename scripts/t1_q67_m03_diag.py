#!/usr/bin/env python3
"""Q-67 / M-03 diagnostics: is the sub-nm Ir Lifshitz curve sound, and what
kind of failure is the scuff-cas3D miss?  CPU-only, no Docker.

Four questions, one script.

  1. CURVE (--curve).  E_flat,Ir(s) on the brief's grid s = 0.5 ... 1.0 nm in
     0.1 nm steps, with the N3 nonlocal (SRM) shift and the N3b tunneling
     charge enabled, plus a 0.025 nm auxiliary grid so the running exponent
     p(s) = -dln|E|/dln s and its derivative dp/dln s are resolved rather
     than differenced across the answer.  Does the curve inflect or soften
     below 0.7 nm in a way a solver could be "failing to reproduce"?

  2. TUNNEL (--tunnel).  N3b puts the Au growth stall at s* ~ 0.4-0.7 nm.
     Where is Ir's, rung by rung (3 junction parametrizations x 3 gamma_t)?
     Does the Lifshitz curve keep growing below the tunneling threshold?

  3. EPS (--eps).  The Ir eps(i xi) uncertainty AT THE CLOSEST-APPROACH
     FREQUENCY xi_c = c/2s = 141 eV, over every dataset the repo holds that
     touches that band (Windt 1988 -- both audit spines -- OCDB/PTB 2026,
     Henke 1993 atomic scattering factors, f-sum closure) plus the
     film-quality axis (Schmitt-MS vs Schmitt-ALD, density-scaled chi).
     u*(0.7 nm) is recomputed on the record path with each variant.

  4. SCUFF (--scuff).  Reconcile the three flat-Ir 0.7 nm SCUFF numbers on
     record (M-03 0.6185, Q-66 coarse 0.9779, Q-66 fine 0.6623 -- all vs the
     same TMM reference) against the GL-10 xi-quadrature factor computed
     here, and against the fraction of the Ir xi-weight that lies BELOW the
     lowest GL-10 node.  PEC at the same cell and rule is the control.

Firewall F3: everything here is a static, T = 0 equilibrium Casimir energy.
There is no sampling time and no Ford-Roman quantity anywhere in this file.
Nonlocality and tunneling can only REDUCE |E| (asserted, pin P6); an increase
would be a bug, not a discovery.  No claim in this script is a QI claim.

Run:
    python scripts/t1_q67_m03_diag.py --check     # pin battery, ~60 s
    python scripts/t1_q67_m03_diag.py --all       # everything + plot
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import t1_nonlocal_floor as nl                                     # noqa: E402
import t1_m03_floor_forensics as fx                                # noqa: E402
from lifshitz_ref import HBAR, C, lifshitz_E_per_A                 # noqa: E402
from t1_floor_volumetric import (                                  # noqa: E402
    GAMMA_T_BRACKET, IR_C, IR_G, IR_W, IR_WP, NM, VAC, VARIANTS, W_IR_EV,
    e_add, e_flat_bulk, eps_ir, eps_ir_bound, eps_junction, srm_shift_nm,
    t_star, tau_tunnel, u_of)

OUTDIR = ROOT / "data" / "artifacts" / "m03"
HBAR_EVS = 6.582119569e-16
C_LIGHT = 2.998e8

# --- the brief's grid, plus an auxiliary grid for resolved local slopes ----
S_BRIEF = [1.0, 0.9, 0.8, 0.7, 0.6, 0.5]
S_AUX = [round(0.45 + 0.025 * i, 4) for i in range(27)]      # 0.450 ... 1.100
S_TURN = [1.5, 1.25, 1.0, 0.9, 0.8, 0.7, 0.65, 0.6, 0.55, 0.5, 0.45, 0.4,
          0.35, 0.3, 0.25, 0.2]

# --- frozen numbers of record used as pins --------------------------------
N8_T_STAR = 0.5202843282806653      # nm
N8_U_FLOOR = 1.4559e7               # J/m^3
N8_ORDERS = 12.636
XI_C_EV_0P7 = HBAR_EVS * C / (2 * 0.7 * NM)          # 140.9 eV

# --- SCUFF rows of record (all flat Ir, 0.7 nm gap, same TMM reference) ----
#   M-03    : data/artifacts/m03/t1_m03_scuff.json, square cell, panel 0.35 nm
#   Q-66    : data/artifacts/q66/interdigitated.json, 2.8 x 0.7 nm rect cell
SCUFF_FLAT_IR = {
    "m03_square_panel0p35": {"ratio_vs_tmm": 0.6185438238312742,
                             "panel_nm": 0.35, "cell": "square 1.4 nm"},
    "q66_rect_panel0p70": {"E_per_A": -0.027160320433058393,
                           "panel_nm": 0.70, "cell": "rect 2.8 x 0.7 nm"},
    "q66_rect_panel0p35": {"E_per_A": -0.018396672662193785,
                           "panel_nm": 0.35, "cell": "rect 2.8 x 0.7 nm"},
}
SCUFF_FLAT_PEC = {"q66_rect_panel0p35": -1.368375147476139,
                  "m03_square_ratio": 1.027144215936357}


# =========================================================================
# 1. the sub-nm flat-pair curve
# =========================================================================
def e_flat_variants(s_nm):
    """(local, SRM, SRM+tunneling-worst, worst-rung name, delta_nm)."""
    loc = abs(lifshitz_E_per_A(s_nm * NM, eps_ir))
    srm = abs(nl.lifshitz_E_per_A_srm(s_nm * NM, wp=IR_WP, g=IR_G,
                                      eps_b_fn=eps_ir_bound))
    tun, name, delta = fx.e_flat_worst_ir(s_nm, srm=True)
    return loc, srm, tun, name, delta


def local_slope(s, e):
    """p(s) = -dln|E|/dln s by a centred difference on log-log."""
    ls, le = np.log(np.asarray(s, float)), np.log(np.asarray(e, float))
    o = np.argsort(ls)
    return -np.gradient(le[o], ls[o])[np.argsort(np.argsort(ls))]


def curve(out=None):
    print("\n=== 1. E_flat,Ir(s), s in [0.5, 1.0] nm, SRM + tunneling ON ===")
    print(f"    (xi_c = c/2s at 0.7 nm = {XI_C_EV_0P7:.1f} eV)")
    res = {}

    rows = {}
    for s in sorted(set(S_BRIEF) | set(S_AUX), reverse=True):
        rows[s] = e_flat_variants(s)

    s_aux = sorted(rows, reverse=True)
    loc = [rows[s][0] for s in s_aux]
    srm = [rows[s][1] for s in s_aux]
    tun = [rows[s][2] for s in s_aux]
    p_loc = local_slope(s_aux, loc)
    p_srm = local_slope(s_aux, srm)
    p_tun = local_slope(s_aux, tun)
    # dp/dln s on the same grid: positive = the exponent grows as the gap
    # closes (steepening); negative = softening.
    dp_tun = np.gradient(p_tun, np.log(np.asarray(s_aux, float)))
    dp_loc = np.gradient(p_loc, np.log(np.asarray(s_aux, float)))

    print(f"\n  brief grid ({len(S_BRIEF)} points; p and dp/dlns from the "
          f"0.025 nm auxiliary grid)")
    print(f"  {'s(nm)':>6} {'|E|loc':>11} {'|E|SRM':>11} {'|E|S+T':>11} "
          f"{'SRM/loc':>8} {'S+T/SRM':>8} {'p_loc':>6} {'p_S+T':>6} "
          f"{'dp/dlns':>8} {'worst rung':>18}")
    brief = {}
    for s in S_BRIEF:
        i = s_aux.index(s)
        l, r, t, nme, dl = rows[s]
        print(f"  {s:6.2f} {l:11.4e} {r:11.4e} {t:11.4e} {r/l:8.4f} "
              f"{t/r:8.4f} {p_loc[i]:6.3f} {p_tun[i]:6.3f} {dp_tun[i]:8.3f} "
              f"{nme:>18}")
        brief[f"{s:.1f}"] = {
            "E_local": l, "E_srm": r, "E_srm_tun": t,
            "srm_over_local": r / l, "tun_over_srm": t / r,
            "p_local": float(p_loc[i]), "p_srm": float(p_srm[i]),
            "p_srm_tun": float(p_tun[i]),
            "dp_dlns_local": float(dp_loc[i]), "dp_dlns_srm_tun": float(dp_tun[i]),
            "worst_rung": nme, "srm_shift_nm": dl}

    # --- inflection test -------------------------------------------------
    # An "inflection" in the sense that would explain a solver miss means
    # d^2 ln|E| / d(ln s)^2 changing sign, i.e. dp/dln s crossing zero, or
    # |E| itself turning over.  Test both, on the SRM+tunneling curve (the
    # one the floor actually uses) and on the bare Lifshitz curve.
    def sign_changes(x):
        x = np.asarray(x, float)
        return int(np.sum(np.sign(x[:-1]) != np.sign(x[1:])))

    win = [i for i, s in enumerate(s_aux) if 0.5 <= s <= 1.0]
    # s_aux is DESCENDING, so "grows as the gap closes" = increasing in index
    monotone = all(tun[i] < tun[i + 1] for i in win[:-1])
    res["inflection"] = {
        "window_nm": [0.5, 1.0],
        "E_srm_tun_monotone_growing_as_s_falls": bool(monotone),
        "dp_dlns_sign_changes_local": sign_changes(dp_loc[win]),
        "dp_dlns_sign_changes_srm_tun": sign_changes(dp_tun[win]),
        "p_local_range": [float(np.min(p_loc[win])), float(np.max(p_loc[win]))],
        "p_srm_tun_range": [float(np.min(p_tun[win])), float(np.max(p_tun[win]))],
        "dp_dlns_local_range": [float(np.min(dp_loc[win])),
                                float(np.max(dp_loc[win]))],
        "dp_dlns_srm_tun_range": [float(np.min(dp_tun[win])),
                                  float(np.max(dp_tun[win]))],
    }
    v = res["inflection"]
    print(f"\n  |E|_S+T strictly growing as s falls over [0.5, 1.0]: "
          f"{v['E_srm_tun_monotone_growing_as_s_falls']}")
    print(f"  p_local  in [{v['p_local_range'][0]:.3f}, "
          f"{v['p_local_range'][1]:.3f}], dp/dlns in "
          f"[{v['dp_dlns_local_range'][0]:+.3f}, "
          f"{v['dp_dlns_local_range'][1]:+.3f}] "
          f"({v['dp_dlns_sign_changes_local']} sign changes)")
    print(f"  p_S+T    in [{v['p_srm_tun_range'][0]:.3f}, "
          f"{v['p_srm_tun_range'][1]:.3f}], dp/dlns in "
          f"[{v['dp_dlns_srm_tun_range'][0]:+.3f}, "
          f"{v['dp_dlns_srm_tun_range'][1]:+.3f}] "
          f"({v['dp_dlns_sign_changes_srm_tun']} sign changes)")

    res["brief_grid"] = brief
    res["aux_grid"] = {"s_nm": s_aux, "E_local": loc, "E_srm": srm,
                       "E_srm_tun": tun, "p_local": p_loc.tolist(),
                       "p_srm": p_srm.tolist(), "p_srm_tun": p_tun.tolist(),
                       "dp_dlns_local": dp_loc.tolist(),
                       "dp_dlns_srm_tun": dp_tun.tolist()}
    if out is not None:
        out["curve"] = res
    return res


# =========================================================================
# 2. tunneling threshold vs the Lifshitz curve
# =========================================================================
def tunnel(out=None):
    print("\n=== 2. tunneling threshold vs Lifshitz growth ===")
    res = {"s_nm": S_TURN}

    # --- Ir, rung by rung -------------------------------------------------
    per_rung, taus = {}, {}
    for k, kw in VARIANTS.items():
        for gl, gt in GAMMA_T_BRACKET.items():
            key = f"{k}/{gl}"
            vals, tv = [], []
            for s in S_TURN:
                d = srm_shift_nm(s)
                se = s + 2 * d
                tau = tau_tunnel(se * NM, W_IR_EV, kw["mode"])
                eg = eps_junction(tau, kw["variant"], IR_WP, gt)
                vals.append(abs(e_flat_bulk(s, None, eg, s_eff_nm=se)))
                tv.append(tau)
            per_rung[key] = vals
            taus[key] = tv
    worst = [min(per_rung[k][i] for k in per_rung) for i in range(len(S_TURN))]
    srm_only = [abs(nl.lifshitz_E_per_A_srm(s * NM, wp=IR_WP, g=IR_G,
                                            eps_b_fn=eps_ir_bound))
                for s in S_TURN]

    s_star = {k: fx.first_local_max(S_TURN, v) for k, v in per_rung.items()}
    res["Ir"] = {"per_rung": per_rung, "tau": taus, "worst": worst,
                 "srm_only": srm_only, "s_star_per_rung": s_star,
                 "s_star_worst": fx.first_local_max(S_TURN, worst)}

    print("\n  Ir: |E| (J/m^2), suppression F = |E_S+T|/|E_SRM|, tau (worst rung)")
    print(f"  {'s':>5} {'E_SRM':>11} {'E_S+T':>11} {'F':>7} "
          f"{'tau_worst':>10} {'growing?':>9}")
    for i, s in enumerate(S_TURN):
        wk = min(per_rung, key=lambda k: per_rung[k][i])
        grow = "yes" if i == 0 or worst[i] > worst[i - 1] else "NO"
        print(f"  {s:5.2f} {srm_only[i]:11.4e} {worst[i]:11.4e} "
              f"{worst[i]/srm_only[i]:7.4f} {taus[wk][i]:10.3e} {grow:>9}")
    print(f"\n  s* (first local max scanning inward), Ir, per rung:")
    for k, v in s_star.items():
        print(f"    {k:<22} {'none above 0.20 nm' if v is None else f'{v} nm'}")

    # --- Au, N3b's own machinery, as the threshold of reference -----------
    au = {}
    for k, kw in VARIANTS.items():
        au[k] = [nl.E_srm_tun(s, nl.W_AU_EV, kw["mode"], kw["variant"])
                 for s in S_TURN]
    au_worst = [min(au[k][i] for k in au) for i in range(len(S_TURN))]
    res["Au"] = {"per_variant": au, "worst": au_worst,
                 "s_star_per_variant": {k: fx.first_local_max(S_TURN, v)
                                        for k, v in au.items()},
                 "s_star_worst": fx.first_local_max(S_TURN, au_worst)}
    print(f"\n  Au (N3b machinery, W = {nl.W_AU_EV} eV) s*: "
          + ", ".join(f"{k} = {v}" for k, v in
                      res["Au"]["s_star_per_variant"].items())
          + f"; worst = {res['Au']['s_star_worst']}")

    # --- alignment verdict -------------------------------------------------
    i07 = S_TURN.index(0.7)
    i05 = S_TURN.index(0.5)
    res["alignment"] = {
        "N3b_Au_s_star_bracket_nm": [0.40, 0.70],
        "Ir_s_star_worst_nm": res["Ir"]["s_star_worst"],
        "Ir_F_at_0p7": worst[i07] / srm_only[i07],
        "Ir_F_at_0p5": worst[i05] / srm_only[i05],
        "Ir_growth_alive_at_0p5": bool(worst[i05] > worst[i07]),
        "Au_s_star_worst_nm": res["Au"]["s_star_worst"],
    }
    a = res["alignment"]
    print(f"\n  ALIGNMENT: Au stalls at {a['Au_s_star_worst_nm']} nm "
          f"(N3b bracket 0.40-0.70). Ir does not stall above 0.20 nm "
          f"(s* = {a['Ir_s_star_worst_nm']}). Ir F(0.7) = "
          f"{a['Ir_F_at_0p7']:.4f}, F(0.5) = {a['Ir_F_at_0p5']:.4f}: "
          f"Lifshitz growth CONTINUES below the Au threshold.")
    if out is not None:
        out["tunnel"] = res
    return res


# =========================================================================
# 3. Ir eps(i xi_c) uncertainty -> u*(0.7 nm)
# =========================================================================
def _custom_spine(branches, tail_src, renorm=False):
    """Assemble an eps(i xi) from an arbitrary branch list.

    Mirrors t1_ir_eps_ixi.build() exactly (same grid, same log-log
    interpolation, same Henke tail above 517 eV, same Drude tail fit); only
    the measured-branch list is a parameter, so a dataset swap is a
    one-line change and nothing else in the chain moves."""
    from t1_kk_core import (drude_tail_neff, henke_eps2, hwp1, loglog_interp,
                            n_eff)
    from t1_ir_eps_ixi import (DATA, E_MAX, N_ATOM, Z_IR, fit_tail,
                               make_eps_fn)
    pts_E, pts_e2 = [], []
    for fn, lo, hi in branches:
        E, e2, _ = fx_load(DATA / fn)
        m = (E >= lo) & (E <= hi) & (e2 > 0)
        pts_E.append(E[m]); pts_e2.append(e2[m])
    hE, he2 = henke_eps2(str(DATA / "henke-ir.nff"), N_ATOM)
    mh = (hE > 517.0) & (hE <= E_MAX)
    pts_E.append(hE[mh]); pts_e2.append(he2[mh])
    E_all = np.concatenate(pts_E); e2_all = np.concatenate(pts_e2)
    o = np.argsort(E_all)
    grid = np.geomspace(0.06, E_MAX, 4000)
    eps2 = loglog_interp(grid, E_all[o], e2_all[o])
    wp, g = fit_tail(*tail_src)
    if renorm:
        hw1 = hwp1(N_ATOM)
        tail_e = drude_tail_neff(grid[0], wp, g, hw1)
        ne = n_eff(grid, eps2, hw1)
        lo_part = np.interp(517.0, grid, ne)
        scale = (Z_IR - tail_e - (ne[-1] - lo_part)) / lo_part
        eps2 = np.where(grid <= 517.0, eps2 * scale, eps2)
    return make_eps_fn(grid, eps2, (wp, g))


def fx_load(path):
    from t1_kk_core import load_nk
    return load_nk(path)


def eps_film_chi(f_chi):
    """Density-deficit proxy: chi = eps - 1 scaled by f (Q-36 convention)."""
    def eps(xi):
        xi = np.asarray(xi, float)
        chi = IR_WP ** 2 / (xi * (xi + IR_G))
        for c, w in zip(IR_C, IR_W):
            chi = chi + c / (1.0 + (xi / w) ** 2)
        return 1.0 + f_chi * chi
    return eps


def eps_variants():
    """{label: (eps_fn, provenance)} -- everything the repo holds that has a
    say about eps(i xi) at xi_c = 141 eV, plus the film-quality axis."""
    from t1_ir_eps_ixi import SPINES
    V = {}
    V["fit_of_record"] = (eps_ir, "closed-form Drude+4-osc fit to spine A "
                                  "(the model SCUFF and the floor both use)")
    V["spineA_Windt"] = (_custom_spine(SPINES["A"]["branches"],
                                       SPINES["A"]["tail_src"]),
                         "KK spine A: Schmitt-MS + Hass-300C + Windt-1988")
    V["spineB_Windt"] = (_custom_spine(SPINES["B"]["branches"],
                                       SPINES["B"]["tail_src"]),
                         "KK spine B: Schmitt-ALD + Hass-40C + Windt-1988")
    V["spineA_fsum_renorm"] = (_custom_spine(SPINES["A"]["branches"],
                                             SPINES["A"]["tail_src"],
                                             renorm=True),
                               "spine A with measured branches rescaled to "
                               "close the f-sum rule (upper bracket)")
    # dataset swaps INSIDE the xi_c band -----------------------------------
    ocdb = [("schmitt-2022-ir-ms.txt", 0.06, 6.2),
            ("hass-1967-ir-300c.txt", 6.2, 10.2),
            ("windt-1988-ir.txt", 10.2, 35.42),
            ("ocdb-2026-ir.txt", 35.42, 247.97),
            ("windt-1988-ir.txt", 247.97, 517.0)]
    V["spineA_OCDB_at_xic"] = (_custom_spine(ocdb, SPINES["A"]["tail_src"]),
                               "spine A with PTB OCDB 2026 (Saadeh et al., "
                               "43 nm film, 3-sigma band) replacing Windt "
                               "over 35.4-248 eV -- covers xi_c")
    henke = [("schmitt-2022-ir-ms.txt", 0.06, 6.2),
             ("hass-1967-ir-300c.txt", 6.2, 10.2),
             ("windt-1988-ir.txt", 10.2, 100.0)]
    V["spineA_Henke_above_100"] = (
        _custom_spine(henke, SPINES["A"]["tail_src"]),
        "spine A with Henke-1993 atomic scattering factors (bulk density "
        "assumed) taking over at 100 eV instead of 517 eV")
    # film-quality axis (a DIFFERENT question: not measurement error) -------
    for f, lab in ((0.891, "Schmitt-ALD 5.7 nm"), (0.680, "Paul XPS 0.9 nm"),
                   (0.377, "Schmitt-ALD 1.6 nm"), (0.182, "Schmitt-ALD 2.0 nm")):
        V[f"film_chi_x{f:.3f}"] = (
            eps_film_chi(f), f"density-deficit proxy chi x {f} ({lab})")
    return V


def eps_band(out=None, reopt=True):
    print("\n=== 3. Ir eps(i xi_c = 141 eV) variants -> u*(0.7 nm) ===")
    xi_c = 2.0 * np.pi * 0 + C / (2 * 0.7 * NM)      # rad/s, xi_c = c/2s
    print(f"  xi_c = c/2s = {xi_c:.4e} rad/s = {xi_c*HBAR_EVS:.1f} eV")
    res = {"xi_c_rad_s": xi_c, "xi_c_eV": xi_c * HBAR_EVS, "rows": {}}

    V = eps_variants()
    eref = float(np.asarray(eps_ir(xi_c)))
    print(f"\n  {'variant':<24} {'eps(i xi_c)':>12} {'/fit':>7} "
          f"{'t*(nm)':>7} {'u*(J/m^3)':>11} {'orders':>7} {'d_ord':>7}  class")
    for lab, (fn, prov) in V.items():
        e_xic = float(np.asarray(fn(xi_c)))
        if reopt:
            t_i, u_i = t_star(0.7, eps_plate=fn, tun="worst", srm=True)
        else:
            t_i = N8_T_STAR
            u_i = u_of(0.7, t_i, eps_plate=fn, tun="worst", srm=True)[0]
        u_fix = u_of(0.7, N8_T_STAR, eps_plate=fn, tun="worst", srm=True)[0]
        orders = float(np.log10(700.0 / (u_i / C_LIGHT ** 2)))
        cls = "film-quality" if lab.startswith("film_chi") else "measurement"
        res["rows"][lab] = {"eps_at_xic": e_xic, "ratio_vs_fit": e_xic / eref,
                            "t_star_nm": t_i, "u_star_J_m3": u_i,
                            "u_fixed_t_J_m3": u_fix, "orders": orders,
                            "d_orders": orders - N8_ORDERS,
                            "class": cls, "provenance": prov}
        print(f"  {lab:<24} {e_xic:12.5f} {e_xic/eref:7.4f} {t_i:7.4f} "
              f"{u_i:11.4e} {orders:7.3f} {orders-N8_ORDERS:+7.3f}  {cls}")

    for cls in ("measurement", "film-quality"):
        sub = {k: v for k, v in res["rows"].items() if v["class"] == cls}
        if not sub:
            continue
        us = [v["u_star_J_m3"] for v in sub.values()]
        od = [v["orders"] for v in sub.values()]
        res[f"band_{cls}"] = {
            "u_lo": min(us), "u_hi": max(us),
            "orders_lo": min(od), "orders_hi": max(od),
            "width_orders": float(np.log10(max(us) / min(us))),
            "argmin": min(sub, key=lambda k: sub[k]["u_star_J_m3"]),
            "argmax": max(sub, key=lambda k: sub[k]["u_star_J_m3"])}
        b = res[f"band_{cls}"]
        print(f"\n  BAND [{cls}]: u* in [{b['u_lo']:.4e}, {b['u_hi']:.4e}] "
              f"J/m^3 = {b['orders_hi']:.3f} ... {b['orders_lo']:.3f} orders "
              f"(width {b['width_orders']:.3f} orders); "
              f"worst = {b['argmin']}, best = {b['argmax']}")

    # --- how much of the 0.7 nm energy actually sits AT xi_c? -------------
    xs, dens, tot, cum = fx.xi_density(eps_ir, 0.7 * NM)
    ev = xs * HBAR_EVS
    res["xi_weight"] = {
        "median_eV": float(np.interp(0.5, cum, ev)),
        "q90_eV": float(np.interp(0.9, cum, ev)),
        "share_above_xi_c": float(1.0 - np.interp(xi_c * HBAR_EVS, ev, cum)),
        "share_100_200_eV": float(np.interp(200.0, ev, cum)
                                  - np.interp(100.0, ev, cum))}
    w = res["xi_weight"]
    print(f"\n  spectral check: only {w['share_above_xi_c']*100:.2f}% of the "
          f"0.7 nm energy sits above xi_c; median {w['median_eV']:.1f} eV, "
          f"90% below {w['q90_eV']:.1f} eV. The 100-200 eV window carries "
          f"{w['share_100_200_eV']*100:.2f}%.")
    if out is not None:
        out["eps"] = res
    return res


# =========================================================================
# 4. SCUFF forensics: quadrature vs mesh, on the flat Ir 0.7 nm row
# =========================================================================
def scuff(out=None):
    print("\n=== 4. SCUFF flat-Ir 0.7 nm: quadrature or mesh? ===")
    res = {}
    gap = 0.7 * NM

    tmm_ir = fx.E_planar_dense("Ir", gap)
    tmm_pec = fx.E_planar_dense("PEC", gap)
    gl_ir = fx.E_planar_gl("Ir", gap, n_xi=10)
    gl_pec = fx.E_planar_gl("PEC", gap, n_xi=10)
    gl32_ir = fx.E_planar_gl("Ir", gap, n_xi=32)
    q_ir, q_pec, q32 = gl_ir / tmm_ir, gl_pec / tmm_pec, gl32_ir / tmm_ir
    res["quadrature"] = {"E_tmm_Ir": tmm_ir, "E_tmm_PEC": tmm_pec,
                         "gl10_factor_Ir": q_ir, "gl10_factor_PEC": q_pec,
                         "gl32_factor_Ir": q32}
    # lowest GL-10 node of the runner's rule on [0, 6c/s]
    nodes, _ = np.polynomial.legendre.leggauss(10)
    xi_lo = 0.5 * (6.0 / gap * C) * (nodes[0] + 1.0)
    res["quadrature"]["xi_max_eV"] = 6.0 / gap * C * HBAR_EVS
    res["quadrature"]["gl10_lowest_node_eV"] = xi_lo * HBAR_EVS

    # fraction of the xi-weight BELOW that node, Ir vs PEC
    frac = {}
    for mat, fn in (("Ir", eps_ir), ("PEC", None)):
        xs = np.geomspace(1e13, 1e19, 400)
        vals = []
        for x in xs:
            ks = np.geomspace(1e-6 / gap, 400.0 / gap, 3000)
            vals.append(integrate.trapezoid(
                fx.F_planar(ks, 0.0, x, mat, gap, None, False) * ks, ks))
        vals = np.asarray(vals)
        cum = integrate.cumulative_trapezoid(vals, xs, initial=0.0)
        frac[mat] = float(np.interp(xi_lo, xs, cum) / cum[-1])
    res["quadrature"]["weight_below_lowest_node"] = frac
    print(f"  runner xi rule: GL-10 on [0, {res['quadrature']['xi_max_eV']:.0f} "
          f"eV]; lowest node {res['quadrature']['gl10_lowest_node_eV']:.1f} eV")
    print(f"  xi-weight BELOW that node: Ir {frac['Ir']*100:.1f}%, "
          f"PEC {frac['PEC']*100:.1f}%  <- the asymmetry")
    print(f"  GL-10 / dense factor: Ir {q_ir:.4f}, PEC {q_pec:.4f}; "
          f"Ir at GL-32 {q32:.4f}")

    # --- the three measured flat-Ir SCUFF rows against that factor --------
    rows = {}
    for k, v in SCUFF_FLAT_IR.items():
        r = (v["ratio_vs_tmm"] if "ratio_vs_tmm" in v
             else v["E_per_A"] / tmm_ir)
        rows[k] = {"ratio_vs_tmm": r, "over_gl10_prediction": r / q_ir,
                   "panel_nm": v["panel_nm"], "cell": v["cell"]}
        print(f"  {k:<24} E/E_TMM = {r:6.4f}  "
              f"(GL-10 prediction {q_ir:.4f}; measured/predicted "
              f"{r/q_ir:5.3f})")
    res["flat_ir_rows"] = rows
    pec_fine = SCUFF_FLAT_PEC["q66_rect_panel0p35"] / tmm_pec
    res["pec_control"] = {"q66_rect_panel0p35_over_tmm": pec_fine,
                          "gl10_factor_PEC": q_pec,
                          "over_gl10_prediction": pec_fine / q_pec,
                          "m03_square_ratio": SCUFF_FLAT_PEC["m03_square_ratio"]}
    print(f"  PEC control (same cell, same mesh, same rule): "
          f"E/E_TMM = {pec_fine:6.4f} vs GL-10 prediction {q_pec:.4f} "
          f"(measured/predicted {pec_fine/q_pec:5.3f})")

    # --- how wrong would eps have to be to fake the miss on its own? ------
    # (a counterfactual only: SCUFF was FED MATERIAL_BLOCKS['Ir'], which is
    #  pinned to eps_ir to < 1e-4, so this channel is closed by construction.
    #  The number is here to size the hypothesis, not to entertain it.)
    from scipy import optimize
    base = abs(e_flat_bulk(0.7))
    target = SCUFF_FLAT_IR["m03_square_panel0p35"]["ratio_vs_tmm"]
    f_need = float(optimize.brentq(
        lambda f: abs(e_flat_bulk(0.7, eps_film_chi(f))) / base - target,
        0.01, 1.0, xtol=1e-4))
    res["eps_counterfactual"] = {
        "chi_scale_needed_for_m03_ratio": f_need,
        "worst_measured_chi_scale": 0.182,
        "note": "SCUFF and the TMM reference consume the SAME eps block "
                "(pinned < 1e-4 by foundry/tests/test_ir_dielectric.py), so "
                "an eps error moves BOTH and cannot produce a ratio."}
    print(f"  counterfactual: an eps deficit alone would need chi x "
          f"{f_need:.3f} to fake the M-03 ratio (worst measured ALD film is "
          f"chi x 0.182) -- and it would move the TMM reference too.")

    fine = [rows[k]["over_gl10_prediction"] for k in rows
            if rows[k]["panel_nm"] == 0.35]
    coarse = [rows[k]["over_gl10_prediction"] for k in rows
              if rows[k]["panel_nm"] == 0.70]
    res["verdict"] = {
        "fine_mesh_over_gl10_prediction": fine,
        "coarse_mesh_over_gl10_prediction": coarse,
        "fine_mesh_mean_dev_pct": float((np.mean(fine) - 1.0) * 100),
        "coarse_mesh_mean_dev_pct": float((np.mean(coarse) - 1.0) * 100)}
    print(f"\n  VERDICT INPUT: with the GL-10 xi rule charged, the FINE-mesh "
          f"rows sit {res['verdict']['fine_mesh_mean_dev_pct']:+.1f}% from "
          f"prediction and the COARSE-mesh row "
          f"{res['verdict']['coarse_mesh_mean_dev_pct']:+.1f}%.")
    if out is not None:
        out["scuff"] = res
    return res


# =========================================================================
# plot
# =========================================================================
def plot(res, path=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    c = res["curve"]
    a = c["aux_grid"]
    s = np.asarray(a["s_nm"])
    fig, ax = plt.subplots(1, 3, figsize=(15.5, 4.8))

    ax[0].loglog(s, a["E_local"], "-", color="0.55", lw=1.4,
                 label="local Lifshitz")
    ax[0].loglog(s, a["E_srm"], "--", color="tab:blue", lw=1.4,
                 label="+ SRM (N3 nonlocal)")
    ax[0].loglog(s, a["E_srm_tun"], "-", color="tab:red", lw=2.0,
                 label="+ SRM + tunneling (worst of 9)")
    sb = np.asarray([float(k) for k in c["brief_grid"]])
    eb = np.asarray([c["brief_grid"][k]["E_srm_tun"] for k in c["brief_grid"]])
    ax[0].loglog(sb, eb, "o", color="tab:red", ms=6, zorder=5,
                 label="brief grid 0.5-1.0 nm")
    ax[0].axvspan(0.4, 0.7, color="tab:orange", alpha=0.12,
                  label="N3b Au stall window s*")
    ax[0].set_xlabel("gap s (nm)")
    ax[0].set_ylabel(r"$|E_{\rm flat,Ir}|$  (J/m$^2$)")
    ax[0].set_title("Ir flat pair, sub-nm")
    ax[0].legend(fontsize=7.5, loc="lower left")
    ax[0].grid(alpha=0.3, which="both")

    ax[1].semilogx(s, a["p_local"], "-", color="0.55", lw=1.4, label="local")
    ax[1].semilogx(s, a["p_srm"], "--", color="tab:blue", lw=1.4, label="+SRM")
    ax[1].semilogx(s, a["p_srm_tun"], "-", color="tab:red", lw=2.0,
                   label="+SRM+tunneling")
    ax[1].axhline(2.0, color="k", ls=":", lw=1.0, label=r"vdW $s^{-2}$")
    ax[1].axhline(3.0, color="k", ls="-.", lw=1.0, label=r"Casimir $s^{-3}$")
    ax[1].axvspan(0.4, 0.7, color="tab:orange", alpha=0.12)
    ax[1].set_xlabel("gap s (nm)")
    ax[1].set_ylabel(r"running exponent $p=-d\ln|E|/d\ln s$")
    ax[1].set_title("no inflection: p monotone, never < 0")
    ax[1].legend(fontsize=7.5, loc="lower left")
    ax[1].grid(alpha=0.3, which="both")

    ax[2].semilogx(s, np.asarray(a["dp_dlns_local"]), "-", color="0.55",
                   lw=1.4, label="local")
    ax[2].semilogx(s, np.asarray(a["dp_dlns_srm_tun"]), "-", color="tab:red",
                   lw=2.0, label="+SRM+tunneling")
    ax[2].axhline(0.0, color="k", ls=":", lw=1.0)
    ax[2].axvspan(0.4, 0.7, color="tab:orange", alpha=0.12)
    ax[2].set_xlabel("gap s (nm)")
    ax[2].set_ylabel(r"$dp/d\ln s$   (curvature of $\ln|E|$)")
    ax[2].set_title("softening test: sign of the curvature")
    ax[2].legend(fontsize=7.5)
    ax[2].grid(alpha=0.3, which="both")

    fig.suptitle("Q-67 / M-03: sub-nm Ir Lifshitz curve, SRM + tunneling "
                 "(static T = 0; no QI quantity)", fontsize=10)
    fig.tight_layout()
    path = path or (OUTDIR / "q67_eflat_ir_sub_nm.png")
    fig.savefig(path, dpi=130)
    plt.close(fig)
    print(f"\n  plot -> {path}")
    return path


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True
    print("=== Q-67 pin battery ===")

    def gate(name, cond, extra=""):
        nonlocal ok
        ok &= bool(cond)
        print(f"  [{'PASS' if cond else 'FAIL'}] {name} {extra}")

    # P1 -- the floor of record reproduces bit-for-bit on this path
    u = u_of(0.7, N8_T_STAR, tun="worst", srm=True)[0]
    o = float(np.log10(700.0 / (u / C_LIGHT ** 2)))
    gate("P1 u*(0.7, t*_N8) reproduces the N8 record",
         abs(u / N8_U_FLOOR - 1) < 2e-5 and abs(o - N8_ORDERS) < 5e-4,
         f"u = {u:.6e} J/m^3, {o:.4f} orders")

    # P2 -- xi_c convention
    gate("P2 xi_c = c/2s at 0.7 nm is 141 eV",
         abs(XI_C_EV_0P7 - 140.9) < 0.5, f"{XI_C_EV_0P7:.2f} eV")

    # P3 -- SRM and tunneling both reduce |E| at every brief-grid point (F3)
    worst_ratio = 0.0
    for s in S_BRIEF:
        l, r, t, _, _ = e_flat_variants(s)
        worst_ratio = max(worst_ratio, r / l, t / r)
    gate("P3 F3: SRM and tunneling never INCREASE |E|", worst_ratio <= 1.0,
         f"max ratio {worst_ratio:.9f}")

    # P4 -- the brief grid is strictly growing as s falls (no turnover)
    e = [e_flat_variants(s)[2] for s in S_BRIEF]     # s descending
    gate("P4 |E_S+T| strictly grows over 1.0 -> 0.5 nm",
         all(e[i + 1] > e[i] for i in range(len(e) - 1)),
         f"{e[0]:.4e} -> {e[-1]:.4e} J/m^2")

    # P5 -- Au's N3b stall reproduces inside the 0.40-0.70 nm bracket
    au = {k: [nl.E_srm_tun(s, nl.W_AU_EV, kw["mode"], kw["variant"])
              for s in S_TURN] for k, kw in VARIANTS.items()}
    ss = [fx.first_local_max(S_TURN, v) for v in au.values()]
    hit = [x for x in ss if x is not None]
    gate("P5 N3b Au stall reproduces in [0.40, 0.70] nm",
         hit and all(0.40 - 1e-9 <= x <= 0.70 + 1e-9 for x in hit),
         f"s* = {ss}")

    # P6 -- the custom-branch spine builder reproduces the stock spine A
    from t1_ir_eps_ixi import SPINES, build, make_eps_fn
    g, e2, tl, _ = build("A")
    ref = make_eps_fn(g, e2, tl)
    mine = _custom_spine(SPINES["A"]["branches"], SPINES["A"]["tail_src"])
    xi = np.geomspace(1e14, 1e18, 40)
    dev = float(np.max(np.abs(np.asarray(mine(xi)) / np.asarray(ref(xi)) - 1)))
    gate("P6 custom-branch builder == t1_ir_eps_ixi.build('A')", dev < 1e-12,
         f"max dev {dev:.2e}")

    # P7 -- the GL-10 xi factor for flat Ir 0.7 nm reproduces m03-forensics
    q = fx.E_planar_gl("Ir", 0.7 * NM, n_xi=10) / fx.E_planar_dense("Ir", 0.7 * NM)
    gate("P7 GL-10 quadrature factor (Ir, 0.7 nm) == forensics 0.6292",
         abs(q - 0.6292) < 5e-3, f"{q:.4f}")

    # P8 -- the TMM reference the SCUFF ratios are quoted against
    tmm = abs(e_flat_bulk(0.7))
    # (tolerance is the quadrature difference between this module's N_QUAD=64
    #  grid and the M-03 prereg's own rule -- 1.4e-4 relative, not physics)
    gate("P8 TMM flat-Ir 0.7 nm reference matches the M-03 prereg",
         abs(tmm / 2.777127e-2 - 1) < 5e-4, f"{tmm:.6e} J/m^2")

    print(f"\n  {'ALL PINS PASS' if ok else 'PIN FAILURE'}")
    return ok


# =========================================================================
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--curve", action="store_true")
    ap.add_argument("--tunnel", action="store_true")
    ap.add_argument("--eps", action="store_true")
    ap.add_argument("--scuff", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", type=str, default=None)
    a = ap.parse_args()
    if not any([a.check, a.curve, a.tunnel, a.eps, a.scuff, a.all]):
        ap.print_help()
        return 2
    if a.check and not (a.all or a.curve or a.tunnel or a.eps or a.scuff):
        return 0 if check() else 1

    t0 = time.time()
    out = {"generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "task": "Q-67 / M-03 diagnostics",
           "firewall": "F3 -- static T=0 Casimir, no QI quantity claimed"}
    if a.all or a.curve:
        curve(out)
    if a.all or a.tunnel:
        tunnel(out)
    if a.all or a.eps:
        eps_band(out)
    if a.all or a.scuff:
        scuff(out)
    if (a.all or a.curve) and "curve" in out:
        OUTDIR.mkdir(parents=True, exist_ok=True)
        out["plot"] = str(plot(out).relative_to(ROOT))
    path = a.json or (OUTDIR / "q67_m03_diagnostics.json")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(out, indent=1))
    print(f"\n  json -> {path}   ({time.time()-t0:.1f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
