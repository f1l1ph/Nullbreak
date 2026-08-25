#!/usr/bin/env python3
"""T2 S1-A: violation-free boundary-mapping harness (ADR-004, decisions/
2026-07-18-adr-004-stage1-program.md).

Reframes T2 from "minimize violation" to "map the boundary of the
violation-free region": walk ONE physical parameter (the LEVER — e.g.
shell mass ``Mshell_t``, polytropic index ``Gamma_p``, anisotropy
``lambda_an``) across a schedule of values and, at each fixed lever value,
run a SMALL local CMA-ES search over the family's remaining parameters to
find the minimum achievable peak-NEC violation (the "floor") at that lever
value — subject to nonzero transported payload volume (a config that
transports nothing is not a candidate metric at all; see
:func:`nec_floor_score`).

The headline output (``--analyze``) fits floor-vs-lever trend models —
exponential decay to a NONZERO asymptote vs power-law decay to ZERO — and
reports, honestly, which one the data support: BOUNDED (nonzero floor,
existence-of-obstruction), CONSISTENT_WITH_ZERO (existence-proof
candidate — an S1-A "yes" — must then survive the full falsifier ladder:
resolution, domain, offset, time-dependence, per ADR-004), or INCONCLUSIVE
when the two hypotheses are not statistically distinguished. Per firewall
F3, any single lever point whose optimizer reaches a non-negative NEC
minimum is flagged VERIFY-REQUIRED rather than celebrated — it is treated
as a probable bug/artifact until independently checked.

One-container rule
-------------------
This harness shares the host with the T1 Casimir pipeline (Docker
scuff-cas3D) and its own Octave/Warp-Factory container. ``--go`` (the only
mode that touches Docker) refuses to start if any ``*.pid`` file under
``data/t1_surrogate/`` or ``data/t1_cmaes/`` names a live process (checked
via ``/proc/<pid>``) — same pattern as ``scripts/run_feasibility_batch.py``.
It arms its own pidfile at ``data/t1_surrogate/t2-boundary-map.pid`` while
running so T1 tooling's own ``container_busy()`` checks see it too.

CLI synopsis
------------
    # validate a schedule/bounds combination, zero Docker/Octave:
    python scripts/t2_boundary_map.py --family warp_shell_tov \\
        --lever Mshell_t --ladder 1e25 2e27 8 \\
        --budget 20 --out data/t2_search/boundary/tov_mshell --dry-run

    # launch live (refuses if the container is busy):
    python scripts/t2_boundary_map.py --family warp_shell_tov \\
        --lever Mshell_t --ladder 1e25 2e27 8 --seeds 1,2 \\
        --budget 20 --popsize 4 --out data/t2_search/boundary/tov_mshell --go

    # pure-CPU trend analysis on an existing run (no Docker):
    python scripts/t2_boundary_map.py --analyze \\
        --out data/t2_search/boundary/tov_mshell

Output (under ``--out``): ``points.jsonl`` (one resumable record per
(lever_value, seed), keyed by ``run_id``), ``runs/<run_id>/evals.jsonl``
(the raw per-eval CMA-ES trace for that lever point), ``summary.json``
(the launch record), and, after ``--analyze``, ``boundary_fit.json``.
"""

import argparse
import json
import math
import os
import sys
import time
import warnings
from pathlib import Path

import numpy as np
from scipy import optimize, stats

import cma

REPO = Path(__file__).resolve().parent.parent
if str(REPO) not in sys.path:  # allow `python scripts/t2_boundary_map.py` from anywhere
    sys.path.insert(0, str(REPO))

from ignition.metrics.families import FAMILIES, evaluate_family  # noqa: E402
from ignition.search import PENALTY  # noqa: E402

# Directories scanned for live-process pidfiles under the one-container rule.
# Module-level list (not a function default) so tests can monkeypatch it.
PIDFILE_DIRS = [REPO / "data" / "t1_surrogate", REPO / "data" / "t1_cmaes"]
DEFAULT_PIDFILE = REPO / "data" / "t1_surrogate" / "t2-boundary-map.pid"


