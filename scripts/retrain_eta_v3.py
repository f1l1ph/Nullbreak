#!/usr/bin/env python3
"""T1-03: v3 eta-ridge retrain on pooled sweep-002+003+004 corrugated rows.

Same conventions as v2 (eta_transfer_analysis.py): target log10(eta),
ridge lambda 1e-3, material coupling via p = 1 - (eps0-1)/(eps0+1)
(p=0 for Au/conductor limit). The h/d>1 rows of sweep-004 probe curvature
the quadratic-in-h v2 form cannot express; candidates add cubic terms.

Mesh caveat (T1-02 / G8): the sweep-004 h/d=1.6 rows are NOT
mesh-converged (eta ny16 vs ny8 +23.7% at the probe; ny16 itself has no
ladder point above it). Their targets are biased low by an unknown >~24%,
so they are EXCLUDED from training by default — fitting them would bake
mesh error into the model and no LOO number over them is meaningful.
--with-16 includes them for diagnostics only (never ships).

Model selection: leave-one-out CV over the pooled set; best candidate by
LOO median (tie -> fewer features). Ship gate (task T1-03, absolute):
the chosen model ships as v3 ONLY if LOO median <= v2's 2.22% AND
LOO max <= 16% on the expanded domain. Otherwise the v2 model in
eta_ridge.json is kept byte-identical except for an advisory
"no_trust"/"v3_attempt" block, and the misfit region is documented in
docs/t1-eta-transfer.md as a no-trust zone.

--dry: fit on sweep-002+003 only (must reproduce v2's LOO 2.2%/15.6%
       as a machinery check) and do not write anything.
"""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data" / "t1_surrogate"
MODEL_PATH = REPO / "data" / "surrogate" / "eta_ridge.json"
RIDGE_LAMBDA = 1e-3

FEATURES = {                      # name -> f(h, l, p); l = log10(lam/d)
    "1": lambda h, l, p: 1.0,
    "h": lambda h, l, p: h,
    "h^2": lambda h, l, p: h * h,
    "l": lambda h, l, p: l,
    "l^2": lambda h, l, p: l * l,
    "h*l": lambda h, l, p: h * l,
    "h^2*l": lambda h, l, p: h * h * l,
    "h*l^2": lambda h, l, p: h * l * l,
    "p*h": lambda h, l, p: p * h,
    "p*h^2": lambda h, l, p: p * h * h,
    "p*h*l": lambda h, l, p: p * h * l,
    "p*l": lambda h, l, p: p * l,
    "h^3": lambda h, l, p: h ** 3,
    "h^3*l": lambda h, l, p: h ** 3 * l,
    "p*h^3": lambda h, l, p: p * h ** 3,
}
V2_NAMES = ["1", "h", "h^2", "l", "l^2", "h*l", "h^2*l", "h*l^2",
            "p*h", "p*h^2", "p*h*l", "p*l"]
CANDIDATES = {
    "v2-form (baseline)": V2_NAMES,
    "v2+h3": V2_NAMES + ["h^3"],
    "v2+h3+ph3": V2_NAMES + ["h^3", "p*h^3"],
    "v2+h3+h3l": V2_NAMES + ["h^3", "h^3*l"],
    "v2+h3+h3l+ph3": V2_NAMES + ["h^3", "h^3*l", "p*h^3"],
}
EPS0 = {"Au": None, "Si": 11.87, "SiO2": 3.801}


def p_of(material):
    e0 = EPS0[material]
    return 0.0 if e0 is None else 1.0 - (e0 - 1.0) / (e0 + 1.0)


def build_X(names, rows):
    return np.array([[FEATURES[n](r["h_over_d"], np.log10(r["lam_over_d"]),
                                  p_of(r["material"])) for n in names]
                     for r in rows])


def load_rows(sweeps, with_16=False):
    rows = []
    for s in sweeps:
        f = DATA / f"sweep-{s:03d}.jsonl"
        for ln in f.read_text().splitlines():
            r = json.loads(ln)
            # v2 convention (eta_transfer_analysis.load_corrugated): every
            # ok corrugated row counts, incl. width/mesh probes — they are
            # valid differential measurements vs their own matched flats.
            if r["status"] == "ok" and r.get("eta") and r["h_over_d"] > 0:
                # G8 mesh gate FAILED at h/d=1.6 (ny8 biased >~24% low,
                # ny16 unladdered) — mesh-soft targets never train.
                if r["h_over_d"] >= 1.6 and not with_16:
                    continue
                rows.append(r)
    return rows


def loo_cv(names, rows):
    X, y = build_X(names, rows), np.log10([r["eta"] for r in rows])
    errs = []
    for i in range(len(rows)):
        m = np.ones(len(rows), bool)
        m[i] = False
        A = X[m].T @ X[m] + RIDGE_LAMBDA * np.eye(X.shape[1])
        w = np.linalg.solve(A, X[m].T @ y[m])
        errs.append(abs(10 ** (X[i] @ w) - 10 ** y[i]) / 10 ** y[i])
    return np.array(errs)


