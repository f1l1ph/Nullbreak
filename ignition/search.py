"""T2 search harness: CMA-ES over warp-metric parameters (blueprint 30, ADR-001).

Minimizes an energy-condition-violation score over a parameterized metric
family, evaluated by Warp Factory via :func:`ignition.driver.evaluate_metric`
(Docker, ~15 s/eval on the reference grid). First family: Alcubierre shape
parameters at a **fixed transport spec** — the bubble speed ``v`` and the grid
are pinned so the optimizer cannot "win" by simply not warping (v -> 0 zeroes
every violation trivially); it must trade wall shape instead.

Objective
---------
For a driver result with energy-condition minima ``nec_min``/``wec_min``
(negative = violated, magnitudes ~1e40+ J/m^3) and integrated negative energy
``neg_energy`` (J):

    score = log10(1 + |min(0, nec_min)|)
          + log10(1 + |min(0, wec_min)|)
          + log10(1 + |neg_energy|)

Log-compression keeps the landscape O(100) and smooth for CMA-ES across the
~40-order dynamic range. A perfect (violation-free, no-negative-energy) metric
scores exactly 0; failed evaluations receive ``PENALTY`` (1e3) so the search
routes around crashing regions without dying.

S3 baseline
-----------
``lentz_baseline()`` evaluates the Lentz soliton on its R3-validated geometry at
the same ``v`` as the search reference and caches the result + its score in
``data/t2_search/lentz_baseline.json``. S3 success = a candidate scoring below
that baseline *after* re-evaluating both on one common grid (the cached baseline
uses the Lentz-validated box, so treat it as a reference line, not a verdict —
Lentz's violation magnitude is grid-artifact-dominated; see the R3 diary).

Determinism
-----------
Warp Factory is deterministic on a fixed grid; CMA-ES is seeded. A run is fully
reproducible from (seed, reference, bounds), all of which are recorded in the
run's ``meta`` record and ``summary.json``.

Usage
-----
    python -m ignition.search --max-evals 40 --seed 1 --out data/t2_search/run1
"""

import argparse
import json
import math
import time
from pathlib import Path

import cma

from ignition.driver import evaluate_metric

# --- fixed transport spec + grid (R3-validated Alcubierre coarse config) -------
REFERENCE = {
    "family": "alcubierre",
    "Ns": 25,            # grid points per spatial axis
    "domain": 20.0,      # full box side, metres -> gridScale = domain/(Ns-1)
    "v": 0.1,            # bubble speed in units of c (fixed: subluminal spec)
}

# Search space: normalized x in [0,1]^n mapped to physical parameter bounds.
# R floor = 2 m is a realizability constraint (bubble must hold a payload);
# sigma bounds keep the wall resolvable on the reference grid.
PARAM_BOUNDS = {
    "R": (2.0, 7.0),         # bubble radius, m
    "sigma": (0.25, 4.0),    # wall sharpness, 1/m
}
PARAM_NAMES = tuple(PARAM_BOUNDS)  # ("R", "sigma")

PENALTY = 1e3  # score assigned to failed evaluations (normal scores are ~130)

DEFAULT_BASELINE_PATH = Path("data/t2_search/lentz_baseline.json")

# Lentz reference geometry: the R3-validated coarse configuration, with v taken
# from REFERENCE so baseline and candidates share the same transport spec.
LENTZ_REFERENCE = {
    "family": "lentz",
    "Ns": 25,
    "domain": 30.0,
    "scale": 5.0,
}


def to_physical(x) -> dict:
    """Map normalized search coordinates x in [0,1]^n to physical parameters."""
    if len(x) != len(PARAM_NAMES):
        raise ValueError(f"expected {len(PARAM_NAMES)} coords, got {len(x)}")
    out = {}
    for xi, name in zip(x, PARAM_NAMES):
        lo, hi = PARAM_BOUNDS[name]
        out[name] = lo + float(xi) * (hi - lo)
    return out