# =============================================================================
# Container-busy guard (mirrors scripts/run_feasibility_batch.py's pattern,
# generalized to scan both known pidfile directories and to accept ANY live
# pid rather than matching a fixed cmdline-substring allowlist).
# =============================================================================

def container_busy():
    """Return (pid, pidfile_name) if any pidfile under PIDFILE_DIRS names a
    live process, else None. Stale pidfiles (dead pid) are ignored."""
    for d in PIDFILE_DIRS:
        if not d.exists():
            continue
        for pid_path in sorted(d.glob("*.pid")):
            try:
                pid = int(pid_path.read_text().strip())
            except (ValueError, OSError):
                continue
            if pid == os.getpid():
                continue
            if Path(f"/proc/{pid}").exists():
                return pid, pid_path.name
    return None


# =============================================================================
# Objective: peak-NEC-violation "floor" score, zero-transport penalized.
# =============================================================================

def nec_floor_score(result: dict) -> float:
    """log10(1 + |min(0, nec_min)|); exactly 0 when NEC is non-negative
    (no violation — the S1-A "found the boundary" case). Zero (or
    negative) transported volume is not a transport metric at all and is
    penalized, same convention as ignition.search.utility_score."""
    vol = result.get("transport", {}).get("volume", 0.0)
    if vol <= 0:
        return PENALTY
    nec_min = result["energy_conditions"]["nec_min"]
    return math.log10(1.0 + abs(min(0.0, nec_min)))


def floor_from_nec(nec_min) -> float:
    """Physical floor value (J/m^3-ish magnitude), not log-compressed."""
    if nec_min is None:
        return None
    return abs(min(0.0, nec_min))


# =============================================================================
# Restricted parameter space: family.bounds minus the fixed lever dimension.
# =============================================================================

def restricted_bounds(family, lever: str) -> dict:
    if lever not in family.bounds:
        raise ValueError(
            f"lever {lever!r} not in {family.name!r} bounds: {sorted(family.bounds)}"
        )
    return {k: v for k, v in family.bounds.items() if k != lever}


def to_physical_restricted(x, bounds: dict, lever: str, lever_value: float) -> dict:
    if len(x) != len(bounds):
        raise ValueError(f"expected {len(bounds)} coords, got {len(x)}")
    out = {}
    for xi, name in zip(x, bounds):
        lo, hi = bounds[name]
        out[name] = lo + float(xi) * (hi - lo)
    out[lever] = float(lever_value)
    return out


def driver_params(physical: dict, reference: dict) -> dict:
    ns = reference["Ns"]
    return {
        "Ns": ns,
        "gridScale": reference["domain"] / (ns - 1),
        "v": reference["v"],
        **physical,
    }


# =============================================================================
# One lever point: small local CMA-ES over the non-lever parameters.
# =============================================================================

def run_lever_point(family, lever, lever_value, reference, seed, budget,
                    popsize, sigma0, evaluate, log_path=None):
    """Run a small CMA-ES search at fixed lever_value; return (records, best).

    ``evaluate`` is called as ``evaluate(family, params)`` (family-mode,
    driver-compatible) — inject a stub for tests. ``best`` is the record
    with the lowest :func:`nec_floor_score` among successful evals, or
    None if every eval failed.
    """
    bounds = restricted_bounds(family, lever)
    names = tuple(bounds)
    records = []
    log_file = Path(log_path) if log_path else None
    if log_file:
        log_file.parent.mkdir(parents=True, exist_ok=True)

    def objective(x) -> float:
        physical = to_physical_restricted(x, bounds, lever, lever_value)
        params = driver_params(physical, reference)
        t0 = time.monotonic()
        try:
            result = evaluate(family, params)
            score = nec_floor_score(result)
            record = {
                "n": len(records),
                "x": [float(v) for v in x],
                "params": physical,
                "score": score,
                "nec_min": result["energy_conditions"]["nec_min"],
                "transport_volume": result.get("transport", {}).get("volume"),
                "status": "ok",
                "t_wall_s": round(time.monotonic() - t0, 2),
            }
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

    if not names:
        # Degenerate case: the lever is the family's only parameter — one
        # evaluation, nothing left for CMA-ES to search.
        objective([])
    else:
        es = cma.CMAEvolutionStrategy(
            [0.5] * len(names), sigma0,
            {"bounds": [0.0, 1.0], "seed": seed, "popsize": popsize,
             "maxfevals": budget, "verbose": -9},
        )
        while not es.stop() and len(records) < budget:
            xs = es.ask()
            es.tell(xs, [objective(x) for x in xs])

    ok = [r for r in records if r["status"] == "ok"]
    # "usable" excludes PENALTY-scored evals (zero transported volume) from
    # candidacy for `best`: a config that transports nothing is not a
    # transport metric at all, so its nec_min must never be reported as an
    # achieved floor even though the eval itself ran without error.
    usable = [r for r in ok if r["score"] < PENALTY]
    best = min(usable, key=lambda r: r["score"]) if usable else None
    return records, best


