"""CPU checks for field energy, interaction energy and the stress convention."""

import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.constants import c, hbar

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from nullbreak_local import calculate, frequency_check


def test_perfect_conductor_control():
    ideal = -(np.pi**2) * hbar * c / (720 * (10e-9) ** 4)
    np.testing.assert_allclose(
        calculate(10, model="PEC")["pair"], ideal * np.array([1, 1, 1, 3]), rtol=2e-7
    )


@pytest.mark.parametrize("nm", [0.7, 5, 100, 1000, 8400])
def test_midpoint_pressure_independent_grid(nm):
    pair = calculate(nm, n=380)["pair"]
    np.testing.assert_allclose(pair[[1, 3]], frequency_check(nm), rtol=3e-4)


def test_dispersive_binding_does_not_determine_midpoint_sign():
    binding, field, two_body, pressure = calculate(0.7)["pair"]
    assert binding < 0 < field
    assert two_body > 0
    assert binding + pressure < 0 < field + pressure
    assert binding * 0.7e-9 == pytest.approx(-0.027774406, rel=1e-5)


def test_temperature_and_normal_null_contraction():
    cold, warm = frequency_check(1000), frequency_check(1000, temperature=300)
    assert cold[0] > 0 and cold.sum() < 0 < warm.sum()


def test_deep_stack_pressure_matches_uniform_gap_derivative():
    def stack(d):
        return calculate(d, 120, thickness=0.52028432828, periods=48)

    step = 1e-4
    a, b = 0.7 - step, 0.7 + step
    p = (a * stack(a)["edge"][0] - b * stack(b)["edge"][0]) / (2 * step)
    assert p == pytest.approx(stack(0.7)["interior"][3], rel=5e-5)


def test_invalid_inputs():
    with pytest.raises(ValueError):
        calculate(5, model="PEC", thickness=1)
    with pytest.raises(ValueError):
        frequency_check(0)
    with pytest.raises(ValueError):
        calculate(5, model="plasma")
