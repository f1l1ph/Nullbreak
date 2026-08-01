#!/usr/bin/env python3
"""T1 L1a optimizer: CMA-ES over the trapezoid family (Blueprint 40 SS3).

Warm-started from the T2 harness pattern (ignition/search.py: seeded CMA,
JSONL per eval, config hash, resumable). Search space theta = (hod, f,
alpha_deg, r_nm), normalized x in [0,1]^4 squashed to PARAM_BOUNDS --
constraints live in the parameterization (C1 via the hod bound at the
fixed 50 nm gap; C2 via the f/r bounds; fillet-fit infeasibility raises
inside trapezoid() and scores PENALTY so the search routes around it,
exactly the T2 crash-region pattern).

Objective: maximize |E/A| at the FIXED coordinate (Au, 50 nm, lam/d=1,
ny8, w2). At a fixed coordinate |E/A| = eta * |E/A_flat(Lifshitz)| with
the flat reference constant, so the minimized score is simply -eta;
every record dual-reports eta AND u (= E/A / d, J/m^3) per standing T1
rules. Pipeline per eval:

    x -> theta -> trapezoid profile -> adaptive mesh
      -> panel-budget check (reject BEFORE Docker: score = PENALTY)
      -> SCUFF eval (run_feasibility_batch.run_one_profile)
      -> eta = E_corr/E_flat(sweep-002 seed), G1/G3/G-PFA gates

Population 8, ~60 evals (design SS3); the surrogate PFA rule ranks
nothing here -- it must NOT gate or pre-screen evals (design SS3: an
unvalidated surrogate that filters the search biases it toward its own
prior). Resumable: the CMA-ES object itself is checkpointed to
es_state.pkl after every tell() (see _load_es_checkpoint) alongside the
evals.jsonl config-hash cache, so a restart continues the exact prior
internal state instead of re-deriving it by replaying the ask sequence
from scratch -- the earlier replay-based scheme could fork silently
whenever a replayed eval's outcome differed from its first attempt
(e.g. a timeout that succeeds on retry).

G8 ladder (standing rule: no optimum exists until SCUFF re-verifies it
at the next mesh tier): ``--verify-winner`` re-runs the summary's best
config at ny16 (running an ny16 flat baseline first if no sweep has one)
and writes winner_g8.json with the deviation verdict (tol 10%).

GATING: refuses to start while sweep-007 (or any sweep/batch runner)
owns the container, and requires --go for live runs.

Run:    python scripts/t1_cmaes.py --go --out data/t1_cmaes/run-001 --seed 1
Verify: python scripts/t1_cmaes.py --go --verify-winner --out data/t1_cmaes/run-001
Check:  python scripts/t1_cmaes.py --dry-run                    (no Docker)
"""
import argparse
import hashlib
import json
import os
import pickle
import sys
import time
from datetime import datetime, timezone
from itertools import product
from pathlib import Path

import cma
import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))
from run_feasibility_batch import (                         # noqa: E402
    GAP_NM, LOD, MATERIAL, NWAVE, NY, container_busy, find_flat,
    load_flat_baseline, row_timeout, run_one_profile)
from run_t1_sweep2 import flat_ref_per_area                 # noqa: E402
from foundry import profile_mesh as pm                      # noqa: E402
from foundry.profile_mesh import trapezoid                  # noqa: E402

# hod upper bound 1.8 = hod_max(50 nm): min local gap d - h/2 >= 5 nm (C1).
# f in [0.28, 0.8]: 10 nm lateral floor at lam = 50 nm (C2); floor raised
# from 0.2 to 0.28 for run-002 (docs/t1-run-002-design.md) — removes
# 11/14 (79%) of run-001's "corner radius does not fit" geometry errors
# without excluding any top-12 point (min top-12 f = 0.293). alpha and r
# use CONDITIONAL squashing (see to_physical): at lam/d = 1 a 50 nm period
# simply cannot hold a shallow wall or a big fillet at large hod, so
# independent boxes are ~86% infeasible geometry; instead alpha's lower
# bound is derived from (hod, f) and r's upper bound from (hod, f, alpha)
# — constraints encoded in the parameterization, never post-hoc (design SS1).
PARAM_BOUNDS = {
    "hod": (0.2, 1.8),
    "f": (0.28, 0.8),
    "alpha_deg": (60.0, 89.5),      # outer envelope; live lower bound is
    "r_nm": (5.0, 15.0),            # conditional, as is r's upper bound
}
PARAM_NAMES = tuple(PARAM_BOUNDS)
ALPHA_FIT_MARGIN = 0.7   # walls may consume at most this fraction of the
                         # tighter flat's width (leaves room for fillets)