# =============================================================================
# Continuation harness: schedule x seeds -> resumable points.jsonl + summary.
# =============================================================================

def build_schedule(values=None, ladder=None, linear=False) -> list:
    """values: iterable of floats. ladder: (lo, hi, n) -> geometric (default)
    or linear ladder. Exactly one of values/ladder must be given."""
    if values is not None and ladder is not None:
        raise ValueError("give --values or --ladder, not both")
    if values is not None:
        return sorted(float(v) for v in values)
    if ladder is not None:
        lo, hi, n = ladder
        n = int(n)
        if n < 1:
            raise ValueError("ladder n must be >= 1")
        if linear:
            arr = np.linspace(lo, hi, n)
        else:
            if lo <= 0 or hi <= 0:
                raise ValueError("geometric ladder requires lo, hi > 0 "
                                "(use --linear-ladder for a lever spanning zero)")
            arr = np.geomspace(lo, hi, n)
        return [float(v) for v in arr]
    raise ValueError("provide --values or --ladder")


def make_run_id(family_name, lever, lever_value, seed) -> str:
    return f"{family_name}__{lever}={lever_value:.6g}__seed{seed}"


def _existing_points(out_dir: Path) -> dict:
    """run_id -> latest point record already completed in points.jsonl."""
    p = out_dir / "points.jsonl"
    done = {}
    if p.exists():
        for ln in p.read_text().splitlines():
            if not ln.strip():
                continue
            row = json.loads(ln)
            if "run_id" in row:
                done[row["run_id"]] = row
    return done


