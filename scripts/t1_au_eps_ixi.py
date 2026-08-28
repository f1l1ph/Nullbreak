#!/usr/bin/env python3
"""Primary-source Au eps(i xi) for T1: Kramers-Kronig from measured optical data.

WHY
---
`docs/t1-si-dielectric-reference.md` §6 flagged that `eps_au` had never been
audited. It was a **pure Drude model**

    eps(i xi) = 1 + wp^2 / (xi (xi + gamma)),   wp = 1.37e16, gamma = 5.32e13

with no interband term at all. Gold's 5d -> 6s interband absorption switches on
at 2.4 eV and dominates the polarizability above ~4 eV, so at the T1
closest-approach frequency xi_c = c/(2 s_min) = 3.0e16 rad/s (19.7 eV) the
Drude form retains only ~13% of the true eps - 1. It passes the f-sum rule
trivially and vacuously: a Drude term carries exactly one electron per atom,
where gold has 79.

This script rebuilds eps(i xi) from measured data and quantifies the damage.

METHOD
------
eps2(w) = 2 n k, assembled on a log grid:

  * w < 0.05 eV     analytic Drude tail, (wp, gamma) fitted to Ordal 1987
                    far-infrared data. Below 5 meV no measured n,k exists and
                    the free-carrier form is exact to the accuracy of the DC
                    conductivity.
  * 0.05 - 4.13 eV  Olmon et al. 2012 template-stripped gold. Template-stripped
                    is the smooth-film sample class a Casimir plate would be.
  * 4.13 - 40 eV    Hagemann et al. 1975 (the only wide-range compilation that
                    covers the VUV).
  * 40 eV - 30 keV  Henke et al. 1993 atomic scattering factors.
  * > 30 keV        Hagemann again, to 150 keV — needed to cross the Au K edge
                    at 80.7 keV and close the electron count.

A second, fully independent assembly ("Hagemann spine", Hagemann everywhere
below 40 eV) is carried throughout as the source-spread estimate; the two agree
to 2.2% at xi_c.

ALL interpolation is log-log. Linear-in-eps2 interpolation across the sparse
1975 Hagemann far-IR grid inflates the Drude tail so badly that the f-sum rule
reports 2.5 conduction electrons per atom instead of 1 — see `--validate` V2.

RESULT (the number that matters)
--------------------------------
    eps_Au(i * 3e16 rad/s) = 2.63   [primary KK]   vs   1.21 [pure Drude]

and |E_flat,Au| at a 5 nm gap rises by a factor **1.94**.

Usage:
    python scripts/t1_au_eps_ixi.py --validate   # gated validation battery
    python scripts/t1_au_eps_ixi.py --fit        # refit the closed form
    python scripts/t1_au_eps_ixi.py --table      # eps(i xi) table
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

DATA = Path(__file__).resolve().parents[1] / "data" / "materials" / "au"

RHO_AU, M_AU = 19.30e3, 196.966570e-3        # kg/m^3, kg/mol
N_ATOM = RHO_AU * N_A / M_AU                 # 5.9009e28 Au atoms / m^3
Z_AU = 79

XI_C = 2.998e8 / (2 * 5e-9)                  # 2.998e16 rad/s, the s_min = 5 nm point

# Far-infrared Drude parameters, fitted to Ordal 1987 below 0.06 eV by --fit.
WP_EV, G_EV = 8.75394, 0.0393149
WP_RAD, G_RAD = WP_EV / HBAR_EVS, G_EV / HBAR_EVS

SPLICE, JOIN_VUV, JOIN_X, JOIN_HI = 0.05, 4.13, 40.0, 3.0e4   # eV

# ---------------------------------------------------------------------------
# Closed-form Drude + 3-oscillator representation of the KK result (--fit).
#   eps(i xi) = 1 + wp^2/(xi (xi + gamma)) + sum_j C_j / (1 + (xi/w_j)^2)
# Max relative error vs the KK curve: 1.95%, and that maximum sits at
# xi ~ 1.4e14 rad/s (0.09 eV) — it is the Ordal/Olmon far-IR source seam, not a
# deficiency of the functional form (a 4th, 5th, 6th oscillator does not reduce
# it; they optimise to zero strength). Over xi >= 1e15 rad/s, the band that
# decides everything at 5-50 nm gaps, the fit is within 0.32%.
#
# The three oscillators land where gold's absorption actually is:
#   4.24 eV   5d -> 6s interband (onset 2.4 eV, peak ~4 eV)
#   17.4 eV   5p / O-shell
#   73.4 eV   4f core (the Au N6,7 edges are at 84 eV)
# ---------------------------------------------------------------------------
AU_C = (4.67923, 2.25174, 0.230655)
AU_W = (6.44947e15, 2.64847e16, 1.11510e17)                  # rad/s


def eps_au_fit(xi):
    """Au eps(i xi), xi in rad/s. Closed-form fit to the primary KK curve."""
    xi = np.asarray(xi, dtype=float)
    out = 1.0 + WP_RAD ** 2 / (xi * (xi + G_RAD))
    for c, w in zip(AU_C, AU_W):
        out = out + c / (1.0 + (xi / w) ** 2)
    return out


def eps_au_drude(xi):
    """The superseded pure-Drude model, for comparison."""
    return 1 + 1.37e16 ** 2 / (xi * (xi + 5.32e13))


def scuff_material_block() -> str:
    """SCUFF-EM MATERIAL block for the same model (real-frequency form)."""
    lines = [f"    c{j} = {c!r};  w{j} = {w:.6g};"
             for j, (c, w) in enumerate(zip(AU_C, AU_W), 1)]
    terms = " + ".join(f"c{j}/(1-(w/w{j})^2)" for j in range(1, len(AU_C) + 1))
    return ("MATERIAL GOLD\n"
            "    # Drude + 4 oscillators; KK(Ordal 1987 + Olmon 2012 +\n"
            "    # Hagemann 1975 + Henke 1993). Interband strength included.\n"
            f"    wp = {WP_RAD:.6g};  gamma = {G_RAD:.6g};\n"
            + "\n".join(lines)
            + f"\n    Eps(w) = 1 - wp^2/(w*(w+i*gamma)) + {terms};\nENDMATERIAL")


# ---------------------------------------------------------------------------
# Primary data -> eps2(w)
# ---------------------------------------------------------------------------
def load_sources():
    hg = load_nk(DATA / "hagemann-1975-au.txt")
    ol = load_nk(DATA / "olmon-2012-au-ts.txt")
    orr = load_nk(DATA / "ordal-1987-au.txt")
    we = load_nk(DATA / "werner-2009-au.txt")
    hk = henke_eps2(str(DATA / "henke-au.nff"), N_ATOM)
    return hg, ol, orr, we, hk


def build(spine="olmon"):
    """Assemble eps2 on a log grid. spine='olmon' is primary; 'hagemann' is the
    independent cross-assembly."""
    (E_hg, e2_hg, _), (E_ol, e2_ol, _), _, _, (E_hk, e2_hk) = load_sources()
    grid = np.unique(np.concatenate([
        np.geomspace(SPLICE, JOIN_VUV, 2000),
        np.geomspace(JOIN_VUV, JOIN_X, 1000),
        np.geomspace(JOIN_X, JOIN_HI, 1500),
        np.geomspace(JOIN_HI, E_hg[-1], 300)]))
    out = loglog_interp(grid, E_hg, e2_hg)
    if spine == "olmon":
        m = grid <= JOIN_VUV
        out[m] = loglog_interp(grid[m], E_ol, e2_ol)
    m = (grid > JOIN_X) & (grid <= JOIN_HI)
    out[m] = loglog_interp(grid[m], E_hk, e2_hk)
    return grid, out


def eps_au_kk(xi_rad, spine="olmon", grid=None, eps2=None):
    """Au eps(i xi) straight from the KK integral. xi in rad/s."""
    if grid is None:
        grid, eps2 = build(spine)
    return eps_ixi(xi_rad, grid, eps2, (WP_EV, G_EV))


# ---------------------------------------------------------------------------
def validate() -> int:
    """Gated validation battery. Returns process exit code."""
    (E_hg, e2_hg, e1_hg), (E_ol, e2_ol, e1_ol), (E_or, e2_or, _), \
        (E_we, e2_we, _), (E_hk, e2_hk) = load_sources()
    g_ol, e_ol = build("olmon")
    g_hg, e_hg = build("hagemann")
    hw1 = hwp1(N_ATOM)
    tail_e = drude_tail_neff(SPLICE, WP_EV, G_EV, hw1)
    gate = Gates()

    print("V1  far-IR Drude closure: does the fitted tail match measured data?")
    print(f"      wp = {WP_EV:.4f} eV ({WP_RAD:.4e} rad/s), "
          f"gamma = {G_EV:.5f} eV ({G_RAD:.4e} rad/s)")
    print(f"      hbar*wp(1 e-/atom, from density) = {hw1:.4f} eV "
          f"<- the 6s conduction electron")
    lo = E_or < 0.06
    dr = WP_EV ** 2 * G_EV / (E_or[lo] * (E_or[lo] ** 2 + G_EV ** 2))
    for E, a, b in zip(E_or[lo][::4], e2_or[lo][::4], dr[::4]):
        print(f"      E={E:8.5f} eV   Ordal eps2 {a:11.4e}   Drude {b:11.4e}"
              f"   ratio {a/b:6.3f}")
    gate("max |Ordal/Drude - 1| below 0.06 eV", np.abs(e2_or[lo] / dr - 1).max(),
         0.0, 0.15)
    gate("fitted wp vs the 1 e-/atom sum-rule value", WP_EV / hw1, 0.94, 1.06)

    print("V2  f-sum rule: n_eff(E) -> Z = 79 electrons/atom")
    print(f"      Drude tail below {SPLICE} eV carries {tail_e:.4f} e-/atom")
    for nm, (g, e) in (("olmon  ", (g_ol, e_ol)), ("hagemann", (g_hg, e_hg))):
        ne = n_eff(g, e, hw1) + tail_e
        row = "  ".join(f"{E:g}eV:{np.interp(E, g, ne):.2f}"
                        for E in (1., 10., 100., 1e4, 1.5e5))
        print(f"      {nm}  {row}")
    ne_ol = n_eff(g_ol, e_ol, hw1) + tail_e
    gate("n_eff(150 keV) vs Z=79 [olmon spine]",
         np.interp(1.5e5, g_ol, ne_ol), 75.0, 83.0)
    gate("n_eff(2 eV) vs 1 conduction e-/atom",
         np.interp(2.0, g_ol, ne_ol), 0.85, 1.15)
    print("      (the 2 eV gate is the interpolation guard: linear-in-eps2")
    print("       interpolation of the sparse far-IR grid reports ~2.5 here)")

    print("V3  KK closure on the real axis: eps1(w) rebuilt from eps2 alone")
    for w in (0.3, 0.5, 1.0, 2.0):
        pred = eps1_kk(w, g_ol, e_ol, (WP_EV, G_EV))[0]
        meas = np.interp(w, E_ol, e1_ol)
        print(f"      w={w:5.2f} eV   KK {pred:11.4f}   measured {meas:11.4f}"
              f"   ratio {pred/meas:7.4f}")
    r = np.array([eps1_kk(w, g_ol, e_ol, (WP_EV, G_EV))[0]
                  / np.interp(w, E_ol, e1_ol) for w in (0.3, 0.5, 1.0)])
    gate("max |KK eps1 / measured - 1|, 0.3-1 eV", np.abs(r - 1).max(), 0.0, 0.12)
    print("      (a metal has no eps(0) to close on — |eps1| ~ wp^2/w^2 diverges;")
    print("       this finite-w closure is the metallic analogue of the Si V1)")

    print("V4  independent assembly: Hagemann spine vs Olmon spine")
    xg = np.geomspace(1e15, 1e18, 200)
    dev = np.abs(eps_au_kk(xg, grid=g_hg, eps2=e_hg)
                 / eps_au_kk(xg, grid=g_ol, eps2=e_ol) - 1)
    print(f"      spread at xi_c = {abs(eps_au_kk(XI_C, grid=g_hg, eps2=e_hg)[0] / eps_au_kk(XI_C, grid=g_ol, eps2=e_ol)[0] - 1)*100:.1f}%")
    gate("max spread over xi in [1e15, 1e18]", dev.max(), 0.0, 0.25)

    print("V5  seams: independent sources where the branches meet")
    for E in (2.0, 4.13, 10.0, 40.0, 200.0, 1000.0):
        vals = []
        for nm, (Es, e2s) in (("Olmon", (E_ol, e2_ol)), ("Hagem", (E_hg, e2_hg)),
                              ("Werner", (E_we, e2_we)), ("Henke", (E_hk, e2_hk))):
            v = (np.interp(E, Es, e2s) if Es[0] <= E <= Es[-1] else np.nan)
            vals.append(f"{nm} {v:9.4g}")
        print(f"      E={E:7.2f} eV   " + "   ".join(vals))
    a = np.interp(40.0, E_hg, e2_hg) / np.interp(40.0, E_hk, e2_hk)
    gate("Hagemann/Henke eps2 ratio at the 40 eV join", a, 0.70, 1.40)

    print("V6  the UV oscillator question: what carries eps - 1 at xi_c?")
    kk = eps_au_kk(XI_C, grid=g_ol, eps2=e_ol)[0]
    dr = eps_au_drude(XI_C)
    drude_part = WP_RAD ** 2 / (XI_C * (XI_C + G_RAD))
    print(f"      xi_c = {XI_C:.4e} rad/s ({XI_C*HBAR_EVS:.2f} eV)")
    print(f"      KK {kk:.4f}   fit {eps_au_fit(np.array([XI_C]))[0]:.4f}   "
          f"pure Drude {dr:.4f}")
    print(f"      Drude term contributes {drude_part:.4f} of eps - 1 = "
          f"{kk-1:.4f}  ->  {100*drude_part/(kk-1):.1f}%")
    print(f"      i.e. {100*(1-drude_part/(kk-1)):.1f}% of the polarizability at")
    print("      xi_c is interband + core, and the old model had NONE of it.")
    gate("fraction of eps-1 at xi_c that Drude misses",
         1 - drude_part / (kk - 1), 0.80, 0.95)
    gate("pure Drude eps(i xi_c) / KK", dr / kk, 0.0, 0.60)

    print("V7  closed-form fit vs the KK curve")
    xg = np.geomspace(1e13, 1e19, 600)
    rel = np.abs(eps_au_fit(xg) / eps_au_kk(xg, grid=g_ol, eps2=e_ol) - 1)
    hi = xg >= 1e15
    gate("max rel error of the fit, xi in [1e13, 1e19]", rel.max(), 0.0, 0.025)
    gate("max rel error of the fit, xi >= 1e15 (the T1 band)",
         rel[hi].max(), 0.0, 0.005)
    print(f"      the [1e13,1e19] maximum sits at xi = "
          f"{xg[np.argmax(rel)]:.2e} rad/s — the Ordal/Olmon far-IR seam,")
    print("      not a failure of the functional form (extra oscillators")
    print("      optimise to zero strength). Irrelevant above 1 um gaps.")

    print("V8  eps -> 1 as xi -> inf (f-sum rule, asymptotic form)")
    for x in (1e18, 1e19, 1e20):
        print(f"      fit eps(i {x:.0e}) - 1 = "
              f"{eps_au_fit(np.array([x]))[0] - 1:.3e}")
    gate("fit eps(i 1e20) - 1", eps_au_fit(np.array([1e20]))[0] - 1, 0.0, 1e-3)

    print("V9  independent physical anchors: Hamaker constant and the")
    print("    Casimir reduction factor, both against published values")
    a_h, a_old = hamaker(), hamaker(eps_au_drude)
    print(f"      A_H(Au|vac|Au), non-retarded  = {a_h:.4e} J")
    print(f"        Tolias arXiv:2003.00571 Table II, full spectral method:")
    print(f"        4.018e-19 J. Literature spread (3.0-4.5)e-19.")
    print(f"      the superseded pure-Drude model gives {a_old:.4e} J "
          f"({a_old/4.018e-19:.2f}x the published value)")
    gate("A_H(Au) / Tolias 2020 full-spectral value", a_h / 4.018e-19, 0.90, 1.12)

    rho = reduction_factors()
    print("      Casimir ENERGY reduction factor vs an ideal metal:")
    print("        gap      this work   Lambrecht-Reynaud 2000 (Eq. 20)")
    for gnm, lr in ((100, 0.55), (500, 0.85), (3000, 0.97)):
        print(f"        {gnm:5g} nm    {rho[gnm]:.3f}       {lr:.2f}")
    gate("rho_E(100 nm) vs Lambrecht-Reynaud 0.55", rho[100], 0.52, 0.58)
    gate("rho_E(500 nm) vs Lambrecht-Reynaud 0.85", rho[500], 0.81, 0.89)
    gate("rho_E(3 um) vs Lambrecht-Reynaud 0.97", rho[3000], 0.94, 1.00)

    return gate.finish()


def hamaker(eps_fn=None, d=0.6e-9):
    """Non-retarded Hamaker constant A_H = 12 pi d^2 |E/A|, evaluated at a gap
    small enough that retardation is negligible (0.6 nm; the value has
    converged to 4 s.f. by 1 nm). Not a physical gap — a limit probe."""
    from lifshitz_ref import lifshitz_E_per_A
    return 12 * np.pi * d ** 2 * abs(lifshitz_E_per_A(d, eps_fn or eps_au_fit))


def reduction_factors(gaps=(100, 500, 3000)):
    """Casimir ENERGY reduction factor |E_Au| / |E_PEC| vs gap in nm."""
    from lifshitz_ref import lifshitz_E_per_A, pec
    return {g: lifshitz_E_per_A(g * 1e-9, eps_au_fit) / pec(g * 1e-9)
            for g in gaps}


def refit(n_osc=4):
    """Refit (wp, gamma) to Ordal and the oscillators to the mean KK curve."""
    from scipy.optimize import least_squares
    _, _, (E_or, e2_or, _), _, _ = load_sources()
    lo = E_or < 0.06
    r0 = least_squares(
        lambda p: np.log(p[0] ** 2 * p[1]
                         / (E_or[lo] * (E_or[lo] ** 2 + p[1] ** 2)) / e2_or[lo]),
        [9.0, 0.035])
    wp, g = r0.x
    print(f"far-IR Drude fit to Ordal 1987: wp = {wp:.6g} eV, gamma = {g:.6g} eV"
          f"   (max resid {np.abs(np.exp(r0.fun) - 1).max()*100:.1f}%)")

    g_ol, e_ol = build("olmon")
    xi = np.geomspace(1e13, 1e19, 700)
    tgt = eps_ixi(xi, g_ol, e_ol, (wp, g))     # the primary spine, not the mean
    wp_r, g_r = wp / HBAR_EVS, g / HBAR_EVS

    def model(p):
        n = len(p) // 2
        c, w = np.exp(p[:n]), np.exp(p[n:])
        return (1.0 + wp_r ** 2 / (xi * (xi + g_r))
                + np.sum(c[:, None] / (1.0 + (xi[None, :] / w[:, None]) ** 2), axis=0))

    # multi-start: a single seed lands in a local minimum that leaves the
    # 1e14-1e15 shoulder (where Au departs from Drude) unmodelled at ~2%.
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
    print(f"n_osc = {n_osc}   max rel err = "
          f"{np.abs(model(r.x)/tgt - 1).max()*100:.4f}%")
    print(f"WP_EV, G_EV = {wp:.6g}, {g:.6g}")
    print("AU_C = (" + ", ".join(f"{v:.6g}" for v in c[o]) + ")")
    print("AU_W = (" + ", ".join(f"{v:.6g}" for v in w[o]) + ")   # rad/s")
    print()
    print(scuff_material_block())


def table():
    g_ol, e_ol = build("olmon")
    g_hg, e_hg = build("hagemann")
    print(f"{'xi [rad/s]':>12} {'hbar xi [eV]':>13} {'KK olmon':>10} "
          f"{'KK hagem':>10} {'fit':>10} {'pure Drude':>11} {'Drude err':>10}")
    for x in (1e13, 1e14, 3e14, 1e15, 3e15, 6.6e15, 1e16, 2e16, 3e16,
              5e16, 1e17, 3e17, 1e18):
        a = eps_au_kk(x, grid=g_ol, eps2=e_ol)[0]
        b = eps_au_kk(x, grid=g_hg, eps2=e_hg)[0]
        d = eps_au_drude(x)
        print(f"{x:12.2e} {x*HBAR_EVS:13.4f} {a:10.4f} {b:10.4f} "
              f"{eps_au_fit(np.array([x]))[0]:10.4f} {d:11.4f} "
              f"{100*(d/a - 1):+9.2f}%")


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
