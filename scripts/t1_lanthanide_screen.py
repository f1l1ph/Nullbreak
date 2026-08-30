#!/usr/bin/env python3
"""Q-81 — lanthanide palette screen vs the Ir record (2026-08-30).

Screens every lanthanide metal with machine-readable PRIMARY optical data —
Ce, Pr, Eu, Ho, Er, Tm, Yb, Lu (all GOLD-group/Larruquert in-situ UHV
transmittance measurements, unoxidized films) — against the frozen Ir
anchors with the Task-A KK pipeline (`t1_kk_core`).

Restated falsifier (pre-registered, Q-81 dispatch): no candidate's full
Lifshitz |E_flat(s)| may exceed the frozen Ir record at s = 5 nm
(4.129e-4 J/m^2) and at the s = 0.7 nm physics floor (2.649e-2 J/m^2
worst-tunneling; 2.778e-2 local). The comparison that matters is eps(i xi)
over 1-35 eV (83.00 % of the 0.7 nm floor energy, median xi = 7.58 eV),
NOT the 140 eV point of the original brief.

eps2 assembly per element (screen-grade, one spine each):
  * below w_lo (2.6-8.3 eV)   analytic Drude tail constrained by the DC
                              conductivity (sigma = eps0 wp^2/gamma), with
                              gamma bracketed [0.1, 1.0] eV (central 0.3);
                              no far-IR n,k exists for any lanthanide metal
  * w_lo - w_hi               measured GOLD-group table (see MATS)
  * w_hi - 30 keV             Henke 1993 atomic scattering factors (KK
                              tail only — NOT an optical/UV source)

KILL-WITH-A-BOUND upper envelope: the full f-sum residual
Delta_n = Z - n_eff(30 keV) - n_Drude is additionally granted to each
candidate as a delta-oscillator at w0 = 1 eV — below any plausible
interband onset, so it over-weights eps(i xi) across the whole Lifshitz
band vs ANY physical placement of the missing strength (free-carrier
strength below 1 eV is capped separately by sigma_DC). If even that
envelope loses to Ir, no data-gap argument can rescue the candidate.

WORST-ON-WORST corner (the envelope graded rigorously): the gamma
bracket and the residual dump cannot be stacked naively — raising gamma
at fixed sigma_DC raises wp^2 (more tail electrons), so the residual must
be recomputed for that tail, and the K-shell 2 e (edges 39-63 keV for
Z = 58-71, provably above the 30 keV Henke cutoff) can NEVER be part of
the sub-window strength and is excluded from the dump. `ub_worst` =
gamma = 1.0 eV tail + (Z - 2 - n_eff) residual at 1 eV, self-consistent.

Floor logic: SRM nonlocality and tunneling are strictly suppressive (N8
pins P8, SRM recession), so each candidate's LOCAL |E_flat(0.7 nm)| is an
upper bound on its corrected value and may be compared against Ir's
CORRECTED 2.649e-2 J/m^2. No candidate SRM parameters are invented.

Usage:
    python scripts/t1_lanthanide_screen.py --check    # gate battery
    python scripts/t1_lanthanide_screen.py --json     # full run + artifact
    python scripts/t1_lanthanide_screen.py --tables   # eps(i xi) tables for
                                                      # the top-3 candidates
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t1_kk_core import (  # noqa: E402
    EPS0, HBAR, HBAR_EVS, N_A, QE, Gates, drude_tail_neff, eps_ixi,
    henke_eps2, hwp1, load_nk, loglog_interp, n_eff)
from lifshitz_ref import EPS, lifshitz_E_per_A, pec  # noqa: E402

DATA = Path(__file__).resolve().parents[1] / "data" / "materials"

# Frozen anchors (foundry/tests/test_ir_dielectric.py, N8 2026-08-06 report)
E_IR_5NM = 4.129e-4          # J/m^2, |E_flat,Ir(5 nm)|, audit-grade
E_IR_FLOOR_LOCAL = 2.778e-2  # J/m^2, |E_flat,Ir(0.7 nm)|, local
E_IR_FLOOR_CORR = 2.649e-2   # J/m^2, worst-variant tunneling charged (N8 §6)

# Band-weight anchors (frozen spectral forensics, Q-80 ruling)
XI_MEDIAN_EV = 7.58
XI_BAND = (1.0, 35.0)

# element: (source file, measured window eV, density kg/m^3 [file comment],
#           molar mass kg/mol, Z, rho_DC 1e-8 Ohm m [CRC-class, 293 K])
MATS = {
    "Ce": ("ce/fernandez-perea-2008-ce.txt", (6.0, 1201.0), 6.771e3,
           140.116e-3, 58, 82.8),
    "Pr": ("pr/fernandez-perea-2008-pr.txt", (3.84, 1600.0), 6.773e3,
           140.90766e-3, 59, 70.0),
    "Eu": ("eu/fernandez-perea-2008-eu.txt", (8.31, 1405.0), 5.25e3,
           151.964e-3, 63, 90.0),
    "Ho": ("ho/fernandez-perea-2011-ho.txt", (3.0, 1344.0), 8.33e3,
           164.93033e-3, 67, 81.4),
    "Er": ("er/larruquert-2011-er.txt", (3.24, 1582.0), 9.066e3,
           167.259e-3, 68, 86.0),
    "Tm": ("tm/vidal-dasilva-2009-tm.txt", (2.581, 1600.0), 9.33e3,
           168.93422e-3, 69, 67.6),
    "Yb": ("yb/larruquert-2003-yb.txt", (6.0, 1698.0), 6.81e3,
           173.045e-3, 70, 25.0),
    "Lu": ("lu/garcia-cortes-2010-lu.txt", (3.0, 1800.0), 9.84e3,
           174.9668e-3, 71, 58.2),
}
G_CENTRAL, G_BRACKET = 0.3, (0.1, 1.0)      # Drude gamma, eV
W0_UB = 1.0                                  # upper-bound oscillator, eV
JOIN_X_MAX = 3.0e4                           # Henke top, eV


def drude_wp_ev(rho_1e8, g_ev):
    """wp (eV) with sigma_DC = eps0 wp^2 / gamma fixed by the resistivity."""
    sigma = 1.0 / (rho_1e8 * 1e-8)
    g_rad = g_ev / HBAR_EVS
    return HBAR * np.sqrt(sigma * g_rad / EPS0) / QE


def build(el, g_ev=G_CENTRAL):
    """Assemble (grid_eV, eps2, (wp,g) tail, meta) for one element."""
    fn, (w_lo, w_hi), rho_m, M, Z, rho_dc = MATS[el]
    E, e2, _ = load_nk(DATA / fn)
    m = (E >= w_lo) & (E <= w_hi)           # measured window only (Lu file
    E, e2 = E[m], e2[m]                     # carries GOLD extrapolations)
    n_atom = rho_m * N_A / M
    E_hk, e2_hk = henke_eps2(str(DATA / el.lower() / f"henke-{el.lower()}.nff"),
                             n_atom)
    grid = np.unique(np.concatenate([
        np.geomspace(w_lo, min(w_hi, 100.0), 1200),
        np.geomspace(min(w_hi, 100.0), w_hi, 600),
        np.geomspace(w_hi, JOIN_X_MAX, 500)]))
    out = np.empty_like(grid)
    lo = grid <= w_hi
    out[lo] = loglog_interp(grid[lo], E, e2)
    out[~lo] = loglog_interp(grid[~lo], E_hk, e2_hk)
    wp = drude_wp_ev(rho_dc, g_ev)
    meta = {"n_atom": n_atom, "Z": Z, "w_lo": w_lo, "w_hi": w_hi,
            "wp_eV": wp, "g_eV": g_ev, "rho_dc_1e-8ohm.m": rho_dc}
    return grid, out, (wp, g_ev), meta


def fsum_residual(grid, eps2, tail, meta):
    """(n_eff(30 keV) incl. tail, residual electrons vs Z)."""
    hw1 = hwp1(meta["n_atom"])
    ne = n_eff(grid, eps2, hw1)[-1] + drude_tail_neff(grid[0], *tail, hw1)
    return ne, max(meta["Z"] - ne, 0.0)


def eps_fn_factory(grid, eps2, tail, ub_extra=None, meta=None):
    """Callable eps(i xi), xi rad/s, via a 400-pt log-log interpolant.

    ub_extra: electrons/atom granted as a delta-oscillator at W0_UB eV
    (upper-envelope mode)."""
    xg = np.geomspace(1e11, 1e19, 400)
    vals = eps_ixi(xg, grid, eps2, tail)
    if ub_extra:
        hw1 = hwp1(meta["n_atom"])
        vals = vals + hw1 ** 2 * ub_extra / (
            W0_UB ** 2 + (xg * HBAR_EVS) ** 2)
    lx, lv = np.log(xg), np.log(vals - 1.0)

    def fn(xi):
        xi = np.asarray(xi, dtype=float)
        return 1.0 + np.exp(np.interp(np.log(xi), lx, lv))
    return fn


def screen(gaps_nm=(5.0, 0.7)):
    """Full screen. Returns the results dict."""
    res = {}
    e_ir = {g: abs(lifshitz_E_per_A(g * 1e-9, EPS["Ir"])) for g in gaps_nm}
    xi_probe_ev = np.array([1.0, 3.0, XI_MEDIAN_EV, 19.73, 35.0, 141.0])
    xi_probe = xi_probe_ev / HBAR_EVS
    eps_ir_probe = EPS["Ir"](xi_probe)
    res["_ir"] = {"E_flat": e_ir,
                  "eps_probe": dict(zip(map(str, xi_probe_ev),
                                        eps_ir_probe.tolist()))}
    for el in MATS:
        grid, e2, tail, meta = build(el)
        ne, resid = fsum_residual(grid, e2, tail, meta)
        fn = eps_fn_factory(grid, e2, tail)
        fn_ub = eps_fn_factory(grid, e2, tail, ub_extra=resid, meta=meta)
        row = {"meta": meta, "n_eff_30keV": ne, "fsum_residual_e": resid,
               "eps_probe": dict(zip(map(str, xi_probe_ev),
                                     fn(xi_probe).tolist())),
               "eps_ratio_vs_ir_at_median":
                   float(fn(np.array([XI_MEDIAN_EV / HBAR_EVS]))[0]
                         / EPS["Ir"](np.array([XI_MEDIAN_EV / HBAR_EVS]))[0]),
               "E_flat": {}, "E_flat_ub": {}, "ratio_vs_ir": {},
               "ratio_vs_ir_ub": {}, "gamma_bracket": {}}
        for g in gaps_nm:
            d = g * 1e-9
            e = abs(lifshitz_E_per_A(d, fn))
            eub = abs(lifshitz_E_per_A(d, fn_ub))
            row["E_flat"][str(g)] = e
            row["E_flat_ub"][str(g)] = eub
            row["ratio_vs_ir"][str(g)] = e / e_ir[g]
            row["ratio_vs_ir_ub"][str(g)] = eub / e_ir[g]
        for gb in G_BRACKET:
            gr, e2b, tb, mb = build(el, g_ev=gb)
            fnb = eps_fn_factory(gr, e2b, tb)
            row["gamma_bracket"][str(gb)] = abs(
                lifshitz_E_per_A(5e-9, fnb)) / row["E_flat"]["5.0"]
        # worst-on-worst envelope: gamma = max bracket, residual
        # self-consistent with that tail, K-shell 2 e excluded (see header)
        gw = G_BRACKET[1]
        gr, e2w, tw, mw = build(el, g_ev=gw)
        _, resid_w = fsum_residual(gr, e2w, tw, mw)
        resid_w = max(resid_w - 2.0, 0.0)
        fn_ubw = eps_fn_factory(gr, e2w, tw, ub_extra=resid_w, meta=mw)
        row["ub_worst"] = {"gamma_eV": gw, "residual_e_minus_K": resid_w,
                           "ratio_vs_ir": {}}
        for g in gaps_nm:
            row["ub_worst"]["ratio_vs_ir"][str(g)] = abs(
                lifshitz_E_per_A(g * 1e-9, fn_ubw)) / e_ir[g]
        res[el] = row
    return res


def check() -> int:
    gate = Gates()
    print("G0  Ir anchor pin: lifshitz_ref quadrature vs the frozen record")
    e5 = abs(lifshitz_E_per_A(5e-9, EPS["Ir"]))
    gate("|E_flat,Ir(5nm)| / 4.129e-4", e5 / E_IR_5NM, 0.995, 1.005)
    e07 = abs(lifshitz_E_per_A(0.7e-9, EPS["Ir"]))
    gate("|E_flat,Ir(0.7nm)| / 2.778e-2 (N8 local)", e07 / E_IR_FLOOR_LOCAL,
         0.99, 1.01)
    print("G1  f-sum (n_eff(30 keV)+tail vs Z; K/L holes above 30 keV and")
    print("    screen-grade seams allowed: 0.70 .. 1.15)")
    print("G2  eps(i 1e20) -> 1     G3 measured/Henke seam ratio in [0.4, 2.5]")
    for el in MATS:
        grid, e2, tail, meta = build(el)
        ne, _ = fsum_residual(grid, e2, tail, meta)
        gate(f"{el} n_eff(30keV)/Z", ne / meta["Z"], 0.70, 1.15)
        fn = eps_fn_factory(grid, e2, tail)
        gate(f"{el} eps(i 1e20) - 1", float(fn(1e20) - 1), 0.0, 1e-3)
        E, e2m, _ = load_nk(DATA / MATS[el][0])
        n_atom = meta["n_atom"]
        E_hk, e2_hk = henke_eps2(
            str(DATA / el.lower() / f"henke-{el.lower()}.nff"), n_atom)
        w_hi = meta["w_hi"]
        seam = (loglog_interp(np.array([w_hi]), E, e2m)[0]
                / loglog_interp(np.array([w_hi]), E_hk, e2_hk)[0])
        gate(f"{el} seam measured/Henke at {w_hi:g} eV", seam, 0.4, 2.5)
    print("G4  PEC ceiling: every candidate |E| < |E_PEC| at 5 nm")
    for el in MATS:
        grid, e2, tail, meta = build(el)
        fn = eps_fn_factory(grid, e2, tail)
        gate(f"{el} |E(5nm)|/|E_PEC|",
             abs(lifshitz_E_per_A(5e-9, fn)) / abs(pec(5e-9)), 0.0, 1.0)
    print("G5  Lu IR-extension cross-check: our sigma_DC Drude tail vs the")
    print("    GOLD composite's own sub-3-eV extension, at 5 nm")
    fn_gold, _ = _lu_gold_composite()
    grid, e2, tail, meta = build("Lu")
    fn = eps_fn_factory(grid, e2, tail)
    r = abs(lifshitz_E_per_A(5e-9, fn_gold)) / abs(lifshitz_E_per_A(5e-9, fn))
    gate("Lu E(5nm) GOLD-composite / this-work", r, 0.7, 1.4)
    return gate.finish()


def _lu_gold_composite():
    """eps(i xi) from the FULL Lu composite file (GOLD group's own IR/X
    extensions, no Drude tail of ours) — cross-check only."""
    E, e2, _ = load_nk(DATA / "lu/garcia-cortes-2010-lu.txt")
    m = (E >= 1e-3) & (E <= 3e4) & (e2 > 0)
    grid, e2 = E[m], e2[m]
    xg = np.geomspace(1e11, 1e19, 400)
    vals = eps_ixi(xg, grid, e2, None)
    lx, lv = np.log(xg), np.log(vals - 1.0)

    def fn(xi):
        xi = np.asarray(xi, dtype=float)
        return 1.0 + np.exp(np.interp(np.log(xi), lx, lv))
    return fn, grid


def report(res):
    print(f"\n=== Q-81 lanthanide screen vs Ir "
          f"(anchor {E_IR_5NM:.3e} J/m^2 @ 5nm) ===")
    print(f"{'el':>3} {'eps(i7.58eV)':>12} {'/Ir':>6} {'E(5nm)':>10}"
          f" {'/Ir':>6} {'UB/Ir':>6} {'E(0.7nm)':>10} {'/Ir_corr':>8}"
          f" {'UB/Ir_corr':>10} {'fsum':>5}")
    ir = res["_ir"]
    for el, r in res.items():
        if el.startswith("_"):
            continue
        ww07 = (r['ub_worst']['ratio_vs_ir']['0.7']
                * res['_ir']['E_flat'][0.7] / E_IR_FLOOR_CORR)
        print(f"{el:>3} {r['eps_probe'][str(XI_MEDIAN_EV)]:12.3f} "
              f"{r['eps_ratio_vs_ir_at_median']:6.3f} "
              f"{r['E_flat']['5.0']:10.3e} {r['ratio_vs_ir']['5.0']:6.3f} "
              f"{r['ratio_vs_ir_ub']['5.0']:6.3f} "
              f"{r['E_flat']['0.7']:10.3e} "
              f"{r['E_flat']['0.7'] / E_IR_FLOOR_CORR:8.3f} "
              f"{r['E_flat_ub']['0.7'] / E_IR_FLOOR_CORR:10.3f} "
              f"{r['n_eff_30keV'] / r['meta']['Z']:5.2f}"
              f"  ww5:{r['ub_worst']['ratio_vs_ir']['5.0']:.3f}"
              f" ww07:{ww07:.3f}")
    print(f"\nIr eps(i xi) probes: " + "  ".join(
        f"{k}eV:{v:.3f}" for k, v in ir["eps_probe"].items()))


def write_tables(res, top3):
    for el in top3:
        grid, e2, tail, meta = build(el)
        _, resid = fsum_residual(grid, e2, tail, meta)
        fn = eps_fn_factory(grid, e2, tail)
        fn_ub = eps_fn_factory(grid, e2, tail, ub_extra=resid, meta=meta)
        glo, ghi = G_BRACKET
        fn_lo = eps_fn_factory(*build(el, g_ev=glo)[:3])
        fn_hi = eps_fn_factory(*build(el, g_ev=ghi)[:3])
        xg = np.geomspace(1e13, 1e18, 60)
        out = DATA / el.lower() / f"eps_ixi-{el.lower()}.txt"
        with open(out, "w") as f:
            f.write(f"# {el} eps(i xi), Q-81 screen-grade "
                    f"(scripts/t1_lanthanide_screen.py)\n"
                    f"# Drude tail: wp={meta['wp_eV']:.4f} eV (sigma_DC-"
                    f"constrained), gamma={meta['g_eV']} eV "
                    f"[bracket {glo}-{ghi}]\n"
                    f"# upper_bound: + f-sum residual {resid:.2f} e/atom as "
                    f"delta-osc at {W0_UB} eV (kill-bound envelope)\n"
                    f"# xi_rad_s  hbar_xi_eV  eps_central  eps_gamma_lo  "
                    f"eps_gamma_hi  eps_upper_bound\n")
            for x in xg:
                f.write(f"{x:.6e} {x * HBAR_EVS:12.5f} {fn(x):12.5f} "
                        f"{fn_lo(x):12.5f} {fn_hi(x):12.5f} "
                        f"{fn_ub(x):12.5f}\n")
        print(f"wrote {out}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--tables", action="store_true")
    a = ap.parse_args()
    if a.check:
        return check()
    res = screen()
    report(res)
    ranked = sorted((el for el in res if not el.startswith("_")),
                    key=lambda el: -res[el]["E_flat"]["5.0"])
    print(f"\nFoM ranking (|E_flat(5nm)|): {', '.join(ranked)}")
    if a.json:
        out = Path(__file__).resolve().parents[1] / "data" / "artifacts" \
            / "q81" / "t1_lanthanide_screen.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        res["_ranking"] = ranked
        res["_anchors"] = {"E_ir_5nm": E_IR_5NM,
                           "E_ir_floor_local": E_IR_FLOOR_LOCAL,
                           "E_ir_floor_corr": E_IR_FLOOR_CORR}
        with open(out, "w") as f:
            json.dump(res, f, indent=1)
        print(f"artifact: {out}")
    if a.tables:
        # top-3 by FoM, plus the brief-named Ce and Lu
        els = list(dict.fromkeys(ranked[:3] + ["Ce", "Lu"]))
        write_tables(res, els)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
