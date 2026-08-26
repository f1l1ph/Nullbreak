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


# Ir: Drude + 4-oscillator fit to the Kramers-Kronig transform of primary
# measured optical data — Schmitt 2022 + Hass 1967 + Windt 1988 + Henke 1993.
# Audit-grade (19/19 gates) per the 2026-08-06 Ir promotion audit; derivation
# and validation battery: scripts/t1_ir_eps_ixi.py. Constants are the 6 s.f.
# values of MATERIAL_BLOCKS["Ir"] (run_t1_sweep.py) so SCUFF-vs-Lifshitz
# comparisons use the identical model; full-precision curve is
# t1_ir_eps_ixi.eps_ir_fit (agreement < 1e-4 relative, pinned by tests).
IR_WP, IR_G = 1.36301e16, 3.39944e14                      # rad/s
IR_C = (55.6627, 17.067, 2.05994, 0.218806)
IR_W = (1.03892e15, 4.14677e15, 2.12911e16, 1.10776e17)   # rad/s


def eps_ir(xi):
    xi = np.asarray(xi, dtype=float)
    out = 1 + IR_WP**2 / (xi * (xi + IR_G))
    for c, w in zip(IR_C, IR_W):
        out = out + c / (1 + (xi / w)**2)
    return out


EPS = {"Au": eps_au, "Si": eps_si, "SiO2": eps_sio2, "Ir": eps_ir}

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


# =========================================================================
# Finite temperature: the Matsubara sum
# =========================================================================
# The T = 0 formula above is the zero-temperature limit of the Lifshitz free
# energy per unit area,
#
#   F/A(T) = (k_B T / 2pi) sum'_{n>=0} int k dk
#              [ ln(1 - r_TM^2 e^{-2 kappa d}) + ln(1 - r_TE^2 e^{-2 kappa d}) ]
#
# evaluated at the Matsubara frequencies xi_n = 2 pi n k_B T / hbar, with the
# n = 0 term carrying weight 1/2 (the prime).  Since
# hbar/(4 pi^2) * Delta = k_B T/(2 pi) with Delta = xi_1, the finite-T sum is
# EXACTLY the trapezoidal rule for the T = 0 integral with step Delta -- which
# is why `sub` below (which divides the step by an integer while keeping the
# same integrand pipeline) drives the same code continuously to the T -> 0
# limit.  That is the only way to extract the thermal correction at nm gaps:
# it is O(1e-5) or smaller there, i.e. far below the difference between two
# independent quadrature schemes.
#
# n = 0 subtlety.  As xi -> 0, k0 = xi/c -> 0, so kappa -> k and kappa_1 -> k
# whenever eps(i xi) stays finite; therefore r_TE(0) = 0 and
# r_TM(0) = (eps(0) - 1)/(eps(0) + 1).  For a Drude metal eps(i xi) ~ wp^2/(xi
# gamma) diverges and r_TM(0) -> 1 (a perfect electrostatic screen) while
# r_TE(0) = 0 -- the Drude prescription.  The plasma prescription instead
# keeps a non-zero TE reflection at n = 0; the Drude/plasma n = 0 controversy
# is unresolved experimentally.  This repo's model of record is Drude
# (eps_au, eps_ir both carry a Drude free-carrier term), and it is kept as-is.
#
# Both n = 0 routes are implemented and agree to machine precision:
#   n0_mode="analytic" -- vacuum k0 = 0 exactly (kappa = k), material term
#                         eps k0^2 evaluated at xi_probe;
#   n0_mode="tiny"     -- evaluate the full Fresnel algebra at xi = xi_probe.
# Note that eps(i xi) k0^2 must NOT be set to zero blindly: for the PLASMA
# model eps ~ wp^2/xi^2, so eps k0^2 -> wp^2/c^2 stays finite and the n = 0 TE
# reflection does not vanish (that is exactly the Drude/plasma split).
# Evaluating that one product at xi_probe is limit-correct for Drude
# (-> 0), dielectrics (-> 0) and plasma (-> wp^2/c^2) alike.
K_B = 1.380649e-23                      # J/K (SI 2019 exact)
XI_CUT_FACTOR = 22.5                    # xi_max = XI_CUT_FACTOR * c / d
K_GRID = (1e4, 1e12, 400)               # same log-k grid as lifshitz_E_per_A


def matsubara_spacing(T: float) -> float:
    """xi_1 = 2 pi k_B T / hbar (rad/s).  2.468e14 at 300 K."""
    return 2 * np.pi * K_B * T / HBAR


def thermal_wavelength(T: float) -> float:
    """lambda_T = hbar c / (k_B T) (m).  7.63 um at 300 K."""
    return HBAR * C / (K_B * T)


