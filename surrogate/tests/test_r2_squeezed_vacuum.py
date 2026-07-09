"""R2 regression test: QuTiP squeezed vacuum.

Build squeezed state (squeeze operator, parameter r), show windows
with <T00> < 0 vs r; match textbook curve.

TODO: implement once QuTiP is installed.
"""

import pytest

pytestmark = pytest.mark.skip(reason="QuTiP not yet installed — implement in Phase 2")


def test_squeezed_vacuum_negative_energy():
    """R2: Squeezed vacuum states exhibit <T00> < 0 windows."""
    # TODO: implement using qutip
    # 1. Create squeezed state S(r)|0>
    # 2. Compute <T00> as function of r
    # 3. Verify negative energy windows exist
    # 4. Match textbook curve
    pass


def test_squeezing_parameter_scaling():
    """Energy density magnitude scales with squeezing parameter r."""
    # TODO: verify <T00> vs r matches expected curve
    pass
