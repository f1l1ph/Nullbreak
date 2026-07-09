"""Python driver for Warp Factory metric evaluation.

Calls Octave/MATLAB via subprocess to evaluate metric families.
"""

import json
import subprocess
from pathlib import Path


METRICS_DIR = Path(__file__).parent / "metrics"


def evaluate_metric(metric_family: str, params: dict, octave_bin: str = "octave") -> dict:
    """Run Warp Factory on a metric, return energy-condition results.

    Args:
        metric_family: "alcubierre", "lentz", or "bobrick_martire"
        params: metric parameters (R, Delta, v, etc.)
        octave_bin: path to octave or matlab binary

    Returns:
        Dict with energy_density, energy conditions, total_energy
    """
    metric_file = METRICS_DIR / f"{metric_family}.m"
    if not metric_file.exists():
        raise FileNotFoundError(f"Metric file not found: {metric_file}")

    # TODO: implement actual Octave call once Warp Factory is set up
    # result = subprocess.run(
    #     [octave_bin, "--no-gui", "--eval", str(metric_file)],
    #     capture_output=True, text=True, timeout=300
    # )
    return {
        "family": metric_family,
        "params": params,
        "energy_density": None,
        "nec": None,
        "wec": None,
        "sec": None,
        "dec": None,
        "total_energy": None,
        "status": "not_implemented",
    }
