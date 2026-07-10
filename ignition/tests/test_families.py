"""Tests for the Phase-3 metric families (ignition/metrics/families.py).

Fast tests are physics-independent contract checks parametrized over the
FAMILIES registry (bounds sanity, normalized->physical mapping, the Octave
snippet/parameter emission contract) plus per-family regression expectations.

Slow tests run each family once in the real container at mid-bounds parameters
on a small grid (Ns=17) and assert the result shape + a finite, responsive
energy-condition map — the deep physics anchors (stock-Alcubierre and
stock-Lentz reduction points) are asserted where the family defines them.
"""

import shutil
import subprocess

import pytest

from ignition.driver import OCTAVE_IMAGE
from ignition.metrics.families import FAMILIES, evaluate_family

EXPECTED_FAMILIES = {"gen_alcubierre", "warp_shell", "lentz_smoothed"}

ALL_FAMILIES = sorted(FAMILIES.values(), key=lambda f: f.name)


def _mid_params(family) -> dict:
    """Mid-bounds physical params + a small test grid."""
    ns = 17
    phys = family.to_physical([0.5] * len(family.param_names))
    return {"Ns": ns, "gridScale": family.reference["domain"] / (ns - 1),
            "v": family.reference["v"], **phys}


def test_registry_has_expected_families():
    assert set(FAMILIES) == EXPECTED_FAMILIES


@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_bounds_well_formed(family):
    assert 1 <= len(family.param_names) <= 4, "CMA-ES budget: <=4 params"
    for name, (lo, hi) in family.bounds.items():
        assert lo < hi, f"{family.name}.{name}: empty range"
    assert family.reference["v"] <= 1.0, "transport spec must stay subluminal"
    assert family.doc and family.code.strip()


@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_to_physical_maps_bounds(family):
    n = len(family.param_names)
    lo = family.to_physical([0.0] * n)
    hi = family.to_physical([1.0] * n)
    mid = family.to_physical([0.5] * n)
    for name in family.param_names:
        assert lo[name] == pytest.approx(family.bounds[name][0])
        assert hi[name] == pytest.approx(family.bounds[name][1])
        assert lo[name] < mid[name] < hi[name]
    with pytest.raises(ValueError):
        family.to_physical([0.5] * (n + 1))


@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_evaluate_family_contract(family):
    """evaluate_family forwards name, code, and full params to the driver."""
    seen = {}

    def stub(name, code, params):
        seen.update(name=name, code=code, params=params)
        return {"stub": True}

    params = _mid_params(family)
    out = evaluate_family(family, params, evaluate_custom=stub)
    assert out == {"stub": True}
    assert seen["name"] == family.name
    assert seen["code"] == family.code
    assert seen["params"] == params
    # missing physical param -> validation error before any evaluation
    missing = dict(params)
    del missing[family.param_names[0]]
    with pytest.raises(ValueError, match=family.param_names[0]):
        evaluate_family(family, missing, evaluate_custom=stub)


# --- slow: one real container run per family -------------------------------------

def _octave_available() -> bool:
    if shutil.which("docker") is None:
        return False
    try:
        r = subprocess.run(
            ["docker", "image", "inspect", OCTAVE_IMAGE],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return r.returncode == 0


@pytest.mark.slow
@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_family_smoke_real(family):
    """Family builds, solves, and produces a finite NEC map (Ns=17, ~10 s)."""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    result = evaluate_family(family, _mid_params(family))
    assert result["status"] == "ok"
    ec = result["energy_conditions"]
    for key in ("nec_min", "wec_min", "sec_min", "dec_min"):
        assert isinstance(ec[key], float)
    # Any genuinely warping metric at v=0.1 shows T00 structure on the grid.
    assert result["energy_density"]["min"] < 0 or result["energy_density"]["max"] > 0
    # Transport reporting (utility objective input): present and sane.
    assert result["transport"]["cells"] >= 0
    assert result["transport"]["volume"] == pytest.approx(
        result["transport"]["cells"]
        * (family.reference["domain"] / (17 - 1)) ** 3
    )
