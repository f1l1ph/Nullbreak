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
import warnings

import numpy as np
from scipy import integrate

HBAR, C = 1.0546e-34, 2.998e8


def eps_au(xi):
    wp, g = 1.37e16, 5.32e13
    return 1 + wp**2 / (xi * (xi + g))


# Si: 4-oscillator Ninham-Parsegian fit to the Kramers-Kronig transform of
# primary measured optical data — Franta et al., Appl. Surf. Sci. 421, 405
# (2017) for 0.004-40 eV plus Henke et al., ADNDT 54, 181 (1993) above 40 eV.
# Derivation, validation battery and provenance: scripts/t1_si_eps_ixi.py and
# docs/t1-si-dielectric-reference.md. Unlike the superseded SCUFF
# `SiliconSlabs` model below, this tends to 1 as xi -> inf (f-sum rule), which
# matters at the closest-approach frequency xi_c = c/(2 s_min) ~ 3e16 rad/s.
SI_C = (7.24669, 3.25951, 0.159546, 0.0179006)
SI_W = (5.58631e15, 9.11400e15, 2.73281e16, 2.35820e17)   # rad/s


def eps_si(xi):
    xi = np.asarray(xi, dtype=float)
    out = np.ones_like(xi)
    for c, w in zip(SI_C, SI_W):
        out = out + c / (1 + (xi / w)**2)
    return out


def eps_si_legacy(xi):
    """SUPERSEDED 2026-08-03: SCUFF `SiliconSlabs` example model. Saturates at
    1.035 instead of 1; kept only to reproduce pre-2026-08-03 Si numbers."""
    return 1.035 + (11.87 - 1.035) / (1 + (xi / 6.6e15)**2)


def eps_sio2(xi):
    return (1 + 1.703 / (1 + (xi / 1.88e14)**2)
            + 1.098 / (1 + (xi / 2.033e16)**2))


EPS = {"Au": eps_au, "Si": eps_si, "SiO2": eps_sio2}

# --- Nonlocal (spatial-dispersion) reflection: specular-reflection model ----
# Kliewer-Fuchs specular-reflection model (SRM) with a hydrodynamic-Drude
# longitudinal response, continued to imaginary frequency (surface-impedance
# form: Esquivel, Villarreal & Mochan, PRA 68, 052103 (2003); Ford & Weber,
# Phys. Rep. 113, 195 (1984)):
#
#   eps_T(i xi)    = eps_b(xi) + wp^2 / D,               D = xi (xi + g)
#   eps_L(i xi, K) = eps_b(xi) + wp^2 / (D + beta^2 K^2),  K^2 = k^2 + q_z^2
#
# The q_z integrals for both surface impedances are elementary (partial
# fractions over K^2), so the nonlocal r's are closed-form -- no extra
# quadrature dimension.  In reduced units z = Z xi/c:
#
#   z_p = k0^2/kap1 - (k^2/eps_T)(1/k - 1/kap1)
#         + [ k D/Et + k^2 beta wp^2 / (eps_b Et sqrt(Et + beta^2 k^2)) ]/eps_b
#   with Et = D + wp^2/eps_b;   r_TM = (kap - z_p)/(kap + z_p).
#
# TE is exactly local (eps_T carries no K-dependence in the hydrodynamic
# model -- nonlocality is a longitudinal-plasmon effect).  beta = 0 collapses
# z_p to kap1/eps_T, i.e. the local Fresnel r_TM, algebraically exactly.
# Closed forms are verified against direct q_z quadrature by srm_zp_quad.
V_F_AU = 1.40e6                       # Au Fermi velocity, m/s
BETA_AU = np.sqrt(3.0 / 5.0) * V_F_AU  # high-frequency hydrodynamic beta


def srm_r_coeffs(xi, k, wp=1.37e16, g=5.32e13, beta=BETA_AU, eps_b_fn=None):
    """Nonlocal (r_TM, r_TE) at imaginary frequency xi (rad/s), in-plane k
    (1/m), for a metal half-space: SRM + hydrodynamic Drude, optional local
    bound-electron background eps_b_fn(xi) (default vacuum, eps_b = 1)."""
    eb = 1.0 if eps_b_fn is None else eps_b_fn(xi)
    k0 = xi / C
    D = xi * (xi + g)
    eT = eb + wp**2 / D
    kap = np.sqrt(k**2 + k0**2)
    kap1 = np.sqrt(k**2 + eT * k0**2)
    rTE = (kap - kap1) / (kap + kap1)
    Et = D + wp**2 / eb
    zp = (k0**2 / kap1 - (k**2 / eT) * (1.0 / k - 1.0 / kap1)
          + (k * D / Et
             + k**2 * beta * wp**2
             / (eb * Et * np.sqrt(Et + beta**2 * k**2))) / eb)
    rTM = (kap - zp) / (kap + zp)
    return rTM, rTE


def srm_zp_quad(xi, k, wp=1.37e16, g=5.32e13, beta=BETA_AU, eps_b_fn=None):
    """z_p by direct numerical q_z quadrature of the SRM integral -- the
    independent check on the closed form used by srm_r_coeffs."""
    eb = 1.0 if eps_b_fn is None else float(eps_b_fn(xi))
    k0 = xi / C
    D = xi * (xi + g)
    eT = eb + wp**2 / D

    def f(q):
        K2 = k**2 + q**2
        eL = eb + wp**2 / (D + beta**2 * K2)
        return (q**2 / (K2 * (eT + K2 / k0**2)) + k**2 / (K2 * eL))

    # the longitudinal term has weight out to the screening wavevector
    # q_s = sqrt(Et)/beta (~ wp/beta ~ 1e10 1/m for Au) -- the cutoff and
    # breakpoints must straddle it or the tail is silently dropped
    Et = D + wp**2 / eb
    qs = np.sqrt(Et) / beta if beta > 0 else k
    qc = 1e4 * max(k, k0, qs)
    v1, _ = integrate.quad(f, 0.0, qc,
                           points=[k, k0, np.sqrt(k * k0), qs, 10 * qs],
                           limit=800)
    with warnings.catch_warnings():
        # the [qc, inf) remainder is O(1e-4) of the total; quad's
        # slow-convergence warning about it is noise here
        warnings.simplefilter("ignore", integrate.IntegrationWarning)
        v2, _ = integrate.quad(f, qc, np.inf, limit=400)
    return (2.0 / np.pi) * (v1 + v2)


def lifshitz_E_per_A_srm(d: float, wp=1.37e16, g=5.32e13, beta=BETA_AU,
                         eps_b_fn=None) -> float:
    """Casimir energy per unit area (J/m^2, negative) for two identical
    nonlocal metal half-spaces, gap d metres, SRM reflection coefficients.
    Same grids as lifshitz_E_per_A; beta = 0 reproduces it exactly."""
    def integrand(logxi, logk):
        xi, k = np.exp(logxi), np.exp(logk)
        rTM, rTE = srm_r_coeffs(xi, k, wp=wp, g=g, beta=beta,
                                eps_b_fn=eps_b_fn)
        kap = np.sqrt(k**2 + (xi / C)**2)
        x = np.exp(-2 * kap * d)
        return (np.log1p(-rTM**2 * x) + np.log1p(-rTE**2 * x)) * k * k * xi

    lx = np.linspace(np.log(1e11), np.log(1e19), 400)
    lk = np.linspace(np.log(1e4), np.log(1e12), 400)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    inner = integrate.trapezoid(integrand(XX, KK), lk, axis=1)
    return HBAR / (4 * np.pi**2) * integrate.trapezoid(inner, lx)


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
