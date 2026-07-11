#!/usr/bin/env python3
"""Material-transfer analysis of the corrugation factor eta (blueprint 40).

Task 5a follow-through: the eta-ratio retarget alone did NOT fix material
transfer — this script pins down why, deterministically, and saves the model
that actually works.

Measurements (all on the frozen sweep-001/002 dataset, material-transfer
split: train = flat + Au corrugated, holdout = Si + SiO2 corrugated, n=8):

1. MLP seed variance, both targets. Single-seed holdout medians swing
   20-82% (raw |E/A| target) and 19-140% (eta target) over seeds — the
   recorded 42.79% baseline was one draw from a wide distribution, not a
   stable number. With 37 training rows a (32,32) MLP's extrapolation is
   initialization-dominated. (Run with --mlp; slow-ish, ~2 min.)

2. Universal-eta floor (model-free). eta(gap, lam/d, h/d) copied from the
   matching Au row: median 2.2%, max 45.2%. The corrugation factor is
   nearly material-universal EXCEPT SiO2 in the diffraction regime
   (lam/d <= 1), where it deviates 15-45%. That structure — not target
   parameterization — is the transfer problem.

3. Ridge universal-eta model (the production answer for now): log10(eta)
   ~ poly(h/d, log10 lam/d) fitted on Au corrugated rows only, applied to
   all materials, E/A = eta * exact_reference(material, gap). Holdout
   median ~2.2%, max ~47% (the SiO2 diffraction points). Deterministic
   (closed form), 8 coefficients. Saved to data/surrogate/eta_ridge.json.

Consequence for blueprint 40: the binding lever is targeted non-Au
corrugated DATA in the lam/d <= 1 regime (SiO2 especially); model/target
tweaks cannot beat the universal-eta floor without it.
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data/t1_surrogate/sweep-002.jsonl"
OUT_JSON = REPO / "data/surrogate/eta-transfer-analysis.json"
RIDGE_JSON = REPO / "data/surrogate/eta_ridge.json"

FEATURE_NAMES = ["1", "h", "h^2", "l", "l^2", "h*l", "h^2*l", "h*l^2"]


def eta_features(h_over_d: float, lam_over_d: float) -> list:
    """Polynomial features in (h/d, log10 lam/d) for the ridge eta model."""
    h, l = float(h_over_d), float(np.log10(lam_over_d))
    return [1.0, h, h * h, l, l * l, h * l, h * h * l, h * l * l]


def predict_log10_eta(coef, h_over_d, lam_over_d) -> float:
    return float(np.dot(coef, eta_features(h_over_d, lam_over_d)))


def load_corrugated():
    rows = [json.loads(ln) for ln in DATA.read_text().splitlines() if ln]
    return [r for r in rows
            if r.get("status") == "ok" and r.get("h_over_d", 0) > 0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mlp", action="store_true",
                    help="also run the (slow) MLP seed-variance measurement")
    ap.add_argument("--ridge-lambda", type=float, default=1e-3)
    args = ap.parse_args()

    corr = load_corrugated()
    au = {(r["gap_nm"], r["lam_over_d"], r["h_over_d"]): r["eta"]
          for r in corr if r["material"] == "Au"}
    report = {"timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "split": "train: flat + Au corrugated; holdout: Si+SiO2 corrugated"}

    # -- 2. model-free universal-eta floor ---------------------------------
    floor = []
    for r in corr:
        if r["material"] == "Au":
            continue
        key = (r["gap_nm"], r["lam_over_d"], r["h_over_d"])
        if key in au:
            floor.append({"material": r["material"], "gap_nm": key[0],
                          "lam_over_d": key[1], "h_over_d": key[2],
                          "eta": r["eta"], "eta_au": au[key],
                          "rel_dev": abs(r["eta"] - au[key]) / r["eta"]})
    devs = np.array([f["rel_dev"] for f in floor])
    report["universal_eta_floor"] = {
        "median": float(np.median(devs)), "max": float(np.max(devs)),
        "n": len(floor), "rows": floor,
        "note": "SiO2 at lam/d<=1 carries all the large deviations",
    }

    # -- 3. ridge universal-eta model (fit on Au only) ---------------------
    tr = [r for r in corr if r["material"] == "Au"]
    ho = [r for r in corr if r["material"] != "Au"]
    Xtr = np.array([eta_features(r["h_over_d"], r["lam_over_d"]) for r in tr])
    ytr = np.log10([r["eta"] for r in tr])
    lam = args.ridge_lambda
    coef = np.linalg.solve(Xtr.T @ Xtr + lam * np.eye(Xtr.shape[1]), Xtr.T @ ytr)
    def rel_err(rows):
        pred = np.array([10 ** predict_log10_eta(coef, r["h_over_d"], r["lam_over_d"])
                         for r in rows])
        eta = np.array([r["eta"] for r in rows])
        return np.abs(pred - eta) / eta
    rel_tr, rel_ho = rel_err(tr), rel_err(ho)
    report["ridge_universal_eta"] = {
        "lambda": lam, "features": FEATURE_NAMES,
        "coef": [float(c) for c in coef],
        "train_au_median": float(np.median(rel_tr)),
        "holdout_median": float(np.median(rel_ho)),
        "holdout_max": float(np.max(rel_ho)),
    }
    RIDGE_JSON.parent.mkdir(parents=True, exist_ok=True)
    RIDGE_JSON.write_text(json.dumps({
        "model": "log10_eta ~ ridge(poly(h/d, log10 lam/d)), Au-corrugated fit",
        "usage": "E/A = 10**predict * exact_flat_reference(material, gap); "
                 "error band: ~2% median, up to ~47% for SiO2 at lam/d<=1",
        "features": FEATURE_NAMES, "lambda": lam,
        "coef": [float(c) for c in coef],
        "fitted_on": [r["run_id"] for r in tr],
    }, indent=1))

    # -- 1. MLP seed variance (optional, slow) ------------------------------
    if args.mlp:
        sys.path.insert(0, str(REPO / "surrogate" / "src"))
        from surrogate.data import load_sweeps
        from surrogate.model import apply
        from surrogate.train import train
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "lifshitz_ref", REPO / "scripts/lifshitz_ref.py")
        lif = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(lif)
        ds = load_sweeps(REPO / "data/t1_surrogate/sweep-001.jsonl", DATA)
        cache, refs = {}, []
        for r in ds["rows"]:
            k = (r["material"], float(r["gap_nm"]))
            if k not in cache:
                d = k[1] * 1e-9
                cache[k] = (lif.pec(d) if k[0] == "PEC"
                            else lif.lifshitz_E_per_A(d, lif.EPS[k[0]]))
            refs.append(cache[k])
        y_eta = ds["y"] - np.log10(-np.array(refs))
        mask = np.array([r.get("geometry_id") == 1 and r["material"] in ("Si", "SiO2")
                         for r in ds["rows"]])
        out = {}
        for name, y in (("raw_log10EA", ds["y"]), ("eta", y_eta)):
            meds = []
            for seed in range(4):
                p, _ = train(ds["X"][~mask], y[~mask], steps=4000, seed=seed)
                pred = np.array(apply(p, ds["X"][mask].astype("float32")))
                meds.append(float(np.median(
                    np.abs(10.0 ** pred - 10.0 ** y[mask]) / 10.0 ** y[mask])))
            out[name] = {"holdout_median_by_seed": meds}
        report["mlp_seed_variance"] = out

    OUT_JSON.write_text(json.dumps(report, indent=1))
    f, g = report["universal_eta_floor"], report["ridge_universal_eta"]
    print(f"universal-eta floor: median {f['median']:.1%}, max {f['max']:.1%} (n={f['n']})")
    print(f"ridge universal-eta: train(Au) {g['train_au_median']:.1%}, "
          f"holdout median {g['holdout_median']:.1%}, max {g['holdout_max']:.1%}")
    if args.mlp:
        for k, v in report["mlp_seed_variance"].items():
            print(f"MLP[{k}] holdout median by seed: "
                  + ", ".join(f"{m:.1%}" for m in v["holdout_median_by_seed"]))
    print(f"wrote {OUT_JSON.relative_to(REPO)} and {RIDGE_JSON.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
