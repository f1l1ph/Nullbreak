"""Tests for scripts/t2_boundary_map.py — the T2 S1-A violation-free
boundary-mapping harness (ADR-004).

All tests here are FAST and stub the evaluator (no Docker/Octave), mirroring
the pattern in ignition/tests/test_t2_search.py. The continuation +
analysis pipeline is validated against a KNOWN floor function
``floor(lever) = a + b*exp(-c*lever)`` so the recovered asymptote can be
checked numerically (bounded / to-zero / inconclusive regimes), per the
task spec.

Nothing here writes to data/t1_surrogate/, data/t1_cmaes/, or any real
pidfile — pidfile-guard tests monkeypatch t2_boundary_map.PIDFILE_DIRS /
DEFAULT_PIDFILE to tmp_path.
"""

import importlib.util
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = REPO / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import t2_boundary_map as tbm  # noqa: E402
from ignition.metrics.families import FAMILIES  # noqa: E402
from ignition.search import PENALTY  # noqa: E402

FAMILY = FAMILIES["warp_shell_tov"]  # 4 bounded params: Mshell_t, R1_t, Rthick_t, smoothF_t
LEVER = "Mshell_t"
REFERENCE = dict(FAMILY.reference)


def _stub_result(nec_min=-1e40, volume=500.0):
    return {
        "energy_conditions": {"nec_min": nec_min, "wec_min": nec_min,
                              "sec_min": 0.0, "dec_min": 0.0},
        "energy_density": {"min": nec_min, "max": 0.0, "total": 0.0,
                           "negative": nec_min},
        "total_energy": 0.0,
        "transport": {"cells": int(volume), "volume": volume},
    }


def _known_floor_evaluate(a, b, c, lever_name=LEVER, volume=500.0, calls=None):
    """floor(lever) = a + b*exp(-c*lever); nec_min = -floor(lever); flat in
    every other parameter (so CMA-ES has nothing to gain by moving them —
    the objective is exactly recoverable regardless of budget)."""
    def _ev(family, params):
        lever_value = params[lever_name]
        if calls is not None:
            calls.append(lever_value)
        floor = a + b * math.exp(-c * lever_value)
        return _stub_result(nec_min=-floor, volume=volume)
    return _ev


# =============================================================================
# container_busy() — pidfile guard
# =============================================================================

def test_container_busy_none_when_no_pidfiles(tmp_path, monkeypatch):
    monkeypatch.setattr(tbm, "PIDFILE_DIRS", [tmp_path / "a", tmp_path / "b"])
    assert tbm.container_busy() is None


def test_container_busy_detects_live_process(tmp_path, monkeypatch):
    monkeypatch.setattr(tbm, "PIDFILE_DIRS", [tmp_path])
    proc = subprocess.Popen(["sleep", "5"])
    try:
        (tmp_path / "other-tool.pid").write_text(str(proc.pid))
        busy = tbm.container_busy()
        assert busy is not None
        pid, name = busy
        assert pid == proc.pid
        assert name == "other-tool.pid"
    finally:
        proc.terminate()
        proc.wait(timeout=5)


def test_container_busy_ignores_stale_pidfile(tmp_path, monkeypatch):
    monkeypatch.setattr(tbm, "PIDFILE_DIRS", [tmp_path])
    # A pid essentially guaranteed not to be alive (or at least not ours).
    (tmp_path / "dead.pid").write_text("99999999")
    assert tbm.container_busy() is None


def test_container_busy_skips_own_pid(tmp_path, monkeypatch):
    monkeypatch.setattr(tbm, "PIDFILE_DIRS", [tmp_path])
    (tmp_path / "self.pid").write_text(str(os.getpid()))
    assert tbm.container_busy() is None


# =============================================================================
# Objective: nec_floor_score
# =============================================================================

