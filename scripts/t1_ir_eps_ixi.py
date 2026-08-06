#!/usr/bin/env python3
"""Primary-source Ir eps(i xi): Task-A-style promotion audit of the Q-2 lead.

WHY
---
The Q-2 screen (`scripts/t1_material_screen.py`,
`literature_miner/2026-08-06-materials-screen.md`) found iridium beating
corrected Au at every gap in [5, 50] nm (x1.044 at the 5 nm floor) at
SCREEN-GRADE evidence. This script promotes the Ir model to the same
audit class as the Au (Task A) and Si references: independent second
optical-data spine, closed-form fit, gated validation battery, and an
explicit source-systematic band on |E_flat|.

SPINES (all interpolation log-log; tails analytic below the grid)
------
  A (primary; the Q-2 screen assembly):
      Drude tail (fit: Schmitt-MS < 0.09 eV) + Schmitt 2022 MS film
      0.06-6.2 eV + Hass 1967 300C film 6.2-10.2 eV + Windt 1988
      10.2-517 eV + Henke to 30 keV.
  B (independent):
      Drude tail (fit: Schmitt-ALD < 0.09 eV) + Schmitt 2022 ALD film
      0.06-2.27 eV + Hass 1967 40C film 2.27-24.8 eV + Windt 1988
      24.8-517 eV + Henke to 30 keV.
  Independence where it matters: over 10.2-24.8 eV — the band that
  dominates eps(i xi_c) at the 5 nm floor — spine A is Windt (e-beam
  film, synchrotron reflectometry) and spine B is Hass (evaporated film,
  reflectance), different samples, labs, decades, methods.

KNOWN DEFICIT, QUANTIFIED HERE
------------------------------
The f-sum rule closes at ~87% of Z = 77 (V2 localizes the missing
strength to the measured-film band, consistent with sub-bulk film
density). A sum-rule-closure variant (measured branches rescaled to
close the f-sum exactly) is carried as the UPPER bracket of the source
band; the raw spines are the LOWER edge. The Q-2 claim that both known
biases point UP for Ir is tested, not assumed.

Usage:
    python scripts/t1_ir_eps_ixi.py --validate   # gated battery
    python scripts/t1_ir_eps_ixi.py --fit        # refit the closed form
    python scripts/t1_ir_eps_ixi.py --table      # eps(i xi) + E_flat tables
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t1_kk_core import (  # noqa: E402
    HBAR_EVS, N_A, Gates, drude_tail_neff, eps1_kk, eps_ixi, henke_eps2,
    hwp1, load_nk, loglog_interp, n_eff)
from t1_au_eps_ixi import eps_au_fit  # noqa: E402
from lifshitz_ref import eps_si, eps_sio2, lifshitz_E_per_A, pec  # noqa: E402

DATA = Path(__file__).resolve().parents[1] / "data" / "materials" / "ir"

RHO_IR, M_IR, Z_IR = 22.56e3, 192.217e-3, 77
N_ATOM = RHO_IR * N_A / M_IR                    # 7.068e28 atoms/m^3
XI_C = 2.998e8 / (2 * 5e-9)                     # 3.0e16 rad/s (19.7 eV)
E_MAX = 3.0e4                                   # eV
SIGMA_DC_BULK = 1.0 / 4.71e-8                   # S/m, bulk Ir resistivity 4.71 uOhm cm

SPINES = {
    "A": dict(tail_src=("schmitt-2022-ir-ms.txt", 0.09),
              branches=[("schmitt-2022-ir-ms.txt", 0.06, 6.2),
                        ("hass-1967-ir-300c.txt", 6.2, 10.2),
                        ("windt-1988-ir.txt", 10.2, 517.0)]),
    "B": dict(tail_src=("schmitt-2022-ir-ald.txt", 0.09),
              branches=[("schmitt-2022-ir-ald.txt", 0.06, 2.27),
                        ("hass-1967-ir-40c.txt", 2.27, 24.8),
                        ("windt-1988-ir.txt", 24.8, 517.0)]),
}

# ---------------------------------------------------------------------------
# Closed-form Drude + 4-oscillator fit to the spine-A KK curve (--fit output).
# Refreshed by `--fit`; constants below are the committed model of record.
# ---------------------------------------------------------------------------
WP_EV, G_EV = 8.97152, 0.223755          # far-IR tail fit, Schmitt-MS film
WP_RAD, G_RAD = WP_EV / HBAR_EVS, G_EV / HBAR_EVS
IR_C = (55.6627, 17.067, 2.05994, 0.218806)
IR_W = (1.03892e15, 4.14677e15, 2.12911e16, 1.10776e17)     # rad/s
# Oscillator placement is physical: 0.68 / 2.7 / 14 / 73 eV -- Ir's 5d shell
# is PARTIALLY FILLED (5d^7 6s^2), so interband absorption starts immediately
# (no 2.4 eV gap as in Au). That immediate interband strength is the physics
# behind Ir beating Au at the closest-approach frequency.


def eps_ir_fit(xi):
    """Ir eps(i xi), xi in rad/s. Closed-form fit to the spine-A KK curve."""
    xi = np.asarray(xi, dtype=float)
    out = 1.0 + WP_RAD ** 2 / (xi * (xi + G_RAD))
    for c, w in zip(IR_C, IR_W):
        out = out + c / (1.0 + (xi / w) ** 2)
    return out


def scuff_material_block() -> str:
    lines = [f"    c{j} = {c!r};  w{j} = {w:.6g};"
             for j, (c, w) in enumerate(zip(IR_C, IR_W), 1)]
    terms = " + ".join(f"c{j}/(1-(w/w{j})^2)" for j in range(1, len(IR_C) + 1))
    return ("MATERIAL IRIDIUM\n"
            "    # Drude + 4 oscillators; KK(Schmitt 2022 + Hass 1967 +\n"
            "    # Windt 1988 + Henke 1993). t1_ir_eps_ixi.py --fit.\n"
            f"    wp = {WP_RAD:.6g};  gamma = {G_RAD:.6g};\n"
            + "\n".join(lines)
            + f"\n    Eps(w) = 1 - wp^2/(w*(w+i*gamma)) + {terms};\nENDMATERIAL")


# ---------------------------------------------------------------------------
def fit_tail(fname, e_max):
    from scipy.optimize import least_squares
    E, e2, _ = load_nk(DATA / fname)
    m = (E > 0) & (E < e_max) & (e2 > 0)
    r = least_squares(
        lambda p: np.log(p[0]**2 * p[1] / (E[m] * (E[m]**2 + p[1]**2)) / e2[m]),
        [8.0, 0.2], bounds=([0.1, 1e-3], [40.0, 5.0]))
    return r.x[0], r.x[1]


def build(spine="A", renorm=False):
    """Assemble eps2 on a log grid. renorm=True rescales the measured
    (non-Henke) branches by a constant that closes the f-sum rule exactly
    -- the sum-rule-closure upper-bracket variant."""
    c = SPINES[spine]
    pts_E, pts_e2, branches = [], [], []
    for fn, lo, hi in c["branches"]:
        E, e2, _ = load_nk(DATA / fn)
        m = (E >= lo) & (E <= hi) & (e2 > 0)
        branches.append((fn, E[m], e2[m]))
        pts_E.append(E[m]); pts_e2.append(e2[m])
    hE, he2 = henke_eps2(str(DATA / "henke-ir.nff"), N_ATOM)
    mh = (hE > 517.0) & (hE <= E_MAX)
    branches.append(("henke", hE[mh], he2[mh]))
    pts_E.append(hE[mh]); pts_e2.append(he2[mh])

    E_all = np.concatenate(pts_E); e2_all = np.concatenate(pts_e2)
    o = np.argsort(E_all)
    grid = np.geomspace(0.06, E_MAX, 4000)
    eps2 = loglog_interp(grid, E_all[o], e2_all[o])
    wp, g = fit_tail(*c["tail_src"])

    if renorm:
        hw1 = hwp1(N_ATOM)
        tail_e = drude_tail_neff(grid[0], wp, g, hw1)
        ne = n_eff(grid, eps2, hw1)
        lo_part = np.interp(517.0, grid, ne)          # measured-branch share
        hi_part = ne[-1] - lo_part                    # Henke share
        scale = (Z_IR - tail_e - hi_part) / lo_part
        eps2 = np.where(grid <= 517.0, eps2 * scale, eps2)
    return grid, eps2, (wp, g), branches


def eps_ir_kk(xi_rad, spine="A", grid=None, eps2=None, tail=None):
    if grid is None:
        grid, eps2, tail, _ = build(spine)
    return eps_ixi(xi_rad, grid, eps2, tail)


def make_eps_fn(grid, eps2, tail):
    xi_g = np.geomspace(1e11, 1e19, 600)
    vals = eps_ixi(xi_g, grid, eps2, tail)
    lg, lv = np.log(xi_g), np.log(vals - 1.0)

    def fn(xi):
        return 1.0 + np.exp(np.interp(np.log(np.asarray(xi, float)), lg, lv))
    return fn


GAPS_NM = (5, 10, 20, 25, 35, 50)


def e_flat_map(eps_fn):
    return {s: lifshitz_E_per_A(s * 1e-9, eps_fn) for s in GAPS_NM}


# ---------------------------------------------------------------------------
def validate() -> int:
    gA, e2A, tA, brA = build("A")
    gB, e2B, tB, brB = build("B")
    gR, e2R, tR, _ = build("A", renorm=True)
    hw1 = hwp1(N_ATOM)
    gate = Gates()

    print("V1  far-IR Drude tails (per-spine film fits) + DC-conductivity note")
    for nm, (wp, g) in (("A/MS ", tA), ("B/ALD", tB)):
        sig = 8.8541878128e-12 * (wp / HBAR_EVS) ** 2 / (g / HBAR_EVS)
        print(f"      {nm}: wp = {wp:.4f} eV, gamma = {g:.4f} eV  "
              f"-> sigma_0 = {sig:.3e} S/m ({sig/SIGMA_DC_BULK:.2f} of bulk DC)")
    print("      film gamma >> bulk (film scattering); irrelevant above")
    print("      xi ~ 1e15 where E_flat(5-50 nm) is decided -- V1b checks that.")
    gate("tail wp spread |A/B - 1|", abs(tA[0] / tB[0] - 1), 0.0, 0.10)

    print("V1b film-scattering systematic on |E_flat|: gamma_film (fit) vs")
    print("    gamma_bulk (rescaled so sigma_0 matches bulk DC resistivity).")
    print("    A real plate sits between the two; the effect is ONE-SIDED +.")
    sig_fit = 8.8541878128e-12 * (tA[0] / HBAR_EVS) ** 2 / (tA[1] / HBAR_EVS)
    g_bulk = tA[1] * sig_fit / SIGMA_DC_BULK
    print(f"      gamma_film = {tA[1]:.4f} eV -> gamma_bulk = {g_bulk:.4f} eV")
    for s in (5, 50):
        base = lifshitz_E_per_A(s * 1e-9, make_eps_fn(gA, e2A, tA))
        blk = lifshitz_E_per_A(s * 1e-9, make_eps_fn(gA, e2A, (tA[0], g_bulk)))
        d = blk / base - 1          # E more negative -> ratio > 1
        print(f"      s = {s:2g} nm   bulk-gamma raises |E| by {d*100:+.2f}%")
        gate(f"bulk-gamma delta at {s} nm (one-sided +)", d, 0.0, 0.06)

    print("V2  f-sum rule: n_eff -> Z = 77, and WHERE the deficit lives")
    for nm, (g, e, t) in (("A     ", (gA, e2A, tA)), ("B     ", (gB, e2B, tB)),
                          ("A+ren ", (gR, e2R, tR))):
        te = drude_tail_neff(g[0], t[0], t[1], hw1)
        ne = n_eff(g, e, hw1) + te
        row = "  ".join(f"{E:g}eV:{np.interp(E, g, ne):.1f}"
                        for E in (1., 10., 100., 1e3, 3e4))
        print(f"      {nm} {row}   (tail {te:.2f} e-)")
    teA = drude_tail_neff(gA[0], tA[0], tA[1], hw1)
    neA = n_eff(gA, e2A, hw1) + teA
    neR = n_eff(gR, e2R, hw1) + drude_tail_neff(gR[0], tR[0], tR[1], hw1)
    gate("n_eff(30 keV) / Z, raw spine A", neA[-1] / Z_IR, 0.82, 1.10)
    gate("n_eff(30 keV) / Z, renormalized", neR[-1] / Z_IR, 0.97, 1.03)
    # localization: measured band vs Henke over the same window
    hE, he2 = henke_eps2(str(DATA / "henke-ir.nff"), N_ATOM)
    mwin = (gA >= 10.2) & (gA <= 517.0)
    ne_meas = n_eff(gA[mwin], e2A[mwin], hw1)[-1]
    gh = gA[mwin]
    ne_henke = n_eff(gh, loglog_interp(gh, hE, he2), hw1)[-1]
    print(f"      10.2-517 eV window: measured {ne_meas:.1f} e- vs Henke-atomic "
          f"{ne_henke:.1f} e-  (ratio {ne_meas/ne_henke:.2f})")
    print("      -> the deficit is localized to the film-data band; consistent")
    print("         with sub-bulk film density. Renorm variant = upper bracket.")

    print("V3  real-axis KK closure vs measured eps1 (Schmitt-MS)")
    E_ms, _, e1_ms = load_nk(DATA / "schmitt-2022-ir-ms.txt")
    r = []
    for w in (0.5, 1.0, 2.0):
        pred = eps1_kk(w, gA, e2A, tA)[0]
        meas = np.interp(w, E_ms, e1_ms)
        r.append(pred / meas)
        print(f"      w={w:4.1f} eV   KK {pred:10.3f}   measured {meas:10.3f}"
              f"   ratio {pred/meas:.4f}")
    gate("max |KK eps1 / measured - 1|, 0.5-2 eV",
         np.abs(np.array(r) - 1).max(), 0.0, 0.15)

    print("V4  independent spine: B vs A on the imaginary axis")
    xg = np.geomspace(1e15, 1e18, 200)
    dev = np.abs(eps_ir_kk(xg, grid=gB, eps2=e2B, tail=tB)
                 / eps_ir_kk(xg, grid=gA, eps2=e2A, tail=tA) - 1)
    sp_c = abs(eps_ir_kk(XI_C, grid=gB, eps2=e2B, tail=tB)[0]
               / eps_ir_kk(XI_C, grid=gA, eps2=e2A, tail=tA)[0] - 1)
    print(f"      spread at xi_c = {sp_c*100:.1f}%   max over [1e15,1e18] = "
          f"{dev.max()*100:.1f}%")
    gate("spread at xi_c", sp_c, 0.0, 0.10)
    gate("max spread over xi in [1e15, 1e18]", dev.max(), 0.0, 0.25)

    print("V5  seams + Roberts 1986 cross-check")
    for (fa, Ea, ea), (fb, Eb, eb) in zip(brA[:-1], brA[1:]):
        Ej = np.sqrt(Ea[-1] * Eb[0])
        ratio = (loglog_interp(np.array([Ej]), Ea, ea)[0]
                 / loglog_interp(np.array([Ej]), Eb, eb)[0])
        gate(f"seam {fa.split('-')[0]}/{fb.split('-')[0]} at {Ej:.1f} eV",
             ratio, 0.5, 2.0)
    E_ro, e2_ro, _ = load_nk(DATA / "roberts-1986-ir.txt")
    for w in (2.0, 3.0, 4.0):
        va = loglog_interp(np.array([w]), gA, e2A)[0]
        vr = loglog_interp(np.array([w]), E_ro, e2_ro)[0]
        print(f"      eps2 at {w:.0f} eV: spine A {va:8.3f}   Roberts {vr:8.3f}"
              f"   ratio {va/vr:.3f}")

    print("V6  what carries eps - 1 at xi_c")
    kk = eps_ir_kk(XI_C, grid=gA, eps2=e2A, tail=tA)[0]
    drude_part = WP_RAD ** 2 / (XI_C * (XI_C + G_RAD))
    print(f"      KK {kk:.4f}   fit {eps_ir_fit(np.array([XI_C]))[0]:.4f}   "
          f"Drude term {drude_part:.4f} of eps-1 = {kk-1:.4f} "
          f"({100*drude_part/(kk-1):.0f}%)")
    gate("interband+core fraction of eps-1 at xi_c",
         1 - drude_part / (kk - 1), 0.60, 0.95)

    print("V7  closed-form fit vs the spine-A KK curve")
    xg = np.geomspace(1e13, 1e19, 600)
    rel = np.abs(eps_ir_fit(xg) / eps_ir_kk(xg, grid=gA, eps2=e2A, tail=tA) - 1)
    hi = xg >= 1e15
    gate("max rel error, xi in [1e13, 1e19]", rel.max(), 0.0, 0.025)
    gate("max rel error, xi >= 1e15 (the T1 band)", rel[hi].max(), 0.0, 0.006)

    print("V8  eps -> 1 as xi -> inf")
    gate("fit eps(i 1e20) - 1", eps_ir_fit(np.array([1e20]))[0] - 1, 0.0, 1e-3)

    print("V9  class-level physical anchors (no published Ir Casimir/Hamaker")
    print("    value exists -- these are plausibility gates, weaker than the")
    print("    Au V9, and are labelled as such)")
    from lifshitz_ref import lifshitz_E_per_A as EpA
    a_h = 12 * np.pi * 0.6e-9 ** 2 * abs(EpA(0.6e-9, eps_ir_fit))
    print(f"      A_H(Ir|vac|Ir) non-retarded = {a_h:.3e} J "
          f"(transition-metal class (2.5-6)e-19 J; Au reference 4.0e-19)")
    gate("A_H(Ir) inside the metal class band", a_h / 1e-19, 2.5, 6.0)
    r100 = EpA(100e-9, eps_ir_fit) / pec(100e-9)
    print(f"      rho_E(100 nm) = {r100:.3f} (Au = 0.55; must be < 1)")
    gate("rho_E(100 nm) between Au-class and PEC", r100, 0.45, 0.85)

    return gate.finish()


def refit(n_osc=4):
    from scipy.optimize import least_squares
    gA, e2A, tail, _ = build("A")
    wp, g = tail
    print(f"far-IR tail (Schmitt-MS film): wp = {wp:.6g} eV, gamma = {g:.6g} eV")
    xi = np.geomspace(1e13, 1e19, 700)
    tgt = eps_ixi(xi, gA, e2A, tail)
    wp_r, g_r = wp / HBAR_EVS, g / HBAR_EVS

    def model(p):
        n = len(p) // 2
        c, w = np.exp(p[:n]), np.exp(p[n:])
        return (1.0 + wp_r ** 2 / (xi * (xi + g_r))
                + np.sum(c[:, None] / (1.0 + (xi[None, :] / w[:, None]) ** 2),
                         axis=0))

    best = None
    for lo_seed in (5e13, 2e14, 1e15, 5e15):
        for amp in (0.3, 3.0, 30.0):
            p0 = np.concatenate([np.log(np.full(n_osc, amp)),
                                 np.log(np.geomspace(lo_seed, 3e17, n_osc))])
            try:
                r = least_squares(lambda p: model(p) / tgt - 1.0, p0,
                                  xtol=1e-14, ftol=1e-14, max_nfev=60000)
            except ValueError:
                continue
            e = np.abs(model(r.x) / tgt - 1).max()
            if best is None or e < best[0]:
                best = (e, r)
    r = best[1]
    c, w = np.exp(r.x[:n_osc]), np.exp(r.x[n_osc:])
    o = np.argsort(w)
    print(f"n_osc = {n_osc}   max rel err = {best[0]*100:.4f}%")
    print(f"WP_EV, G_EV = {wp:.6g}, {g:.6g}")
    print("IR_C = (" + ", ".join(f"{v:.6g}" for v in c[o]) + ")")
    print("IR_W = (" + ", ".join(f"{v:.6g}" for v in w[o]) + ")   # rad/s")
    print()
    print(scuff_material_block())


def table():
    gA, e2A, tA, _ = build("A")
    gB, e2B, tB, _ = build("B")
    gR, e2R, tR, _ = build("A", renorm=True)
    fnA, fnB, fnR = (make_eps_fn(gA, e2A, tA), make_eps_fn(gB, e2B, tB),
                     make_eps_fn(gR, e2R, tR))
    print(f"{'xi rad/s':>11} {'eV':>7} {'KK A':>8} {'KK B':>8} {'A+renorm':>9} "
          f"{'fit':>8} {'Au corr':>8}")
    for x in (1e14, 1e15, 3e15, 6e15, 1e16, 2e16, XI_C, 5e16, 1e17, 1e18):
        print(f"{x:11.2e} {x*HBAR_EVS:7.2f} {fnA(x):8.3f} {fnB(x):8.3f} "
              f"{fnR(x):9.3f} {eps_ir_fit(np.array([x]))[0]:8.3f} "
              f"{eps_au_fit(np.array([x]))[0]:8.3f}")

    print("\n|E_flat| (J/m^2) and ratio vs corrected Au")
    au_fn = lambda xi: eps_au_fit(np.asarray(xi, float))   # noqa: E731
    env_fn = lambda xi: np.maximum(eps_ir_fit(xi), au_fn(xi))  # noqa: E731
    maps = {"fit": e_flat_map(eps_ir_fit), "A": e_flat_map(fnA),
            "B": e_flat_map(fnB), "A+renorm": e_flat_map(fnR),
            "Au_corr": e_flat_map(au_fn), "env{AuIr}": e_flat_map(env_fn)}
    hdr = f"{'s nm':>6}" + "".join(f"{k:>12}" for k in maps)
    print(hdr)
    for s in GAPS_NM:
        print(f"{s:6g}" + "".join(f"{abs(maps[k][s]):12.4e}" for k in maps))
    print(f"{'ratio':>6}" + "".join(
        f"{maps[k][5]/maps['Au_corr'][5]:12.4f}" for k in maps) + "   (at 5 nm)")
    for s in GAPS_NM:
        row = f"  s={s:3g}: fit x{maps['fit'][s]/maps['Au_corr'][s]:.4f}  " \
              f"B x{maps['B'][s]/maps['Au_corr'][s]:.4f}  " \
              f"renorm x{maps['A+renorm'][s]/maps['Au_corr'][s]:.4f}  " \
              f"env x{maps['env{AuIr}'][s]/maps['Au_corr'][s]:.4f}"
        print(row)
    # where does Ir dominate the {Au_corr, Ir} envelope?
    xg = np.geomspace(1e13, 1e18, 2000)
    ir_wins = eps_ir_fit(xg) > au_fn(xg)
    cross = xg[np.where(np.diff(ir_wins.astype(int)))[0]]
    print("\nenvelope crossings eps_Ir = eps_Au_corr at xi =",
          ", ".join(f"{x:.3e}" for x in cross), "rad/s")
    print("(Ir dominates below the crossing; Au above. Si/SiO2 never dominate:",
          f"max eps_Si/env = "
          f"{np.max(eps_si(xg)/env_fn(xg)):.3f},",
          f"max eps_SiO2/env = {np.max(eps_sio2(xg)/env_fn(xg)):.3f})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--fit", action="store_true")
    ap.add_argument("--n-osc", type=int, default=4)
    ap.add_argument("--table", action="store_true")
    a = ap.parse_args()
    if a.fit:
        refit(a.n_osc)
    elif a.table:
        table()
    else:
        sys.exit(validate())
