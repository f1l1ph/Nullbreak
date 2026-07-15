#!/usr/bin/env python3
"""T1-03/iter-3+4: v3 eta-ridge retrain on pooled sweep-002..006 corrugated rows.

Same conventions as v2 (eta_transfer_analysis.py): target log10(eta),
ridge lambda 1e-3, material coupling via p = 1 - (eps0-1)/(eps0+1)
(p=0 for Au/conductor limit).

Sweep-005 changes vs the first (failed) v3 attempt:
- The G8 ny ladder CONVERGED at the h/d=1.6 corner (ny16->ny32 7.6% < 10%),
  so h/d=1.6 geometries with a mesh-converged row (finest ny >= 16 backed
  by a ladder) are now trainable. Per geometry (material,gap,lod,hod,w)
  only the FINEST-ny row trains; geometries whose finest row is ny8 at
  h/d >= 1.6 stay excluded (mesh-soft, biased ~19-25% low). QC_FLAG rows
  whose flag is the G8 pair deviation are accepted: the flag indicts the
  ny8 partner, not the finer row carrying it.
- Residual mesh softness on ny16-finest rows is ~6-9% LOW (ladder ratio
  r ~= 0.4); targets are measured values, NOT Richardson-corrected.
- eta(25nm) != eta(50nm) measured (2.229 vs 2.480 at Au lod0.5 hod1.0):
  gap-feature candidates g*h, g*h^2 with g = log10(gap/50nm), plus the
  hinge gm = min(g, 0) (100 nm rows showed no gap effect under v2; the
  deviation appears only BELOW 50 nm). Bare "g" is excluded: eta(h=0)=1
  at every gap, so gap terms must vanish with h. With only ONE trusted
  25 nm row, any gap coefficient is single-row-determined and its LOO
  error is a pure extrapolation test — expected to gate-fail until
  sweep-006 supplies more 25 nm rows.

Sweep-006 changes (2026-07-14, unblock criteria from the predictions
JSON all met): 5 trusted 25 nm corrugated rows (4 Au spanning hod
0.5-1.6 + 1 Si), 3 mesh-converged Au h/d=1.6 geometries, SiO2 + Si
corner rows at ny16, and a lod=0.25 ny16 row outside the corner. The
gap features (g*h, gm*h, ...) are now multi-row-determined; measured
gap ratio is material-universal within 0.4% (H2, sweep-006 scoring).

v3 restructure (2026-07-15): after THREE global-refit gate failures
(2.70%/13.7% -> 4.05%/32.9% -> 3.84%/78.6%) with a FORM diagnosis, the
global ridge scan below is retained as a DIAGNOSTIC only (recorded to
eta_ridge.json under global_ridge_diagnostic_<date>). The production
re-fit path is the HYBRID (surrogate/src/surrogate/hybrid_v3.py): its
form components — gap-coupling constants, mesh-shift table, gap-ratio
table — are refit from the pool, its overrides update by construction,
and its hard ship gate is the frozen sweep-006 benchmark (fit on
sweeps 2-5 must keep reproducing the pre-registered 3.03%/9.76%).
The hybrid ships to eta_ridge.json under key "v3" (status provisional
until the pre-registered sweep-007 gate passes); the top-level v2
coefficients stay byte-identical — they ARE v3's R6 fallback component.
The form-vs-override split is the v3 novelty: overrides are data,
forms are the refit surface, and the two are never conflated in the
error accounting (tiers T0-T4).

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
DATE = "2026-07-15"
SWEEPS_FULL = (2, 3, 4, 5, 6)

FEATURES = {          # name -> f(h, l, p, g); l = log10(lam/d), g = log10(gap/50nm)
    "1": lambda h, l, p, g: 1.0,
    "h": lambda h, l, p, g: h,
    "h^2": lambda h, l, p, g: h * h,
    "l": lambda h, l, p, g: l,
    "l^2": lambda h, l, p, g: l * l,
    "h*l": lambda h, l, p, g: h * l,
    "h^2*l": lambda h, l, p, g: h * h * l,
    "h*l^2": lambda h, l, p, g: h * l * l,
    "p*h": lambda h, l, p, g: p * h,
    "p*h^2": lambda h, l, p, g: p * h * h,
    "p*h*l": lambda h, l, p, g: p * h * l,
    "p*l": lambda h, l, p, g: p * l,
    "h^3": lambda h, l, p, g: h ** 3,
    "h^3*l": lambda h, l, p, g: h ** 3 * l,
    "p*h^3": lambda h, l, p, g: p * h ** 3,
    # gap features vanish as h -> 0 (eta(h=0) = 1 at every gap)
    "g*h": lambda h, l, p, g: g * h,
    "g*h^2": lambda h, l, p, g: g * h * h,
    "gm*h": lambda h, l, p, g: min(g, 0.0) * h,
    "gm*h^2": lambda h, l, p, g: min(g, 0.0) * h * h,
}
V2_NAMES = ["1", "h", "h^2", "l", "l^2", "h*l", "h^2*l", "h*l^2",
            "p*h", "p*h^2", "p*h*l", "p*l"]
CANDIDATES = {
    "v2-form (baseline)": V2_NAMES,
    "v2+h3": V2_NAMES + ["h^3"],
    "v2+h3+ph3": V2_NAMES + ["h^3", "p*h^3"],
    "v2+h3+h3l": V2_NAMES + ["h^3", "h^3*l"],
    "v2+h3+h3l+ph3": V2_NAMES + ["h^3", "h^3*l", "p*h^3"],
    "v2+gh": V2_NAMES + ["g*h"],
    "v2+gmh": V2_NAMES + ["gm*h"],
    "v2+gmh2": V2_NAMES + ["gm*h^2"],
    "v2+h3+gmh": V2_NAMES + ["h^3", "gm*h"],
    "v2+h3+h3l+gmh": V2_NAMES + ["h^3", "h^3*l", "gm*h"],
    "v2+h3+h3l+gmh2": V2_NAMES + ["h^3", "h^3*l", "gm*h^2"],
}
EPS0 = {"Au": None, "Si": 11.87, "SiO2": 3.801}


def p_of(material):
    e0 = EPS0[material]
    return 0.0 if e0 is None else 1.0 - (e0 - 1.0) / (e0 + 1.0)


def build_X(names, rows):
    return np.array([[FEATURES[n](r["h_over_d"], np.log10(r["lam_over_d"]),
                                  p_of(r["material"]),
                                  np.log10(r["gap_nm"] / 50.0)) for n in names]
                     for r in rows])


def load_rows(sweeps, with_16=False):
    """Pool corrugated rows, one per geometry at the FINEST available ny.

    v2 convention (eta_transfer_analysis.load_corrugated): every ok
    corrugated row counts, incl. width probes — they are valid
    differential measurements vs their own matched flats. New for
    sweeps >= 5: QC_FLAG rows whose flag is the G8 pair deviation are
    accepted (the flag indicts the ny8 partner, not the finer row);
    per (material, gap, lod, hod, w) only the finest-ny row trains;
    h/d >= 1.6 geometries whose finest row is still ny8 are mesh-soft
    (biased ~19-25% low) and stay excluded unless --with-16.
    """
    by_geom = {}
    for s in sweeps:
        f = DATA / f"sweep-{s:03d}.jsonl"
        for ln in f.read_text().splitlines():
            r = json.loads(ln)
            g8_flag = r["status"] == "QC_FLAG" and str(
                r.get("bug", "")).startswith("G8:")
            if (r["status"] == "ok" or g8_flag) and r.get("eta") \
                    and r["h_over_d"] > 0:
                key = (r["material"], r["gap_nm"], r["lam_over_d"],
                       r["h_over_d"], r.get("nwave", 2))
                ny = r.get("protocol", {}).get("ny_per_lam", 8)
                if key not in by_geom or ny > by_geom[key][0]:
                    by_geom[key] = (ny, r)
    rows = []
    for (mat, gap, lod, hod, w), (ny, r) in sorted(by_geom.items()):
        if hod >= 1.6 and ny < 16 and not with_16:
            continue        # mesh-soft: no converged ladder point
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
    rows = load_rows((2, 3) if dry else (2, 3, 4, 5, 6), with_16=with_16)
    if not dry:
        # sweep-006's Au lod0.25 hod1.0 ny16 supersedes sweep-004's ny8
        # row under finest-ny dedup, so sweep-004 retains 3 rows, not 4
        n4 = sum(r.get("sweep") == 4 for r in rows)
        if n4 < 3:
            print(f"REFUSING: only {n4} clean sweep-004 corrugated rows (<3) "
                  "— sweep incomplete?")
            return 2
        n5 = sum(r.get("sweep") == 5 for r in rows)
        if n5 < 3:
            print(f"REFUSING: only {n5} sweep-005 rows survived pooling (<3)")
            return 2
        n6 = sum(r.get("sweep") == 6 for r in rows)
        if n6 < 5:
            print(f"REFUSING: only {n6} sweep-006 rows survived pooling (<5)")
            return 2
    n16 = sum(r["h_over_d"] >= 1.6 for r in rows)
    n25 = sum(r["gap_nm"] == 25 for r in rows)
    print(f"pooled rows: {len(rows)} "
          f"({'sweeps 2+3 [DRY]' if dry else 'sweeps 2..6, finest-ny'}"
          f"{', INCL mesh-soft h/d=1.6 [diagnostic only]' if with_16 else ''}"
          f"; h/d>=1.6: {n16}, 25nm-gap: {n25})")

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
    print(f"\nbest global form: {chosen} — median={r['median']:.2%} "
          f"max={r['max']:.2%}")
    print(f"global-ridge gate (median <= {GATE_MEDIAN:.2%} AND max <= "
          f"{GATE_MAX:.0%}): " + ("PASS" if passes else
                                  "FAIL (expected — form diagnosis, "
                                  "sweep-006 audit)"))
    if dry:
        print("[dry] nothing written")
        return 0
    if with_16:
        print("[--with-16] diagnostic pool — never ships; nothing written")
        return 0

    model = json.loads(MODEL_PATH.read_text())
    selection = {k: {kk: v[kk] for kk in ("median", "max")}
                 for k, v in results.items()}
    model[f"global_ridge_diagnostic_{DATE}"] = {
        "verdict": ("gate PASSED (unexpected — review before trusting; "
                    "hybrid remains production)" if passes else
                    "gate FAILED (form diagnosis: log10-eta super-cubic "
                    "near the corner; a global polynomial cannot span "
                    "eta in [1.02, 16.87])"),
        "pool": f"{len(rows)} corrugated rows (sweeps 2..6, finest-ny "
                "per geometry; ny8-only h/d>=1.6 excluded)",
        "gate": {"median": GATE_MEDIAN, "max": GATE_MAX},
        "best": {"form": chosen, "median": r["median"], "max": r["max"]},
        "selection": selection,
        "note": "LOO CV, not an untouched holdout; diagnostic only — "
                "the ship path is the hybrid below",
    }

    # ---------------- hybrid v3: the production re-fit + ship path ------
    # Form components (gap-coupling constants, mesh-shift table, gap-ratio
    # table) are REFIT from the pool; measured overrides update by
    # construction. Hard gate: the frozen sweep-006 benchmark (fit on 2-5,
    # predict the 7 pre-registered rows) must stay reproduced.
    sys.path.insert(0, str(REPO / "surrogate" / "src"))
    from surrogate.hybrid_v3 import (HybridV3, TIER_BAND,
                                     benchmark_sweep006)
    print("\nhybrid v3 — frozen sweep-006 benchmark (fit 2-5):")
    try:
        bench = benchmark_sweep006(verbose=False)
    except AssertionError as exc:
        print(f"BENCHMARK BROKEN — v3 NOT updated, v2 stays production: "
              f"{exc}")
        MODEL_PATH.write_text(json.dumps(model, indent=1) + "\n")
        return 1
    print(f"  frozen median={bench['frozen_median']:.2%} "
          f"max={bench['frozen_max']:.2%} (audited 3.03%/9.76%); "
          f"recomputed {bench['recomputed_median']:.2%}"
          f"/{bench['recomputed_max']:.2%}")

    hyb = HybridV3.from_sweeps(SWEEPS_FULL)
    loo = hyb.loo()
    by_tier = {}
    for e in loo:
        by_tier.setdefault(e["tier"], []).append(e["rel_err"])
    tier_stats = {t: {"n": len(v), "median": float(np.median(v)),
                      "max": float(np.max(v))}
                  for t, v in sorted(by_tier.items())}
    print("hybrid LOO (exact override hidden per row; rules must "
          "re-derive it):")
    for t, s in tier_stats.items():
        print(f"  {t}: n={s['n']:2d} median={s['median']:6.2%} "
              f"max={s['max']:6.2%}   [{TIER_BAND[t]}]")

    model["v3"] = {
        "model": "hybrid v3: measured overrides + mechanistic transfer "
                 "rules (R0 measured > R1 mesh-lift > R2 mesh-midpoint "
                 "> R3 measured gap-ratio > R4 fitted gap-form ensemble "
                 "> R5 separability > R6 v2 ridge fallback)",
        "implementation": "surrogate/src/surrogate/hybrid_v3.py "
                          "(class HybridV3; --dry reproduces the "
                          "sweep-006 3.03%/9.76% pre-registration)",
        "status": "provisional — pre-registered confirmation gate: "
                  "data/t1_surrogate/sweep-007-hybrid-prereg.json",
        "fit_pool": f"sweeps {SWEEPS_FULL}, finest-ny per geometry, "
                    "G8-benign rows accepted",
        "fitted_components": hyb.fit_report(),
        "tier_bands": TIER_BAND,
        "benchmark_sweep006_frozen": {
            "median": bench["frozen_median"], "max": bench["frozen_max"],
            "recomputed_median": bench["recomputed_median"],
            "recomputed_max": bench["recomputed_max"],
            "note": "genuine pre-registration (predictions committed "
                    "before launch); the ONE untouched-holdout number "
                    "in this file",
        },
        "hybrid_loo": {
            "per_tier": tier_stats,
            "note": "LOO CV over the pool (exact entry hidden), NOT an "
                    "untouched holdout; T3/T4 rows fall to the ridge "
                    "fallback — do not optimize against T4",
        },
        "date": DATE,
    }
    model["production"] = (
        "v3 hybrid cascade (key 'v3'; implementation "
        "surrogate/src/surrogate/hybrid_v3.py). Top-level model/coef "
        "remain the v2 ridge = v3's R6 fallback component and stay "
        "byte-identical for existing consumers.")
    MODEL_PATH.write_text(json.dumps(model, indent=1) + "\n")
    print(f"\nwrote {MODEL_PATH.relative_to(REPO)}: v3 hybrid shipped "
          f"(provisional), v2 coefficients untouched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