def violation_score(result: dict) -> float:
    """Scalar objective from a driver result. 0 = no violation, no negative energy."""
    ec = result["energy_conditions"]
    neg = result["energy_density"]["negative"]
    return (
        math.log10(1.0 + abs(min(0.0, ec["nec_min"])))
        + math.log10(1.0 + abs(min(0.0, ec["wec_min"])))
        + math.log10(1.0 + abs(min(0.0, neg)))
    )


def utility_score(result: dict) -> float:
    """Violation score per m^3 of transported (co-moving) volume.

    The raw violation score is nearly size-neutral, so the optimizer drifts
    bubble size to its bounds (seen in the seed-1 family runs). Dividing by
    the transported volume — the driver's count of cells whose x-shift is
    within 5% of full bubble velocity — makes payload capacity count: bigger
    useful interiors score better per unit of violation. A candidate that
    transports NOTHING (e.g. a wall smoothed into nonexistence, or a shift
    that never reaches v) gets PENALTY: it is not a transport metric at all,
    which also closes the "smooth everything away" exploit.
    """
    vol = result["transport"]["volume"]
    if vol <= 0:
        return PENALTY
    return violation_score(result) / vol


def intensity_score(result: dict) -> float:
    """Violation INTENSITY: log of peak NEC/WEC violation per unit payload
    volume — ``log10(1+|nec|) + log10(1+|wec|) - 2*log10(volume)``.

    Why a third objective: under :func:`utility_score` the numerator is the
    full ~125-point log-compressed score, so a mechanism that changes peak
    violation by tens of percent (e.g. the TOV shell-mass effect, -47% NEC =
    0.28 log units) is invisible against ~10% payload-volume jitter (50:1).
    Keeping BOTH terms in log space rebalances that to ~7:1 in favour of the
    violation term, making violation-magnitude mechanisms searchable while
    still charging for payload. Zero transport -> PENALTY, as in utility.
    """
    vol = result["transport"]["volume"]
    if vol <= 0:
        return PENALTY
    ec = result["energy_conditions"]
    return (
        math.log10(1.0 + abs(min(0.0, ec["nec_min"])))
        + math.log10(1.0 + abs(min(0.0, ec["wec_min"])))
        - 2.0 * math.log10(vol)
    )


def qi_score(result: dict) -> float:
    """log10 of the Ford-Roman QI violation factor — ADR-003 D1.

    F = |T00_min| / rho_QI(tau), tau = Delta/(v c), with the wall thickness
    Delta estimated geometry-agnostically as V_half / (4 pi r_min^2): the
    volume of cells deeper than half the peak negative density, spread over
    the shell at the reported violation radius. rho_QI = 3hbar/(32 pi^2 c^3
    tau^4) = 3.718e-62/tau^4 J/m^3 (docs/qi-analysis.md). Minimizing this is
    minimizing DISTANCE TO QI COMPLIANCE: the tau^4 term rewards thin walls
    even at higher peak density — deliberately opposing the violation-score
    gradient (the paper's duration-domination finding). The Delta proxy is
    crude but consistent across configurations, which is what an optimizer
    ranks on; absolute F values quote the per-optimum analysis, not this.
    Zero transport, zero wall cells, or non-negative T00 -> PENALTY.
    """
    if result["transport"]["volume"] <= 0:
        return PENALTY
    t00_min = result["energy_density"]["min"]
    cells = result.get("t00_half_cells", 0)
    r_min = result.get("min_cell_radius", 0.0)
    if t00_min >= 0 or cells <= 0 or r_min <= 0:
        return PENALTY
    ns = result["grid"]["Ns"]
    dv = result["grid"]["gridScale"] ** 3
    delta = cells * dv / (4.0 * math.pi * r_min**2)
    v = result["params"]["v"]
    tau = delta / (v * 2.998e8)
    rho_qi = 3.718e-62 / tau**4
    return math.log10(abs(t00_min) / rho_qi)


# Demand objective constants (S1-B, docs/s1-vdb-design.md §3.2-3.3)
PAYLOAD_MIN_CELLS = 27   # 3^3 coordinate cells: payload resolvability guard (F6)
FACE_TOL = 1e-3          # in-run domain-clipping gate on the 6 faces (F2)
VOLUME_BARRIER = 50.0    # graded-barrier weight, points per decade below V_min


