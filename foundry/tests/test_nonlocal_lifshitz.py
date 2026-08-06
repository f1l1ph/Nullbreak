"""Pins for the nonlocal (SRM + hydrodynamic Drude) Lifshitz channel (N3).

The closed-form reflection coefficients in lifshitz_ref.srm_r_coeffs were
derived by doing the Kliewer-Fuchs q_z integrals analytically (partial
fractions over K^2). These tests pin: the beta=0 collapse to the local
Fresnel path (bit-exact on the shared quadrature), the closed form against
direct q_z quadrature, passivity, the weakening sign (no spill-out in the
hydrodynamic model), and the 5 nm validation-gate window against the
reflection-plane systematic band.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import (  # noqa: E402
    BETA_AU, C, eps_au, lifshitz_E_per_A, lifshitz_E_per_A_srm,
    srm_r_coeffs, srm_zp_quad)


def test_beta_zero_is_exactly_local():
    a = lifshitz_E_per_A_srm(5e-9, beta=0.0)
    b = lifshitz_E_per_A(5e-9, eps_au)
    assert abs(a - b) / abs(b) < 1e-12


def test_closed_form_zp_matches_qz_quadrature():
    for xi, k in [(1e12, 1e6), (3e16, 5e8), (1e15, 1e10), (1e18, 1e7)]:
        rTM, _ = srm_r_coeffs(xi, k)
        kap = np.sqrt(k**2 + (xi / C)**2)
        zp_cf = kap * (1 - rTM) / (1 + rTM)
        zp_q = srm_zp_quad(xi, k)
        assert abs(zp_cf - zp_q) / zp_q < 5e-4, (xi, k)


def test_passivity_and_te_locality():
    xi = np.logspace(11, 19, 40)[:, None]
    k = np.logspace(4, 12, 40)[None, :]
    rTM, rTE = srm_r_coeffs(xi, k)
    assert np.all(np.abs(rTM) <= 1.0) and np.all(np.abs(rTE) <= 1.0)
    # TE is exactly local in the hydrodynamic model (eps_T has no K)
    _, rTE_b0 = srm_r_coeffs(xi, k, beta=0.0)
    assert np.array_equal(rTE, rTE_b0)


def test_nonlocality_weakens_binding_monotonically():
    ratios = [abs(lifshitz_E_per_A_srm(s * 1e-9))
              / abs(lifshitz_E_per_A(s * 1e-9, eps_au))
              for s in (5.0, 2.0, 1.0)]
    assert all(r < 1.0 for r in ratios)          # weakening sign (no spill-out)
    assert ratios[0] > ratios[1] > ratios[2]     # grows as the gap shrinks


def test_srm_5nm_inside_rigid_shift_band():
    """The N3 validation gate: the SRM correction at 5 nm must land inside
    the ±0.1 nm rigid-shift band (−7.9%/+8.9%) of the reflection-plane
    systematic, i.e. an equivalent shift within [0, 0.1] nm/surface."""
    base = abs(lifshitz_E_per_A(5e-9, eps_au))
    lo = abs(lifshitz_E_per_A(5.2e-9, eps_au)) / base
    ratio = abs(lifshitz_E_per_A_srm(5e-9)) / base
    assert lo < ratio < 1.0