POPSIZE, SIGMA0, MAX_EVALS_DEFAULT = 8, 0.3, 60
PENALTY = 1e3          # ok scores are -eta in (-25, -0.5)
G8_TOL = 0.10
PIDFILE = REPO / "data" / "t1_surrogate" / "t1-cmaes.pid"
# T1-12a option (b), Filip 2026-07-18: SEARCH at corner tier epr=2
# (RAM-safe: finest element = the measured 2.3-2.5 GB tier), winner
# VERIFIED at ny16 AND epr=4 — the G8 ladder in both mesh knobs.
EPR_SEARCH = 2
EPR_VERIFY = 4


def to_physical(x) -> dict:
    """Map normalized x in [0,1]^4 to physical trapezoid parameters.

    hod and f are squashed through their fixed bounds. alpha's LOWER bound
    is then the shallowest wall whose y-run fits inside ALPHA_FIT_MARGIN of
    the tighter flat at this (hod, f); r's UPPER bound is the largest fillet
    whose tangent offsets fit the resulting flats and walls (95% of exact).
    Every normalized point therefore maps to a buildable trapezoid except a
    thin sliver where r_max < the 5 nm floor (-> ValueError -> PENALTY).
    """
    if len(x) != len(PARAM_NAMES):
        raise ValueError(f"expected {len(PARAM_NAMES)} coords, got {len(x)}")
    x = [float(np.clip(v, 0.0, 1.0)) for v in x]
    lo, hi = PARAM_BOUNDS["hod"]
    hod = lo + x[0] * (hi - lo)
    lo, hi = PARAM_BOUNDS["f"]
    f = lo + x[1] * (hi - lo)
    # alpha: wall run w = hod/tan(alpha) must fit the tighter flat
    flat_min = min(f, 1.0 - f) * LOD
    a_lo, a_hi = PARAM_BOUNDS["alpha_deg"]
    a_fit = np.degrees(np.arctan(hod / (ALPHA_FIT_MARGIN * flat_min)))
    a_lo = min(max(a_lo, a_fit), a_hi - 1e-6)
    alpha = a_lo + x[2] * (a_hi - a_lo)
    # r: tangent offset t = r*tan(alpha/2) must fit top/2, half-bottom, wall/2
    w = hod / np.tan(np.radians(alpha))
    top = f * LOD - w
    b = ((1.0 - f) * LOD - w) / 2.0
    wall = np.hypot(w, hod)
    t_max = 0.95 * min(top / 2.0, b, wall / 2.0)
    r_lo, r_cap = PARAM_BOUNDS["r_nm"]
    r_hi = min(r_cap, t_max / np.tan(np.radians(alpha) / 2.0) * GAP_NM)
    r_hi = max(r_lo, r_hi)   # collapses the axis when only the floor fits
    return {"hod": float(hod), "f": float(f), "alpha_deg": float(alpha),
            "r_nm": float(r_lo + x[3] * (r_hi - r_lo))}


def config_hash(physical: dict, ny: int = NY, elems_per_r: int = None) -> str:
    """Hash-stable eval identity: rounded params + coordinate + mesh tier
    (ny AND elems_per_r — both knobs change the mesh, so both are part
    of the eval's identity)."""
    epr = elems_per_r if elems_per_r is not None else EPR_SEARCH
    key = {"material": MATERIAL, "gap_nm": GAP_NM, "lam_over_d": LOD,
           "nwave": NWAVE, "ny": ny, "elems_per_r": epr,
           "mesher": "profile_mesh-v1",
           "params": {k: round(v, 10) for k, v in physical.items()}}
    return hashlib.sha256(json.dumps(key, sort_keys=True).encode()).hexdigest()[:16]


def make_profile(physical: dict):
    """theta -> trapezoid Profile. Raises ValueError when infeasible."""
    return trapezoid(physical["hod"], LOD, physical["f"],
                     physical["alpha_deg"], physical["r_nm"], GAP_NM)


def evaluate_real(profile, physical, ny=NY, elems_per_r=None):
    """The Docker-backed evaluator (split out so tests can inject a stub).
    Runs at the option-(b) search tier EPR_SEARCH unless overridden."""
    epr = elems_per_r if elems_per_r is not None else EPR_SEARCH
    _txt, meta = pm.profile_geo(profile, GAP_NM, NWAVE, ny, elems_per_r=epr)
    return run_one_profile(profile, ny=ny,
                           timeout=row_timeout(meta["cost_est_s"]),
                           elems_per_r=epr)


