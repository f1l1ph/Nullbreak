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
        # geometry_id 0 (plates) + flat-convention (h/d, log lam/d) = (0, 0)
        X.append([np.log10(r["gap_nm"]), *onehot, 0.0, 0.0, 0.0])
        e = r["energy_per_area_J_m2"]
        if e >= 0:
            raise ValueError(f"non-negative energy in {r['run_id']}: {e}")
        y.append(np.log10(-e))
    return {"X": np.array(X), "y": np.array(y), "rows": rows}


def load_sweeps(flat_path, corr_path=None) -> dict:
    """Load sweep-001 (flat) + optional sweep-002 (corrugated ribbon) rows.

    Corrugated rows use the eta-based estimate ``energy_per_area_J_m2_est``
    (eta x Lifshitz flat reference; see docs/t1-sweep-001.md + the sweep-002
    design diary) and carry geometry_id=1 with (h/d, log10 lambda/d) features.
    Rows with status != "ok" (QC gates) are EXCLUDED and counted.
    """
    import numpy as np
    from surrogate.model import MATERIALS

    X, y, rows, skipped = [], [], [], 0
    for r in (json.loads(ln) for ln in Path(flat_path).read_text().splitlines() if ln):
        onehot = [1.0 if r["material"] == m else 0.0 for m in MATERIALS]
        X.append([np.log10(r["gap_nm"]), *onehot, 0.0, 0.0, 0.0])
        y.append(np.log10(-r["energy_per_area_J_m2"]))
        rows.append(r)
    if corr_path and Path(corr_path).exists():
        for r in (json.loads(ln) for ln in Path(corr_path).read_text().splitlines() if ln):
            if r.get("status") != "ok" or r.get("h_over_d", 0) == 0:
                skipped += 1 if r.get("status") != "ok" else 0
                continue
            e = r.get("energy_per_area_J_m2_est")
            if e is None or e >= 0:
                skipped += 1
                continue
            onehot = [1.0 if r["material"] == m else 0.0 for m in MATERIALS]
            X.append([np.log10(r["gap_nm"]), *onehot, 1.0,
                      r["h_over_d"], np.log10(r["lam_over_d"])])
            y.append(np.log10(-e))
            rows.append(r)
    return {"X": np.array(X), "y": np.array(y), "rows": rows,
            "n_skipped_qc": skipped}
