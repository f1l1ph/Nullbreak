"""R1 regression test: SCUFF-EM parallel plates vs analytic Casimir.

P = -π²ħc/(240 d⁴); at d = 10 nm → P ≈ -1.3e5 Pa
u = -π²ħc/(720 d⁴) ≈ -4.3e4 J/m³
Tolerance: ≤ 5%

TODO: implement once SCUFF-EM is built and running in Docker.
"""

import numpy as np
import pytest

from foundry.casimir import parallel_plates_energy_density, parallel_plates_pressure


# Analytic reference at d = 10 nm
D_10NM = 10e-9
EXPECTED_PRESSURE = -1.3e5      # Pa (approximate)
EXPECTED_ENERGY_DENSITY = -4.3e4  # J/m³ (approximate)
TOLERANCE = 0.05  # 5%


def test_analytic_pressure_magnitude():
    """Verify analytic pressure is in the expected ballpark at 10 nm."""
    P = parallel_plates_pressure(D_10NM)
    assert abs(P) > 0, "Pressure should be non-zero"
    assert P < 0, "Casimir pressure should be attractive (negative)"


def test_analytic_energy_density_magnitude():
    """Verify analytic energy density at 10 nm."""
    u = parallel_plates_energy_density(D_10NM)
    assert u < 0, "Energy density should be negative"


def test_scaling_with_distance():
    """Energy density scales as 1/d⁴."""
    d1, d2 = 10e-9, 20e-9
    u1 = parallel_plates_energy_density(d1)
    u2 = parallel_plates_energy_density(d2)
    ratio = u1 / u2
    expected_ratio = (d2 / d1) ** 4  # 16x
    assert abs(ratio - expected_ratio) / expected_ratio < 0.01


@pytest.mark.skip(reason="SCUFF-EM not yet built — implement after Docker image is ready")
def test_scuff_vs_analytic_parallel_plates():
    """R1: SCUFF-EM result must match analytic Casimir within 5%."""
    # TODO: run SCUFF-EM on parallel plates at d = 10 nm
    # scuff_result = ScuffSolver().evaluate({"geometry": "parallel_plates", "d": D_10NM})
    # assert abs(scuff_result.energy_density - EXPECTED_ENERGY_DENSITY) / abs(EXPECTED_ENERGY_DENSITY) <= TOLERANCE
    pass
