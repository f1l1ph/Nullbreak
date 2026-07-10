"""Common-grid S3 comparison: candidate metric vs Lentz, same grid (ADR-001).

The search harness's cached Lentz baseline (``ignition.search.lentz_baseline``)
uses the Lentz R3-validated box while candidates run on the Alcubierre box —
fine as a reference line, useless as a verdict: energy-condition minima depend
on the grid spacing, and R3 showed Lentz's violation magnitude is dominated by
finite-difference spikes at its piecewise-constant template edges.

S3 ("strictly below the Lentz baseline", blueprint 30) therefore gets its own
protocol here:

1. **One common grid.** Candidate (Alcubierre-family) and Lentz are evaluated
   at the SAME box, Ns (hence dx), and v, and scored with the same
   :func:`ignition.search.violation_score`. Default box 30 m — big enough for
   the Lentz scale-5 soliton (R3-validated) and for any candidate in the search
   bounds (bubble edge ~ R + 2/sigma <= 7 + 8 = 15 m = the half-width).
2. **Two resolutions.** The verdict (candidate score < Lentz score) must hold
   at BOTH Ns values to count ("robust"). Per R3, Lentz's violation grows with
   resolution while Alcubierre's converges, so a real margin should widen with
   Ns; a verdict that flips with resolution is a discretization artifact, not a
   result.

A verdict from this protocol is a statement about *these two metrics on this
grid at this v* — not a claim that the candidate beats Lentz's continuum
physics (firewall F3/F4: the Lentz positive-energy question is contested and
its discretized violation is template-artifact-dominated; see the R3 diary).

Usage
-----
    python -m ignition.s3 --from-run data/t2_search/run-001-seed1
    python -m ignition.s3 --R 5.58 --sigma 0.262 --out data/t2_search/s3.json
"""

import argparse
import json
from pathlib import Path

from ignition.driver import evaluate_metric
from ignition.search import LENTZ_REFERENCE, REFERENCE, violation_score

DEFAULT_RESOLUTIONS = (25, 33)
DEFAULT_DOMAIN = 30.0  # m; contains both structures (see module docstring)


def _score_result(result: dict) -> dict:
    """Score + key violation numbers from a driver result."""
    vol = result.get("transport", {}).get("volume")
    return {
        "score": violation_score(result),
        "utility_score": (violation_score(result) / vol
                          if vol and vol > 0 else None),
        "transport_volume": vol,
        "nec_min": result["energy_conditions"]["nec_min"],
        "wec_min": result["energy_conditions"]["wec_min"],
        "neg_energy": result["energy_density"]["negative"],
        "total_energy": result["total_energy"],
    }


def _eval_scored(evaluate, family: str, params: dict) -> dict:
    """Evaluate one metric and return its score + key violation numbers."""
    return _score_result(evaluate(family, params))


