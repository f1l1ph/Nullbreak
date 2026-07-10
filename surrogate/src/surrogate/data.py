"""Load the T1 SCUFF-EM sweep JSONL as surrogate training data."""

import json
from pathlib import Path

import numpy as np

from surrogate.model import MATERIALS


def load_sweep(path) -> dict:
    """Load a sweep JSONL (scripts/run_t1_sweep.py format).

    Returns dict with:
        X: (n, INPUT_DIM) float array of descriptors
        y: (n,) float array of log10|E/A| targets
        rows: the raw records (provenance: config_hash, git_sha, ...)
    """
    rows = [json.loads(ln) for ln in Path(path).read_text().splitlines() if ln]
    X, y = [], []
    for r in rows:
        onehot = [1.0 if r["material"] == m else 0.0 for m in MATERIALS]
        X.append([np.log10(r["gap_nm"]), *onehot, 0.0])  # geometry_id 0: plates
        e = r["energy_per_area_J_m2"]
        if e >= 0:
            raise ValueError(f"non-negative energy in {r['run_id']}: {e}")
        y.append(np.log10(-e))
    return {"X": np.array(X), "y": np.array(y), "rows": rows}