def demand_score(result: dict, v_min: float) -> float:
    """TOTAL negative energy (proper measure) at a fixed transport spec — S1-B.

    ``log10(1 + |E-_proper|)`` plus a graded barrier of ``VOLUME_BARRIER``
    points per decade of proper payload volume below ``v_min`` (a smooth
    constraint keeps the CMA landscape informative near it; 50/decade
    dominates any feasible score ~40-47, so no optimum sits below V_min).
    PENALTY paths: payload under the 27-cell resolvability floor (F6 — a
    sub-resolution pocket fails the volume constraint instead of silently
    winning) and in-run face-gate violations (F2 — the box-45 lesson:
    domain-clipped evals are penalized during search, not discovered post
    hoc). Requires an S1-template result (proper_energy/payload/faces).
    QI is deliberately NOT a term here: every macroscopic candidate violates
    the flat-space QI by ~70 orders, so it would be a constant offset with
    zero gradient — it is a mandatory REPORT on every curve point instead
    (ADR-004; F3: a metre-scale QI-compliance report is a bug).
    """
    payload = result["payload"]
    faces = result["faces"]
    if payload["cells"] < PAYLOAD_MIN_CELLS:
        return PENALTY
    if faces["shift_max"] > FACE_TOL or faces["gamma_dev"] > FACE_TOL:
        return PENALTY
    score = math.log10(1.0 + abs(min(0.0, result["proper_energy"]["negative"])))
    vol = payload["volume_proper"]
    if vol < v_min:
        score += VOLUME_BARRIER * math.log10(v_min / vol)
    return score


_SCORE_FNS = {
    "violation": violation_score,
    "utility": utility_score,
    "intensity": intensity_score,
    "qi": qi_score,
    # "demand" is dispatched in make_objective (needs V_min from the reference)
}

_OBJECTIVES = sorted(_SCORE_FNS) + ["demand"]


def _driver_params(physical: dict, reference: dict) -> dict:
    """Assemble the evaluate_metric params dict for a candidate."""
    ns = reference["Ns"]
    params = {
        "Ns": ns,
        "gridScale": reference["domain"] / (ns - 1),
        "v": reference["v"],
        **physical,
    }
    if "Nt" in reference:  # optional time-dependent solves (driver validates)
        params["Nt"] = reference["Nt"]
    return params


