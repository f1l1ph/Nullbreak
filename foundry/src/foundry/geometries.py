"""Parameterized geometry definitions for Casimir inverse design."""

from dataclasses import dataclass


@dataclass
class ParallelPlates:
    """Two parallel plates separated by gap d."""
    gap: float              # m (≥ 5e-9)
    area: float             # m²
    material: str           # "Au", "Si", "SiO2"


@dataclass
class CorrugatedPlates:
    """Corrugated parallel plates."""
    gap: float              # m
    amplitude: float        # m
    wavelength: float       # m
    material: str


@dataclass
class SpherePlate:
    """Sphere above a plate."""
    radius: float           # m
    gap: float              # m
    material: str


MATERIALS = {"Au", "Si", "SiO2"}
MIN_FEATURE = 5e-9  # 5 nm