def s3_compare(
    candidate: dict,
    resolutions=DEFAULT_RESOLUTIONS,
    domain: float = DEFAULT_DOMAIN,
    v: float = REFERENCE["v"],
    lentz_scale: float = LENTZ_REFERENCE["scale"],
    evaluate=evaluate_metric,
    out_path=None,
    family=None,
    evaluate_fam=None,
    ref_family=None,
    ref_params=None,
) -> dict:
    """Compare a candidate metric against a reference on common grids.

    Args:
        candidate: candidate physical params. Legacy (family=None):
            ``{"R": ..., "sigma": ...}`` evaluated as stock Alcubierre.
            With ``family`` (a MetricFamily): the family's parameter dict.
        resolutions: Ns values; the verdict must hold at every one.
        domain / v / lentz_scale: shared physical configuration.
        evaluate: driver-compatible callable for the stock-Lentz reference
            (and the candidate side in legacy mode); injectable for tests.
        family / evaluate_fam: custom candidate family and its evaluator
            (defaults to :func:`ignition.metrics.families.evaluate_family`).
        ref_family / ref_params: optional custom REFERENCE — a MetricFamily
            plus its params — replacing stock Lentz as the comparison side
            (e.g. compare a challenger against the current champion). The
            report's ``lentz`` row key then holds the custom reference
            (see ``reference_family`` / ``reference_params`` in the report).
        out_path: optional JSON report destination.

    Returns:
        Report dict; ``verdict_below_lentz`` is True only if the candidate
        scores strictly below the reference at EVERY resolution.
    """
    if family is None:
        for key in ("R", "sigma"):
            if key not in candidate:
                raise ValueError(f"candidate missing {key!r}: {candidate}")
    else:
        family.validate(candidate)
    if (ref_family is None) != (ref_params is None):
        raise ValueError("ref_family and ref_params must be given together")
    if ref_family is not None:
        ref_family.validate(ref_params)
    if evaluate_fam is None and (family is not None or ref_family is not None):
        from ignition.metrics.families import evaluate_family as evaluate_fam

    rows = []
    for ns in resolutions:
        grid = {"Ns": ns, "gridScale": domain / (ns - 1), "v": v}
        if family is None:
            cand = _eval_scored(evaluate, "alcubierre", {**grid, **candidate})
        else:
            cand = _score_result(evaluate_fam(family, {**grid, **candidate}))
        if ref_family is None:
            lentz = _eval_scored(evaluate, "lentz", {**grid, "scale": lentz_scale})
        else:
            lentz = _score_result(evaluate_fam(ref_family, {**grid, **ref_params}))
        has_util = (cand["utility_score"] is not None
                    and lentz["utility_score"] is not None)
        rows.append({
            "Ns": ns,
            "dx": domain / (ns - 1),
            "candidate": cand,
            "lentz": lentz,
            "margin": lentz["score"] - cand["score"],  # >0 = candidate better
            "candidate_below": cand["score"] < lentz["score"],
            "margin_utility": (lentz["utility_score"] - cand["utility_score"]
                               if has_util else None),
            "candidate_below_utility": (
                cand["utility_score"] < lentz["utility_score"]
                if has_util else None),
        })

    verdict = all(r["candidate_below"] for r in rows)
    utility_flags = [r["candidate_below_utility"] for r in rows]
    verdict_utility = (all(utility_flags)
                       if all(f is not None for f in utility_flags) else None)
    margins = [r["margin"] for r in rows]
    report = {
        "candidate": candidate,
        "candidate_family": family.name if family is not None else "alcubierre",
        "reference_family": (ref_family.name if ref_family is not None
                             else "lentz (stock)"),
        "reference_params": (ref_params if ref_params is not None
                             else {"scale": lentz_scale}),
        "domain": domain,
        "v": v,
        "lentz_scale": lentz_scale,
        "resolutions": rows,
        "verdict_below_lentz": verdict,
        "verdict_below_lentz_utility": verdict_utility,
        "margin_widens_with_ns": margins == sorted(margins) and len(margins) > 1,
    }
    if out_path:
        out_path = Path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2) + "\n")
    return report


def load_candidate_from_run(run_dir) -> dict:
    """Read the best candidate params from a search run's summary.json."""
    summary = json.loads((Path(run_dir) / "summary.json").read_text())
    best = summary.get("best")
    if not best:
        raise ValueError(f"no successful best candidate in {run_dir}/summary.json")
    return {"R": best["params"]["R"], "sigma": best["params"]["sigma"]}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Common-grid S3 comparison: candidate vs Lentz")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--from-run", type=Path,
                     help="search run dir; uses its summary.json best")
    src.add_argument("--R", type=float, help="candidate bubble radius, m")
    parser.add_argument("--sigma", type=float,
                        help="candidate wall sharpness, 1/m (with --R)")
    parser.add_argument("--ns", type=int, action="append",
                        help="resolution(s); repeatable (default 25, 33)")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)

    if args.from_run:
        candidate = load_candidate_from_run(args.from_run)
        out = args.out or (args.from_run / "s3_common_grid.json")
    else:
        if args.sigma is None:
            parser.error("--R requires --sigma")
        candidate = {"R": args.R, "sigma": args.sigma}
        out = args.out

    report = s3_compare(
        candidate,
        resolutions=tuple(args.ns) if args.ns else DEFAULT_RESOLUTIONS,
        out_path=out,
    )
    for r in report["resolutions"]:
        print(f"Ns={r['Ns']:>3} dx={r['dx']:.3f}  "
              f"candidate={r['candidate']['score']:.2f}  "
              f"lentz={r['lentz']['score']:.2f}  margin={r['margin']:+.2f}")
    print(f"verdict (below Lentz at ALL resolutions): {report['verdict_below_lentz']}")
    print(f"margin widens with resolution: {report['margin_widens_with_ns']}")
    if out:
        print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