def make_objective(evaluate=None, log_path=None, reference=None, family=None,
                   utility=False, objective=None):
    """Build the CMA-ES objective: normalized x -> violation score.

    Args:
        evaluate: injectable evaluator. Legacy mode (family=None): called as
            ``evaluate(family_name, params)`` (driver-compatible), defaulting
            to :func:`ignition.driver.evaluate_metric`. Family mode: called as
            ``evaluate(family, params)``, defaulting to
            :func:`ignition.metrics.families.evaluate_family`.
        log_path: optional JSONL file; one record is appended per evaluation.
        reference: fixed grid + transport spec; defaults to REFERENCE (legacy)
            or ``family.reference`` (family mode).
        family: optional :class:`ignition.metrics.families.MetricFamily` —
            switches parameter space (family.bounds) and evaluation path.

    Returns:
        (objective, records) — the callable and the in-memory list of records.
    """
    mode = objective if objective is not None else ("utility" if utility else "violation")
    if mode not in _OBJECTIVES:
        raise ValueError(f"unknown objective {mode!r}; known: {_OBJECTIVES}")
    if family is None:
        reference = reference if reference is not None else REFERENCE
        evaluate = evaluate if evaluate is not None else evaluate_metric
        to_phys = to_physical
        family_label = reference["family"]
    else:
        from ignition.metrics.families import evaluate_family

        reference = reference if reference is not None else family.reference
        evaluate = evaluate if evaluate is not None else evaluate_family
        to_phys = family.to_physical
        family_label = family.name

    if mode == "demand":
        # V_min (proper m^3, the transport spec) travels via the reference
        # dict — mirroring how v does — so it is recorded in the run meta.
        if "V_min" not in reference:
            raise ValueError(
                "demand objective requires 'V_min' (proper m^3) in the "
                "reference dict")
        v_min = float(reference["V_min"])
        score_fn = lambda r: demand_score(r, v_min)  # noqa: E731
    else:
        score_fn = _SCORE_FNS[mode]

    records = []
    log_file = Path(log_path) if log_path else None
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)

    def objective(x) -> float:
        physical = to_phys(x)
        params = _driver_params(physical, reference)
        t0 = time.monotonic()
        try:
            result = evaluate(family_label if family is None else family, params)
            score = score_fn(result)
            record = {
                "n": len(records),
                "x": [float(v) for v in x],
                "params": physical,
                "score": score,
                "violation_score": violation_score(result),
                "transport_volume": result.get("transport", {}).get("volume"),
                "nec_min": result["energy_conditions"]["nec_min"],
                "wec_min": result["energy_conditions"]["wec_min"],
                "neg_energy": result["energy_density"]["negative"],
                "total_energy": result["total_energy"],
                "status": "ok",
                "t_wall_s": round(time.monotonic() - t0, 2),
            }
            if "proper_energy" in result:  # S1-template extras (demand curve)
                record.update(
                    neg_energy_proper=result["proper_energy"]["negative"],
                    payload_cells=result["payload"]["cells"],
                    payload_volume_proper=result["payload"]["volume_proper"],
                    face_shift_max=result["faces"]["shift_max"],
                    face_gamma_dev=result["faces"]["gamma_dev"],
                    neck_cells=result["support"]["neck_cells"],
                    wall_cells=result["support"]["wall_cells"],
                )
        except Exception as exc:  # noqa: BLE001 — any eval failure -> penalty
            score = PENALTY
            record = {
                "n": len(records),
                "x": [float(v) for v in x],
                "params": physical,
                "score": score,
                "status": "error",
                "error": f"{type(exc).__name__}: {exc}",
                "t_wall_s": round(time.monotonic() - t0, 2),
            }
        records.append(record)
        if log_file:
            with log_file.open("a") as fh:
                fh.write(json.dumps(record) + "\n")
        return score

    return objective, records


def lentz_baseline(
    evaluate=evaluate_metric,
    path: Path = DEFAULT_BASELINE_PATH,
    v: float = REFERENCE["v"],
    force: bool = False,
) -> dict:
    """Compute (or load cached) Lentz S3 reference: driver result + score.

    The baseline shares the search's transport spec ``v`` but keeps the Lentz
    R3-validated domain; see the module docstring for the comparability caveat.
    """
    path = Path(path)
    if path.exists() and not force:
        cached = json.loads(path.read_text())
        if (cached.get("v") == v and cached.get("reference") == LENTZ_REFERENCE
                and "utility_score" in cached):
            return cached

    ns = LENTZ_REFERENCE["Ns"]
    result = evaluate(
        "lentz",
        {
            "Ns": ns,
            "gridScale": LENTZ_REFERENCE["domain"] / (ns - 1),
            "v": v,
            "scale": LENTZ_REFERENCE["scale"],
        },
    )
    baseline = {
        "v": v,
        "reference": LENTZ_REFERENCE,
        "score": violation_score(result),
        "utility_score": utility_score(result),
        "transport_volume": result["transport"]["volume"],
        "nec_min": result["energy_conditions"]["nec_min"],
        "wec_min": result["energy_conditions"]["wec_min"],
        "neg_energy": result["energy_density"]["negative"],
        "total_energy": result["total_energy"],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(baseline, indent=2) + "\n")
    return baseline


