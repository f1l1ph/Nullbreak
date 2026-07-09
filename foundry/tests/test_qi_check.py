"""QI violation check — CI gate.

Ford–Roman quantum inequalities: |E| × duration ≲ ħ
Any run violating this is a BUG, not a breakthrough.
"""

HBAR = 1.0546e-34  # J·s


def check_qi_violation(energy_density: float, duration: float, volume: float = 1.0) -> bool:
    """Check if a run violates Ford–Roman quantum inequalities.

    Args:
        energy_density: energy density in J/m³ (can be negative)
        duration: duration of the negative energy window in seconds
        volume: volume over which energy density is measured in m³

    Returns:
        True if VIOLATION detected (bug), False if within bounds
    """
    total_energy = abs(energy_density) * volume
    qi_bound = HBAR / duration if duration > 0 else float("inf")
    return total_energy > qi_bound
