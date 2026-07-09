"""R3 regression test: Warp Factory reproduction.

Run Alcubierre + Lentz metrics; reproduce published energy-condition maps.

TODO: implement once Warp Factory + Octave container is built.
"""

import pytest

pytestmark = pytest.mark.skip(reason="Warp Factory not yet set up — implement in Phase 2")


def test_alcubierre_energy_conditions():
    """R3: Alcubierre metric energy-condition maps reproduced."""
    # from ignition.driver import evaluate_metric
    # result = evaluate_metric("alcubierre", {"R": 10, "D": 1, "v": 0.5})
    # assert result["nec"] is not None
    pass


def test_lentz_energy_conditions():
    """R3: Lentz soliton energy-condition maps reproduced."""
    pass