def test_nec_floor_score_zero_when_nec_nonnegative():
    assert tbm.nec_floor_score(_stub_result(nec_min=0.0)) == 0.0
    assert tbm.nec_floor_score(_stub_result(nec_min=3.0)) == 0.0


def test_nec_floor_score_matches_hand_formula():
    r = _stub_result(nec_min=-4.2e40)
    assert tbm.nec_floor_score(r) == pytest.approx(math.log10(1 + 4.2e40))


def test_nec_floor_score_penalizes_zero_transport():
    assert tbm.nec_floor_score(_stub_result(volume=0.0)) == PENALTY


def test_floor_from_nec():
    assert tbm.floor_from_nec(-5.0) == 5.0
    assert tbm.floor_from_nec(2.0) == 0.0
    assert tbm.floor_from_nec(None) is None


# =============================================================================
# Restricted parameter space
# =============================================================================

def test_restricted_bounds_excludes_lever():
    bounds = tbm.restricted_bounds(FAMILY, LEVER)
    assert LEVER not in bounds
    assert set(bounds) == set(FAMILY.bounds) - {LEVER}


def test_restricted_bounds_rejects_unknown_lever():
    with pytest.raises(ValueError, match="not in"):
        tbm.restricted_bounds(FAMILY, "not_a_real_param")


def test_to_physical_restricted_fixes_lever_and_maps_rest():
    bounds = tbm.restricted_bounds(FAMILY, LEVER)
    names = tuple(bounds)
    phys = tbm.to_physical_restricted([0.0] * len(names), bounds, LEVER, 4.2e26)
    assert phys[LEVER] == 4.2e26
    for name in names:
        assert phys[name] == bounds[name][0]  # x=0 -> lower bound


def test_driver_params_shapes_grid_keys():
    params = tbm.driver_params({"Mshell_t": 1e26}, REFERENCE)
    assert params["Ns"] == REFERENCE["Ns"]
    assert params["v"] == REFERENCE["v"]
    assert params["gridScale"] == pytest.approx(REFERENCE["domain"] / (REFERENCE["Ns"] - 1))
    assert params["Mshell_t"] == 1e26


# =============================================================================
# build_schedule
# =============================================================================

def test_build_schedule_from_values():
    assert tbm.build_schedule(values=[3, 1, 2]) == [1.0, 2.0, 3.0]


def test_build_schedule_geometric_ladder():
    sched = tbm.build_schedule(ladder=(1.0, 100.0, 3))
    assert sched[0] == pytest.approx(1.0)
    assert sched[-1] == pytest.approx(100.0)
    assert sched[1] == pytest.approx(10.0)  # geometric midpoint


def test_build_schedule_linear_ladder():
    sched = tbm.build_schedule(ladder=(0.0, 10.0, 3), linear=True)
    assert sched == pytest.approx([0.0, 5.0, 10.0])


def test_build_schedule_geometric_rejects_nonpositive_lo():
    with pytest.raises(ValueError, match="lo, hi > 0"):
        tbm.build_schedule(ladder=(0.0, 10.0, 3))


def test_build_schedule_requires_one_source():
    with pytest.raises(ValueError):
        tbm.build_schedule()
    with pytest.raises(ValueError):
        tbm.build_schedule(values=[1.0], ladder=(1.0, 2.0, 2))


# =============================================================================
# run_lever_point — recovers the exact known floor (flat landscape in the
# non-lever params, so the recovered best is exact regardless of budget).
# =============================================================================

def test_run_lever_point_recovers_known_floor():
    a, b, c = 5.0, 60.0, 2e-27
    lever_value = 3e26
    evaluate = _known_floor_evaluate(a, b, c)
    records, best = tbm.run_lever_point(
        FAMILY, LEVER, lever_value, REFERENCE, seed=1, budget=8, popsize=4,
        sigma0=0.3, evaluate=evaluate,
    )
    # CMA-ES may stop before exhausting the budget once it detects a FLAT
    # landscape (this stub's score depends only on the fixed lever, not the
    # searched params) — assert on correctness, not eval count.
    assert 1 <= len(records) <= 8
    assert best is not None
    expected_nec = -(a + b * math.exp(-c * lever_value))
    assert best["nec_min"] == pytest.approx(expected_nec)
    assert best["transport_volume"] == 500.0
    # Every recorded eval (flat landscape) reproduces the same known floor.
    for r in records:
        assert r["nec_min"] == pytest.approx(expected_nec)


