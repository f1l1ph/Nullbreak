"""CI gates: QI-violation check, energy-condition sanity, R1–R3 regressions."""

from foundry.tests.test_qi_check import check_qi_violation

HBAR = 1.0546e-34  # J·s


def qi_gate(energy_density: float, duration: float, volume: float = 1.0) -> bool:
    """CI gate: Ford–Roman quantum inequality check.

    Returns True if PASS (no violation), False if FAIL (bug detected).
    """
    violation = check_qi_violation(energy_density, duration, volume)
    if violation:
        # This is a BUG, not a breakthrough
        return False
    return True


def energy_condition_gate(result: dict) -> bool:
    """CI gate: energy-condition sanity check (NEC/WEC/SEC/DEC).

    Returns True if PASS. Some metrics intentionally violate NEC,
    so this is a flag, not a hard fail — but unexpected violations
    should be investigated.
    """
    # TODO: implement proper energy-condition checks
    return True