def run_boundary_map(family, lever, schedule, reference, seeds, budget,
                     popsize=4, sigma0=0.3, out_dir=None, evaluate=None,
                     resume=True) -> dict:
    """Continuation harness: for each (lever_value, seed) in schedule x seeds,
    resume-or-run one :func:`run_lever_point`, appending to
    ``out_dir/points.jsonl`` and writing the raw eval trace to
    ``out_dir/runs/<run_id>/evals.jsonl``. Returns (and writes) the
    aggregate ``summary.json``.
    """
    if out_dir is None:
        raise ValueError("out_dir is required")
    evaluate = evaluate if evaluate is not None else evaluate_family
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    points_path = out_dir / "points.jsonl"

    done = _existing_points(out_dir) if resume else {}

    results = []
    for lever_value in schedule:
        for seed in seeds:
            run_id = make_run_id(family.name, lever, lever_value, seed)
            if run_id in done:
                results.append(done[run_id])
                continue
            run_dir = out_dir / "runs" / run_id
            log_path = run_dir / "evals.jsonl"
            t0 = time.monotonic()
            try:
                records, best = run_lever_point(
                    family, lever, lever_value, reference, seed, budget,
                    popsize, sigma0, evaluate, log_path=log_path,
                )
                ok = [r for r in records if r["status"] == "ok"]
                nec_min = best["nec_min"] if best else None
                if best is not None:
                    status = "ok"
                elif not ok:
                    status = "all_failed"          # every eval raised
                else:
                    status = "no_transport"         # ran, but never usable
                point = {
                    "run_id": run_id,
                    "family": family.name,
                    "lever": lever,
                    "lever_value": lever_value,
                    "seed": seed,
                    "n_evals": len(records),
                    "n_failed": len(records) - len(ok),
                    "status": status,
                    "best_nec_min": nec_min,
                    "best_floor": floor_from_nec(nec_min),
                    "best_params": best["params"] if best else None,
                    "best_transport_volume": best["transport_volume"] if best else None,
                    "verify_required": bool(best is not None and nec_min >= 0),
                    "t_wall_s": round(time.monotonic() - t0, 2),
                }
            except Exception as exc:  # noqa: BLE001 — record, don't crash the sweep
                point = {
                    "run_id": run_id, "family": family.name, "lever": lever,
                    "lever_value": lever_value, "seed": seed,
                    "status": "error", "error": f"{type(exc).__name__}: {exc}",
                    "t_wall_s": round(time.monotonic() - t0, 2),
                }
            with points_path.open("a") as fh:
                fh.write(json.dumps(point) + "\n")
            results.append(point)

    verify_points = [r["run_id"] for r in results if r.get("verify_required")]
    summary = {
        "family": family.name,
        "lever": lever,
        "schedule": schedule,
        "seeds": seeds,
        "reference": reference,
        "budget": budget,
        "popsize": popsize,
        "sigma0": sigma0,
        "n_points": len(results),
        "verify_required_points": verify_points,
        "points": results,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


# =============================================================================
# --analyze: floor-vs-lever trend fit (pure CPU; no Docker/Octave).
# =============================================================================

def _fit_stats(model, lam, floor, popt, pcov, asymptote_idx=None):
    resid = floor - model(lam, *popt)
    n, k = len(floor), len(popt)
    dof = max(n - k, 1)
    rss = float(np.sum(resid**2))
    aicc = (n * np.log(max(rss, 1e-300) / n) + 2 * k
           + (2 * k * (k + 1)) / max(n - k - 1, 1))
    out = {
        "params": [float(v) for v in popt],
        "rss": rss,
        "aicc": float(aicc),
        "max_resid": float(np.max(np.abs(resid))) if n else None,
        "dof": int(dof),
        "n": int(n),
    }
    if asymptote_idx is not None:
        a = float(popt[asymptote_idx])
        a_var = float(pcov[asymptote_idx, asymptote_idx])
        # Non-finite or negative variance (singular covariance at a bound,
        # e.g. a pinned exactly at 0) means the CI is UNKNOWN, not tight —
        # report it as maximally uninformative rather than silently zero.
        if not math.isfinite(a_var) or a_var < 0:
            half = math.inf
        else:
            half = float(stats.t.ppf(0.975, dof) * math.sqrt(a_var))
        out["asymptote"] = a
        out["asymptote_ci95"] = [a - half, a + half]
    return out


def _fit_exp_asymptote(lam, floor):
    """floor = a + b*exp(-c*lever); a = nonzero-asymptote candidate, a>=0.

    Lever axes span wildly different physical scales (kg for a shell mass,
    O(1) for a dimensionless ratio, ...), which makes the raw decay
    constant ``c`` differ from ``a``/``b`` by dozens of orders of
    magnitude — numerically hostile for least-squares. Fit on the
    DIMENSIONLESS lever ``lam/lam_scale`` instead (so the fitted decay
    constant is O(1)) and rescale ``c`` (and its covariance) back to
    physical units afterwards; ``a``/``b`` and the model shape are
    unaffected by the reparameterization.
    """
    def model(l, a, b, c):
        return a + b * np.exp(-c * l)

    lam_scale = float(np.max(np.abs(lam))) or 1.0
    lam_n = lam / lam_scale
    span = float(max(floor.max() - floor.min(), 1e-12))
    # The floor can live at wildly different magnitudes across families
    # (~1e2 for a marginal floor up to ~1e40 here), so normalize BOTH the
    # lever AND the floor before fitting: the physical sign constraints are
    # a >= 0, c > 0, and the numeric bounds must actually contain the data.
    floor_scale = float(np.max(np.abs(floor))) or 1.0
    floor_n = floor / floor_scale
    span_n = span / floor_scale
    p0 = [float(floor_n.min()), span_n, 1.0]
    # Bounds only encode the physical sign constraints (a >= 0: a floor
    # magnitude can't be negative; c > 0: a genuine DECAY, not growth).
    # Fit on the dimensionless (floor_n, lam_n) pair so the numeric bounds
    # are always large relative to the data regardless of physical scale.
    with warnings.catch_warnings():
        # Benign trust-region-reflective solver chatter when the box
        # bounds are hit while exploring (e.g. a poorly-fitting model on
        # non-exponential data); the fit result and its (possibly
        # non-finite) covariance are still handled honestly downstream.
        warnings.simplefilter("ignore", category=RuntimeWarning)
        warnings.simplefilter("ignore", category=optimize.OptimizeWarning)
        popt_n, pcov_n = optimize.curve_fit(
            model, lam_n, floor_n, p0=p0,
            bounds=([0.0, -1e12, 1e-9], [1e12, 1e12, 1e9]),
            maxfev=40000, x_scale="jac",
        )
    # rescale back to physical units: a' = a*floor_scale, b' = b*floor_scale,
    # c' = c/lam_scale (the model is linear in a,b and the decay constant
    # lives on the (normalized) lever axis).
    scale_vec = np.array([floor_scale, floor_scale, 1.0 / lam_scale])
    popt = popt_n * scale_vec
    pcov = pcov_n * np.outer(scale_vec, scale_vec)
    return _fit_stats(model, lam, floor, popt, pcov, asymptote_idx=0)


def _fit_power_to_zero(lam, floor):
    """floor = a * lever**b, b < 0; a pure decay-to-zero hypothesis (no
    additive constant — the asymptote is fixed at 0 by construction)."""
    def model(l, a, b):
        return a * l**b

    mask = (lam > 0) & (floor > 0)
    if mask.sum() < 3:
        raise ValueError("power-law fit needs >=3 points with lever>0 and floor>0")
    lm, fm = lam[mask], floor[mask]
    # Normalize both axes before fitting (levers span kg to dimensionless,
    # floors can be ~1e40 here): the exponent b is scale-invariant, and a is
    # rescaled back to physical units afterwards. Keeps curve_fit inside a
    # numerically healthy region (the previous failure was maxfev exhaustion
    # on raw ~1e40 data, not a physics statement).
    l_scale = float(np.max(np.abs(lm))) or 1.0
    f_scale = float(np.max(np.abs(fm))) or 1.0
    lm_n, fm_n = lm / l_scale, fm / f_scale
    p0 = [float(fm_n[0] / lm_n[0] ** -1.0), -1.0]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=RuntimeWarning)
        warnings.simplefilter("ignore", category=optimize.OptimizeWarning)
        popt_n, pcov_n = optimize.curve_fit(
            model, lm_n, fm_n, p0=p0,
            bounds=([1e-300, -10.0], [1e300, -1e-3]),
            maxfev=400000,
        )
    # a_physical = a_norm * f_scale / l_scale**b  (since floor = a l^b and we
    # fitted floor/f_scale = a_norm (l/l_scale)^b).
    a_n, b = popt_n
    cov = pcov_n
    # Jacobian of (a,b) -> (a_phys, b): da_phys/da_n = f_scale * l_scale**(-b),
    # db/db = 1; the cross terms are O(b * a_phys/l_scale) and dropped (b is
    # the physically interesting parameter; its CI is what the verdict uses).
    jac = np.array([[f_scale * l_scale ** (-b), 0.0], [0.0, 1.0]])
    popt = np.array([a_n * f_scale * l_scale ** (-b), b])
    pcov = jac @ cov @ jac.T
    return _fit_stats(model, lm, fm, popt, pcov, asymptote_idx=None)