def test_run_lever_point_writes_eval_log(tmp_path):
    evaluate = _known_floor_evaluate(1.0, 2.0, 1e-27)
    log_path = tmp_path / "evals.jsonl"
    records, best = tbm.run_lever_point(
        FAMILY, LEVER, 1e26, REFERENCE, seed=1, budget=6, popsize=3,
        sigma0=0.3, evaluate=evaluate, log_path=log_path,
    )
    lines = log_path.read_text().splitlines()
    assert len(lines) == len(records)
    assert 1 <= len(records) <= 6
    assert all(json.loads(ln)["status"] == "ok" for ln in lines)


def test_run_lever_point_penalizes_failures():
    def broken(family, params):
        raise RuntimeError("octave exploded")

    records, best = tbm.run_lever_point(
        FAMILY, LEVER, 1e26, REFERENCE, seed=1, budget=4, popsize=4,
        sigma0=0.3, evaluate=broken,
    )
    assert best is None
    assert all(r["status"] == "error" for r in records)
    assert all(r["score"] == PENALTY for r in records)


# =============================================================================
# run_boundary_map — continuation harness (resumable points.jsonl + summary)
# =============================================================================

def test_run_boundary_map_writes_points_and_summary(tmp_path):
    a, b, c = 5.0, 80.0, 2e-27
    lo, hi = FAMILY.bounds[LEVER]
    schedule = tbm.build_schedule(ladder=(lo, hi, 4))
    evaluate = _known_floor_evaluate(a, b, c)

    summary = tbm.run_boundary_map(
        FAMILY, LEVER, schedule, REFERENCE, seeds=[1], budget=6, popsize=3,
        sigma0=0.3, out_dir=tmp_path, evaluate=evaluate,
    )
    assert summary["n_points"] == 4
    points_path = tmp_path / "points.jsonl"
    rows = [json.loads(ln) for ln in points_path.read_text().splitlines()]
    assert len(rows) == 4
    for lv, row in zip(schedule, rows):
        expected = a + b * math.exp(-c * lv)
        assert row["best_floor"] == pytest.approx(expected, rel=1e-9)
        assert row["status"] == "ok"
        assert row["verify_required"] is False
        assert (tmp_path / "runs" / row["run_id"] / "evals.jsonl").exists()


def test_run_boundary_map_resume_skips_completed_points(tmp_path):
    a, b, c = 5.0, 80.0, 2e-27
    lo, hi = FAMILY.bounds[LEVER]
    schedule = tbm.build_schedule(ladder=(lo, hi, 3))
    calls = []
    evaluate = _known_floor_evaluate(a, b, c, calls=calls)

    tbm.run_boundary_map(FAMILY, LEVER, schedule, REFERENCE, seeds=[1],
                         budget=4, popsize=3, sigma0=0.3, out_dir=tmp_path,
                         evaluate=evaluate)
    n_calls_first = len(calls)
    assert n_calls_first > 0

    # Extend the schedule by one new point; resume must NOT re-invoke the
    # evaluator for the 3 already-completed (lever_value, seed) points.
    calls.clear()
    extended = schedule + [hi * 1.0]  # duplicate lever value on purpose is
    # avoided below; use a genuinely new point instead:
    new_point = schedule[-1] * 1.001 if schedule[-1] * 1.001 <= hi else schedule[-1] * 0.5
    extended = schedule + [new_point]
    summary2 = tbm.run_boundary_map(FAMILY, LEVER, extended, REFERENCE,
                                    seeds=[1], budget=4, popsize=3,
                                    sigma0=0.3, out_dir=tmp_path,
                                    evaluate=evaluate)
    assert summary2["n_points"] == 4
    # Only the ONE new lever point should have triggered fresh evaluator
    # calls (CMA-ES may stop before the full budget on a flat landscape,
    # so assert on WHICH lever value was called, not the exact count).
    assert 1 <= len(calls) <= 4
    assert all(v == pytest.approx(new_point) for v in calls)

    rows = [json.loads(ln) for ln in
           (tmp_path / "points.jsonl").read_text().splitlines()]
    assert len(rows) == 4  # 3 original + 1 new, no duplicate re-runs written