def run_search(
    max_evals: int,
    seed: int,
    out_dir,
    evaluate=None,
    reference=None,
    popsize: int = 4,
    sigma0: float = 0.25,
    baseline: dict | None = None,
    family=None,
    utility: bool = False,
    objective: str = None,
) -> dict:
    """Run a seeded CMA-ES search; write evals.jsonl + summary.json to out_dir.

    Pass ``family`` (a MetricFamily) to search a custom family; defaults to the
    legacy 2-param Alcubierre space. ``utility=True`` switches the objective to
    the volume-normalized :func:`utility_score`. Returns the summary dict.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    log_path = out_dir / "evals.jsonl"

    bounds = family.bounds if family is not None else PARAM_BOUNDS
    if family is not None and reference is None:
        reference = family.reference
    mode = objective if objective is not None else ("utility" if utility else "violation")
    meta = {
        "family": family.name if family is not None else REFERENCE["family"],
        "objective": mode,
        "reference": reference if reference is not None else REFERENCE,
        "bounds": bounds,
        "seed": seed,
        "popsize": popsize,
        "sigma0": sigma0,
        "max_evals": max_evals,
    }
    with log_path.open("a") as fh:
        fh.write(json.dumps({"meta": meta}) + "\n")

    objective_fn, records = make_objective(evaluate, log_path, reference,
                                           family=family, objective=mode)

    es = cma.CMAEvolutionStrategy(
        [0.5] * len(bounds),
        sigma0,
        {
            "bounds": [0.0, 1.0],
            "seed": seed,
            "popsize": popsize,
            "maxfevals": max_evals,
            "verbose": -9,
        },
    )
    while not es.stop() and len(records) < max_evals:
        xs = es.ask()
        es.tell(xs, [objective_fn(x) for x in xs])

    ok = [r for r in records if r["status"] == "ok"]
    best = min(ok, key=lambda r: r["score"]) if ok else None
    # Compare like-for-like; intensity has no cached baseline key -> None.
    _bkey = {"violation": "score", "utility": "utility_score",
             "intensity": "intensity_score", "qi": "qi_score",
             "demand": "demand_score"}[mode]
    summary = {
        "meta": meta,
        "n_evals": len(records),
        "n_failed": len(records) - len(ok),
        "best": best,
        "baseline": baseline,
        "below_baseline": (
            bool(best and best["score"] < baseline[_bkey])
            if baseline and best and _bkey in baseline
            else None
        ),
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="T2 metric search (CMA-ES / Warp Factory)")
    parser.add_argument("--max-evals", type=int, default=40)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--out", type=Path, required=True, help="run output dir")
    parser.add_argument("--popsize", type=int, default=4)
    parser.add_argument("--skip-baseline", action="store_true")
    parser.add_argument("--family", default=None,
                        help="registered MetricFamily name (default: legacy "
                             "2-param Alcubierre)")
    parser.add_argument("--utility", action="store_true",
                        help="volume-normalized objective (violation per m^3 "
                             "of transported interior)")
    parser.add_argument("--objective", default=None,
                        choices=["violation", "utility", "intensity", "qi",
                                 "demand"],
                        help="objective mode (overrides --utility)")
    parser.add_argument("--v-min", type=float, default=None,
                        help="transport spec for the demand objective: "
                             "minimum proper payload volume, m^3")
    args = parser.parse_args(argv)

    family = None
    if args.family:
        from ignition.metrics.families import FAMILIES

        if args.family not in FAMILIES:
            parser.error(f"unknown family {args.family!r}; "
                         f"registered: {sorted(FAMILIES)}")
        family = FAMILIES[args.family]

    baseline = None
    if not args.skip_baseline:
        baseline = lentz_baseline()
        print(f"Lentz baseline: score={baseline['score']:.2f} "
              f"nec_min={baseline['nec_min']:.3e}")

    reference = None
    if args.v_min is not None:
        reference = {**(family.reference if family else REFERENCE),
                     "V_min": args.v_min}

    summary = run_search(args.max_evals, args.seed, args.out, baseline=baseline,
                         popsize=args.popsize, family=family, reference=reference,
                         utility=args.utility, objective=args.objective)
    best = summary["best"]
    if best:
        print(f"best: score={best['score']:.2f} params={best['params']} "
              f"nec_min={best['nec_min']:.3e}")
        if summary["below_baseline"] is not None:
            print(f"below Lentz baseline: {summary['below_baseline']} "
                  "(S3 claim requires a common-grid re-run; see module docstring)")
    else:
        print("no successful evaluations")
    print(f"wrote {args.out}/evals.jsonl and summary.json ({summary['n_evals']} evals)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
