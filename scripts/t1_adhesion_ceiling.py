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

Usage
-----
    python scripts/t1_adhesion_ceiling.py --check      # pin battery (~1 min)
    python scripts/t1_adhesion_ceiling.py --run        # curve + band + T_munu
    python scripts/t1_adhesion_ceiling.py --all --json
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if not any((a.check, a.run, a.all)):
        a.all = True

    payload = {}
    if a.check or a.all:
        print("=== Q-37 pin battery ===")
        ok = check()
        payload["check_pass"] = bool(ok)
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if a.check and not a.all and not a.run:
            return 0
    if a.run or a.all:
        res = run(payload)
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