def test_run_boundary_map_f3_verify_required_flag(tmp_path):
    """A lever point whose optimizer reaches non-negative NEC must be
    flagged VERIFY-REQUIRED, never silently treated as a clean win (F3)."""
    def no_violation_evaluate(family, params):
        return _stub_result(nec_min=+1.0, volume=100.0)

    summary = tbm.run_boundary_map(
        FAMILY, LEVER, [1e26], REFERENCE, seeds=[1], budget=3, popsize=3,
        sigma0=0.3, out_dir=tmp_path, evaluate=no_violation_evaluate,
    )
    assert summary["n_points"] == 1
    point = summary["points"][0]
    assert point["verify_required"] is True
    assert point["run_id"] in summary["verify_required_points"]


def test_run_boundary_map_zero_transport_all_fail_gracefully(tmp_path):
    def zero_transport(family, params):
        return _stub_result(nec_min=-1e30, volume=0.0)

    summary = tbm.run_boundary_map(
        FAMILY, LEVER, [1e26], REFERENCE, seeds=[1], budget=3, popsize=3,
        sigma0=0.3, out_dir=tmp_path, evaluate=zero_transport,
    )
    point = summary["points"][0]
    # Every eval RAN successfully but scored PENALTY (zero transport) -> no
    # usable best; distinguished from a real eval failure ("all_failed").
    assert point["status"] == "no_transport"
    assert point["best_nec_min"] is None
    assert point["n_failed"] == 0


# =============================================================================
# analyze_boundary — floor-vs-lever trend fit: bounded / to-zero / inconclusive
# =============================================================================

def _write_points(out_dir, family_name, lever, lever_values, floors,
                  verify=None):
    out_dir.mkdir(parents=True, exist_ok=True)
    verify = verify or [False] * len(lever_values)
    with (out_dir / "points.jsonl").open("a") as fh:
        for i, (lv, fl, vr) in enumerate(zip(lever_values, floors, verify)):
            row = {
                "run_id": f"{family_name}__{lever}={lv:.6g}__seed1",
                "family": family_name, "lever": lever, "lever_value": lv,
                "seed": 1, "status": "ok", "n_evals": 4, "n_failed": 0,
                "best_nec_min": -fl, "best_floor": fl,
                "best_params": {}, "best_transport_volume": 100.0,
                "verify_required": vr,
            }
            fh.write(json.dumps(row) + "\n")


def test_analyze_boundary_bounded_case(tmp_path):
    a, b, c = 5.0, 80.0, 2e-27
    lo, hi = 1e25, 2e27
    levers = tbm.build_schedule(ladder=(lo, hi, 6))
    floors = [a + b * math.exp(-c * l) for l in levers]
    _write_points(tmp_path, "warp_shell_tov", LEVER, levers, floors)

    report = tbm.analyze_boundary(tmp_path)
    assert report["verdict"] == "BOUNDED"
    assert report["fits"]["exp_asymptote"]["asymptote"] == pytest.approx(a, rel=1e-6)
    lo_ci, hi_ci = report["fits"]["exp_asymptote"]["asymptote_ci95"]
    assert lo_ci > 0.0
    assert lo_ci <= a <= hi_ci
    assert (tmp_path / "boundary_fit.json").exists()


