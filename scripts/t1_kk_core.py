#!/usr/bin/env python3
"""Shared Kramers-Kronig machinery for the T1 eps(i xi) material references.

Used by `t1_au_eps_ixi.py` and `t1_sio2_eps_ixi.py`. The Si reference
(`t1_si_eps_ixi.py`, 2026-08-03) predates this module and carries its own
copies; the formulas are identical.

    eps(i xi) = 1 + (2/pi) INT_0^inf  w eps2(w) / (w^2 + xi^2) dw
    eps1(w)   = 1 + (2/pi) P INT_0^inf  w' eps2(w') / (w'^2 - w^2) dw'
    n_eff(w)  = (2/pi) / wp1^2  INT_0^w  w' eps2(w') dw'      (f-sum rule)

Energies are in eV throughout; `xi` arguments to `eps_ixi` are in rad/s.
"""
from __future__ import annotations

import numpy as np

HC_EV_UM = 1.239841984              # eV um
HBAR_EVS = 6.582119569e-16          # eV s
R_E = 2.8179403262e-15              # classical electron radius, m
N_A = 6.02214076e23
QE, M_E, EPS0, HBAR = (1.602176634e-19, 9.1093837015e-31,
                       8.8541878128e-12, 1.054571817e-34)


# --------------------------------------------------------------- data loading
def load_nk(path):
    """Read a 3-column `wavelength [um] n k` table -> (E_eV, eps2, eps1), E-sorted."""
    d = np.loadtxt(path)
    E = HC_EV_UM / d[:, 0]
    eps2 = 2 * d[:, 1] * d[:, 2]
    eps1 = d[:, 1] ** 2 - d[:, 2] ** 2
    o = np.argsort(E)
    return E[o], eps2[o], eps1[o]


def henke_eps2(paths, n_unit, weights=None):
    """eps2 from Henke atomic scattering factors f2.

    eps2 = n_a r_e lambda^2 f2 / pi, with f2 summed over the formula unit
    (`paths` one file per element, `weights` its stoichiometric count).
    `n_unit` is formula units per m^3.
    """
    paths = [paths] if isinstance(paths, (str, bytes)) else list(paths)
    weights = weights if weights is not None else [1.0] * len(paths)
    E = np.loadtxt(paths[0], skiprows=1)[:, 0]
    f2 = np.zeros_like(E)
    for p, w in zip(paths, weights):
        t = np.loadtxt(p, skiprows=1)
        f2 = f2 + w * np.interp(E, t[:, 0], t[:, 2])
    lam = HC_EV_UM * 1e-6 / E
    return E, n_unit * R_E * lam ** 2 * f2 / np.pi


def loglog_interp(x, xp, fp):
    """Interpolate a positive quantity in log-log.

    Mandatory for anything with a Drude or X-ray tail: those branches are steep
    power laws sampled on coarse log grids, and linear-in-eps2 interpolation
    across them overestimates by factors of ~2 (this is exactly the artefact
    that made the 1975 Hagemann Au branch look like it carried 2.5 conduction
    electrons per atom instead of 1).
    """
    ok = fp > 0
    return np.exp(np.interp(np.log(x), np.log(xp[ok]), np.log(fp[ok])))


# ------------------------------------------------------------------ sum rules
def hwp1(n_unit):
    """hbar * plasma frequency for one electron per formula unit, eV."""
    return HBAR * np.sqrt(QE ** 2 * n_unit / (EPS0 * M_E)) / QE


def n_eff(grid, eps2, hw1):
    """Cumulative effective electron count per formula unit vs cutoff energy."""
    cum = np.concatenate([[0.0], np.cumsum(
        0.5 * (grid[1:] ** 2 * eps2[1:] + grid[:-1] ** 2 * eps2[:-1])
        * np.diff(np.log(grid)))])
    return (2 / np.pi) * cum / hw1 ** 2


def drude_tail_neff(w0, wp, g, hw1):
    """Electron count carried by an analytic Drude tail below w0."""
    return (2 / np.pi) * wp ** 2 * np.arctan(w0 / g) / hw1 ** 2


