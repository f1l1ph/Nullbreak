"""Tests for the T1 Casimir surrogate scaffold (Task J).

All fast (CPU, no Docker): synthetic power-law recovery pins that the
model/optimizer actually learn the physics-shaped target; contract tests pin
featurization, determinism, and save/load; a real-data smoke trains on
whatever sweep rows exist (skipped if the sweep file is absent).
"""

import json
from pathlib import Path

import jax
import numpy as np
import pytest

from surrogate.data import load_sweep
from surrogate.model import (INPUT_DIM, MATERIALS, apply, featurize,
                             init_params, load_params, predict_energy,
                             save_params)
from surrogate.train import train

SWEEP = Path(__file__).resolve().parents[2] / "data/t1_surrogate/sweep-001.jsonl"


def _synthetic(n_per=8, seed=0):
    """PEC-like law with material offsets: log10|E| = a - 3*log10(gap) + off."""
    rng = np.random.default_rng(seed)
    offsets = {"PEC": 0.0, "Au": -0.3, "Si": -0.6, "SiO2": -1.2}
    X, y = [], []
    for m in MATERIALS:
        for g in np.geomspace(10, 500, n_per):
            X.append(np.array(featurize(g, m)))
            y.append(-3.35 - 3.0 * np.log10(g) + offsets[m]
                      + rng.normal(0, 0.01))
    return np.array(X), np.array(y)


def test_featurize_shape_and_validation():
    x = featurize(100.0, "Au")
    assert x.shape == (INPUT_DIM,)
    assert float(x[0]) == pytest.approx(2.0)      # log10(100)
    assert [float(v) for v in x[1:5]] == [0.0, 1.0, 0.0, 0.0]
    assert [float(v) for v in x[6:8]] == [0.0, 0.0]   # flat: (h/d, log lam/d)
    xc = featurize(50.0, "Au", geometry_id=1, h_over_d=0.5,
                   log10_lambda_over_d=0.6)
    assert [round(float(v), 3) for v in xc[5:8]] == [1.0, 0.5, 0.6]
    with pytest.raises(ValueError, match="unknown material"):
        featurize(100.0, "unobtainium")


def test_init_deterministic_and_apply_shape():
    p1 = init_params(jax.random.PRNGKey(7))
    p2 = init_params(jax.random.PRNGKey(7))
    assert all(bool((p1[k] == p2[k]).all()) for k in p1)
    X, _ = _synthetic(n_per=3)
    out = apply(p1, X)
    assert out.shape == (X.shape[0],)


def test_learns_synthetic_power_law(tmp_path):
    """The scaffold must recover a physics-shaped target to ~1% in log space."""
    X, y = _synthetic()
    params, history = train(X, y, steps=1500, seed=1,
                            log_path=tmp_path / "log.jsonl")
    assert history[-1]["mae_log10"] < 0.02          # ~<5% in linear space
    assert history[-1]["loss"] < history[0]["loss"] / 100
    # metrics logged as JSONL
    recs = [json.loads(l) for l in (tmp_path / "log.jsonl").read_text().splitlines()]
    assert recs[-1]["step"] == 1499 and "median_rel_err" in recs[-1]


def test_save_load_roundtrip(tmp_path):
    params = init_params(jax.random.PRNGKey(3))
    save_params(params, tmp_path / "p.json")
    loaded = load_params(tmp_path / "p.json")
    X, _ = _synthetic(n_per=2)
    assert np.allclose(apply(params, X), apply(loaded, X))


def test_predict_energy_sign_and_scale():
    X, y = _synthetic()
    params, _ = train(X, y, steps=800, seed=2)
    e = predict_energy(params, 100.0, "PEC")
    assert e < 0, "Casimir energy must come out negative"
    # synthetic law at 100nm PEC: log10|E| = -3.35 - 6 = -9.35
    assert 10 ** -9.35 * 0.5 < -e < 10 ** -9.35 * 2.0


def test_real_sweep_smoke(tmp_path):
    """Train on whatever validated sweep rows exist; interpolation smoke only."""
    if not SWEEP.exists():
        pytest.skip("sweep-001.jsonl not present")
    ds = load_sweep(SWEEP)
    if len(ds["y"]) < 5:
        pytest.skip(f"only {len(ds['y'])} sweep rows so far")
    params, history = train(ds["X"], ds["y"], steps=1500, seed=0,
                            log_path=tmp_path / "log.jsonl")
    assert history[-1]["loss"] < history[0]["loss"] / 10
    # tiny dataset: the net should at least interpolate its training rows
    assert history[-1]["median_rel_err"] < 0.30
