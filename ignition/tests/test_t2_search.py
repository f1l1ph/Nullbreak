"""Tests for the T2 search harness (ignition/search.py).

Fast tests inject a stub evaluator (no Docker): objective math, bounds mapping,
JSONL logging, failure penalty, and seeded reproducibility of the CMA-ES loop.

The slow test runs the real thing end-to-end on a deliberately tiny grid
(Ns=13, one CMA-ES generation, ~1 min) plus the cached Lentz baseline — same
pattern as R1/R3: Docker, deterministic, bounded runtime.
"""

import json
import math
import shutil
import subprocess

import pytest

from ignition.driver import OCTAVE_IMAGE
from ignition.search import (
    PARAM_BOUNDS,
    PARAM_NAMES,
    PENALTY,
    lentz_baseline,
    make_objective,
    run_search,
    to_physical,
    utility_score,
    violation_score,
)


def _stub_result(nec_min=-1e40, wec_min=-2e40, neg=-3e45, total=1e44,
                 volume=100.0):
    """Minimal driver-shaped result dict."""
    return {
        "energy_conditions": {"nec_min": nec_min, "wec_min": wec_min,
                              "sec_min": 0.0, "dec_min": 0.0},
        "energy_density": {"min": nec_min, "max": 0.0, "total": total,
                           "negative": neg},
        "total_energy": total,
        "transport": {"cells": int(volume), "volume": volume},
    }


# --- fast: objective math -------------------------------------------------------

def test_violation_score_matches_hand_formula():
    r = _stub_result()
    expected = (
        math.log10(1 + 1e40) + math.log10(1 + 2e40) + math.log10(1 + 3e45)
    )
    assert violation_score(r) == pytest.approx(expected)


def test_violation_score_zero_for_clean_metric():
    # Positive EC minima (satisfied) and zero negative energy -> score exactly 0.
    assert violation_score(_stub_result(nec_min=5.0, wec_min=0.0, neg=0.0)) == 0.0


def test_violation_score_monotone_in_violation():
    assert violation_score(_stub_result(nec_min=-1e42)) > violation_score(
        _stub_result(nec_min=-1e40)
    )


# --- fast: utility (volume-normalized) objective ----------------------------------

def test_utility_score_divides_by_volume():
    r = _stub_result(volume=200.0)
    assert utility_score(r) == pytest.approx(violation_score(r) / 200.0)


def test_utility_score_rewards_bigger_bubbles():
    # Same violation, double the payload volume -> better (lower) score.
    small = _stub_result(volume=50.0)
    big = _stub_result(volume=500.0)
    assert utility_score(big) < utility_score(small)


def test_utility_score_penalizes_zero_transport():
    # A metric that transports nothing is not a candidate at all.
    assert utility_score(_stub_result(volume=0.0)) == PENALTY


def test_make_objective_utility_mode(tmp_path):
    def stub(family, params):
        return _stub_result(volume=250.0)

    objective, records = make_objective(evaluate=stub,
                                        log_path=tmp_path / "e.jsonl",
                                        utility=True)
    score = objective([0.5, 0.5])
    assert score == pytest.approx(utility_score(_stub_result(volume=250.0)))
    rec = records[0]
    assert rec["transport_volume"] == 250.0
    assert rec["violation_score"] == pytest.approx(
        violation_score(_stub_result()))
    assert rec["score"] < rec["violation_score"]  # divided by 250 m^3


def test_run_search_utility_meta_and_baseline(tmp_path):
    def stub(family, params):
        return _stub_result(volume=100.0)

    baseline = {"score": 126.0, "utility_score": 2.0}
    summary = run_search(8, seed=3, out_dir=tmp_path, evaluate=stub,
                         baseline=baseline, utility=True)
    assert summary["meta"]["objective"] == "utility"
    # Like-for-like: compared against baseline utility_score (2.0), not 126.0.
    expected = utility_score(_stub_result(volume=100.0))
    assert summary["best"]["score"] == pytest.approx(expected)
    assert summary["below_baseline"] is (expected < 2.0)


# --- fast: parameter mapping ----------------------------------------------------