def make_objective(flat_energy, log_path, cache, evaluate=evaluate_real):
    """Build the CMA objective: x -> -eta (PENALTY on any failure path).

    ``cache`` maps config_hash -> prior record (resume); every eval —
    fresh, cached or failed — appends one JSONL record to log_path.
    """
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    records = []
    ref = flat_ref_per_area(MATERIAL, GAP_NM * 1e-9)

    def objective(x) -> float:
        physical = to_physical(x)
        chash = config_hash(physical)
        record = {"n": len(records), "x": [float(v) for v in x],
                  "params": physical, "config_hash": chash}
        t0 = time.monotonic()
        cached = cache.get(chash)
        if cached is not None and cached.get("status") in ("ok", "QC_FLAG"):
            record.update({k: cached[k] for k in
                           ("score", "eta", "eta_pfa_profile",
                            "energy_per_area_J_m2", "u_J_m3", "status")
                           if k in cached})
            record["cached"] = True
        else:
            try:
                profile = make_profile(physical)
                _txt, meta = pm.profile_geo(profile, GAP_NM, NWAVE, NY,
                                            elems_per_r=EPR_SEARCH)
                record["panels_total_est"] = meta["panels_total_est"]
                if not meta["within_budget"]:
                    raise ValueError(
                        f"panel budget {meta['panels_total_est']} > "
                        f"{meta['panel_cap_total']} (pre-Docker reject)")
                r = evaluate(profile, physical, NY)
                eta = r["energy_cell"] / flat_energy
                hi = max(25.0, 1.3 * profile.eta_pfa())
                if r["energy_cell"] == 0.0 or not (0.5 < eta < hi):
                    raise ValueError(f"G1 failed: eta={eta!r} (band 0.5-{hi:.1f})")
                record.update({
                    "score": -eta, "eta": eta,
                    "eta_pfa_profile": profile.eta_pfa(),
                    "energy_per_area_J_m2": eta * ref,
                    "u_J_m3": eta * ref / (GAP_NM * 1e-9),
                    "xi_top_frac": r.get("xi_top_frac"),
                    "panels": r.get("panels"),
                    "peak_rss_gb": r.get("peak_rss_gb"), "status": "ok"})
                if r.get("xi_top_frac", 0.0) >= 1e-3:
                    record["status"] = "QC_FLAG"
                    record["qc"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"
                _ok, det = pm.g_pfa_check(profile, eta)
                record["g_pfa_ratio"] = det["ratio"]
                if not _ok:
                    record["status"] = "QC_FLAG"
                    record["qc"] = (f"G-PFA ratio {det['ratio']:.3f} > "
                                    f"{det['suspect_above']}")
            except Exception as exc:  # noqa: BLE001 — any failure -> penalty
                record.update({"score": PENALTY, "status": "error",
                               "error": f"{type(exc).__name__}: {exc}"})
        record["t_wall_s"] = round(time.monotonic() - t0, 2)
        records.append(record)
        cache[chash] = record
        with log_path.open("a") as fh:
            fh.write(json.dumps(record) + "\n")
        return record["score"]

    return objective, records


def load_cache(log_path):
    cache = {}
    log_path = Path(log_path)
    if log_path.exists():
        for ln in log_path.read_text().splitlines():
            if not ln.strip():
                continue
            rec = json.loads(ln)
            if "config_hash" in rec:
                cache[rec["config_hash"]] = rec
    return cache


def _es_checkpoint_paths(out_dir):
    out_dir = Path(out_dir)
    return out_dir / "es_state.pkl", out_dir / "es_state_meta.json"


def _load_es_checkpoint(out_dir, seed, popsize, sigma0, max_evals):
    """Load a checkpointed CMA-ES object if this run's launch params match
    the checkpoint's — refuses a mismatched resume rather than silently
    diverging.

    Replaces the old ask-sequence-replay resume: a fresh `es` re-asked from
    x0 only reproduces the original trajectory if every replayed eval tells()
    the SAME score as it did originally. An eval whose outcome flips between
    attempts (e.g. a Docker timeout that succeeds on retry) forks the
    replay from the real historical trajectory right there — silently,
    since CMA-ES has no way to notice. Checkpointing the actual `es` object
    sidesteps this: a resume continues the exact prior internal state
    (mean, covariance, step size, RNG) instead of re-deriving it.
    """
    es_path, meta_path = _es_checkpoint_paths(out_dir)
    if not es_path.exists():
        return None
    ckpt_meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    expected_raw = {"seed": seed, "popsize": popsize, "sigma0": sigma0,
                     "max_evals": max_evals, "bounds": PARAM_BOUNDS}
    # round-trip through JSON so e.g. PARAM_BOUNDS tuples compare equal to
    # the lists the checkpoint's meta file was deserialized into
    expected = json.loads(json.dumps(expected_raw))
    if ckpt_meta != expected:
        raise SystemExit(
            f"es_state.pkl in {out_dir} was checkpointed with launch params "
            f"{ckpt_meta} but this call passed {expected} — resuming with "
            "changed settings would silently diverge; use a fresh --out dir")
    with es_path.open("rb") as fh:
        return pickle.load(fh)


def _save_es_checkpoint(out_dir, es, seed, popsize, sigma0, max_evals):
    es_path, meta_path = _es_checkpoint_paths(out_dir)
    with es_path.open("wb") as fh:
        pickle.dump(es, fh)
    meta_path.write_text(json.dumps(
        {"seed": seed, "popsize": popsize, "sigma0": sigma0,
         "max_evals": max_evals, "bounds": PARAM_BOUNDS}, indent=2) + "\n")


def run_search(max_evals, seed, out_dir, popsize=POPSIZE, sigma0=SIGMA0,
               evaluate=evaluate_real, flat_energy=None):
    """Seeded CMA-ES loop; writes evals.jsonl + summary.json. Resumable via
    an es_state.pkl checkpoint of the actual CMA-ES object (see
    _load_es_checkpoint) plus the config-hash eval cache."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    log_path = out_dir / "evals.jsonl"
    if flat_energy is None:
        flat_energy, flat_src, _h = load_flat_baseline()
        if flat_energy is None:
            raise SystemExit("no sweep-002 flat baseline — cannot score eta")
    meta = {"family": "trapezoid-L1a", "objective": "-eta (max |E/A| at "
            f"fixed Au/{GAP_NM}nm/lod{LOD})", "bounds": PARAM_BOUNDS,
            "seed": seed, "popsize": popsize, "sigma0": sigma0,
            "max_evals": max_evals, "ny": NY, "elems_per_r": EPR_SEARCH,
            "flat_energy": flat_energy, "mesher": "profile_mesh-v1"}
    cache = load_cache(log_path)
    with log_path.open("a") as fh:
        fh.write(json.dumps({"meta": meta}) + "\n")
    objective, records = make_objective(flat_energy, log_path, cache, evaluate)

    es = _load_es_checkpoint(out_dir, seed, popsize, sigma0, max_evals)
    if es is None:
        es = cma.CMAEvolutionStrategy(
            [0.5] * len(PARAM_BOUNDS), sigma0,
            {"bounds": [0.0, 1.0], "seed": seed, "popsize": popsize,
             "maxfevals": max_evals, "verbose": -9})
    while not es.stop() and es.countevals < max_evals:
        xs = es.ask()
        es.tell(xs, [objective(x) for x in xs])
        _save_es_checkpoint(out_dir, es, seed, popsize, sigma0, max_evals)

    # summary is derived from the FULL cache (this session's evals merged
    # with whatever was already on disk), not the local `records` list --
    # a resumed session only performs the evals still missing, so `records`
    # alone would undercount everything from before the resume.
    all_recs = list(cache.values())
    ok = [r for r in all_recs if r["status"] in ("ok", "QC_FLAG")]
    best = min(ok, key=lambda r: r["score"]) if ok else None
    summary = {"meta": meta, "n_evals": len(all_recs),
               "n_failed": sum(1 for r in all_recs if r["status"] == "error"),
               "n_cached": sum(1 for r in all_recs if r.get("cached")),
               "best": best,
               "g8_verified": None,   # set by --verify-winner
               "note": "best is NOT a result until the G8 ladder passes "
                       "(--verify-winner)"}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def verify_winner(out_dir, evaluate=None):
    """G8 ladder on the optimizer winner: re-run at ny16 AND epr=4 —
    the next tier in BOTH mesh knobs (T1-12a advisory), dev < 10%.

    No sweep has an (Au, 50 nm, lod=1) ny16 flat baseline, so one is run
    first when missing (recorded in winner_g8.json for reuse)."""
    if evaluate is None:
        def evaluate(profile, physical, ny):
            return evaluate_real(profile, physical, ny, EPR_VERIFY)
    out_dir = Path(out_dir)
    summary = json.loads((out_dir / "summary.json").read_text())
    best = summary.get("best")
    if not best:
        raise SystemExit("no successful best eval in summary.json")
    physical = best["params"]
    profile = make_profile(physical)
    g8_path = out_dir / "winner_g8.json"

    flat16, flat16_src, _h = find_flat(MATERIAL, GAP_NM, LOD, 16)
    if flat16 is None and g8_path.exists():   # reuse a prior verify's flat
        prior = json.loads(g8_path.read_text())
        if prior.get("flat16_energy"):
            flat16 = prior["flat16_energy"]
            flat16_src = prior.get("flat16_source", "prior-verify")
    if flat16 is None:
        from foundry.profile_mesh import sinusoid
        flat_prof = sinusoid(0.0, LOD)
        r = evaluate(flat_prof, {"hod": 0.0}, 16)
        flat16, flat16_src = r["energy_cell"], "run:this-verify"
        assert flat16 < 0, "G2: flat energy must be negative"
    r16 = evaluate(profile, physical, 16)
    eta16 = r16["energy_cell"] / flat16
    dev = abs(eta16 - best["eta"]) / best["eta"]
    verdict = {"params": physical, "eta_ny8": best["eta"], "eta_ny16": eta16,
               "flat16_source": flat16_src, "flat16_energy": flat16,
               "g8_dev": dev, "g8_tol": G8_TOL, "pass": bool(dev < G8_TOL),
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    g8_path.write_text(json.dumps(verdict, indent=1) + "\n")
    summary["g8_verified"] = verdict
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"G8 ladder: eta ny8={best['eta']:.4f} ny16={eta16:.4f} "
          f"dev={dev:.1%} -> {'PASS' if verdict['pass'] else 'FAIL'}")
    return 0 if verdict["pass"] else 1


def dry_run() -> int:
    """No-Docker pre-flight: bounds mapping, feasibility + budget coverage
    of the search box, flat baseline, cost projection."""
    grid = list(product([0.05, 0.5, 0.95], repeat=4))
    feas = over = 0
    costs = []
    for x in grid:
        physical = to_physical(x)
        try:
            prof = make_profile(physical)
            _t, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY,
                                      elems_per_r=EPR_SEARCH)
            if meta["within_budget"]:
                feas += 1
                costs.append(meta["cost_est_s"])
            else:
                over += 1
        except ValueError:
            pass
    infeas = len(grid) - feas - over
    print(f"search box probe ({len(grid)} corner/centre points): "
          f"{feas} feasible, {infeas} infeasible->PENALTY, {over} over-budget")
    mean_cost = float(np.mean(costs)) if costs else float("nan")
    print(f"mean eval cost ~{mean_cost:.0f}s at search tier epr={EPR_SEARCH} "
          f"-> {MAX_EVALS_DEFAULT} evals ~"
          f"{MAX_EVALS_DEFAULT * mean_cost / 3600:.1f} h "
          "(option (b): search at epr2, winner verified at ny16+epr4)")
    flat, src, _h = load_flat_baseline()
    if flat is None:
        print("PROBLEM: no sweep-002 flat baseline")
        return 1
    print(f"flat baseline: {src} E={flat:.6e}")
    x = [0.5] * 4
    print(f"centre point: {to_physical(x)} hash={config_hash(to_physical(x))}")
    print("dry-run OK — no Docker touched")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="T1 L1a trapezoid CMA-ES")
    ap.add_argument("--max-evals", type=int, default=MAX_EVALS_DEFAULT)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", type=Path, help="run output dir")
    ap.add_argument("--popsize", type=int, default=POPSIZE)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verify-winner", action="store_true")
    ap.add_argument("--go", action="store_true",
                    help="explicit clearance: sweep-007 done + Filip's go")
    args = ap.parse_args(argv)

    if args.dry_run:
        return dry_run()
    if not args.out:
        ap.error("--out is required for live runs")
    if not args.go:
        print("REFUSING live run: gated on sweep-007 completion + the "
              "feasibility batch decision (LAUNCH_L1a). Pass --go once "
              "cleared, or --dry-run to validate.")
        return 2
    busy = container_busy()
    if busy:
        print(f"container busy: pid {busy[0]} ({busy[1]}) — exiting "
              "(resumable: cached evals replay instantly)")
        return 2
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))
    try:
        if args.verify_winner:
            return verify_winner(args.out)
        summary = run_search(args.max_evals, args.seed, args.out,
                             popsize=args.popsize)
        best = summary["best"]
        if best:
            print(f"best: eta={best['eta']:.4f} params={best['params']} "
                  f"E/A={best['energy_per_area_J_m2']:.4e} J/m^2 "
                  f"u={best['u_J_m3']:.4e} J/m^3")
            print("NOT a result until --verify-winner passes the G8 ladder")
        else:
            print("no successful evaluations")
        return 0
    finally:
        PIDFILE.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