def _floor_verdict(fits: dict, all_zero: bool, floor_span: float = None):
    """Primary call is the CI on the exponential model's asymptote 'a' —
    that model NESTS both hypotheses (a>0 significant = bounded; a not
    excluded from 0 = consistent with zero), so it is the right object to
    test directly rather than picking a winner between two disjoint
    models by AICc alone (which is fragile with noiseless/synthetic data:
    two different decaying shapes can both look "significant" against
    each other even when neither departs meaningfully from zero). The
    power-law-to-zero fit is reported as SECONDARY supporting context in
    the detail string (its own AICc), never as an override.

    floor_span (max-min of measured floors, optional): when the fitted
    asymptote's 95% CI is WIDER than the measured data span, the model
    cannot resolve the asymptote at all — "CI includes zero" is then a
    degenerate-fit artifact (the data barely moves), NOT evidence the
    floor tends to zero. Such runs are INCONCLUSIVE, never
    CONSISTENT_WITH_ZERO (which is reserved for a real existence
    CANDIDATE that then triggers the F3 verify ladder).
    """
    if all_zero:
        return ("VERIFY_REQUIRED_ALL_ZERO",
                "every measured floor is exactly zero (no violation at any "
                "lever point) — treat as a probable bug/artifact (F3) until "
                "the full falsifier ladder (resolution, domain, offset, "
                "time-dependence) runs; do NOT read this as an existence "
                "proof yet.")

    exp_fit = fits.get("exp_asymptote")
    pow_fit = fits.get("power_to_zero")
    exp_ok = exp_fit is not None and "error" not in exp_fit
    pow_ok = pow_fit is not None and "error" not in pow_fit

    if not exp_ok:
        return ("INCONCLUSIVE",
                "exponential-asymptote model did not converge: "
                f"{exp_fit.get('error') if exp_fit else 'no fit attempted'}")

    lo, hi = exp_fit["asymptote_ci95"]
    a = exp_fit["asymptote"]
    context = ""
    if pow_ok:
        delta = exp_fit["aicc"] - pow_fit["aicc"]  # negative => exp favored
        context = f" (power-law-to-zero ΔAICc={delta:+.2f} vs exponential)"
    elif pow_fit is not None:
        context = f" (power-law-to-zero fit unavailable: {pow_fit.get('error')})"

    if not math.isfinite(lo) or not math.isfinite(hi):
        return ("INCONCLUSIVE",
                f"asymptote CI is unresolved (a={a:.4g}, CI [{lo}, {hi}]) — "
                "too few/too clustered lever points to bound the fit "
                f"(dof={exp_fit['dof']}); widen the schedule or add points."
                + context)

    # Degenerate-fit guard: if the fitted asymptote's 95% CI is wide relative
    # to the measured data span, the model cannot localize the asymptote at
    # all — "CI includes zero" is then a fit artifact (the data barely moves
    # the fit), NOT evidence the floor tends to zero. A resolvable fit pins
    # the asymptote well inside the range the data itself covers (CI width
    # < ~1.5x span); an uninformative fit spans more. Such runs are
    # INCONCLUSIVE, never CONSISTENT_WITH_ZERO (reserved for a real
    # existence candidate that then triggers the F3 verify ladder).
    if floor_span is not None and floor_span > 0 and (hi - lo) > 1.5 * floor_span:
        return ("INCONCLUSIVE",
                f"asymptote CI [{lo:.3g}, {hi:.3g}] is wider than ~1.5x the "
                f"measured floor span ({floor_span:.3g}) — the exponential "
                "model cannot localize the asymptote on this data (the lever "
                "barely moves the floor). Not evidence of decay-to-zero; raw "
                "floor magnitudes are the primary result."
                + context)

    if lo > 0.0:
        return ("BOUNDED",
                f"nonzero asymptote a={a:.4g}, 95% CI [{lo:.4g}, {hi:.4g}] "
                "excludes zero — the floor is bounded away from zero over "
                "this lever's range." + context)

    return ("CONSISTENT_WITH_ZERO",
            f"asymptote a={a:.4g}, 95% CI [{lo:.4g}, {hi:.4g}] includes "
            "zero — the data cannot exclude the floor -> 0 on this "
            "lever's range." + context)


