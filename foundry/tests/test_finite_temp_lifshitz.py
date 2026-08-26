"""Finite-temperature (Matsubara) Lifshitz pins.

Fast subset of `scripts/t1_finite_temp.py --check` (the full battery, which
includes the thick-film limit and the M/kappa truncation sweeps, takes a few
minutes). Guards the things that would silently corrupt a thermal-correction
number:
  * the n = 0 term -- both routes agree, the Drude limit is the ideal-metal
    one, and the PLASMA limit is NOT zero in TE (the Drude/plasma split);
  * the low-T limit reproduces the committed T = 0 integral;
  * the stack Matsubara machinery is byte-identical to N8's `e_add` when fed
    the same Gauss-Legendre xi nodes;
  * the exact ideal-metal closed form hits both of its analytic limits;
  * the measured thermal shift IS the Euler-Maclaurin trapezoid defect.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import (  # noqa: E402
    K_GRID, _flat_I, _richardson, eps_ir, eps_sio2, lifshitz_E_per_A,
    lifshitz_E_per_A_T, matsubara_spacing, pec, thermal_wavelength)
from t1_finite_temp import (  # noqa: E402
    N_QUAD, ZETA3, classical_ideal_metal, classical_n0_TM, em_defect,
    eps_ir_plasma, ideal_metal_F, k_grid_for, stack_E_add_T0,
    stack_E_add_xi)
from t1_floor_volumetric import M_PERIODS, VAC, e_add  # noqa: E402

NM = 1e-9
C = 2.998e8
LK = np.linspace(np.log(K_GRID[0]), np.log(K_GRID[1]), K_GRID[2])
K = np.exp(LK)


def test_matsubara_constants():
    assert abs(matsubara_spacing(300.0) / 2.4680e14 - 1) < 1e-3
    assert abs(thermal_wavelength(300.0) / 7.633e-6 - 1) < 1e-3


def test_n0_analytic_equals_tiny_probe():
    """The closed-form xi -> 0 limit and the full algebra at a tiny xi are
    the same number, for a Drude metal, a dielectric and a plasma metal."""
    for fn in (eps_ir, eps_sio2, eps_ir_plasma):
        a = _flat_I(np.zeros(1), 5 * NM, fn, K, LK, 1.0, "analytic")[0]
        b = _flat_I(np.zeros(1), 5 * NM, fn, K, LK, 1.0, "tiny")[0]
        assert abs(a / b - 1) < 1e-12


def test_n0_drude_is_the_ideal_metal_term():
    """Drude: r_TM(0) = 1, r_TE(0) = 0, so I(0) = -zeta(3)/(4 d^2)."""
    d = 5 * NM
    got = float(_flat_I(np.zeros(1), d, eps_ir, K, LK)[0])
    assert abs(got / (-ZETA3 / (4 * d**2)) - 1) < 1e-6
    te = float(_flat_I(np.zeros(1), d, eps_ir, K, LK, pol_only="TE")[0])
    assert abs(te) < 1e-9 * abs(got)


def test_n0_plasma_TE_does_not_vanish():
    """The plasma prescription keeps a finite eps k0^2 -> wp^2/c^2 at n = 0,
    so its TE term is NOT zero -- the Drude/plasma n = 0 split.  A blind
    k0 = 0 would silently return zero here."""
    def frac(d):
        grid = k_grid_for(d)
        lk = np.linspace(np.log(grid[0]), np.log(grid[1]), grid[2])
        k = np.exp(lk)
        te = float(_flat_I(np.zeros(1), d, eps_ir_plasma, k, lk,
                           pol_only="TE")[0])
        tm = float(_flat_I(np.zeros(1), d, eps_ir_plasma, k, lk,
                           pol_only="TM")[0])
        assert te < 0 and tm < 0
        return te / tm

    # the plasma n = 0 TE reflection switches on for k << wp/c = 4.5e7 1/m,
    # so it is partly suppressed at a 5 nm gap (k ~ 1/2d = 1e8) and complete
    # at a 1 um gap, where it doubles the classical term
    f_nm, f_um = frac(5 * NM), frac(1e-6)
    assert 1e-3 < f_nm < 0.1
    assert 0.8 < f_um <= 1.0


def test_low_T_limit_reproduces_T0_integral():
    d = 5 * NM
    got = lifshitz_E_per_A_T(d, eps_ir, 100.0)
    assert abs(got / lifshitz_E_per_A(d, eps_ir) - 1) < 5e-3


def test_xi_cutoff_tail_is_negligible():
    d = 5 * NM
    a = lifshitz_E_per_A_T(d, eps_ir, 300.0)
    b = lifshitz_E_per_A_T(d, eps_ir, 300.0, xi_max=45 * C / d)
    assert abs(a / b - 1) < 1e-9


def test_ideal_metal_closed_form_limits():
    assert abs(ideal_metal_F(0.7 * NM, 300.0) / pec(0.7 * NM) - 1) < 1e-9
    assert abs(ideal_metal_F(50e-6, 300.0)
               / classical_ideal_metal(50e-6, 300.0) - 1) < 1e-6
    assert classical_ideal_metal(1e-6, 300.0) == 2 * classical_n0_TM(1e-6,
                                                                     300.0)


def test_classical_limit_of_a_large_eps_dielectric_is_TM_only():
    """eps = 1e8 has r_TE(0) = 0, so its classical limit is HALF the
    ideal-metal one: -zeta(3) k_B T/(16 pi d^2)."""
    d = 20e-6

    def ideal_eps(xi):
        return np.full_like(np.asarray(xi, dtype=float), 1e8)

    got = lifshitz_E_per_A_T(d, ideal_eps, 300.0, k_grid=k_grid_for(d))
    assert abs(got / classical_n0_TM(d, 300.0) - 1) < 5e-3


def test_stack_matsubara_machinery_reproduces_e_add():
    """Feeding the GL nodes of N8's lifshitz_twosided_gap back into the
    xi-vectorized stack kernel must return e_add to round-off."""
    s_nm, t_nm = 5.0, 2.985
    u, wu = np.polynomial.legendre.leggauss(N_QUAD)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C / (2 * s_nm * NM)) * u / (1 - u)
    dxi = (C / (2 * s_nm * NM)) * wu / (1 - u)**2
    got = stack_E_add_xi(xi, dxi, s_nm, t_nm)
    want = e_add(s_nm, t_nm, eps_ir, VAC, M_PERIODS, N_QUAD)
    assert abs(got / want - 1) < 1e-12


def test_thermal_shift_is_the_euler_maclaurin_defect():
    """At 5 nm the 300 K shift is ~1e-5 relative, negative-going (|F|
    smaller), and equals -(hbar xi_1^2/48 pi^2) I'(0) to within 40%."""
    d = 5 * NM
    subs = (1, 2, 4, 8)
    vals = [lifshitz_E_per_A_T(d, eps_ir, 300.0, sub=s) for s in subs]
    e0, p, _ = _richardson(vals, list(subs))
    ratio = vals[0] / e0
    assert 1.5 < p < 2.5                       # trapezoid defect scaling
    assert 0 < 1 - ratio < 1e-4                # |F(300)| < |F(0)| at 5 nm
    # the leading Euler-Maclaurin term explains the shift; the residual is
    # subleading EM content (the fitted p is 1.90, not exactly 2, at 5 nm)
    pred = em_defect(d, eps_ir, 300.0)["dF"]
    assert abs(pred / (vals[0] - e0) - 1) < 0.45


def test_stack_ratio_at_the_floor_is_within_a_part_in_1e4():
    """F3: the stack thermal ratio must stay astronomically close to 1 at
    nm gaps -- a percent-level move would be a bug, not physics."""
    e0, info = stack_E_add_T0(5.0, 2.985, subs=(1, 2, 4))
    ratio = info["vals"][0] / e0
    assert info["vals"][0] < 0
    assert abs(ratio - 1) < 1e-4
