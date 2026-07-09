"""Dataset loading and preprocessing for surrogate training."""

import json
from pathlib import Path

import numpy as np


def load_dataset(path: str) -> dict:
    """Load SCUFF-EM run results as training data.

    Returns dict with:
        X: geometry parameter vectors
        y: [energy_density, total_energy_per_area]
        families: geometry family labels (for train/val split)
    """
    artifact_dir = Path(path)
    samples = []

    for json_file in artifact_dir.glob("*.json"):
        with open(json_file) as f:
            data = json.load(f)
        samples.append(data)

    if not samples:
        return {"X": np.array([]), "y": np.array([]), "families": []}

    # TODO: implement actual feature extraction once data format is finalized
    return {"X": np.array([]), "y": np.array([]), "families": []}


def split_by_family(X, y, families, test_family: str) -> tuple:
    """Train/val split by geometry family to test generalization honestly."""
    train_idx = [i for i, f in enumerate(families) if f != test_family]
    val_idx = [i for i, f in enumerate(families) if f == test_family]
    return (
        (X[train_idx], y[train_idx]),
        (X[val_idx], y[val_idx]),
    )
