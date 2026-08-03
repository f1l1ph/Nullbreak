"""Pins for the primary-source Si eps(i xi) (docs/t1-si-dielectric-reference.md).

The model is a 4-oscillator Ninham-Parsegian fit to the Kramers-Kronig
transform of Franta et al. (2017) + Henke et al. (1993) optical data. These
tests pin the properties that made the superseded SCUFF `SiliconSlabs` model
unusable at the closest-approach frequency xi_c = c/(2 s_min) ~ 3e16 rad/s,
plus the fit's agreement with the KK curve it represents.

The KK-integral tests read the primary data files under data/materials/si/ and
are skipped if those are absent.
"""
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import SI_C, SI_W, eps_si, eps_si_legacy  # noqa: E402
import t1_si_eps_ixi as si  # noqa: E402

XI_C = 2.998e8 / (2 * 5e-9)          # 2.998e16 rad/s, the s_min = 5 nm point
HAS_DATA = (si.DATA / "franta-2017-cSi-25C.txt").exists() and \
           (si.DATA / "henke-si.nff").exists()
needs_data = pytest.mark.skipif(not HAS_DATA, reason="primary optical data absent")


def test_tends_to_one_at_high_frequency():
    """The defect that motivated the replacement: the old model saturated at
    1.035, violating the f-sum rule."""
    assert float(eps_si(1e19)) == pytest.approx(1.0, abs=1e-4)
    assert float(eps_si(1e20)) == pytest.approx(1.0, abs=1e-6)
    assert float(eps_si_legacy(1e20)) == pytest.approx(1.035, abs=1e-6)


def test_monotone_decreasing_and_above_unity():
    xi = np.geomspace(1e12, 1e19, 500)
    e = eps_si(xi)
    assert np.all(e > 1.0)                      # passive dielectric, eps(i xi) > 1
    assert np.all(np.diff(e) < 0.0)             # KK-required monotonicity


def test_static_limit_matches_c_si():
    """eps(0) = 1 + sum C_j must land on the measured c-Si value 11.7."""
    assert 1 + sum(SI_C) == pytest.approx(11.68, abs=0.15)
    assert float(eps_si(0.0)) == pytest.approx(1 + sum(SI_C), rel=1e-12)


def test_oscillator_parameters_are_physical():
    assert len(SI_C) == len(SI_W) == 4
    assert all(c > 0 for c in SI_C)
    assert list(SI_W) == sorted(SI_W)
    # all resonances sit in the UV/VUV where c-Si actually absorbs
    assert 1e15 < SI_W[0] and SI_W[-1] < 1e18


def test_value_at_the_closest_approach_frequency():
    """xi_c ~ 3e16 rad/s is where the §6b Si lever is decided."""
    assert float(eps_si(XI_C)) == pytest.approx(1.6089, rel=2e-3)
    # and the old model was materially low there
    assert float(eps_si_legacy(XI_C)) / float(eps_si(XI_C)) < 0.96


@needs_data
def test_fit_tracks_the_kk_curve():
    grid, eps2, _, _ = si.load_eps2()
    xi = np.geomspace(1e13, 1e18, 200)
    rel = np.abs(eps_si(xi) / si.eps_si_kk(xi, grid, eps2) - 1)
    assert rel.max() < 1e-3


@needs_data
def test_kk_reproduces_static_permittivity():
    """KK self-consistency: eps(i xi -> 0) must equal the source model's own
    eps1(w -> 0). Independent of any fitting."""
    grid, eps2, (_, _, eps1_fr), _ = si.load_eps2()
    assert si.eps_si_kk(0.0, grid, eps2)[0] == pytest.approx(eps1_fr[0], rel=5e-3)


@needs_data
def test_f_sum_rule_recovers_the_electron_count():
    grid, eps2, _, _ = si.load_eps2()
    ne, hwp1 = si.n_eff(grid, eps2)
    assert np.interp(3e4, grid, ne) == pytest.approx(14.0, rel=0.05)   # Z = 14
    assert 2 * hwp1 == pytest.approx(16.7, rel=0.05)   # valence plasmon, eV


@needs_data
def test_validation_battery_passes():
    assert si.validate() == 0
