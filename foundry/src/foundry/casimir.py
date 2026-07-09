"""Analytic Casimir reference solutions for validation."""

import numpy as np

# Physical constants
HBAR = 1.0546e-34   # J·s
C = 2.998e8           # m/s


def parallel_plates_energy_density(d: float) -> float:
    """Casimir energy density between parallel plates.

    u = -π²ħc / (720 d⁴)

    Args:
        d: plate separation in meters

    Returns:
        Energy density in J/m³ (negative)
    """
    return -np.pi**2 * HBAR * C / (720 * d**4)


def parallel_plates_pressure(d: float) -> float:
    """Casimir pressure between parallel plates.

    P = -π²ħc / (240 d⁴)

    Args:
        d: plate separation in meters

    Returns:
        Pressure in Pa (negative = attractive)
    """
    return -np.pi**2 * HBAR * C / (240 * d**4)
