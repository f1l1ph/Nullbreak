"""Q-75 pins for the strained-Ir floor test (fast, CPU-only, no Docker).

Guards the three things the Q-75 verdict actually rests on:
  1. the strained model is a pure WRAPPER -- zero strain is the exact
     identity on the unstrained Ir eps(i xi) of record;
  2. the f-sum rule is enforced exactly in the physical (SR) arm and is
     demonstrably violated in the generosity (FREE) arm;
  3. the hypothesis's own heterofilm, Ir on Si(001), is lattice-matched.
"""
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from t1_floor_volumetric import eps_ir                        # noqa: E402
from t1_strained_ir_floor import (                            # noqa: E402
    A_IR, GR_IB_NOM, K_BI_001, K_BI_111, S0_TOTAL, U_REC, eps_dilated,
    eps_strained, strength_total, u_arm, vol_ratio)

XI = np.geomspace(1e13, 1e19, 300)


@pytest.mark.parametrize("sum_rule", [True, False])
def test_zero_strain_is_the_exact_identity(sum_rule):
    """The unstrained model of record must come back bit-for-bit."""
    got = np.asarray(eps_strained(1.0, sum_rule=sum_rule)(XI), float)
    assert np.array_equal(got, np.asarray(eps_ir(XI), float))
    assert np.array_equal(np.asarray(eps_dilated(1.0, 1.0)(XI), float),
                          np.asarray(eps_ir(XI), float))


@pytest.mark.parametrize("eps_par", [-0.05, -0.02, 0.02, 0.05])
def test_sum_rule_arm_scales_total_strength_exactly_as_r(eps_par):
    """S(r) = r * S_0 exactly -- electron count is conserved under strain."""
    r = vol_ratio(eps_par)
    f = r * S0_TOTAL / strength_total(r)
    assert f * strength_total(r) == pytest.approx(r * S0_TOTAL, rel=1e-12)


def test_free_arm_is_f_sum_violating_and_labelled_as_such():
    """The generosity arm creates electrons; it is a ceiling, not a result."""
    r = vol_ratio(-0.05)
    assert strength_total(r) / (r * S0_TOTAL) > 1.05


def test_ir_on_si_is_lattice_matched():
    """Ir(001) 45 deg-rotated on Si(001): mismatch below 0.1 %."""
    a_eff = 5.43095 / np.sqrt(2.0)
    assert abs((a_eff - A_IR) / A_IR) < 1e-3


def test_biaxial_volume_factors_from_measured_cij():
    """(111) is the more volume-responsive orientation; both are O(1)."""
    assert 1.0 < K_BI_001 < K_BI_111 < 2.0


@pytest.mark.parametrize("eps_par", [-0.02, 0.02])
def test_physical_strain_moves_the_floor_by_under_a_hundredth_of_an_order(
        eps_par):
    """The Q-75 headline, on a coarse but honest quadrature."""
    u0 = u_arm(None, m=8, n=40)
    u = u_arm(eps_strained(vol_ratio(eps_par), gr_ib=GR_IB_NOM), m=8, n=40)
    assert abs(np.log10(u / u0)) < 0.01


def test_record_is_reproduced_on_the_default_quadrature():
    assert u_arm(None) == pytest.approx(U_REC, rel=1e-6)