# ---------------------------------------------------------------- Drude tails
def drude_tail_ixi(xi_eV, w0, wp, g):
    """(2/pi) INT_0^w0 w eps2_Drude(w) / (w^2 + xi^2) dw, in closed form.

    eps2_Drude = wp^2 g / (w (w^2 + g^2)), so the integral is
        (2 wp^2 g / pi) [arctan(w0/g)/g - arctan(w0/xi)/xi] / (xi^2 - g^2),
    with the removable xi -> g singularity replaced by its limit.
    """
    xi = np.atleast_1d(np.asarray(xi_eV, float))
    if np.any(xi <= 0):
        raise ValueError("the Drude tail diverges as xi -> 0; pass xi > 0")
    near = np.abs(xi - g) < 1e-6 * g
    x = np.where(near, 2.0 * g, xi)                       # dummy, masked below
    t = (np.arctan(w0 / g) / g - np.arctan(w0 / x) / x) / (x ** 2 - g ** 2)
    t0 = 0.5 * np.arctan(w0 / g) / g ** 3 + 0.5 * w0 / (g ** 2 * (g ** 2 + w0 ** 2))
    return (2 * wp ** 2 * g / np.pi) * np.where(near, t0, t)


def drude_tail_eps1(w_eV, w0, wp, g):
    """(2/pi) P INT_0^w0 w' eps2_Drude(w') / (w'^2 - w^2) dw', for w > w0."""
    w = np.atleast_1d(np.asarray(w_eV, float))
    if np.any(w <= w0):
        raise ValueError("the real-axis Drude tail needs w > w0")
    return -(2 * wp ** 2 * g / np.pi) / (w ** 2 + g ** 2) * (
        np.arctan(w0 / g) / g + np.arctanh(w0 / w) / w)


# ------------------------------------------------------------------ transforms
def eps_ixi(xi_rad, grid, eps2, tail=None):
    """eps(i xi) from a tabulated eps2 grid; `tail` = (wp, gamma) in eV."""
    xi = np.atleast_1d(np.asarray(xi_rad, float)) * HBAR_EVS
    integ = (grid ** 2 * eps2)[None, :] / (grid[None, :] ** 2 + xi[:, None] ** 2)
    out = 1.0 + (2 / np.pi) * np.trapezoid(integ, np.log(grid), axis=1)
    if tail is not None:
        out = out + drude_tail_ixi(xi, grid[0], *tail)
    return out


def eps1_kk(w_eV, grid, eps2, tail=None):
    """Real-axis KK closure: eps1(w) reconstructed from eps2 alone.

    Subtracted principal value,
        P INT [w' eps2(w') - w eps2(w)] / (w'^2 - w^2) dw'
          + w eps2(w) P INT dw' / (w'^2 - w^2),
    the first integrand being regular at w' = w. The second term vanishes only
    over (0, inf); on the finite grid [a, b] it is added back explicitly.
    """
    w = np.atleast_1d(np.asarray(w_eV, float))
    e2w = np.interp(w, grid, eps2)
    num = (grid ** 2 * eps2)[None, :] - (w * e2w)[:, None] * grid[None, :]
    den = grid[None, :] ** 2 - w[:, None] ** 2
    bad = np.abs(den) < 1e-12
    integ = np.where(bad, 0.0, num / np.where(bad, 1.0, den))
    a, b = grid[0], grid[-1]
    corr = e2w * (np.arctanh(np.minimum(a / w, 1 - 1e-15))
                  + 0.5 * np.log(np.abs((b - w) / (b + w))))
    out = 1.0 + (2 / np.pi) * (np.trapezoid(integ, np.log(grid), axis=1) + corr)
    if tail is not None:
        out = out + drude_tail_eps1(w, a, *tail)
    return out


# ------------------------------------------------------------------- reporting
class Gates:
    """Collect pass/fail gates and print them in the house format."""

    def __init__(self):
        self.fails = []

    def __call__(self, name, value, lo, hi, unit=""):
        ok = lo <= value <= hi
        print(f"  [{'PASS' if ok else 'FAIL'}] {name:<48s} "
              f"{value:12.5f}{unit}  (want {lo} .. {hi})")
        if not ok:
            self.fails.append(name)

    def finish(self) -> int:
        print()
        if self.fails:
            print(f"VALIDATION FAILED: {len(self.fails)} gate(s): "
                  f"{', '.join(self.fails)}")
            return 1
        print("VALIDATION PASSED: all gates green.")
        return 0
