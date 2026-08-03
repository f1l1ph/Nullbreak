#!/usr/bin/env python3
"""Primary-source Si eps(i xi) for T1: Kramers-Kronig from measured optical data.

WHY
---
`docs/t1-material-levers-plan.md` §6b caveat 1: the repo's Si model was
SCUFF-EM's `SiliconSlabs` example,

    eps(i xi) = 1.035 + (11.87 - 1.035) / (1 + (xi/6.6e15)^2),

a single-oscillator fit that saturates at **1.035**, not 1, as xi -> inf. That
violates the f-sum rule and it is used far above its fitted range at the
closest-approach characteristic frequency xi_c = c/(2 s_min) ~ 3e16 rad/s,
which is exactly where the §6b Si lever lives. This script replaces it with a
dispersion relation built from primary measured data.

METHOD
------
    eps(i xi) = 1 + (2/pi) INT_0^inf  w eps2(w) / (w^2 + xi^2) dw

with eps2(w) = 2 n k assembled from two primary sources:

  * 0.004 - 40 eV  D. Franta, A. Dubroka, C. Wang, A. Giglia, J. Vohanka,
                   P. Franta, I. Ohlidal, "Temperature-dependent dispersion
                   model of float zone crystalline silicon", Appl. Surf. Sci.
                   421, 405-419 (2017), doi:10.1016/j.apsusc.2017.02.021,
                   25 degC table. A KK-consistent, sum-rule-constrained
                   universal dispersion model fitted to combined ellipsometric
                   + spectrophotometric + synchrotron-VUV data on float-zone
                   (high-resistivity, hence no free-carrier term) c-Si.
                   Obtained from the refractiveindex.info database (CC0),
                   file `database/data/main/Si/nk/Franta-25C.yml`.
  * > 40 eV        B. L. Henke, E. M. Gullikson, J. C. Davis, "X-ray
                   interactions", At. Data Nucl. Data Tables 54, 181 (1993),
                   CXRO `sf/si.nff` atomic scattering factors, 10 eV - 30 keV.
                   eps2 = n_a r_e lambda^2 f2 / pi.

Franta is preferred wherever it exists: below ~30 eV the Henke atomic tables
ignore solid-state structure and overstate eps2 by up to 4x (see --validate).
The two agree to 2.5% at the 40 eV join, which is the seam validation.

Below 0.004 eV nothing is added: c-Si is non-polar, the multiphonon IR strength
is ~0.04 in eps, and the KK integral already reproduces eps(0) to 0.02% (see
--validate). Above 30 keV the tail is beyond the last core edge and negligible.

RESULT (the number that matters for §6b)
----------------------------------------
    eps_Si(i * 3e16 rad/s) = 1.608   [primary KK]   vs   1.535 [old model]

i.e. the old model was 4.5% LOW at xi_c, and 1.6-1.9% HIGH below 8e15.

Usage:
    python scripts/t1_si_eps_ixi.py --validate   # gated validation battery
    python scripts/t1_si_eps_ixi.py --fit        # refit the closed form
    python scripts/t1_si_eps_ixi.py --table      # eps(i xi) table
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "data" / "materials" / "si"

HBAR_EVS = 6.582119569e-16          # eV s
HC_EV_UM = 1.239841984              # eV um
R_E = 2.8179403262e-15              # classical electron radius, m
RHO_SI, M_SI = 2.329e3, 28.0855e-3  # kg/m^3, kg/mol
N_A = 6.02214076e23
N_ATOM = RHO_SI * N_A / M_SI        # Si atoms / m^3  = 4.9937e28
QE, M_E, EPS0, HBAR = 1.602176634e-19, 9.1093837015e-31, 8.8541878128e-12, 1.054571817e-34

JOIN_EV = 40.0                      # Franta -> Henke handover

# ---------------------------------------------------------------------------
# Closed-form 4-oscillator representation of the KK result (this script, --fit).
# Ninham-Parsegian form; tends to 1 as xi -> inf BY CONSTRUCTION.
#   eps(i xi) = 1 + sum_j C_j / (1 + (xi/w_j)^2)
# max relative error vs the KK curve: 0.029% over xi in [1e13, 1e18] rad/s.
# ---------------------------------------------------------------------------
SI_C = (7.24669, 3.25951, 0.159546, 0.0179006)
SI_W = (5.58631e15, 9.11400e15, 2.73281e16, 2.35820e17)   # rad/s


def eps_si_fit(xi):
    """Si eps(i xi), xi in rad/s. Closed-form fit to the primary KK curve."""
    xi = np.asarray(xi, dtype=float)
    out = np.ones_like(xi)
    for c, w in zip(SI_C, SI_W):
        out = out + c / (1.0 + (xi / w) ** 2)
    return out


def scuff_material_block() -> str:
    """SCUFF-EM MATERIAL block for the same model (real-frequency form)."""
    terms = " + ".join(f"c{j}/(1-(w/w{j})^2)" for j in range(1, len(SI_C) + 1))
    lines = [f"    c{j} = {c!r};  w{j} = {w:.6g};" for j, (c, w)
             in enumerate(zip(SI_C, SI_W), 1)]
    return ("MATERIAL SILICON\n"
            "    # 4-oscillator fit to KK(Franta 2017 + Henke 1993); eps->1.\n"
            + "\n".join(lines)
            + f"\n    Eps(w) = 1 + {terms};\nENDMATERIAL")


# ---------------------------------------------------------------------------
# Primary data -> eps2(w) -> KK
# ---------------------------------------------------------------------------
def load_eps2():
    """Return (E_eV, eps2) on a merged log grid, plus the two raw branches."""
    fr = np.loadtxt(DATA / "franta-2017-cSi-25C.txt")
    E_fr = HC_EV_UM / fr[:, 0]
    eps2_fr = 2 * fr[:, 1] * fr[:, 2]
    eps1_fr = fr[:, 1] ** 2 - fr[:, 2] ** 2
    o = np.argsort(E_fr)
    E_fr, eps2_fr, eps1_fr = E_fr[o], eps2_fr[o], eps1_fr[o]

    he = np.loadtxt(DATA / "henke-si.nff", skiprows=1)
    E_he = he[:, 0]
    lam_he = HC_EV_UM * 1e-6 / E_he
    eps2_he = N_ATOM * R_E * lam_he ** 2 * he[:, 2] / np.pi

    grid = np.unique(np.concatenate([
        np.geomspace(E_fr[0], JOIN_EV, 4000),
        np.geomspace(JOIN_EV, E_he[-1], 2000)]))
    eps2 = np.where(grid <= JOIN_EV,
                    np.interp(grid, E_fr, eps2_fr),
                    np.interp(grid, E_he, eps2_he))
    return grid, eps2, (E_fr, eps2_fr, eps1_fr), (E_he, eps2_he)


def eps_si_kk(xi_rad, grid=None, eps2=None):
    """Si eps(i xi) straight from the KK integral. xi in rad/s."""
    if grid is None:
        grid, eps2, _, _ = load_eps2()
    xi_eV = np.atleast_1d(np.asarray(xi_rad, dtype=float)) * HBAR_EVS
    integ = (grid ** 2 * eps2)[None, :] / (grid[None, :] ** 2 + xi_eV[:, None] ** 2)
    return 1.0 + (2 / np.pi) * np.trapezoid(integ, np.log(grid), axis=1)


def n_eff(grid, eps2):
    """Effective electron count per atom vs cutoff energy (f-sum rule)."""
    hwp1 = HBAR * np.sqrt(QE ** 2 * N_ATOM / (EPS0 * M_E)) / QE   # 1 e-/atom, eV
    cum = np.concatenate([[0.0], np.cumsum(
        0.5 * (grid[1:] ** 2 * eps2[1:] + grid[:-1] ** 2 * eps2[:-1])
        * np.diff(np.log(grid)))])
    return (2 / np.pi) * cum / hwp1 ** 2, hwp1


# ---------------------------------------------------------------------------
def validate() -> int:
    """Gated validation battery. Returns process exit code."""
    grid, eps2, (E_fr, eps2_fr, eps1_fr), (E_he, eps2_he) = load_eps2()
    ne, hwp1 = n_eff(grid, eps2)
    fails = []

    def gate(name, value, lo, hi, unit=""):
        ok = lo <= value <= hi
        print(f"  [{'PASS' if ok else 'FAIL'}] {name:<46s} "
              f"{value:12.5f}{unit}  (want {lo} .. {hi})")
        if not ok:
            fails.append(name)

    print("V1  KK self-consistency: eps(i xi -> 0) vs the model's own eps1(w->0)")
    e0_kk = eps_si_kk(0.0, grid, eps2)[0]
    print(f"      KK eps(0) = {e0_kk:.5f} ; Franta eps1(4 meV) = {eps1_fr[0]:.5f}")
    gate("eps(0) vs Franta eps1 at 4 meV, ratio", e0_kk / eps1_fr[0], 0.995, 1.005)
    gate("eps(0) vs literature c-Si 11.7", e0_kk, 11.55, 11.85)

    print("V2  f-sum rule: n_eff(E) -> Z = 14 electrons/atom")
    print(f"      hbar*w_p(1 e-/atom) = {hwp1:.4f} eV")
    for E in (20.0, 40.0, 1000.0, 30000.0):
        print(f"      n_eff({E:8.0f} eV) = {np.interp(E, grid, ne):7.3f}")
    gate("n_eff(30 keV) vs Z=14", np.interp(3e4, grid, ne), 13.5, 14.6)
    gate("valence plasmon hbar*w_p(4 e-), eV", 2 * hwp1, 16.2, 17.2, " eV")

    print("V3  seam: Franta vs Henke eps2 at the 40 eV handover")
    for E in (10.0, 20.0, 40.0):
        a, b = np.interp(E, E_fr, eps2_fr), np.interp(E, E_he, eps2_he)
        print(f"      E={E:5.1f} eV   Franta {a:8.4f}   Henke {b:8.4f}   ratio {a/b:6.3f}")
    a, b = np.interp(39.9, E_fr, eps2_fr), np.interp(39.9, E_he, eps2_he)
    gate("Franta/Henke eps2 ratio at the join", a / b, 0.90, 1.10)

    print("V4  independent source: Klimchitskaya-Mostepanenko analytic approx")
    print("      eps = 1.035 + 10.73/(1+(xi/6.6e15)^2), from Palik-based KK of")
    print("      rho=1000 Ohm.cm Si; stated valid only over the Matsubara range")
    print("      of micron-scale Casimir experiments (xi <~ 1e16 rad/s).")
    xg = np.geomspace(1e13, 1e16, 300)
    dev = np.abs(eps_si_kk(xg, grid, eps2) / (1.035 + 10.73 / (1 + (xg / 6.6e15) ** 2)) - 1)
    gate("max |KK/K-M - 1| on xi <= 1e16", dev.max(), 0.0, 0.05)

    print("V5  closed-form fit vs the KK curve, xi in [1e13, 1e18] rad/s")
    xg = np.geomspace(1e13, 1e18, 600)
    rel = np.abs(eps_si_fit(xg) / eps_si_kk(xg, grid, eps2) - 1)
    gate("max relative error of the 4-oscillator fit", rel.max(), 0.0, 0.01)
    gate("fit eps(0) = 1 + sum C_j", 1 + sum(SI_C), 11.55, 11.85)

    print("V6  the property that failed before: eps -> 1 as xi -> inf")
    for x in (1e17, 1e18, 1e19):
        print(f"      fit eps(i {x:.0e}) = {eps_si_fit(np.array([x]))[0]:.6f}")
    gate("fit eps(i 1e19) - 1", eps_si_fit(np.array([1e19]))[0] - 1, 0.0, 1e-3)
    print("      (old SCUFF SiliconSlabs model saturates at 1.035000)")

    print("V7  the §6b operating point: xi_c = c/(2 s_min) at s_min = 5 nm")
    xic = 2.998e8 / (2 * 5e-9)
    kk = eps_si_kk(xic, grid, eps2)[0]
    old = 1.035 + (11.87 - 1.035) / (1 + (xic / 6.6e15) ** 2)
    print(f"      xi_c = {xic:.4e} rad/s ({xic*HBAR_EVS:.2f} eV)")
    print(f"      KK {kk:.4f}   fit {eps_si_fit(np.array([xic]))[0]:.4f}   "
          f"old {old:.4f}   (old is {100*(old/kk-1):+.2f}%)")

    print()
    if fails:
        print(f"VALIDATION FAILED: {len(fails)} gate(s): {', '.join(fails)}")
        return 1
    print("VALIDATION PASSED: all gates green.")
    return 0


def refit(n_osc=4, seed_from_current=True):
    from scipy.optimize import least_squares
    grid, eps2, _, _ = load_eps2()
    xi = np.geomspace(1e13, 1e18, 600)
    tgt = eps_si_kk(xi, grid, eps2)

    def model(p):
        n = len(p) // 2
        c, w = np.exp(p[:n]), np.exp(p[n:])
        return 1.0 + np.sum(c[:, None] / (1.0 + (xi[None, :] / w[:, None]) ** 2), axis=0)

    if seed_from_current and n_osc == len(SI_C):
        p0 = np.concatenate([np.log(SI_C), np.log(SI_W)])
    else:
        p0 = np.concatenate([np.log(np.full(n_osc, 10.7 / n_osc)),
                             np.log(np.geomspace(4e15, 2e17, n_osc))])
    r = least_squares(lambda p: model(p) / tgt - 1.0, p0,
                      xtol=1e-14, ftol=1e-14, max_nfev=50000)
    c, w = np.exp(r.x[:n_osc]), np.exp(r.x[n_osc:])
    o = np.argsort(w)
    c, w = c[o], w[o]
    print(f"n_osc = {n_osc}   max rel err = {np.abs(model(r.x)/tgt - 1).max()*100:.4f}%"
          f"   eps(0) = {1+c.sum():.5f}")
    print("SI_C = (" + ", ".join(f"{v:.6g}" for v in c) + ")")
    print("SI_W = (" + ", ".join(f"{v:.6g}" for v in w) + ")   # rad/s")
    print()
    print(scuff_material_block())


def table():
    grid, eps2, _, _ = load_eps2()
    print(f"{'xi [rad/s]':>12} {'hbar xi [eV]':>13} {'eps KK':>10} {'eps fit':>10} "
          f"{'eps old':>10} {'old err':>9}")
    for x in (1e13, 1e14, 1e15, 3e15, 6.6e15, 1e16, 2e16, 3e16,
              5e16, 1e17, 3e17, 1e18):
        kk = eps_si_kk(x, grid, eps2)[0]
        old = 1.035 + (11.87 - 1.035) / (1 + (x / 6.6e15) ** 2)
        print(f"{x:12.2e} {x*HBAR_EVS:13.4f} {kk:10.4f} "
              f"{eps_si_fit(np.array([x]))[0]:10.4f} {old:10.4f} "
              f"{100*(old/kk-1):+8.2f}%")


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
