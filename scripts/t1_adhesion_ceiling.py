#!/usr/bin/env python3
"""Q-37 — adhesion-limited sub-0.7 nm volumetric ceiling u(s, t*).

Drops the assumption "0.7 nm is a physics-absolute minimum gap".  N8 SS6
quotes the floor at 0.7 nm on granularity + adhesion + image-force risk,
NOT tunneling (the Ir knee is deeper than 0.45 nm).  This script walks the
record path below 0.7 nm and prices what adhesion engineering could buy.

Record path: t1_floor_volumetric.u_of(s, t, tun="worst", srm=True) — the
N8 machinery (two-sided TMM Ir/vacuum stack, SRM reflection-plane shift,
maximin over 9 tunneling variant x gamma_t combinations).  The dispatch
says "via lifshitz_ref.py"; lifshitz_ref is the Fresnel core that u_of is
built on — the stack + corrections live here (verify-briefs note in the
Q-37 report).

Cross-pinned against data/artifacts/m03_forensics/t1_m03_floor_forensics
.json, whose sub-nm sweep (2026-08-26) walked the same grid.

Everything is a STATIC T = 0 equilibrium Casimir number: no sampling time,
no QI claim (F3).  The stress-tensor audit reuses Q-18's gated machinery
(t1_stress_tensor) at s = 0.5 nm.

P2 extension (2026-08-28) — `--subnm` walks the extended axis
s in {0.7, 0.6, 0.5, 0.4, 0.3} nm plus a denser local grid and audits the
running volumetric exponent p_u(s) = -d ln u / d ln s.  It writes a SEPARATE
artifact (subnm_floor.json); S_GRID_NM and adhesion_ceiling.json are left
byte-for-byte alone.

Usage
-----
    python scripts/t1_adhesion_ceiling.py --check      # pin battery (~1 min)
    python scripts/t1_adhesion_ceiling.py --run        # curve + band + T_munu
    python scripts/t1_adhesion_ceiling.py --all --json
    python scripts/t1_adhesion_ceiling.py --subnm --json   # P2 extended axis
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import t1_floor_volumetric as n8                                  # noqa: E402
import t1_stress_tensor as st                                     # noqa: E402
from lifshitz_ref import eps_ir as eps_ir_ref, lifshitz_E_per_A   # noqa: E402
from t1_nonlocal_floor import tau_tunnel                          # noqa: E402

HBAR, C = 1.0546e-34, 2.998e8
NM = 1e-9
S_GRID_NM = [0.5, 0.6, 0.7, 0.8, 1.0]
S_REF_NM = 0.7
W_IMAGE_EV = 2.0            # N3b SS3 image-force-lowered effective barrier

# Frozen cross-pins: m03-forensics sub-nm sweep (Ir, srm=True, tun="worst"),
# data/artifacts/m03_forensics/t1_m03_floor_forensics.json sweep.volumetric.
FORENSICS = {
    0.5: dict(t_star=0.47000130810931956, u=28231265.704429213),
    0.6: dict(t_star=0.48601354446662176, u=20604920.45533896),
    0.7: dict(t_star=0.5202843282806653,  u=14559003.265700039),
    0.8: dict(t_star=0.5723300852798326,  u=10196778.090974702),
    1.0: dict(t_star=0.6978860955184769,  u=5320875.658011141),
}
U_RECORD = FORENSICS[0.7]["u"]          # 12.636 orders, number of record

OUT_JSON = ROOT / "data" / "artifacts" / "q37" / "adhesion_ceiling.json"

# -------------------------------------------------------------------------
# P2 sub-nm extension (2026-08-28).  New gaps 0.6 (already on the Q-37 grid)
# and 0.4 (new); 0.3 carried from the tunneling-verify run.  S_GRID_NM above
# is FROZEN so `--run` still regenerates adhesion_ceiling.json unchanged.
# -------------------------------------------------------------------------
S_SUBNM_GRID_NM = [0.7, 0.6, 0.5, 0.4, 0.3]
# denser local grid for the running exponent (union with the axis above)
S_DENSE_NM = [0.30, 0.325, 0.35, 0.375, 0.40, 0.425, 0.45, 0.475, 0.50,
              0.55, 0.60, 0.65, 0.70, 0.80, 1.00]
DLNS = 0.02                 # central-difference step in ln s
TAU_QCM_MAX = 1.0e-2        # tau above this leaves the QCM tau << 1 regime
GRANULARITY_MIN_DIAMS = 2.0  # N8 SS6 / N3b SS4 continuum line

# Frozen cross-pins: tunneling-verify (2026-08-27) record-path P_stack rows,
# data/artifacts/tunneling_verify/t1_tunneling_verify.json paths.P_stack.
TUNVERIFY_STACK = {
    0.7: dict(t_star=0.5202843282806653, u=14559003.265700039,
              F=0.9373313264971423),
    0.5: dict(t_star=0.47000130810931956, u=28231265.704429213,
              F=0.6780837191700172),
    0.3: dict(t_star=0.36965312414825224, u=70983730.39273228,
              F=0.3939019178513704),
}
# New gap, computed on the record path in this run and frozen as a pin so
# later edits cannot silently move it (t* from n8.t_star(0.4, 0.2, 1.5)).
T_STAR_0P4_NM = 0.44334154020402844
U_0P4 = 39898498.90814638

SUBNM_JSON = ROOT / "data" / "artifacts" / "q37" / "subnm_floor.json"


def orders(u):
    """Orders below the 700 kg/m^3 ship target."""
    return float(np.log10(700.0 / (u / C ** 2)))


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b)
        good = dev < rtol
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e}  (dev {dev:.2e}, tol {rtol:g})")
        return good

    if verbose:
        print("P1: record reproduction u(0.7, t*) on the exact Q-31/Q-36 path")
    u, _, x = n8.u_of(S_REF_NM, FORENSICS[0.7]["t_star"], tun="worst", srm=True)
    gate("u(0.7, 0.5203)", u, U_RECORD, 1e-6)
    good = x["variant"] == "cond_mid/au_anchor"
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] worst variant = {x['variant']} "
              f"(record: cond_mid/au_anchor), tau = {x['tau']:.3e}")

    if verbose:
        print("P2: forensics sub-nm sweep cross-pins at the frozen t* values")
    for s in (0.5, 0.6, 0.8, 1.0):
        u = n8.u_of(s, FORENSICS[s]["t_star"], tun="worst", srm=True)[0]
        gate(f"u({s}, {FORENSICS[s]['t_star']:.4f})", u, FORENSICS[s]["u"], 1e-4)

    if verbose:
        print("P3: tau-model regularity at s = 0.5 nm (no new singularities)")
    se = 0.5 + 2 * n8.srm_shift_nm(0.5)
    for mode in ("wkb", "midgap"):
        tau = tau_tunnel(se * NM, n8.W_IR_EV, mode)
        good = 0.0 < tau < 1.0 and np.isfinite(tau)
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] tau_{mode}(s_eff) = "
                  f"{tau:.4e} in (0, 1)")
    # every junction eps finite and >= 1 on the working xi range
    xi = np.logspace(11, 19, 400)
    for k, kw in n8.VARIANTS.items():
        for gl, gt in n8.GAMMA_T_BRACKET.items():
            tau = tau_tunnel(se * NM, n8.W_IR_EV, kw["mode"])
            e = n8.eps_junction(tau, kw["variant"], n8.IR_WP, gt)(xi)
            good = bool(np.all(np.isfinite(e)) and np.all(e >= 1.0))
            ok = ok and good
            if not good and verbose:
                print(f"  [FAIL] eps_junction {k}/{gl} not finite/>=1")
    if verbose:
        print("  [ok] all 9 variant x gamma_t junction eps finite, >= 1 "
              "on xi in [1e11, 1e19]")

    if verbose:
        print("P4: F3 direction gate at s = 0.5 nm -- tunneling only SUPPRESSES")
    u_srm = n8.u_of(0.5, FORENSICS[0.5]["t_star"], tun=None, srm=True)[0]
    u_tun, _, x5 = n8.u_of(0.5, FORENSICS[0.5]["t_star"], tun="worst", srm=True)
    for name, val in x5["per_variant"].items():
        good = abs(val) <= abs(u_srm * (0.5 + FORENSICS[0.5]["t_star"]) * NM) \
            * (1 + 1e-9)
        ok = ok and good
        if not good and verbose:
            print(f"  [FAIL] variant {name} ENHANCES at 0.5 nm")
    if verbose:
        print(f"  [ok] all 9 variants suppress; worst supp = "
              f"{u_tun / u_srm:.4f} ({x5['variant']})")

    if verbose:
        print("P5: stress machinery at s = 0.5 nm -- direct p_z vs -dE/ds, "
              "eta identity")
    d = 0.5 * NM
    h = 0.005 * d
    p_direct = st.lifshitz_P_per_A(d, eps_ir_ref)
    p_fd = -(lifshitz_E_per_A(d + h, eps_ir_ref)
             - lifshitz_E_per_A(d - h, eps_ir_ref)) / (2 * h)
    gate("p_z direct vs FD @0.5nm", p_direct, p_fd, 5e-3)
    E = lifshitz_E_per_A(d, eps_ir_ref)
    eta = p_direct / (E / d)
    slope = -(np.log(abs(lifshitz_E_per_A(d + h, eps_ir_ref)))
              - np.log(abs(lifshitz_E_per_A(d - h, eps_ir_ref)))) \
        / (np.log(d + h) - np.log(d - h))
    # exact identity: eta = p_z/(E/d) = -dln|E|/dln s
    gate("eta vs -dln|E|/dln s identity", eta, slope, 1e-2)

    if verbose:
        print("P6: F3 static envelopes at s = 0.5 nm")
    cap = abs(n8.e_flat_bulk(0.5)) * 1.02
    worst = max(abs(n8.e_add(0.5, t)) for t in (0.25, 0.47, 2.0, 10.0))
    good = worst <= cap
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] max|E_add(0.5, t)| "
              f"{worst:.4e} <= 1.02 |E_flat_bulk| {cap:.4e}")
    from lifshitz_ref import pec
    u_pec = abs(pec(0.5 * NM)) / (0.5 * NM)
    good = u_tun <= u_pec
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] u_worst(0.5) {u_tun:.3e} <= "
              f"PEC same-gap envelope {u_pec:.3e}")

    # ---- P2 sub-nm extension pins (2026-08-28) --------------------------
    if verbose:
        print("P7: tunneling-verify P_stack cross-pins (record path, 0.3 nm "
              "row is new to this axis)")
    for s in (0.7, 0.5, 0.3):
        ref = TUNVERIFY_STACK[s]
        u_w = n8.u_of(s, ref["t_star"], tun="worst", srm=True)[0]
        u_s = n8.u_of(s, ref["t_star"], tun=None, srm=True)[0]
        gate(f"u({s}, {ref['t_star']:.6f})", u_w, ref["u"], 1e-6)
        gate(f"F_stack({s})", u_w / u_s, ref["F"], 1e-6)

    if verbose:
        print("P8: new 0.4 nm row -- value pin + du/dt = 0 stationarity at t*")
    u4 = n8.u_of(0.4, T_STAR_0P4_NM, tun="worst", srm=True)[0]
    gate("u(0.4, 0.443342)", u4, U_0P4, 1e-6)
    h = 1e-2                              # relative step in t
    up = n8.u_of(0.4, T_STAR_0P4_NM * (1 + h), tun="worst", srm=True)[0]
    um = n8.u_of(0.4, T_STAR_0P4_NM * (1 - h), tun="worst", srm=True)[0]
    dlnu_dlnt = (np.log(up) - np.log(um)) / (2 * h)
    good = abs(dlnu_dlnt) < 5e-3 and up <= u4 and um <= u4
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] |dln u/dln t|(0.4, t*) = "
              f"{abs(dlnu_dlnt):.2e} < 5e-3 and t* is a maximum")

    if verbose:
        print("P9: F3 direction gate on the NEW gaps -- 0.4 and 0.3 nm")
    for s, t in ((0.4, T_STAR_0P4_NM), (0.3, TUNVERIFY_STACK[0.3]["t_star"])):
        u_s = n8.u_of(s, t, tun=None, srm=True)[0]
        u_w, _, xs = n8.u_of(s, t, tun="worst", srm=True)
        cell = (s + t) * NM
        bad = [k for k, v in xs["per_variant"].items()
               if abs(v) > abs(u_s * cell) * (1 + 1e-9)]
        good = not bad and u_w <= u_s
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] s = {s} nm: all 9 variants "
                  f"suppress, F = {u_w / u_s:.4f}"
                  + (f"  ENHANCING: {bad}" if bad else ""))
    return ok


# =========================================================================
# the ceiling curve + bands
# =========================================================================
def band_fns():
    try:
        from t1_ir_eps_ixi import build, make_eps_fn
    except Exception as exc:                                # pragma: no cover
        print(f"  [warn] Ir spine rebuild unavailable ({exc}); band skipped")
        return {}
    fns = {}
    for label, kw in (("spineA", dict(spine="A")),
                      ("spineB", dict(spine="B")),
                      ("renorm", dict(spine="A", renorm=True))):
        g, e2, tl, _ = build(**kw)
        fns[label] = make_eps_fn(g, e2, tl)
    return fns


def run(json_out=None):
    print("=== Q-37 adhesion-limited sub-0.7 nm ceiling "
          "(Ir/vacuum stack, SRM + worst-variant tunneling) ===")
    bands = band_fns()
    rows = []
    print(f"\n{'s':>5} {'t*':>7} {'t*/s':>6} {'u_srm':>11} {'u_worst':>11} "
          f"{'supp':>7} {'variant':>20} {'orders':>7} {'gain':>7}")
    for s in S_GRID_NM:
        t_opt, u_opt = n8.t_star(s, t_lo=0.2, t_hi=1.5, tun="worst", srm=True)
        u_srm, _, _ = n8.u_of(s, t_opt, tun=None, srm=True)
        u_w, E_w, x = n8.u_of(s, t_opt, tun="worst", srm=True)
        row = dict(s_nm=s, t_star_nm=t_opt, t_star_over_s=t_opt / s,
                   t_star_ML=t_opt / n8.D_ML_IR_NM,
                   s_atomic_diams=s / n8.D_ATOM_IR_NM,
                   u_srm=u_srm, u_worst=u_w, supp_tun=u_w / u_srm,
                   tun_variant=x["variant"], tau=x["tau"],
                   srm_delta_nm=x["delta_nm"], E_add=E_w,
                   E_add_over_2gamma=abs(E_w) / n8.TWO_GAMMA_IR[0],
                   rho_kg_m3=u_w / C ** 2, orders_to_700=orders(u_w),
                   gain_orders_vs_0p7=float(np.log10(u_w / U_RECORD)))
        if bands:
            base = abs(n8.e_add(s, t_opt, bands["spineA"]))
            row["ir_band_ratios"] = {
                k: abs(n8.e_add(s, t_opt, f)) / base for k, f in bands.items()}
            row["ir_band_u"] = {k: u_w * v
                                for k, v in row["ir_band_ratios"].items()}
        rows.append(row)
        print(f"{s:5.2f} {t_opt:7.4f} {t_opt / s:6.3f} {u_srm:11.4e} "
              f"{u_w:11.4e} {u_w / u_srm:7.4f} {x['variant']:>20} "
              f"{row['orders_to_700']:7.3f} {row['gain_orders_vs_0p7']:+7.3f}")

    # report-blocking monotonicity gates (dispatch requirement)
    t_stars = [r["t_star_nm"] for r in rows]
    u_ws = [r["u_worst"] for r in rows]
    supp = [r["supp_tun"] for r in rows]
    mono_t = all(a < b for a, b in zip(t_stars, t_stars[1:]))
    mono_u = all(a > b for a, b in zip(u_ws, u_ws[1:]))
    mono_supp = all(a <= b + 1e-9 for a, b in zip(supp, supp[1:]))
    print(f"\nR1 t*(s) strictly increasing with s: "
          f"{'PASS' if mono_t else 'FAIL'}")
    print(f"R2 u*(s) strictly decreasing with s: "
          f"{'PASS' if mono_u else 'FAIL'}")
    print(f"R3 tunneling suppression monotone (deeper at smaller s): "
          f"{'PASS' if mono_supp else 'FAIL'}  "
          f"[{', '.join(f'{v:.4f}' for v in supp)}]")
    if not (mono_t and mono_u and mono_supp):
        print("MONOTONICITY GATE FAILURE -- refusing to report the ratio")
        return None

    r05 = next(r for r in rows if r["s_nm"] == 0.5)
    r07 = next(r for r in rows if r["s_nm"] == 0.7)
    ratio = r05["u_worst"] / r07["u_worst"]
    gain = float(np.log10(ratio))
    print(f"\nu(0.5)/u(0.7) = {ratio:.4f}  =  +{gain:.4f} orders")

    # gain band under the correlated Ir eps systematic
    gain_band = {}
    if bands:
        for k in rows[0]["ir_band_ratios"]:
            gain_band[k] = float(np.log10(
                r05["ir_band_u"][k] / r07["ir_band_u"][k]))
        print("gain per eps spine (correlated systematic): "
              + ", ".join(f"{k}: +{v:.4f}" for k, v in gain_band.items()))
        for lab, r in (("0.5", r05), ("0.7", r07)):
            b = r["ir_band_u"]
            w = float(np.log10(max(b.values()) / min(b.values())))
            r["ir_band_width_orders"] = w
            print(f"eps band at s = {lab} nm: [{min(b.values()):.3e}, "
                  f"{max(b.values()):.3e}] J/m^3, width {w:.3f} orders")

    # work-function / image-force band (the N8 reason 0.7 nm is the floor)
    print("\nwork-function band (u_worst at frozen t*):")
    wf = {}
    for s, t in ((0.5, r05["t_star_nm"]), (0.7, r07["t_star_nm"])):
        wf[f"{s:g}"] = {}
        for W in (n8.W_IR_BRACKET[0], n8.W_IR_EV, n8.W_IR_BRACKET[1],
                  W_IMAGE_EV):
            wf[f"{s:g}"][f"{W:g}"] = n8.u_of(s, t, tun="worst", srm=True,
                                             W_eV=W)[0]
        u0 = wf[f"{s:g}"][f"{n8.W_IR_EV:g}"]
        print(f"  s = {s} nm: "
              + ", ".join(f"W={k} eV -> {v:.3e} ({v / u0 - 1:+.1%})"
                          for k, v in wf[f"{s:g}"].items()))

    # gain robustness brackets: does +0.29 survive the standing systematics?
    print("\ngain brackets (u(0.5)/u(0.7), both sides charged identically):")
    brackets = {}
    # (i) gap-scaled image-force barrier lowering: Simmons-type dW ~ 1/s,
    # calibrated to N3b SS3's illustrative W_eff = 2 eV at s = 0.7 nm.
    # One-sided [calc]; at W_eff ~ 0.7 eV tau_mid ~ 0.1 stretches the QCM
    # junction's tau << 1 regime (forensics model-scope caveat applies).
    img = {}
    for s, t in ((0.5, r05["t_star_nm"]), (0.7, r07["t_star_nm"])):
        W = n8.W_IR_EV - (n8.W_IR_EV - W_IMAGE_EV) * (0.7 / s)
        img[f"{s:g}"] = dict(W_eff_eV=W, u=n8.u_of(s, t, tun="worst",
                                                   srm=True, W_eV=W)[0])
    brackets["image_force_scaled"] = img
    g = float(np.log10(img["0.5"]["u"] / img["0.7"]["u"]))
    brackets["gain_image_force"] = g
    print(f"  image-force branch (W_eff 0.69/2.0 eV): "
          f"u = {img['0.5']['u']:.3e}/{img['0.7']['u']:.3e} -> +{g:.3f} orders")
    # (ii) Q-31 percolation-constrained film t = t_perc (not t*)
    perc = {}
    for tp in (1.0, 3.1):
        u5 = n8.u_of(0.5, tp, tun="worst", srm=True)[0]
        u7 = n8.u_of(0.7, tp, tun="worst", srm=True)[0]
        perc[f"{tp:g}"] = dict(u_0p5=u5, u_0p7=u7,
                               gain=float(np.log10(u5 / u7)))
        print(f"  percolation t = {tp} nm: u = {u5:.3e}/{u7:.3e} -> "
              f"+{perc[f'{tp:g}']['gain']:.3f} orders")
    brackets["percolation_constrained"] = perc

    # continuity floor and adhesion anchors
    u_cont = n8.u_of(0.5, n8.T_CONTINUITY_NM, tun="worst", srm=True)[0]
    print(f"\n3 ML continuity floor at s = 0.5 (t = {n8.T_CONTINUITY_NM:.3f}):"
          f" u = {u_cont:.4e} ({u_cont / r05['u_worst'] - 1:+.1%} vs t*)")
    print(f"adhesion anchor: |E_add(0.5, t*)| = {abs(r05['E_add']):.3e} J/m^2"
          f" = {abs(r05['E_add']) / n8.TWO_GAMMA_IR[0] * 100:.2f}% of"
          f" 2 gamma_Ir ({n8.TWO_GAMMA_IR[0]}-{n8.TWO_GAMMA_IR[1]} J/m^2)")
    print(f"granularity: s = 0.5 nm = {0.5 / n8.D_ATOM_IR_NM:.2f} Ir atomic"
          f" diameters (0.7 nm = {0.7 / n8.D_ATOM_IR_NM:.2f});"
          f" t* = {r05['t_star_nm']:.3f} nm = {r05['t_star_ML']:.2f} ML")

    # ---------------- stress tensor audit at s = 0.5 nm --------------------
    print("\n=== T_munu audit at s = 0.5 nm (Q-18 machinery) ===")
    d = 0.5 * NM
    E = lifshitz_E_per_A(d, eps_ir_ref)
    p_z = st.lifshitz_P_per_A(d, eps_ir_ref)
    pair = dict(s_nm=0.5, E_per_A=E, p_z=p_z, E_pec=st.pec(d),
                p_z_pec=st.pec_pressure(d), **st.derived(E, p_z, d))
    print(f"flat Ir pair: E = {E:.4e} J/m^2, rho_bar = {pair['rho_bar']:.4e},"
          f" p_z = {p_z:.4e}, p_par = {pair['p_par']:.4e}")
    print(f"  eta = p_z/rho_bar = {pair['eta']:.4f} (PEC: 3; retarded->vdW"
          f" crossover expects ~2)")
    print(f"  NEC combos: rho+p_z = {pair['nec_z']:.4e},"
          f" rho+p_par = {pair['nec_par']:.4e} J/m^3")

    t5 = r05["t_star_nm"]
    Ea = n8.e_add(0.5, t5)
    pz_s = st.stack_gap_pressure(0.5, t5)
    cell = (0.5 + t5) * NM
    der = st.derived(Ea, pz_s, d)
    stack = dict(s_nm=0.5, t_nm=t5, E_add=Ea, p_z_gap=pz_s,
                 rho_cell=Ea / cell, rho_gap=Ea / d, eta_gap=der["eta"],
                 p_par_gap=der["p_par"],
                 p_par_cell=der["p_par"] * 0.5 / (0.5 + t5),
                 nec_z_cell=Ea / cell + pz_s,
                 nec_par_cell=Ea / cell + der["p_par"] * 0.5 / (0.5 + t5),
                 nec_z_gap=der["nec_z"], nec_par_gap=der["nec_par"])
    print(f"N8 stack (0.5, t* = {t5:.3f}): E_add = {Ea:.4e} J/m^2,"
          f" rho_cell = {stack['rho_cell']:.4e}, p_z(gap) = {pz_s:.4e}")
    print(f"  eta_gap = {stack['eta_gap']:.4f}, p_par_cell ="
          f" {stack['p_par_cell']:.4e}")
    print(f"  NEC: rho_cell+p_z = {stack['nec_z_cell']:.4e},"
          f" rho_cell+p_par = {stack['nec_par_cell']:.4e} J/m^3")

    # QI / F3 audit: static T = 0 equilibrium; the worldline statement is
    # the structural envelope, not a sampling bound (no Ford-Roman clock).
    from lifshitz_ref import pec
    u_pec = abs(pec(d)) / d
    qi = dict(static=True, u_over_pec_envelope=r05["u_worst"] / u_pec,
              anisotropy_below_pec=pair["eta"] < 3.0,
              tunneling_all_suppress=all(v <= 1 + 1e-9 for v in supp))
    print(f"\nQI/F3: static T = 0 Casimir -- no sampling-time bound applies;"
          f"\n  u_worst(0.5)/u_PEC-envelope(0.5) = {qi['u_over_pec_envelope']:.3e}"
          f" (<< 1), eta = {pair['eta']:.3f} < 3 (PEC),"
          f"\n  all tunneling variants suppress -> NO worldline-QI anomaly,"
          f" no F3 bug.")

    out = dict(
        spec="Q-37 adhesion-limited sub-0.7 nm ceiling (record path "
             "u_of(s, t*, tun='worst', srm=True))",
        run_date="2026-08-27",
        grid_s_nm=S_GRID_NM, rows=rows,
        ratio_u05_over_u07=ratio, gain_orders=gain,
        gain_band_per_spine=gain_band,
        gain_brackets=brackets,
        work_function_band=wf,
        u_continuity_floor_0p5=u_cont,
        stress_tensor_0p5=dict(pair=pair, stack=stack,
                               conventions="see t1_stress_tensor.py"),
        qi_f3_audit=qi,
        anchors=dict(u_record_0p7=U_RECORD,
                     two_gamma_ir_J_m2=n8.TWO_GAMMA_IR,
                     d_atom_ir_nm=n8.D_ATOM_IR_NM,
                     d_ml_ir_nm=n8.D_ML_IR_NM,
                     forensics_crosspins=FORENSICS))
    if json_out is not None:
        json_out.update(out)
    return out


# =========================================================================
# P2 — extended sub-nm axis and the running volumetric exponent p_u(s)
# =========================================================================
def _u_worst(s, t):
    u, E, x = n8.u_of(s, t, tun="worst", srm=True)
    return u, abs(E), x


def _u_srm(s, t):
    u, E, _ = n8.u_of(s, t, tun=None, srm=True)
    return u, abs(E)


def subnm_row(s, t_opt=None, h=DLNS):
    """One row of the extended axis: t*, u, F, and the LOCAL exponents.

    t* is defined by du/dt = 0, so the envelope theorem gives
    d ln u*(s)/d ln s = (partial ln u/partial ln s) at fixed t = t*.  The
    local exponents below are therefore taken at FIXED t = t*, which avoids
    differentiating the golden-section optimiser (xatol 1e-3 in ln t).

    Decomposition (exact, since u = |E| / ((s + t) * 1 nm)):
        p_u = p_E_srm + p_F + p_cell
        p_E_srm = -d ln|E_srm-only| / d ln s   (Casimir/vdW growth)
        p_F     = -d ln F / d ln s             (tunneling drag, <= 0)
        p_cell  = s / (s + t*)                 (cell-shrink gain, > 0)
    """
    if t_opt is None:
        t_opt, _ = n8.t_star(s, t_lo=0.2, t_hi=1.5, tun="worst", srm=True)
    u_w, E_w, x = _u_worst(s, t_opt)
    u_s, E_s = _u_srm(s, t_opt)
    sp, sm = s * np.exp(h), s * np.exp(-h)
    uwp, Ewp, _ = _u_worst(sp, t_opt)
    uwm, Ewm, _ = _u_worst(sm, t_opt)
    usp, Esp = _u_srm(sp, t_opt)
    usm, Esm = _u_srm(sm, t_opt)
    p_u = -(np.log(uwp) - np.log(uwm)) / (2 * h)
    p_u_srm = -(np.log(usp) - np.log(usm)) / (2 * h)
    p_E = -(np.log(Ewp) - np.log(Ewm)) / (2 * h)
    p_E_srm = -(np.log(Esp) - np.log(Esm)) / (2 * h)
    # cell term: the SAME central difference as the others, so the identity
    # closes to machine precision (the analytic s/(s+t*) is carried too and
    # differs only by the O(h^2) truncation, ~3e-6 at h = 0.02).
    p_cell = (np.log(sp + t_opt) - np.log(sm + t_opt)) / (2 * h)
    p_cell_analytic = s / (s + t_opt)
    p_F = p_u - p_u_srm
    return dict(
        s_nm=float(s), t_star_nm=float(t_opt), t_star_over_s=t_opt / s,
        t_star_ML=t_opt / n8.D_ML_IR_NM,
        s_atomic_diams=s / n8.D_ATOM_IR_NM,
        u_srm=float(u_s), u_worst=float(u_w), F_tun=float(u_w / u_s),
        tun_variant=x["variant"], tau=float(x["tau"]),
        srm_delta_nm=float(x["delta_nm"]), s_eff_nm=float(x["s_eff_nm"]),
        E_add=float(-E_w), orders_to_700=orders(u_w),
        gain_orders_vs_0p7=float(np.log10(u_w / U_RECORD)),
        p_u=float(p_u), p_u_srm_only=float(p_u_srm), p_E=float(p_E),
        p_E_srm=float(p_E_srm), p_F=float(p_F), p_cell=float(p_cell),
        p_cell_analytic=float(p_cell_analytic),
        p_identity_resid=float(p_u - (p_E + p_cell)),
        p_split_resid=float(p_u - (p_E_srm + p_F + p_cell)))


def grade_granularity(row):
    """Granularity grading, applied to EVERY gap on the axis.

    Two INDEPENDENT axes, kept separate on purpose:

    * model validity (does the continuum Lifshitz/QCM model apply at all)
      -- N3b SS4's own line: ~2.4 atomic diameters is "marginal but
      meaningful", ~1.4 is "not a continuum gap"; tunneling-verify SS6 adds
      tau_mid > ~1e-2 as leaving the QCM tau << 1 regime.
    * buildability (t* below the 3 ML continuity floor / Q-31 percolation).
      This flag fires on the RECORD row too (t*(0.7) = 2.35 ML) -- it is
      precisely why the BUILDABLE number is 15.24 and not 12.64, and it does
      NOT make the record model-diagnostic.

    Nothing below 0.7 nm is ever a floor: sub-0.7 rows are conditional
    ceilings (Q-34/Q-37 precedent) whatever this grading returns.
    """
    s, t = row["s_nm"], row["t_star_nm"]
    diams, ml = row["s_atomic_diams"], row["t_star_ML"]
    model_flags, build_flags = [], []
    if diams < 1.5:
        model_flags.append(f"{diams:.2f} Ir atomic diameters -- NOT a "
                           f"continuum gap (N3b SS4 line at ~1.4)")
    elif diams < GRANULARITY_MIN_DIAMS:
        model_flags.append(f"{diams:.2f} Ir atomic diameters -- sub-continuum "
                           f"(< 2), granularity-blocked")
    if row["tau"] > TAU_QCM_MAX:
        model_flags.append(f"tau_mid = {row['tau']:.2e} leaves the QCM "
                           f"tau << 1 regime")
    if ml < 3.0:
        build_flags.append(f"t* = {ml:.2f} ML, below the 3 ML continuity "
                           f"floor (Q-31 percolation)")
    if any("NOT a continuum" in f for f in model_flags) or \
            row["tau"] > TAU_QCM_MAX:
        grade = "MODEL-DIAGNOSTIC ONLY"
    elif model_flags:
        grade = "CONDITIONAL CEILING (sub-continuum, granularity-blocked)"
    elif s < S_REF_NM:
        grade = "CONDITIONAL CEILING (continuum marginal)"
    else:
        grade = "record row (continuum marginal, 2.58 diameters)"
    return dict(s_nm=s, t_star_nm=t, atomic_diameters=diams, t_star_ML=ml,
                tau=row["tau"], model_flags=model_flags,
                buildability_flags=build_flags, grade=grade,
                quotable_as_floor=False)


def n3b_crosscheck(gaps=None):
    """Grade Ir's tunneling charge against N3b SS2 on the extended axis.

    Primary grading is (b) from tunneling-verify SS2.2: N3b's OWN code path
    re-evaluated at Ir's W = 5.27 eV.  N3b's literal Au numbers (W = 5.10 eV)
    are context only -- N3b SS3's baseline-independence sentence is WITHDRAWN
    on record (tunneling-verify SS5), so the Au table does not transfer.
    """
    from t1_tunneling_verify import (f_n3b_model_ir, f_flat_srm,   # noqa: E402
                                     N3B_AU, N3B_COLS, GATE_PCT)
    gaps = S_SUBNM_GRID_NM if gaps is None else gaps
    out = {}
    for s in gaps:
        for key, kw in (("cond_wkb", dict(mode="wkb", variant="conductance")),
                        ("dens_wkb", dict(mode="wkb", variant="density")),
                        ("cond_mid", dict(mode="midgap",
                                          variant="conductance"))):
            F_ir = f_flat_srm(s, kw["mode"], kw["variant"],
                              n8.GAMMA_T_BRACKET["au_anchor"])[0]
            pb = f_n3b_model_ir(s, kw["mode"], kw["variant"])
            au = N3B_AU.get(s)
            pa = au[N3B_COLS[key]] if au else None
            dev_b = (F_ir - pb) / pb * 100.0
            out[f"{s}/{key}"] = dict(
                F_ir_primary=float(F_ir), pred_b_n3b_model_ir_W=float(pb),
                pred_a_n3b_literal_au=(float(pa) if pa is not None else None),
                dev_b_pct=float(dev_b),
                dev_a_pct=(float((F_ir - pa) / pa * 100.0)
                           if pa is not None else None),
                gate_b_fired=bool(abs(dev_b) > GATE_PCT),
                n3b_au_crossover_flag=bool(au[4]) if au else None)
    return out


def subnm(json_out=None):
    print("=== P2 extended sub-nm axis + running exponent p_u(s) "
          "(record path, t* re-optimised per gap) ===")
    grid = sorted(set(S_DENSE_NM) | set(S_SUBNM_GRID_NM), reverse=True)
    rows = []
    print(f"\n{'s':>6} {'t*':>7} {'ML':>5} {'diam':>5} {'u_srm':>10} "
          f"{'u_worst':>10} {'F':>7} {'orders':>7} {'p_u':>6} {'p_Esrm':>7} "
          f"{'p_F':>7} {'p_cell':>6}")
    for s in grid:
        r = subnm_row(s)
        rows.append(r)
        print(f"{s:6.3f} {r['t_star_nm']:7.4f} {r['t_star_ML']:5.2f} "
              f"{r['s_atomic_diams']:5.2f} {r['u_srm']:10.3e} "
              f"{r['u_worst']:10.3e} {r['F_tun']:7.4f} "
              f"{r['orders_to_700']:7.3f} {r['p_u']:6.3f} "
              f"{r['p_E_srm']:7.3f} {r['p_F']:7.3f} {r['p_cell']:6.3f}")

    by_s = {r["s_nm"]: r for r in rows}
    axis = [by_s[s] for s in S_SUBNM_GRID_NM]

    # ---- report-blocking gates ----------------------------------------
    asc = sorted(axis, key=lambda r: r["s_nm"])          # 0.3 -> 0.7
    mono_t = all(a["t_star_nm"] < b["t_star_nm"]
                 for a, b in zip(asc, asc[1:]))
    mono_u = all(a["u_worst"] > b["u_worst"] for a, b in zip(asc, asc[1:]))
    mono_F = all(a["F_tun"] < b["F_tun"] for a, b in zip(asc, asc[1:]))
    resid = max(abs(r["p_split_resid"]) for r in rows)
    ident = max(abs(r["p_identity_resid"]) for r in rows)
    print(f"\nR1 t*(s) strictly increasing with s: "
          f"{'PASS' if mono_t else 'FAIL'}")
    print(f"R2 u*(s) strictly decreasing with s: "
          f"{'PASS' if mono_u else 'FAIL'}")
    print(f"R3 F(s) strictly increasing with s (deeper charge at small s): "
          f"{'PASS' if mono_F else 'FAIL'}")
    print(f"R4 exponent split residual max |p_u-(p_Esrm+p_F+p_cell)| = "
          f"{resid:.2e}; |p_u-(p_E+p_cell)| = {ident:.2e}: "
          f"{'PASS' if max(resid, ident) < 1e-12 else 'FAIL'}")

    # envelope-theorem verification: re-optimise t* at s(1 +- h) and compare
    # the total-derivative exponent with the fixed-t one (2 gaps, ~2.5 min)
    env = {}
    for s in (0.7, 0.4):
        sp, sm = s * np.exp(DLNS), s * np.exp(-DLNS)
        up = n8.t_star(sp, t_lo=0.2, t_hi=1.5, tun="worst", srm=True)[1]
        um = n8.t_star(sm, t_lo=0.2, t_hi=1.5, tun="worst", srm=True)[1]
        p_env = -(np.log(up) - np.log(um)) / (2 * DLNS)
        env[f"{s:g}"] = dict(p_u_envelope=float(p_env),
                             p_u_fixed_t=by_s[s]["p_u"],
                             dev=float(p_env - by_s[s]["p_u"]))
        print(f"R5 envelope check s = {s} nm: p_u(re-optimised t*) = "
              f"{p_env:.4f} vs fixed-t* {by_s[s]['p_u']:.4f} "
              f"(dev {p_env - by_s[s]['p_u']:+.2e})")
    env_ok = all(abs(v["dev"]) < 5e-3 for v in env.values())
    print(f"   envelope theorem holds to < 5e-3: "
          f"{'PASS' if env_ok else 'FAIL'}")
    gates_ok = mono_t and mono_u and mono_F and max(resid, ident) < 1e-12 \
        and env_ok
    if not gates_ok:
        print("GATE FAILURE -- refusing to report the exponent audit")
        return None

    # ---- adjacent-grid finite differences on the 5-point axis ----------
    print("\nadjacent-gap finite differences on the extended axis "
          "(t* re-optimised at both ends):")
    fd = []
    for a, b in zip(asc, asc[1:]):                 # a smaller s than b
        p = float(np.log(a["u_worst"] / b["u_worst"])
                  / np.log(b["s_nm"] / a["s_nm"]))
        fd.append(dict(s_lo=a["s_nm"], s_hi=b["s_nm"],
                       s_mid=float(np.sqrt(a["s_nm"] * b["s_nm"])), p_u_fd=p,
                       gain_orders=float(np.log10(a["u_worst"]
                                                  / b["u_worst"]))))
        print(f"  {b['s_nm']:.2f} -> {a['s_nm']:.2f} nm: p_u = {p:.4f}  "
              f"(+{fd[-1]['gain_orders']:.4f} orders)")
    p_07_05 = float(np.log(by_s[0.5]["u_worst"] / by_s[0.7]["u_worst"])
                    / np.log(0.7 / 0.5))
    print(f"  Q-37 anchor 0.7 -> 0.5 nm: p_u = {p_07_05:.4f} "
          f"(report says s^-1.97): "
          f"{'PASS' if abs(p_07_05 - 1.97) < 0.01 else 'CHECK'}")

    # ---- p_u shape audit ----------------------------------------------
    ps = [(r["s_nm"], r["p_u"]) for r in sorted(rows, key=lambda r: r["s_nm"])]
    smin, pmin = min(ps, key=lambda z: z[1])
    i = [z[0] for z in ps].index(smin)
    interior = 0 < i < len(ps) - 1
    d = np.diff([z[1] for z in ps])
    sign_changes = int(np.sum(np.sign(d[:-1]) * np.sign(d[1:]) < 0))
    monotone = sign_changes == 0
    neg = [z for z in ps if z[1] <= 0]
    vert = None
    if interior:      # parabola in ln s through the bracketing triple
        x = np.log([ps[i - 1][0], ps[i][0], ps[i + 1][0]])
        y = np.array([ps[i - 1][1], ps[i][1], ps[i + 1][1]])
        c = np.polyfit(x, y, 2)
        vert = dict(s_min_nm=float(np.exp(-c[1] / (2 * c[0]))),
                    p_u_min=float(np.polyval(c, -c[1] / (2 * c[0]))))
    print(f"\np_u(s) shape: minimum {pmin:.4f} at s = {smin:g} nm "
          f"({'INTERIOR -> non-monotone' if interior else 'at an endpoint'}); "
          f"{sign_changes} interior turning point(s); "
          f"sign anomalies (p_u <= 0): {len(neg)}")
    if vert:
        print(f"  parabola vertex (ln s): p_u,min = {vert['p_u_min']:.4f} at "
              f"s = {vert['s_min_nm']:.4f} nm")
    # the same shape audit on the drag term, which is where it comes from
    pf = [(r["s_nm"], r["p_F"]) for r in sorted(rows, key=lambda r: r["s_nm"])]
    sf, pfmin = min(pf, key=lambda z: z[1])
    pe = [(r["s_nm"], r["p_u_srm_only"])
          for r in sorted(rows, key=lambda r: r["s_nm"])]
    de = np.diff([z[1] for z in pe])
    print(f"  drag term p_F minimum {pfmin:.4f} at s = {sf:g} nm; "
          f"untunneled p_u(SRM only) is monotone: "
          f"{'YES' if np.all(de > 0) else 'NO'} "
          f"({pe[0][1]:.3f} at {pe[0][0]:g} nm -> {pe[-1][1]:.3f} at "
          f"{pe[-1][0]:g} nm)")
    shape = dict(p_u_min=float(pmin), s_at_min_nm=float(smin),
                 parabola_vertex=vert,
                 p_F_min=float(pfmin), s_at_p_F_min_nm=float(sf),
                 untunneled_p_u_monotone=bool(np.all(de > 0)),
                 untunneled_p_u_range=[float(pe[0][1]), float(pe[-1][1])],
                 interior_minimum=bool(interior), monotone=bool(monotone),
                 turning_points=sign_changes,
                 negative_or_zero_points=[float(z[0]) for z in neg],
                 naive_p3_gain_0p7_to_0p3=float(3 * np.log10(0.7 / 0.3)),
                 actual_gain_0p7_to_0p3=float(np.log10(
                     by_s[0.3]["u_worst"] / U_RECORD)))
    print(f"  naive s^-3 over 0.7 -> 0.3 nm would give "
          f"+{shape['naive_p3_gain_0p7_to_0p3']:.3f} orders; actual "
          f"+{shape['actual_gain_0p7_to_0p3']:.3f}")

    # ---- granularity grading ------------------------------------------
    print("\ngranularity grading (every gap on the axis):")
    grading = {}
    for r in axis:
        g = grade_granularity(r)
        grading[f"{r['s_nm']:g}"] = g
        print(f"  s = {r['s_nm']:.2f} nm ({g['atomic_diameters']:.2f} Ir "
              f"atomic diameters, t* = {g['t_star_ML']:.2f} ML, "
              f"tau = {g['tau']:.2e}): {g['grade']}")
        for f in g["model_flags"] + g["buildability_flags"]:
            print(f"      - {f}")

    # ---- N3b cross-check ----------------------------------------------
    print("\nN3b SS2 cross-check (primary grading (b): N3b's model at Ir's "
          "W = 5.27 eV; Au literal = context only):")
    n3b = n3b_crosscheck()
    for k, v in n3b.items():
        pa = v["pred_a_n3b_literal_au"]
        print(f"  {k:>14}: F_Ir {v['F_ir_primary']:.4f} vs (b) "
              f"{v['pred_b_n3b_model_ir_W']:.4f} "
              f"({v['dev_b_pct']:+.1f}%)"
              + (f", (a) Au {pa:.4f}" if pa is not None else "")
              + ("  GATE FIRED" if v["gate_b_fired"] else ""))
    n3b_fired = sum(1 for v in n3b.values() if v["gate_b_fired"])
    print(f"  gate fired at {n3b_fired}/{len(n3b)} graded points")

    # ---- F1-F4 audit ---------------------------------------------------
    # NOTE: F_tun is the WORST rung (maximin over the 9 variant x gamma_t
    # combinations), so this is max over gaps of the worst rung.  The
    # per-rung direction gate is pins P4 (0.5 nm) and P9 (0.4 / 0.3 nm).
    f3_max_F = max(r["F_tun"] for r in rows)
    f3 = dict(static_T0=True, max_F=float(f3_max_F),
              max_worst_rung_F_over_gaps=float(f3_max_F),
              definition="max over gaps of the worst-rung F; per-rung gate "
                         "is pins P4/P9",
              pass_=bool(f3_max_F <= 1),
              u_increasing_levers_graded_conditional=True)
    print(f"\nF1-F4: static T = 0 equilibrium Casimir; no extraction (F1), no "
          f"thrust (F2), no timeline (F4).\n  F3: max over gaps of the "
          f"worst-rung F = {f3_max_F:.9f} <= 1 -- every gap's tunneling "
          f"charge SUPPRESSES;\n  no |E|-increasing anomaly. Every sub-0.7 "
          f"row is a CONDITIONAL CEILING, not a floor.")

    out = dict(
        spec="Q-37 P2 extended sub-nm axis + running volumetric exponent "
             "p_u(s) on the record path u_of(s, t*, tun='worst', srm=True)",
        run_date="2026-08-28",
        axis_s_nm=S_SUBNM_GRID_NM, dense_grid_s_nm=grid,
        rows=rows, axis_rows=axis,
        gates=dict(mono_t=bool(mono_t), mono_u=bool(mono_u),
                   mono_F=bool(mono_F), split_resid=float(resid),
                   identity_resid=float(ident), envelope=env,
                   envelope_ok=bool(env_ok)),
        finite_differences=fd, p_u_0p7_to_0p5=p_07_05,
        p_u_shape=shape, granularity=grading, n3b_crosscheck=n3b,
        n3b_gate_fired_points=n3b_fired, f3_audit=f3,
        frozen=dict(central_orders=12.636, buildable_orders=15.24,
                    record_u_0p7=U_RECORD,
                    note="sub-0.7 rows are CONDITIONAL CEILINGS "
                         "(Q-34/Q-37 precedent); 0.3 and 0.4 nm rows are "
                         "MODEL-DIAGNOSTIC ONLY -- do not quote as floors"),
        crosspins=dict(tunverify_stack=TUNVERIFY_STACK,
                       forensics=FORENSICS,
                       t_star_0p4_nm=T_STAR_0P4_NM, u_0p4=U_0P4))
    if json_out is not None:
        json_out.update(out)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--subnm", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const="", default=None)
    a = ap.parse_args()
    if not any((a.check, a.run, a.subnm, a.all)):
        a.all = True
    # --subnm writes its OWN artifact; adhesion_ceiling.json is never touched
    # by it (the committed Q-37 curve stays byte-identical).
    default_json = SUBNM_JSON if (a.subnm and not (a.run or a.all)) \
        else OUT_JSON
    if a.json == "":
        a.json = str(default_json)

    payload = {}
    if a.check or a.all:
        print("=== Q-37 pin battery ===")
        ok = check()
        payload["check_pass"] = bool(ok)
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if a.check and not a.all and not (a.run or a.subnm):
            return 0
    if a.run or a.all:
        res = run(payload)
        if res is None:
            return 1
    if a.subnm:
        res = subnm(payload)
        if res is None:
            return 1
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
