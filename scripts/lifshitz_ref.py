#!/usr/bin/env python3
"""Exact Lifshitz reference energies for the T1 parallel-plate sweep.

Zero-temperature Lifshitz formula for two identical dispersive half-spaces
(gap d), integrated on wide log grids; the same Drude/oscillator models as
scripts/run_t1_sweep.py. Self-check: eps -> 1e8 reproduces the PEC result to
0.2%. This is the independent anchor for the SCUFF-EM dielectric sweep —
scuff rows agreed to 0.2-8% (protocol class) on 2026-07-10.

Usage: python scripts/lifshitz_ref.py [gap_nm ...]   (default: sweep gaps)
"""
import sys

import numpy as np
from scipy import integrate

HBAR, C = 1.0546e-34, 2.998e8


def eps_au(xi):
    wp, g = 1.37e16, 5.32e13
    return 1 + wp**2 / (xi * (xi + g))


def eps_si(xi):
    return 1.035 + (11.87 - 1.035) / (1 + (xi / 6.6e15)**2)


def eps_sio2(xi):
    return (1 + 1.703 / (1 + (xi / 1.88e14)**2)
            + 1.098 / (1 + (xi / 2.033e16)**2))


EPS = {"Au": eps_au, "Si": eps_si, "SiO2": eps_sio2}


def lifshitz_E_per_A(d: float, eps_fn) -> float:
    """Casimir energy per unit area (J/m^2, negative) for gap d metres."""
    def integrand(logxi, logk):
        xi, k = np.exp(logxi), np.exp(logk)
        e = eps_fn(xi)
        k0 = xi / C
        kap = np.sqrt(k**2 + k0**2)
        kap1 = np.sqrt(k**2 + e * k0**2)
        rTM = (e * kap - kap1) / (e * kap + kap1)
        rTE = (kap - kap1) / (kap + kap1)
        x = np.exp(-2 * kap * d)
        # jacobian: dxi dk = xi k dlogxi dlogk; measure k dk -> k*k*xi
        return (np.log1p(-rTM**2 * x) + np.log1p(-rTE**2 * x)) * k * k * xi

    lx = np.linspace(np.log(1e11), np.log(1e19), 400)
    lk = np.linspace(np.log(1e4), np.log(1e12), 400)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    inner = integrate.trapezoid(integrand(XX, KK), lk, axis=1)
    return HBAR / (4 * np.pi**2) * integrate.trapezoid(inner, lx)


def pec(d: float) -> float:
    return -np.pi**2 * HBAR * C / (720 * d**3)


def main() -> int:
    gaps = [float(a) for a in sys.argv[1:]] or [10, 20, 50, 100, 200, 500]
    big = lifshitz_E_per_A(100e-9, lambda xi: np.full_like(np.asarray(xi, float), 1e8))
    print(f"self-check eps=1e8 @100nm vs PEC: {big / pec(100e-9):.4f} (want ~1)")
    for g in gaps:
        d = g * 1e-9
        for name, fn in EPS.items():
            E = lifshitz_E_per_A(d, fn)
            print(f"{name}@{g:g}nm: E/A={E:.4e} J/m2  ratio_to_PEC={E / pec(d):.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
