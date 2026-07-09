"""SCUFF-EM re-verification of surrogate-proposed optima.

Every claimed optimum must be re-verified by SCUFF-EM before it's called a result.
"""


def verify_optimum(candidate: dict, solver) -> dict:
    """Re-verify a surrogate-proposed optimum in SCUFF-EM.

    Args:
        candidate: geometry parameters from surrogate optimization
        solver: SCUFF-EM solver instance

    Returns:
        Verified result with ground-truth energy density.
    """
    result = solver.evaluate(candidate)
    return {
        "candidate": candidate,
        "verified_energy_density": result.energy_density,
        "verified_total_energy": result.total_energy_per_area,
        "mesh_path": result.mesh_path,
    }