def test_analyze_boundary_to_zero_case(tmp_path):
    a, b, c = 0.0, 90.0, 2e-27  # true asymptote is exactly zero
    lo, hi = 1e25, 2e27
    levers = tbm.build_schedule(ladder=(lo, hi, 7))
    floors = [a + b * math.exp(-c * l) for l in levers]
    _write_points(tmp_path, "warp_shell_tov", LEVER, levers, floors)

    report = tbm.analyze_boundary(tmp_path)
    assert report["verdict"] == "CONSISTENT_WITH_ZERO"
    lo_ci, hi_ci = report["fits"]["exp_asymptote"]["asymptote_ci95"]
    assert lo_ci <= 0.0 <= hi_ci
    assert abs(report["fits"]["exp_asymptote"]["asymptote"]) < 1e-3


def test_analyze_boundary_inconclusive_case(tmp_path):
    # Only 3 points -> dof=1 for the 3-parameter exponential model -> the
    # asymptote CI is unresolved (genuinely not enough data to tell).
    a, b, c = 0.3, 8.0, 3e-27
    levers = tbm.build_schedule(ladder=(1e26, 2e27, 3))
    floors = [a + b * math.exp(-c * l) for l in levers]
    _write_points(tmp_path, "warp_shell_tov", LEVER, levers, floors)

    report = tbm.analyze_boundary(tmp_path)
    assert report["verdict"] == "INCONCLUSIVE"


def test_analyze_boundary_all_zero_triggers_verify_required(tmp_path):
    levers = [1e25, 5e26, 2e27]
    floors = [0.0, 0.0, 0.0]
    _write_points(tmp_path, "warp_shell_tov", LEVER, levers, floors,
                  verify=[True, True, True])

    report = tbm.analyze_boundary(tmp_path)
    assert report["verdict"] == "VERIFY_REQUIRED_ALL_ZERO"
    assert report["all_zero"] is True
    assert len(report["verify_required_points"]) == 3


def test_analyze_boundary_insufficient_points(tmp_path):
    _write_points(tmp_path, "warp_shell_tov", LEVER, [1e26, 2e26], [1.0, 2.0])
    report = tbm.analyze_boundary(tmp_path)
    assert "error" in report
    assert not (tmp_path / "boundary_fit.json").exists()


def test_analyze_boundary_missing_run(tmp_path):
    report = tbm.analyze_boundary(tmp_path / "does_not_exist")
    assert "error" in report


def test_analyze_boundary_end_to_end_via_run_boundary_map(tmp_path):
    """Full pipeline: run_boundary_map (stub evaluator, resumable) ->
    analyze_boundary — the continuation + analysis path together provably
    recover the known asymptote."""
    a, b, c = 4.0, 70.0, 3e-27
    lo, hi = FAMILY.bounds[LEVER]
    schedule = tbm.build_schedule(ladder=(lo, hi, 6))
    evaluate = _known_floor_evaluate(a, b, c)

    tbm.run_boundary_map(FAMILY, LEVER, schedule, REFERENCE, seeds=[1, 2],
                         budget=5, popsize=3, sigma0=0.3, out_dir=tmp_path,
                         evaluate=evaluate)
    report = tbm.analyze_boundary(tmp_path)
    assert report["verdict"] == "BOUNDED"
    assert report["fits"]["exp_asymptote"]["asymptote"] == pytest.approx(a, rel=1e-6)


# =============================================================================
# CLI: --dry-run and the --go refusal-under-live-pidfile safety rail
# =============================================================================

def test_cli_dry_run_validates_zero_docker(tmp_path, capsys):
    lo, hi = FAMILY.bounds[LEVER]
    rc = tbm.main([
        "--family", "warp_shell_tov", "--lever", LEVER,
        "--ladder", str(lo), str(hi), "4",
        "--out", str(tmp_path / "dry"), "--dry-run",
    ])
    assert rc == 0
    out = capsys.readouterr().out
    assert "zero Docker/Octave invoked" in out
    assert "schedule (4 points)" in out
    # Dry-run must not create any run artifacts.
    assert not (tmp_path / "dry" / "points.jsonl").exists()