def test_to_physical_maps_bounds():
    lo = to_physical([0.0] * len(PARAM_NAMES))
    hi = to_physical([1.0] * len(PARAM_NAMES))
    for name in PARAM_NAMES:
        assert lo[name] == PARAM_BOUNDS[name][0]
        assert hi[name] == PARAM_BOUNDS[name][1]


def test_to_physical_rejects_wrong_arity():
    with pytest.raises(ValueError):
        to_physical([0.5])


# --- fast: objective wrapper (logging, penalty) ----------------------------------

def test_make_objective_logs_jsonl(tmp_path):
    calls = []

    def stub(family, params):
        calls.append((family, params))
        return _stub_result()

    log = tmp_path / "evals.jsonl"
    objective, records = make_objective(evaluate=stub, log_path=log)
    score = objective([0.5, 0.5])

    assert calls and calls[0][0] == "alcubierre"
    assert calls[0][1]["v"] == 0.1 and calls[0][1]["Ns"] == 25  # fixed spec
    assert records[0]["score"] == pytest.approx(score)
    logged = json.loads(log.read_text().splitlines()[0])
    assert logged["status"] == "ok" and logged["params"] == records[0]["params"]


def test_make_objective_penalizes_failures(tmp_path):
    def broken(family, params):
        raise RuntimeError("octave exploded")

    objective, records = make_objective(evaluate=broken,
                                        log_path=tmp_path / "e.jsonl")
    assert objective([0.5, 0.5]) == PENALTY
    assert records[0]["status"] == "error"
    assert "octave exploded" in records[0]["error"]


# --- fast: seeded search loop ----------------------------------------------------

def _quadratic_stub(family, params):
    """Smooth synthetic landscape with optimum at R=3, sigma=1."""
    q = (params["R"] - 3.0) ** 2 + (params["sigma"] - 1.0) ** 2
    return _stub_result(nec_min=-(10.0 ** (5 * q)), wec_min=0.0, neg=0.0)


def test_run_search_reproducible_and_improving(tmp_path):
    s1 = run_search(24, seed=7, out_dir=tmp_path / "a", evaluate=_quadratic_stub)
    s2 = run_search(24, seed=7, out_dir=tmp_path / "b", evaluate=_quadratic_stub)

    # Same seed -> identical trajectory and best.
    assert s1["best"]["x"] == s2["best"]["x"]
    assert s1["best"]["score"] == s2["best"]["score"]

    # Bounds respected everywhere; the search improved on its first generation.
    lines = (tmp_path / "a" / "evals.jsonl").read_text().splitlines()
    recs = [json.loads(ln) for ln in lines if "meta" not in json.loads(ln)]
    for r in recs:
        for name in PARAM_NAMES:
            lo, hi = PARAM_BOUNDS[name]
            assert lo <= r["params"][name] <= hi
    first_gen_best = min(r["score"] for r in recs[:4])
    assert s1["best"]["score"] <= first_gen_best

    # summary.json written and consistent.
    summary = json.loads((tmp_path / "a" / "summary.json").read_text())
    assert summary["n_evals"] == len(recs)
    assert summary["n_failed"] == 0


# --- slow: real end-to-end smoke (Docker + Warp Factory) -------------------------

