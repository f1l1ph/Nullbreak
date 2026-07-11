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
DATA3 = REPO / "data/t1_surrogate/sweep-003.jsonl"
OUT_JSON = REPO / "data/surrogate/eta-transfer-analysis.json"
RIDGE_JSON = REPO / "data/surrogate/eta_ridge.json"

FEATURE_NAMES = ["1", "h", "h^2", "l", "l^2", "h*l", "h^2*l", "h*l^2"]
# v2 material-coupled terms: p = 1 - (eps0-1)/(eps0+1), the static-limit
# reflectivity DEFICIT (p=0 for a conductor). Sweep-003 showed the
# corrugation response is material-coupled exactly where p is large
# (SiO2, short lam/d, tall corrugation) — these interactions carry it.
FEATURE_NAMES_V2 = FEATURE_NAMES + ["p*h", "p*h^2", "p*h*l", "p*l"]
EPS0 = {"Au": None, "Si": 11.87, "SiO2": 3.801}  # None -> conductor, p = 0


def _p_material(material: str) -> float:
    eps0 = EPS0[material]
    if eps0 is None:
        return 0.0
    return 1.0 - (eps0 - 1.0) / (eps0 + 1.0)


def eta_features(h_over_d: float, lam_over_d: float) -> list:
    """Polynomial features in (h/d, log10 lam/d) for the ridge eta model."""
    h, l = float(h_over_d), float(np.log10(lam_over_d))
    return [1.0, h, h * h, l, l * l, h * l, h * h * l, h * l * l]


def eta_features_v2(h_over_d: float, lam_over_d: float, material: str) -> list:
    h, l = float(h_over_d), float(np.log10(lam_over_d))
    p = _p_material(material)
    return eta_features(h_over_d, lam_over_d) + [p * h, p * h * h, p * h * l, p * l]


def predict_log10_eta(coef, h_over_d, lam_over_d) -> float:
    return float(np.dot(coef, eta_features(h_over_d, lam_over_d)))


def predict_log10_eta_v2(coef, h_over_d, lam_over_d, material) -> float:
    return float(np.dot(coef, eta_features_v2(h_over_d, lam_over_d, material)))


def load_corrugated(include_sweep3: bool = True):
    paths = [DATA] + ([DATA3] if include_sweep3 and DATA3.exists() else [])
    rows = []
    for p in paths:
        rows += [json.loads(ln) for ln in p.read_text().splitlines() if ln]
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
    # -- 3b. v2 material-coupled ridge (production; pooled fit, LOO CV) ----
    X2 = np.array([eta_features_v2(r["h_over_d"], r["lam_over_d"], r["material"])
                   for r in corr])
    y2 = np.log10([r["eta"] for r in corr])
    def _fit(X, y):
        return np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T @ y)
    loo = []
    for i in range(len(corr)):
        m = np.ones(len(corr), bool)
        m[i] = False
        w = _fit(X2[m], y2[m])
        loo.append(abs(10 ** (X2[i] @ w) - 10 ** y2[i]) / 10 ** y2[i])
    loo = np.array(loo)
    coef2 = _fit(X2, y2)
    per_mat = {m: {"median": float(np.median(loo[[r["material"] == m for r in corr]])),
                   "max": float(np.max(loo[[r["material"] == m for r in corr]]))}
               for m in ("Au", "Si", "SiO2")}
    report["ridge_material_coupled_v2"] = {
        "lambda": lam, "features": FEATURE_NAMES_V2,
        "coef": [float(c) for c in coef2],
        "loo_cv_median": float(np.median(loo)),
        "loo_cv_max": float(np.max(loo)),
        "loo_cv_per_material": per_mat,
        "n_rows": len(corr),
    }

    RIDGE_JSON.parent.mkdir(parents=True, exist_ok=True)
    RIDGE_JSON.write_text(json.dumps({
        "model": "v2: log10_eta ~ ridge(poly(h/d, log10 lam/d) + p*interactions), "
                 "pooled Au+Si+SiO2 corrugated fit (sweep-002 + sweep-003)",
        "usage": "E/A = 10**predict_log10_eta_v2(coef, h/d, lam/d, material) * "
                 "exact_flat_reference(material, gap); p = 1-(eps0-1)/(eps0+1)",
        "error_band": "LOO CV: median ~2%, max ~16% (all materials, "
                      "lam/d in [0.5,4], h/d in [0.2,1])",
        "features": FEATURE_NAMES_V2, "lambda": lam, "eps0": EPS0,
        "coef": [float(c) for c in coef2],
        "loo_cv": {"median": float(np.median(loo)), "max": float(np.max(loo)),
                   "per_material": per_mat},
        "fitted_on": [r["run_id"] for r in corr],
        "v1_universal": {
            "model": "log10_eta ~ ridge(poly(h/d, log10 lam/d)), Au-only fit",
            "features": FEATURE_NAMES, "coef": [float(c) for c in coef],
            "note": "kept for comparison; SiO2 at lam/d<=2 unusable (to 69%)",
        },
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
    v2 = report["ridge_material_coupled_v2"]
    print(f"universal-eta floor: median {f['median']:.1%}, max {f['max']:.1%} (n={f['n']})")
    print(f"ridge universal-eta: train(Au) {g['train_au_median']:.1%}, "
          f"holdout median {g['holdout_median']:.1%}, max {g['holdout_max']:.1%}")
    print(f"ridge v2 material-coupled ({v2['n_rows']} rows, LOO CV): "
          f"median {v2['loo_cv_median']:.1%}, max {v2['loo_cv_max']:.1%}")
    for m, e in v2["loo_cv_per_material"].items():
        print(f"  {m:5}: median {e['median']:.1%}, max {e['max']:.1%}")
    if args.mlp:
        for k, v in report["mlp_seed_variance"].items():
            print(f"MLP[{k}] holdout median by seed: "
                  + ", ".join(f"{m:.1%}" for m in v["holdout_median_by_seed"]))
    print(f"wrote {OUT_JSON.relative_to(REPO)} and {RIDGE_JSON.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
