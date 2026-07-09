"""SCUFF-EM solver wrapper.

Geometry → mesh → scuff-cas3d → Casimir energy density + stress tensor.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class CasimirResult:
    """Result of a SCUFF-EM Casimir computation."""
    energy_density: float          # J/m³
    total_energy_per_area: float   # J/m²
    stress_tensor: list            # 4x4 stress-energy tensor components
    mesh_path: str
    config: dict


class ScuffSolver:
    """Wrapper around scuff-cas3d for Casimir energy computations."""

    def __init__(self, scuff_bin: str = "scuff-cas3d"):
        self.scuff_bin = scuff_bin

    def evaluate(self, geometry_config: dict) -> CasimirResult:
        """Evaluate Casimir energy for a geometry configuration.

        TODO: implement mesh generation, SCUFF-EM call, result parsing.
        """
        raise NotImplementedError("SCUFF-EM integration not yet implemented")