def _octave_available() -> bool:
    if shutil.which("docker") is None:
        return False
    try:
        r = subprocess.run(
            ["docker", "image", "inspect", OCTAVE_IMAGE],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return r.returncode == 0


@pytest.mark.slow
def test_search_smoke_real(tmp_path):
    """One real CMA-ES generation on a tiny grid + the Lentz baseline (~1.5 min)."""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    baseline = lentz_baseline(path=tmp_path / "lentz_baseline.json")
    assert baseline["nec_min"] < 0, "Lentz baseline must show a violation (R3)"
    assert baseline["score"] > 0

    tiny = {"family": "alcubierre", "Ns": 13, "domain": 20.0, "v": 0.1}
    summary = run_search(
        max_evals=4, seed=1, out_dir=tmp_path / "run",
        reference=tiny, popsize=4, baseline=baseline,
    )
    assert summary["n_evals"] == 4
    assert summary["n_failed"] == 0
    assert summary["best"]["score"] < PENALTY
    # Alcubierre at any wall shape violates NEC (R3 ground truth).
    assert summary["best"]["nec_min"] < 0
    assert isinstance(summary["below_baseline"], bool)


# --- fast: intensity (violation-per-volume, log-log) objective --------------------

def test_intensity_score_sees_violation_mechanisms():
    """A 47% NEC change (the TOV mass effect) must dominate 10% volume jitter
    under intensity — the failure mode of utility_score it exists to fix."""
    from ignition.search import intensity_score

    base = _stub_result(nec_min=-1e41, wec_min=-1e41, volume=2500.0)
    less_violating = _stub_result(nec_min=-0.53e41, wec_min=-0.53e41,
                                  volume=2250.0)  # -47% NEC, -10% volume
    assert intensity_score(less_violating) < intensity_score(base)
    # ...while utility MIS-RANKS the same pair: its numerator barely moves
    # (0.28 of ~125 log-points) so the 10% volume shrink dominates and the
    # 47%-less-violating candidate scores WORSE. That inversion is the
    # documented blindness this objective exists to fix.
    from ignition.search import utility_score
    assert utility_score(less_violating) > utility_score(base)


def test_intensity_zero_transport_penalty():
    from ignition.search import intensity_score
    assert intensity_score(_stub_result(volume=0.0)) == PENALTY


def test_run_search_objective_mode(tmp_path):
    def stub(family, params):
        return _stub_result(volume=100.0)

    s = run_search(8, seed=1, out_dir=tmp_path, evaluate=stub,
                   objective="intensity")
    assert s["meta"]["objective"] == "intensity"
    from ignition.search import intensity_score
    assert s["best"]["score"] == pytest.approx(
        intensity_score(_stub_result(volume=100.0)))
    with pytest.raises(ValueError, match="unknown objective"):
        from ignition.search import make_objective
        make_objective(evaluate=stub, objective="nonsense")


# --- fast: QI-violation-factor objective (ADR-003 D1) ------------------------------

def _qi_stub(t00_min=-2.2e40, cells=40, r_min=5.0, ns=25, gs=1.25, v=0.1):
    r = _stub_result(nec_min=t00_min, volume=3000.0)
    r["energy_density"]["min"] = t00_min
    r["t00_half_cells"] = cells
    r["min_cell_radius"] = r_min
    r["grid"] = {"Ns": ns, "Nt": 1, "gridScale": gs}
    r["params"] = {"v": v}
    return r


def test_qi_score_matches_hand_formula():
    import math
    from ignition.search import qi_score
    r = _qi_stub()
    delta = 40 * 1.25**3 / (4 * math.pi * 25.0)          # V_half / 4 pi r^2
    tau = delta / (0.1 * 2.998e8)
    expected = math.log10(2.2e40 / (3.718e-62 / tau**4))
    assert qi_score(r) == pytest.approx(expected)
    # sanity: the champion-scale numbers land in the ~1e70 regime of the
    # per-optimum analysis (docs/qi-analysis.md) within a couple of orders
    assert 66 < expected < 74


def test_qi_score_rewards_thin_walls():
    """tau^4 must beat linear peak growth: half thickness at 8x the peak
    density is still a big QI win — the duration-domination physics."""
    from ignition.search import qi_score
    thick = _qi_stub(t00_min=-1e40, cells=80)
    thin = _qi_stub(t00_min=-8e40, cells=10)   # 8x peak, 1/8 thickness
    assert qi_score(thin) < qi_score(thick)


def test_qi_score_penalties():
    from ignition.search import qi_score
    assert qi_score(_qi_stub(t00_min=1.0)) == PENALTY       # no negative T00
    assert qi_score(_qi_stub(cells=0)) == PENALTY           # no wall
    r = _qi_stub(); r["transport"]["volume"] = 0.0
    assert qi_score(r) == PENALTY                           # no transport


def test_every_objective_mode_runs_end_to_end(tmp_path):
    """Adding a score fn without wiring run_search's baseline-key map crashed
    D2 (KeyError: 'qi'). Every registered mode must survive a full search."""
    from ignition.search import _SCORE_FNS

    def stub(family, params):
        return _qi_stub()

    for mode in _SCORE_FNS:
        s = run_search(4, seed=1, out_dir=tmp_path / mode, evaluate=stub,
                       objective=mode)
        assert s["meta"]["objective"] == mode
        assert s["best"] is not None, mode
