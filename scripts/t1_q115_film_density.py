#!/usr/bin/env python3
"""Q-115 -- inverse-Casimir film-density recovery: E_flat(rho_film, T).

Question (TASK_QUEUE Q-115): can precision Casimir metrology at several gaps
and temperatures invert the Ir film density without optical data?  The
brief's falsifier: if dE_flat/drho_film < 1 order per 10 % density change,
film corrections are noise-level and NOT a new lever.

Model
  eps_Ir(i xi; rho, T) = lifshitz_multilayer.eps_ir_film_density(rho, gamma(T),
  model) with gamma(T) the Q-88 "film" Matthiessen variant
  (finite_t_floor.gamma_of_T, residual pinned to the audit gamma at 293 K).
  Three density -> eps scalings ("chi" = every susceptibility term ~ rho,
  "drude" = free-carrier term only, "cm" = Clausius-Mossotti local field on
  the bound part).  Geometry: two Ir half-spaces of film eps across a vacuum
  gap (the N8 cell is an all-film periodic Ir/vacuum stack).  A film-on-bulk
  variant (bulk Ir | gap | film(t* = 0.5201 nm) | bulk Ir) is priced at T = 0
  as the screened lower bound.  Energies: lifshitz_ref.lifshitz_E_per_A
  (T = 0 integral) and lifshitz_E_per_A_T (Matsubara sum at T).

Usage
  python scripts/t1_q115_film_density.py --check     # pins, ~1 min
  python scripts/t1_q115_film_density.py             # full matrix, ~40 min
  python scripts/t1_q115_film_density.py --quick     # 300 K only, ~2 min
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lifshitz_ref as L                                        # noqa: E402
from lifshitz_multilayer import (RHO_IR_BULK, eps_ir_film_density,   # noqa: E402
                                 lifshitz_nlayer_E_per_A)
from finite_t_floor import G_AUDIT, WP, gamma_of_T, orders       # noqa: E402

RHO_B = RHO_IR_BULK                                   # 22.56 g/cm^3
RHO_GRID = (18.0, 19.0, 20.0, round(0.90 * RHO_B, 4), 21.0,
            round(0.97 * RHO_B, 4), 22.0, RHO_B, 23.0,
            round(1.03 * RHO_B, 4), 24.0)
T_LIST = (4.0, 77.0, 300.0)
GAPS_NM = (0.7, 5.0)
MODELS = ("chi", "drude", "cm")
T_STAR_NM = 0.5201                                    # N8 record plate thickness


def rho_grid(model):
    """The cm model is defined for sub-dense films only (CM pole above bulk)."""
    return tuple(r for r in RHO_GRID if model != "cm" or r <= RHO_B)


NOISE_REL = 1e-4                                      # brief: cryo-torsion relative
NOISE_FORCE_N = 0.1e-9                                # brief: ~0.1 nN
LAYER_FRAC = 0.03                                     # brief: 1 layer ~ 3 %
R_SPHERE_REF_M = 100e-6                               # reference PFA sphere
PIN_5NM = 4.12925e-4
ART = "data/artifacts/q115"


# ---------------------------------------------------------------------------
def eps_at(rho, T, model):
    return eps_ir_film_density(rho, gamma=gamma_of_T(T, "film"), model=model)


def point(args):
    """One (gap, T, model, rho) cell: T = 0 integral with gamma(T) and the
    Matsubara free energy at T.  Pure function -> Pool-safe."""
    d_nm, T, model, rho = args
    d = d_nm * 1e-9
    eps = eps_at(rho, T, model)
    t0 = time.time()
    e_t0 = L.lifshitz_E_per_A(d, eps)
    f_t = L.lifshitz_E_per_A_T(d, eps, T)
    return dict(d_nm=d_nm, T_K=T, model=model, rho=rho,
                gamma_rad_s=gamma_of_T(T, "film"), E_T0=e_t0, F_T=f_t,
                thermal_ratio_vs_T0=f_t / e_t0, wall_s=time.time() - t0)


def coated_T0(d_nm, rho, model, t_nm=T_STAR_NM):
    """bulk Ir | gap | film(rho, t) | bulk Ir at T = 0, audit gamma."""
    eps_f = eps_ir_film_density(rho, model=model)
    return lifshitz_nlayer_E_per_A(d_nm * 1e-9, L.eps_ir, [(eps_f, t_nm * 1e-9)],
                                   L.eps_ir)


def sensitivity(rhos, es):
    """Local sensitivities about bulk from an E(rho) sample.  Returns dict."""
    rhos, es = np.asarray(rhos, float), np.abs(np.asarray(es, float))
    lr, le = np.log(rhos), np.log(es)
    # cubic fit in log-log; S = d ln E / d ln rho at bulk
    c = np.polyfit(lr, le, 3)
    S = float(np.polyval(np.polyder(c), np.log(RHO_B)))
    e_b = float(np.exp(np.polyval(c, np.log(RHO_B))))
    i_b = int(np.argmin(np.abs(rhos - RHO_B)))
    i_90 = int(np.argmin(np.abs(rhos - 0.90 * RHO_B)))
    i_97 = int(np.argmin(np.abs(rhos - 0.97 * RHO_B)))
    i_103 = int(np.argmin(np.abs(rhos - 1.03 * RHO_B)))
    two_sided = abs(rhos[i_103] - 1.03 * RHO_B) < 1e-3
    dE_drho = S * es[i_b] / RHO_B                       # J/m^2 per g/cm^3
    ord_10 = math.log10(es[i_b] / es[i_90])             # orders per -10 % (grid)
    if two_sided:                                       # per 3 % (grid, centred)
        rel_layer = (es[i_103] - es[i_97]) / (2 * es[i_b])
        fd = (es[i_103] - es[i_97]) / (rhos[i_103] - rhos[i_97])
    else:                                               # cm: one-sided (sub-dense)
        rel_layer = (es[i_b] - es[i_97]) / es[i_b]
        fd = (es[i_b] - es[i_97]) / (rhos[i_b] - rhos[i_97])
    snr_layer = rel_layer / NOISE_REL
    rho_min = NOISE_REL / S * RHO_B                     # smallest resolvable delta-rho
    return dict(S_dlnE_dlnrho=S, E_bulk=float(es[i_b]), E_bulk_fit=e_b,
                dE_drho_J_m2_per_gcm3=float(dE_drho),
                dE_drho_finite_diff=float(fd), two_sided=bool(two_sided),
                orders_per_10pct_grid=float(ord_10),
                orders_per_10pct_linear=float(S * math.log10(1.1)),
                rel_signal_per_layer_3pct=float(rel_layer),
                snr_per_layer_at_1e4=float(snr_layer),
                rho_resolution_gcm3_at_1e4=float(rho_min),
                layers_resolvable_at_1e4=float(rho_min / (LAYER_FRAC * RHO_B)),
                E_range=[float(es.min()), float(es.max())],
                orders_18_to_24=float(math.log10(es[-1] / es[0])))


def jacobian_T0(gaps_nm=(0.7, 1.0, 2.0, 5.0, 10.0), h=0.02):
    """d ln|E| / d ln p at T = 0 over several gaps for p in
    (rho_chi, rho_drude, rho_cm, gamma, bound-oscillator strength).  Rows = gaps,
    columns = parameters.  SVD -> how many independent parameter directions
    a multi-gap force map can recover at NOISE_REL."""
    def e_of(d, eps):
        return abs(L.lifshitz_E_per_A(d, eps))

    def eps_bound_scaled(fb):
        def _eps(xi):
            xi = np.asarray(xi, float)
            out = 1.0 + WP ** 2 / (xi * (xi + G_AUDIT))
            for c, w in zip(L.IR_C, L.IR_W):
                out = out + fb * c / (1.0 + (xi / w) ** 2)
            return out
        return _eps

    names = ["ln rho (chi)", "ln rho (drude)", "ln rho (cm)", "ln gamma",
             "ln bound strength"]
    J = []
    for g in gaps_nm:
        d = g * 1e-9
        row = []
        for m in MODELS:
            hp = 0.0 if m == "cm" else h                 # cm: backward difference
            ep = e_of(d, eps_ir_film_density(RHO_B * (1 + hp), model=m))
            em = e_of(d, eps_ir_film_density(RHO_B * (1 - h), model=m))
            row.append(math.log(ep / em) / (math.log(1 + hp) - math.log(1 - h)))
        ep = e_of(d, eps_ir_film_density(RHO_B, gamma=G_AUDIT * (1 + h)))
        em = e_of(d, eps_ir_film_density(RHO_B, gamma=G_AUDIT * (1 - h)))
        row.append(math.log(ep / em) / (math.log(1 + h) - math.log(1 - h)))
        ep = e_of(d, eps_bound_scaled(1 + h))
        em = e_of(d, eps_bound_scaled(1 - h))
        row.append(math.log(ep / em) / (math.log(1 + h) - math.log(1 - h)))
        J.append(row)
    J = np.array(J)
    sv = np.linalg.svd(J, compute_uv=False)
    # pairwise degeneracy: angle between the rho column and every other column
    ang = {}
    for j, n in enumerate(names[1:], 1):
        c = float(np.dot(J[:, 0], J[:, j]) / (np.linalg.norm(J[:, 0]) * np.linalg.norm(J[:, j])))
        ang[n] = dict(cos=c, angle_deg=float(math.degrees(math.acos(max(-1, min(1, c))))))
    # rank at noise: directions whose singular value exceeds noise / (h-scale)
    return dict(gaps_nm=list(gaps_nm), params=names, J=J.tolist(),
                singular_values=sv.tolist(),
                condition_number=float(sv[0] / sv[-1]),
                angle_to_rho_chi=ang)


# ---------------------------------------------------------------------------
def check() -> int:
    ok = True

    def gate(name, cond, msg=""):
        nonlocal ok
        ok = ok and bool(cond)
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}{'  ' + msg if msg else ''}")

    print("t1_q115_film_density --check")
    xi = np.logspace(11, 19, 300)
    for m in ("chi", "drude"):
        dev = np.max(np.abs(eps_ir_film_density(RHO_B, model=m)(xi) / L.eps_ir(xi) - 1))
        gate(f"P0 eps_film(22.56, {m}) == lifshitz_ref.eps_ir bit-for-bit", dev == 0.0,
             f"dev={dev:.1e}")
    dev = np.max(np.abs(eps_ir_film_density(RHO_B, model="cm")(xi) / L.eps_ir(xi) - 1))
    gate("P0b eps_film(22.56, cm) == record to 1e-14", dev < 1e-14, f"dev={dev:.1e}")
    g293 = gamma_of_T(293.0, "film")
    dev = np.max(np.abs(eps_ir_film_density(RHO_B, gamma=g293)(xi) / L.eps_ir(xi) - 1))
    gate("P1 Q-88 gamma_film(293 K) closes on the record eps", dev < 1e-12, f"dev={dev:.1e}")
    e5 = abs(L.lifshitz_E_per_A(5e-9, eps_ir_film_density(RHO_B)))
    gate("P2 |E_flat,Ir(5 nm)| == 4.12925e-4 J/m^2", abs(e5 / PIN_5NM - 1) < 1e-4,
         f"got {e5:.6e}")
    # P3 monotone in rho for every model, both gaps (F3 direction)
    for m in MODELS:
        for g in GAPS_NM:
            rr = [r for r in (18.0, 20.0, RHO_B, 24.0) if m != "cm" or r <= RHO_B]
            es = [abs(L.lifshitz_E_per_A(g * 1e-9, eps_ir_film_density(r, model=m)))
                  for r in rr]
            gate(f"P3 |E| monotone increasing in rho ({m}, {g} nm)",
                 all(es[i] < es[i + 1] for i in range(len(es) - 1)),
                 " < ".join(f"{v:.5e}" for v in es))
    # P4 chi x0.9 at 0.7 nm: same sign and within 2x of Q-36's -0.034 orders (u* path)
    e_b = abs(L.lifshitz_E_per_A(0.7e-9, eps_ir_film_density(RHO_B, model="chi")))
    e_9 = abs(L.lifshitz_E_per_A(0.7e-9, eps_ir_film_density(0.9 * RHO_B, model="chi")))
    o = orders(e_9, e_b)
    gate("P4 chi x0.9 @0.7 nm within 2x of Q-36 -0.0340 orders (flat vs u*)",
         -0.068 < o < -0.017, f"got {o:+.4f}")
    # P5 finite-T cell at 300 K, 5 nm: F3 finite, negative, thermal ratio ~ 1
    r = point((5.0, 300.0, "chi", 20.0))
    gate("P5 F3: finite, negative, |F_T/E_T0 - 1| < 1e-3",
         np.isfinite(r["F_T"]) and r["F_T"] < 0 and abs(r["thermal_ratio_vs_T0"] - 1) < 1e-3,
         f"ratio={r['thermal_ratio_vs_T0']:.8f}")
    # P6 coated geometry: film-on-bulk sensitivity <= symmetric half-space sensitivity
    sc = abs(coated_T0(0.7, 0.9 * RHO_B, "chi")) / abs(coated_T0(0.7, RHO_B, "chi"))
    gate("P6 film-on-bulk |dlnE| <= half-space |dlnE| (screened)", abs(math.log10(sc)) <= abs(o),
         f"coated {math.log10(sc):+.4f} vs half-space {o:+.4f}")
    # P7 coated t -> large reproduces bulk-Ir | gap | film half-space
    big = abs(coated_T0(0.7, 20.0, "chi", t_nm=200.0))
    hs = abs(lifshitz_nlayer_E_per_A(0.7e-9, L.eps_ir, [],
                                     eps_ir_film_density(20.0, model="chi")))
    gate("P7 coated(t=200 nm) == bulk|gap|film half-space to 1e-3", abs(big / hs - 1) < 1e-3,
         f"rel={big / hs - 1:.1e}")
    print("CHECK", "PASS" if ok else "FAIL")
    return 0 if ok else 1


# ---------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--quick", action="store_true", help="300 K only")
    ap.add_argument("--procs", type=int, default=2)
    ap.add_argument("--json", default=f"{ART}/sensitivity_matrix.json")
    a = ap.parse_args()
    if a.check:
        return check()

    t_list = (300.0,) if a.quick else T_LIST
    cells = [(g, T, m, r) for g in GAPS_NM for T in t_list for m in MODELS
             for r in rho_grid(m)]
    # slowest first (4 K, 0.7 nm) so the pool balances
    cells.sort(key=lambda c: (c[1], c[0]))
    print(f"Q-115 film-density matrix: {len(cells)} cells, {a.procs} procs")
    print(f"gamma_film(T): " + ", ".join(f"{T:.0f} K -> {gamma_of_T(T, 'film'):.4e}"
                                         for T in t_list))
    t0 = time.time()
    rows = []
    with Pool(a.procs) as pool:
        for r in pool.imap_unordered(point, cells):
            rows.append(r)
            print(f"  {r['d_nm']:>4} nm {r['T_K']:>4.0f} K {r['model']:<6} "
                  f"rho={r['rho']:>7.4f}  E_T0={r['E_T0']:.6e}  F_T={r['F_T']:.6e}  "
                  f"({r['wall_s']:.1f} s, {len(rows)}/{len(cells)})", flush=True)

    # ---- F3 -------------------------------------------------------------
    f3 = dict(finite_negative=all(np.isfinite(r["F_T"]) and r["F_T"] < 0
                                  and np.isfinite(r["E_T0"]) and r["E_T0"] < 0 for r in rows),
              thermal_ratio_band=all(abs(r["thermal_ratio_vs_T0"] - 1) < 1e-3 for r in rows))
    # static ceiling: densest grid point of each model at gamma = 0 (Q-68 P4 logic)
    ceiling = {g: max(abs(L.lifshitz_E_per_A(g * 1e-9,
                                             eps_ir_film_density(max(rho_grid(m)), gamma=0.0,
                                                                 model=m)))
                      for m in MODELS) for g in GAPS_NM}
    f3["below_gamma0_rho24_ceiling"] = all(abs(r["F_T"]) <= ceiling[r["d_nm"]] * (1 + 1e-3)
                                           for r in rows)
    mono = True
    for g in GAPS_NM:
        for T in t_list:
            for m in MODELS:
                sel = sorted((r for r in rows if r["d_nm"] == g and r["T_K"] == T
                              and r["model"] == m), key=lambda r: r["rho"])
                es = [abs(r["F_T"]) for r in sel]
                mono &= all(es[i] < es[i + 1] for i in range(len(es) - 1))
    f3["monotone_in_rho"] = mono
    f3["clean"] = all(f3.values())
    print("\nF3:", f3)
    if not f3["clean"]:
        print("F3 VIOLATION -- stopping (bug, not discovery)")

    # ---- sensitivity table ---------------------------------------------
    sens = {}
    print("\n" + "=" * 100)
    print(f"{'gap':>5} {'T':>4} {'model':<6} {'|E|bulk J/m2':>14} {'dE/drho':>12} "
          f"{'S=dlnE/dlnrho':>14} {'ord/10%':>9} {'sig/layer':>10} {'SNR@1e-4':>9} "
          f"{'drho_min':>9}")
    for g in GAPS_NM:
        for T in t_list:
            for m in MODELS:
                sel = sorted((r for r in rows if r["d_nm"] == g and r["T_K"] == T
                              and r["model"] == m), key=lambda r: r["rho"])
                s = sensitivity([r["rho"] for r in sel], [r["F_T"] for r in sel])
                s["gamma_rad_s"] = gamma_of_T(T, "film")
                # force-side: PFA sphere-plate F = 2 pi R |E|
                F_ref = 2 * math.pi * R_SPHERE_REF_M * s["E_bulk"]
                s["force_PFA_R100um_N"] = F_ref
                s["rel_noise_0p1nN_at_R100um"] = NOISE_FORCE_N / F_ref
                s["R_for_0p1nN_eq_1e-4_m"] = NOISE_FORCE_N / (NOISE_REL * 2 * math.pi * s["E_bulk"])
                s["rho_grid"] = [r["rho"] for r in sel]
                s["F_T_grid"] = [r["F_T"] for r in sel]
                s["E_T0_grid"] = [r["E_T0"] for r in sel]
                sens[f"{g}nm_{T:.0f}K_{m}"] = s
                print(f"{g:>5} {T:>4.0f} {m:<6} {s['E_bulk']:>14.6e} "
                      f"{s['dE_drho_J_m2_per_gcm3']:>12.4e} {s['S_dlnE_dlnrho']:>14.5f} "
                      f"{s['orders_per_10pct_grid']:>9.4f} {s['rel_signal_per_layer_3pct']:>10.3e} "
                      f"{s['snr_per_layer_at_1e-4']:>9.1f} {s['rho_resolution_gcm3_at_1e-4']:>9.4f}")

    # ---- film-on-bulk (screened) geometry at T = 0 ----------------------
    coated = {}
    for g in GAPS_NM:
        for m in MODELS:
            es = [coated_T0(g, r, m) for r in rho_grid(m)]
            coated[f"{g}nm_{m}"] = sensitivity(rho_grid(m), es)
            coated[f"{g}nm_{m}"]["rho_grid"] = list(rho_grid(m))
            coated[f"{g}nm_{m}"]["E_grid"] = [float(e) for e in es]
            print(f"coated(t*={T_STAR_NM} nm) {g} nm {m:<6} S={coated[f'{g}nm_{m}']['S_dlnE_dlnrho']:.5f} "
                  f"ord/10%={coated[f'{g}nm_{m}']['orders_per_10pct_grid']:.4f}")

    # ---- T = 0 Jacobian over gaps: which parameters are separable? -----
    jac = jacobian_T0()
    print("\nJacobian d ln|E| / d ln p  (rows = gaps", jac["gaps_nm"], "nm)")
    for i, g in enumerate(jac["gaps_nm"]):
        print(f"  {g:>5} nm  " + "  ".join(f"{v:+.4f}" for v in jac["J"][i]))
    print("  singular values:", " ".join(f"{v:.3e}" for v in jac["singular_values"]),
          f"  cond = {jac['condition_number']:.3e}")
    for n, v in jac["angle_to_rho_chi"].items():
        print(f"  angle(rho_chi, {n}) = {v['angle_deg']:.2f} deg")

    # ---- verdict ---------------------------------------------------------
    max_ord = max(s["orders_per_10pct_grid"] for s in sens.values())
    verdict = dict(max_orders_per_10pct=max_ord,
                   falsifier_threshold=1.0,
                   falsifier_holds=max_ord < 1.0,
                   min_snr_per_layer=min(s["snr_per_layer_at_1e4"] for s in sens.values()),
                   T_lever_orders_4K_vs_300K={
                       f"{g}nm_{m}": orders(sens[f"{g}nm_4K_{m}"]["E_bulk"],
                                            sens[f"{g}nm_300K_{m}"]["E_bulk"])
                       for g in GAPS_NM for m in MODELS} if not a.quick else {})
    print("\nVERDICT:", json.dumps(verdict, indent=1))

    out = dict(generated=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               script="scripts/t1_q115_film_density.py",
               core=["scripts/lifshitz_ref.py", "scripts/lifshitz_multilayer.py",
                     "scripts/finite_t_floor.py"],
               inputs=dict(rho_bulk_gcm3=RHO_B, rho_grid=list(RHO_GRID), T_K=list(t_list),
                           gaps_nm=list(GAPS_NM), models=list(MODELS),
                           gamma_variant="Q-88 film (Matthiessen, pinned to audit at 293 K)",
                           gamma_T={f"{T:.0f}K": gamma_of_T(T, "film") for T in t_list},
                           wp_rad_s=WP, noise_rel=NOISE_REL, noise_force_N=NOISE_FORCE_N,
                           layer_frac=LAYER_FRAC, R_sphere_ref_m=R_SPHERE_REF_M,
                           t_star_nm=T_STAR_NM),
               f3=f3, cells=rows, sensitivity=sens, coated_T0=coated, jacobian_T0=jac,
               verdict=verdict, wall_s=time.time() - t0)
    os.makedirs(os.path.dirname(a.json), exist_ok=True)
    with open(a.json, "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"\nartifact -> {a.json}   ({time.time() - t0:.0f} s)")
    return 0 if f3["clean"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