def analyze_boundary(out_dir) -> dict:
    """Pure-CPU: read out_dir/points.jsonl, fit floor-vs-lever trend models,
    write + return out_dir/boundary_fit.json. No Docker/Octave."""
    out_dir = Path(out_dir)
    points_path = out_dir / "points.jsonl"
    if not points_path.exists():
        return {"error": f"no points.jsonl under {out_dir}"}

    latest = {}
    for ln in points_path.read_text().splitlines():
        if not ln.strip():
            continue
        row = json.loads(ln)
        if "run_id" in row:
            latest[row["run_id"]] = row

    ok_rows = [r for r in latest.values()
              if r.get("status") == "ok" and r.get("best_floor") is not None]
    if len(ok_rows) < 3:
        return {"error": "insufficient completed points for a floor-trend "
                         f"fit (need >=3 ok points, have {len(ok_rows)})",
               "n_ok": len(ok_rows)}

    by_lever = {}
    for r in ok_rows:
        by_lever.setdefault(r["lever_value"], []).append(r)
    lever_values = sorted(by_lever)
    best_per_lever = [min(by_lever[lv], key=lambda r: r["best_floor"])
                      for lv in lever_values]
    floors = [r["best_floor"] for r in best_per_lever]
    verify_points = [r["run_id"] for r in best_per_lever if r.get("verify_required")]

    lam = np.array(lever_values, dtype=float)
    floor = np.array(floors, dtype=float)
    all_zero = bool(np.all(floor <= 0.0))

    fits = {}
    try:
        fits["exp_asymptote"] = _fit_exp_asymptote(lam, floor)
    except Exception as exc:  # noqa: BLE001 — report failed fits honestly
        fits["exp_asymptote"] = {"error": f"{type(exc).__name__}: {exc}"}
    if not all_zero:
        try:
            fits["power_to_zero"] = _fit_power_to_zero(lam, floor)
        except Exception as exc:  # noqa: BLE001
            fits["power_to_zero"] = {"error": f"{type(exc).__name__}: {exc}"}
    else:
        fits["power_to_zero"] = {"error": "all floors are zero"}

    verdict, detail = _floor_verdict(
        fits, all_zero,
        floor_span=float(floor.max() - floor.min()))

    report = {
        "source": str(points_path),
        "family": ok_rows[0].get("family"),
        "lever": ok_rows[0].get("lever"),
        "n_points_used": len(lever_values),
        "lever_values": lam.tolist(),
        "floor": floor.tolist(),
        "fits": fits,
        "verdict": verdict,
        "detail": detail,
        "verify_required_points": verify_points,
        "all_zero": all_zero,
    }
    (out_dir / "boundary_fit.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


# =============================================================================
# CLI
# =============================================================================

def _print_analysis(report: dict) -> None:
    if "error" in report:
        print(f"ANALYZE ERROR: {report['error']}")
        return
    print(f"family={report['family']} lever={report['lever']} "
         f"n_points={report['n_points_used']}")
    print(f"lever values: {report['lever_values']}")
    print(f"floors:       {report['floor']}")
    for name, f in report["fits"].items():
        if "error" in f:
            print(f"  {name}: FAILED ({f['error']})")
        else:
            extra = ""
            if "asymptote" in f:
                lo, hi = f["asymptote_ci95"]
                extra = f" asymptote={f['asymptote']:.4g} CI=[{lo:.4g},{hi:.4g}]"
            print(f"  {name}: aicc={f['aicc']:.2f}{extra}")
    print(f"VERDICT: {report['verdict']}")
    print(f"  {report['detail']}")
    if report["verify_required_points"]:
        print("*** F3 VERIFY-REQUIRED: the following lever points reached "
             "non-negative NEC (no violation) — treat as probable bug/"
             "artifact until the falsifier ladder confirms it: "
             f"{report['verify_required_points']}")
    if report.get("all_zero"):
        print("*** F3 VERIFY-REQUIRED: EVERY measured floor is exactly "
             "zero. Do not report this as an existence proof without "
             "independent verification.")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="T2 S1-A violation-free boundary-mapping harness")
    parser.add_argument("--family", choices=sorted(FAMILIES))
    parser.add_argument("--lever", help="family parameter name to walk")
    parser.add_argument("--values", help="comma-separated lever values")
    parser.add_argument("--ladder", nargs=3, type=float, metavar=("LO", "HI", "N"),
                        help="lo hi n -> geometric ladder (--linear-ladder for linear)")
    parser.add_argument("--linear-ladder", action="store_true")
    parser.add_argument("--seeds", default="1", help="comma-separated seed list")
    parser.add_argument("--budget", type=int, default=20,
                        help="CMA-ES evals per lever point (small local search)")
    parser.add_argument("--popsize", type=int, default=4)
    parser.add_argument("--sigma0", type=float, default=0.3)
    parser.add_argument("--v", type=float, default=None, help="override transport v")
    parser.add_argument("--ns", type=int, default=None, help="override grid Ns")
    parser.add_argument("--domain", type=float, default=None, help="override box side, m")
    parser.add_argument("--out", type=Path, help="run output directory")
    parser.add_argument("--go", action="store_true",
                        help="launch live (Docker/Octave); refuses if the "
                             "container is busy (one-container rule)")
    parser.add_argument("--dry-run", action="store_true",
                        help="validate family/lever/schedule/bounds; zero Docker/Octave")
    parser.add_argument("--analyze", action="store_true",
                        help="pure-CPU floor-vs-lever trend fit on an existing --out run")
    parser.add_argument("--no-resume", action="store_true")
    args = parser.parse_args(argv)

    if args.analyze:
        if not args.out:
            parser.error("--analyze requires --out")
        report = analyze_boundary(args.out)
        _print_analysis(report)
        return 0 if "error" not in report else 1

    if not args.family or not args.lever or not args.out:
        parser.error("--family, --lever and --out are required "
                     "(unless --analyze)")
    family = FAMILIES[args.family]
    if args.lever not in family.bounds:
        parser.error(f"lever {args.lever!r} not in {args.family!r} bounds: "
                     f"{sorted(family.bounds)}")

    values = [v for v in args.values.split(",")] if args.values else None
    ladder = tuple(args.ladder) if args.ladder else None
    try:
        schedule = build_schedule(values=values, ladder=ladder, linear=args.linear_ladder)
    except ValueError as exc:
        parser.error(str(exc))
    seeds = [int(s) for s in args.seeds.split(",")]

    reference = dict(family.reference)
    if args.v is not None:
        reference["v"] = args.v
    if args.ns is not None:
        reference["Ns"] = args.ns
    if args.domain is not None:
        reference["domain"] = args.domain

    lo, hi = family.bounds[args.lever]
    out_of_range = [v for v in schedule if not (lo <= v <= hi)]

    if args.dry_run:
        print(f"family={family.name} lever={args.lever} "
             f"registered_bounds={family.bounds[args.lever]}")
        print(f"schedule ({len(schedule)} points): {schedule}")
        print(f"seeds={seeds} budget={args.budget} popsize={args.popsize} "
             f"sigma0={args.sigma0}")
        print(f"reference (transport spec): {reference}")
        other_params = sorted(k for k in family.bounds if k != args.lever)
        print(f"remaining searched params ({len(other_params)}): {other_params}")
        if out_of_range:
            print(f"WARNING: {len(out_of_range)} schedule point(s) OUTSIDE "
                 f"the registered bounds {family.bounds[args.lever]} — "
                 f"these are extrapolation points: {out_of_range}")
        total_evals = len(schedule) * len(seeds) * args.budget
        print(f"total evals if launched live: {total_evals} "
             f"({len(schedule)} lever values x {len(seeds)} seeds x {args.budget} budget)")
        print("dry-run: zero Docker/Octave invoked")
        return 0

    if not args.go:
        print("no --go: nothing launched. Use --dry-run to validate, or "
             "call run_boundary_map(..., evaluate=<stub>) directly for tests.")
        return 1

    busy = container_busy()
    if busy:
        pid, name = busy
        print(f"REFUSED: container busy — live process pid {pid} ({name}) "
             "under data/t1_surrogate or data/t1_cmaes. One-container rule: "
             "not launching.")
        return 1

    DEFAULT_PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    DEFAULT_PIDFILE.write_text(str(os.getpid()))
    try:
        summary = run_boundary_map(
            family, args.lever, schedule, reference, seeds, args.budget,
            popsize=args.popsize, sigma0=args.sigma0, out_dir=args.out,
            resume=not args.no_resume,
        )
    finally:
        DEFAULT_PIDFILE.unlink(missing_ok=True)

    print(f"wrote {args.out}/points.jsonl and summary.json "
         f"({summary['n_points']} points)")
    if summary["verify_required_points"]:
        print("*** F3 VERIFY-REQUIRED points (non-negative NEC reached): "
             f"{summary['verify_required_points']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