def _flat_I(xi, d, eps_fn, k, lk, xi_probe=1.0, n0_mode="analytic",
            pol_only=None):
    """Inner integral I(xi) = int k dk [ln(1-r_TM^2 x) + ln(1-r_TE^2 x)].

    Same Fresnel algebra and log-k trapezoid as lifshitz_E_per_A; xi may be a
    vector and may contain exact zeros (handled per n0_mode).  pol_only in
    {"TM", "TE"} keeps a single polarization (diagnostics only)."""
    xi = np.atleast_1d(np.asarray(xi, dtype=float))[:, None]
    zero = xi <= 0.0
    xi_eps = np.where(zero, xi_probe, xi)          # eps never sees xi = 0
    xi_kin = xi_eps if n0_mode == "tiny" else np.where(zero, 0.0, xi)
    e = np.asarray(eps_fn(xi_eps), dtype=float)
    k0 = xi_kin / C                                # vacuum: -> 0 at n = 0
    k0m = xi_eps / C                               # material: limit-correct
    kap = np.sqrt(k**2 + k0**2)
    kap1 = np.sqrt(k**2 + e * k0m**2)
    rTM = (e * kap - kap1) / (e * kap + kap1)
    rTE = (kap - kap1) / (kap + kap1)
    x = np.exp(-2 * kap * d)
    f = 0.0
    if pol_only != "TE":
        f = f + np.log1p(-rTM**2 * x)
    if pol_only != "TM":
        f = f + np.log1p(-rTE**2 * x)
    return integrate.trapezoid(f * k * k, lk, axis=1)


def lifshitz_E_per_A_T(d: float, eps_fn, T: float, sub: int = 1,
                       xi_max=None, k_grid=K_GRID, xi_probe=1.0,
                       n0_mode="analytic", chunk=4096) -> float:
    """Lifshitz free energy per unit area (J/m^2, negative) at temperature T.

    d      gap in metres, T in kelvin, eps_fn(xi) = eps(i xi), xi in rad/s.
    sub    subdivide the Matsubara step (sub=1 is the physical sum; sub > 1
           is the same trapezoid with step xi_1/sub and converges to the
           T = 0 integral -- used by lifshitz_E_per_A_T0_matsubara).
    xi_max frequency cutoff; default XI_CUT_FACTOR*c/d, where the gap
           exponential e^{-2 kappa d} has decayed by e^{-45}.
    """
    if sub < 1:
        raise ValueError("sub must be >= 1")
    delta = matsubara_spacing(T) / sub
    if xi_max is None:
        xi_max = XI_CUT_FACTOR * C / d
    n_max = int(np.ceil(xi_max / delta))
    lk = np.linspace(np.log(k_grid[0]), np.log(k_grid[1]), k_grid[2])
    k = np.exp(lk)
    total = 0.5 * float(_flat_I(np.zeros(1), d, eps_fn, k, lk,
                                xi_probe, n0_mode)[0])
    for start in range(1, n_max + 1, chunk):
        ns = np.arange(start, min(start + chunk, n_max + 1), dtype=float)
        total += float(np.sum(_flat_I(ns * delta, d, eps_fn, k, lk,
                                      xi_probe, n0_mode)))
    return HBAR * delta / (4 * np.pi**2) * total


def _richardson(vals, subs):
    """Limit of S(h) = S0 + a h^p from a sub-ladder (h = 1/sub).

    Returns (S0, p, rel_residual): p is fitted from the last three entries,
    rel_residual is the size of the last correction relative to S0."""
    vals = [float(v) for v in vals]
    d1, d2 = vals[-3] - vals[-2], vals[-2] - vals[-1]
    ratio = subs[-1] / subs[-2]
    if d2 == 0.0 or d1 / d2 <= 0.0:
        return vals[-1], float("nan"), 0.0
    p = np.log(d1 / d2) / np.log(ratio)
    corr = d2 / (ratio**p - 1.0)
    s0 = vals[-1] + corr
    return s0, float(p), abs(corr / s0)


def lifshitz_E_per_A_T0_matsubara(d: float, eps_fn, T_ref: float = 300.0,
                                  subs=(1, 2, 4, 8), **kw):
    """T = 0 limit of the SAME Matsubara pipeline (Richardson in the step).

    Returns (E0, info).  Using this as the T = 0 baseline makes the ratio
    E(T)/E(0) a pure step-size (i.e. temperature) effect: every quadrature
    error of the k-grid, the cutoff and the Fresnel evaluation is common to
    numerator and denominator and cancels to leading order."""
    vals = [lifshitz_E_per_A_T(d, eps_fn, T_ref, sub=s, **kw) for s in subs]
    e0, p, res = _richardson(vals, list(subs))
    return e0, {"subs": list(subs), "vals": vals, "p": p,
                "rel_residual": res, "T_ref": T_ref}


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