def test_cli_dry_run_flags_out_of_range_schedule(tmp_path, capsys):
    lo, hi = FAMILY.bounds[LEVER]
    rc = tbm.main([
        "--family", "warp_shell_tov", "--lever", LEVER,
        "--values", f"{lo/10},{hi}",
        "--out", str(tmp_path / "dry"), "--dry-run",
    ])
    assert rc == 0
    assert "WARNING" in capsys.readouterr().out


def test_cli_refuses_go_without_flag(tmp_path, capsys):
    rc = tbm.main([
        "--family", "warp_shell_tov", "--lever", LEVER,
        "--values", "1e26", "--out", str(tmp_path / "run"),
    ])
    assert rc == 1
    assert "no --go" in capsys.readouterr().out
    assert not (tmp_path / "run").exists()


def test_cli_go_refuses_under_live_pidfile(tmp_path, monkeypatch, capsys):
    """The one-container-rule safety rail: --go must refuse (and touch
    NOTHING) while any pidfile under the guarded dirs names a live pid."""
    monkeypatch.setattr(tbm, "PIDFILE_DIRS", [tmp_path / "pids"])
    monkeypatch.setattr(tbm, "DEFAULT_PIDFILE", tmp_path / "pids" / "t2-boundary-map.pid")
    (tmp_path / "pids").mkdir()

    proc = subprocess.Popen(["sleep", "5"])
    try:
        (tmp_path / "pids" / "sweep-999.pid").write_text(str(proc.pid))
        rc = tbm.main([
            "--family", "warp_shell_tov", "--lever", LEVER,
            "--values", "1e26", "--out", str(tmp_path / "run"), "--go",
        ])
        assert rc == 1
        out = capsys.readouterr().out
        assert "REFUSED" in out
        assert str(proc.pid) in out
        # No Docker/Octave was touched, no output written.
        assert not (tmp_path / "run" / "points.jsonl").exists()
        assert not (tmp_path / "pids" / "t2-boundary-map.pid").exists()
    finally:
        proc.terminate()
        proc.wait(timeout=5)


def test_cli_go_proceeds_when_container_free(tmp_path, monkeypatch):
    """Container-free path with a stub evaluator injected via run_boundary_map
    directly is covered elsewhere; here we only check main()'s busy-check
    correctly reports "not busy" when no pidfiles exist, without touching
    Docker (we stop short of --go's real evaluate_family call by asserting
    on container_busy() in isolation, matching the CLI code path)."""
    monkeypatch.setattr(tbm, "PIDFILE_DIRS", [tmp_path / "pids"])
    assert tbm.container_busy() is None


def test_cli_unknown_lever_errors(tmp_path):
    with pytest.raises(SystemExit):
        tbm.main([
            "--family", "warp_shell_tov", "--lever", "nonexistent_param",
            "--values", "1.0", "--out", str(tmp_path / "run"), "--dry-run",
        ])


def test_cli_analyze_missing_out_requires_flag(tmp_path):
    with pytest.raises(SystemExit):
        tbm.main(["--analyze"])


def test_cli_analyze_end_to_end(tmp_path, capsys):
    a, b, c = 5.0, 80.0, 2e-27
    levers = tbm.build_schedule(ladder=(1e25, 2e27, 6))
    floors = [a + b * math.exp(-c * l) for l in levers]
    _write_points(tmp_path, "warp_shell_tov", LEVER, levers, floors)

    rc = tbm.main(["--analyze", "--out", str(tmp_path)])
    assert rc == 0
    out = capsys.readouterr().out
    assert "VERDICT: BOUNDED" in out
    assert (tmp_path / "boundary_fit.json").exists()