def fit(names, rows):
    X, y = build_X(names, rows), np.log10([r["eta"] for r in rows])
    return np.linalg.solve(X.T @ X + RIDGE_LAMBDA * np.eye(X.shape[1]), X.T @ y)


GATE_MEDIAN = 0.022216338692630868   # v2's shipped LOO median (2.22%)
GATE_MAX = 0.16                      # task T1-03 gate


def main() -> int:
    dry = "--dry" in sys.argv
    with_16 = "--with-16" in sys.argv
    rows = load_rows((2, 3) if dry else (2, 3, 4), with_16=with_16)
    if not dry:
        n4 = sum(r.get("sweep") == 4 for r in rows)
        if n4 < 4:
            print(f"REFUSING: only {n4} clean sweep-004 corrugated rows (<4) "
                  "— sweep incomplete?")
            return 2
    print(f"pooled rows: {len(rows)} "
          f"({'sweeps 2+3 [DRY]' if dry else 'sweeps 2+3+4'}"
        f"{', INCL mesh-soft h/d=1.6 [diagnostic only]' if with_16 else ''})")

    results = {}
    for label, names in CANDIDATES.items():
        e = loo_cv(names, rows)
        per_mat = {m: float(np.median(e[[r['material'] == m for r in rows]]))
                   for m in ("Au", "Si", "SiO2")}
        results[label] = {"names": names, "median": float(np.median(e)),
                          "max": float(np.max(e)), "per_mat_median": per_mat}
        print(f"{label:22s} LOO median={np.median(e):6.2%} max={np.max(e):6.2%} "
              f"(Au {per_mat['Au']:.2%} Si {per_mat['Si']:.2%} "
              f"SiO2 {per_mat['SiO2']:.2%})")

    chosen = min(results, key=lambda k: (results[k]["median"],
                                         len(results[k]["names"])))
    r = results[chosen]
    passes = r["median"] <= GATE_MEDIAN and r["max"] <= GATE_MAX
    print(f"\nbest form: {chosen} — median={r['median']:.2%} max={r['max']:.2%}")
    print(f"ship gate (median <= {GATE_MEDIAN:.2%} AND max <= {GATE_MAX:.0%}): "
          + ("PASS -> ship v3" if passes else "FAIL -> keep v2"))
    if dry:
        print("[dry] nothing written")
        return 0
    if with_16:
        print("[--with-16] diagnostic pool — never ships; nothing written")
        return 0

    model = json.loads(MODEL_PATH.read_text())
    selection = {k: {kk: v[kk] for kk in ("median", "max")}
                 for k, v in results.items()}
    if not passes:
        # v2 stays byte-identical in model/coef; record the attempt +
        # machine-readable no-trust zones for the propose step (T1-05).
        model["no_trust"] = [
            "h/d >= 1.6: SCUFF truth mesh-soft (G8 ny16/ny8 +23.7%) AND "
            "v2 underpredicts 18-60% with material ranking inverted",
            "lam/d = 0.25 at h/d >= 1.0: v2 extrapolation err 17%; "
            "pooled refit LOO still ~14% there",
        ]
        model["v3_attempt_2026-07-12"] = {
            "verdict": "gate FAILED - v2 kept",
            "pool": f"{len(rows)} corrugated rows (sweeps 2+3+4, "
                    "h/d>=1.6 excluded as mesh-soft)",
            "gate": {"median": GATE_MEDIAN, "max": GATE_MAX},
            "best": {"form": chosen, "median": r["median"], "max": r["max"]},
            "selection": selection,
            "note": "LOO CV, not an untouched holdout",
        }
        MODEL_PATH.write_text(json.dumps(model, indent=1) + "\n")
        print(f"kept v2; advisory no_trust/v3_attempt recorded in "
              f"{MODEL_PATH.relative_to(REPO)}")
        return 0

    names = r["names"]
    coef = fit(names, rows)
    prev = {k: model[k] for k in ("model", "features", "coef", "loo_cv",
                                  "error_band") if k in model}
    domain = "lam/d in [0.25,4], h/d in [0.2,1.3], gaps 50-100 nm"
    model.update({
        "model": f"v3: log10_eta ~ ridge({chosen}), pooled sweep-002+003+004",
        "error_band": (f"LOO CV: median {r['median']:.1%}, "
                       f"max {r['max']:.1%} ({domain}); "
                       "LOO is not an untouched holdout"),
        "features": names,
        "lambda": RIDGE_LAMBDA,
        "coef": [float(c) for c in coef],
        "loo_cv": {"median": r["median"], "max": r["max"],
                   "per_material_median": r["per_mat_median"]},
        "fitted_on": [x["run_id"] for x in rows],
        "selection": selection,
        "v2_previous": prev,
    })
    MODEL_PATH.write_text(json.dumps(model, indent=1) + "\n")
    print(f"wrote {MODEL_PATH.relative_to(REPO)} "
          f"(form: {chosen}, {len(names)} features, n={len(rows)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
