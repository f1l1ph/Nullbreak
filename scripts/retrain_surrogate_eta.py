#!/usr/bin/env python3
"""Retrain the T1 surrogate on an eta-ratio target (blueprint 40, lever 1).

Motivation: the sweep-002 retrain measured HOLDOUT 42.79% median rel err
(material-transfer split) with the raw log10|E/A| target — the model wastes
capacity re-learning the exact Lifshitz flat reference across ~6 decades.
This variant subtracts the exact reference: the target becomes

    y_eta = log10|E/A| - log10|E_ref(material, gap)|

which is exactly log10(eta) for corrugated rows (eta = E(h)/E(0)) and the
small SCUFF-vs-reference solver residual for flat rows. E_ref is analytic
PEC for PEC rows and the zero-T Lifshitz integral (scripts/lifshitz_ref.py)
for Au/Si/SiO2. At inference: E/A = 10**y_eta_pred * E_ref(material, gap).

Everything else — features, architecture, split, steps, seed — is identical
to scripts/retrain_surrogate.py, so train/holdout numbers are a clean A/B
vs the 0.89% / 42.79% baseline. Params go to params_eta.json (the baseline
params.json is NOT overwritten).

Self-check (always on): the corrugated y_eta must equal log10(row.eta) to
1e-6 — guards against a reference-model mismatch with the sweep pipeline.
"""
import argparse
import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "surrogate" / "src"))
import numpy as np                                  # noqa: E402
from surrogate.data import load_sweeps              # noqa: E402
from surrogate.model import apply, save_params      # noqa: E402
from surrogate.train import train                   # noqa: E402


def _load_lifshitz():
    spec = importlib.util.spec_from_file_location(
        "lifshitz_ref", REPO / "scripts" / "lifshitz_ref.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def reference_E_per_A(rows) -> np.ndarray:
    """Exact flat reference E/A (J/m^2, negative) per row, cached per
    (material, gap)."""
    lif = _load_lifshitz()
    cache = {}
    refs = []
    for r in rows:
        key = (r["material"], float(r["gap_nm"]))
        if key not in cache:
            d = key[1] * 1e-9
            if key[0] == "PEC":
                cache[key] = lif.pec(d)
            else:
                cache[key] = lif.lifshitz_E_per_A(d, lif.EPS[key[0]])
        refs.append(cache[key])
    return np.array(refs)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=4000)
    args = ap.parse_args()

    ds = load_sweeps(REPO / "data/t1_surrogate/sweep-001.jsonl",
                     REPO / "data/t1_surrogate/sweep-002.jsonl")
    rows = ds["rows"]
    refs = reference_E_per_A(rows)
    y_eta = ds["y"] - np.log10(-refs)

    # Self-check: corrugated target must be exactly log10(eta) from the sweep.
    corr = np.array([r.get("geometry_id") == 1 for r in rows])
    eta_logged = np.array([np.log10(r["eta"]) for r, c in zip(rows, corr) if c])
    dev = np.max(np.abs(y_eta[corr] - eta_logged))
    if dev > 1e-6:
        print(f"SELF-CHECK FAILED: corrugated y_eta vs log10(eta) dev {dev:.2e}"
              " — reference model mismatch with the sweep pipeline; aborting.")
        return 2
    print(f"self-check: corrugated target == log10(eta) (max dev {dev:.1e}); "
          f"flat residual band {np.min(y_eta[~corr]):+.4f}..{np.max(y_eta[~corr]):+.4f} log10")

    holdout = np.array([r.get("geometry_id") == 1 and r["material"] in ("Si", "SiO2")
                        for r in rows])
    Xtr, ytr = ds["X"][~holdout], y_eta[~holdout]
    Xho, yho = ds["X"][holdout], y_eta[holdout]
    params, hist = train(Xtr, ytr, steps=args.steps, seed=0,
                         log_path=REPO / "data/surrogate/training-log.jsonl",
                         log_extra={"phase": "eta-retrain",
                                    "target": "log10_eta_vs_exact_ref",
                                    "n_holdout": int(holdout.sum())})
    save_params(params, REPO / "data/surrogate/params_eta.json")
    print(f"train: {hist[-1]['median_rel_err']:.2%} median rel err "
          f"({len(ytr)} rows)")

    pred = np.array(apply(params, Xho.astype("float32")))
    rel = np.abs(10.0**pred - 10.0**yho) / 10.0**yho
    print(f"HOLDOUT (Si+SiO2 corrugated, n={int(holdout.sum())}): "
          f"median rel err {np.median(rel):.2%} "
          f"(reconstructed E/A error is identical — the reference is exact). "
          f"Baseline (raw-|E/A| target): 42.79%.")
    for mat in ("Si", "SiO2"):
        m = np.array([r["material"] == mat for r, h in zip(rows, holdout) if h])
        print(f"  {mat}: median {np.median(rel[m]):.2%}, max {np.max(rel[m]):.2%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
