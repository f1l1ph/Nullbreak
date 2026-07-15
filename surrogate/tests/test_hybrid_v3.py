"""Hybrid v3 regression tests — pure JSONL reads, no Docker (fast suite).

The frozen sweep-006 benchmark is the model's one untouched-holdout
number: fit on sweeps 2-5, predict the 7 pre-registered rows, score
against sweep-006 truth. These tests pin (a) that reproduction, (b) the
rule each row fires, (c) leak-freedom of the hybrid LOO.
"""
import numpy as np
import pytest

from surrogate.hybrid_v3 import HybridV3, benchmark_sweep006

FROZEN_MEDIAN, FROZEN_MAX = 0.0303, 0.0976


@pytest.fixture(scope="module")
def bench():
    return benchmark_sweep006(verbose=False)


@pytest.fixture(scope="module")
def full():
    return HybridV3.from_sweeps((2, 3, 4, 5, 6))


def test_benchmark_reproduces_audited_numbers(bench):
    assert abs(bench["frozen_median"] - FROZEN_MEDIAN) < 5e-4
    assert abs(bench["frozen_max"] - FROZEN_MAX) < 5e-4
    # recomputed predictions match the frozen (rounded) preregs <= 0.2%
    assert all(r["repro_dev"] <= 0.002 for r in bench["rows"])


def test_benchmark_rules(bench):
    expected = {
        ("Si", 25, 0.5, 1.0, 8): "R3-gap-ratio",
        ("Au", 25, 0.5, 0.5, 8): "R4-gap-form",
        ("Au", 25, 0.5, 1.3, 8): "R4-gap-form",
        ("Au", 25, 0.5, 1.6, 16): "R1-mesh-lift",
        ("Au", 50, 0.25, 1.0, 16): "R2-mesh-midpoint",
        ("SiO2", 50, 0.5, 1.6, 16): "R1-mesh-lift",
        ("Si", 50, 0.25, 1.6, 16): "R5-separability",
    }
    got = {tuple(r["row"]): r["rule"] for r in bench["rows"]}
    assert got == expected


def test_r0_returns_measured_truth(full):
    # the sweep-006 champion is measured: R0 must return it exactly
    p = full.predict("Au", 25, 0.5, 1.6, 16)
    assert p["rule"] == "R0-measured" and p["tier"] == "T0"
    assert p["eta"] == full.M[("Au", 25, 0.5, 1.6)][16]


def test_r5_support_restriction(full):
    # separability is forbidden in the diffraction band (hod <= 1.0):
    # a hod-1.0 geometry with no lod-0.71 measurement anywhere must fall
    # through to the ridge, never compose across materials
    p = full.predict("Au", 50, 0.71, 1.0, 8)
    assert p["rule"] == "R6-v2-ridge"


def test_loo_leak_free_and_banded(full):
    recs = full.loo()
    assert len(recs) >= 40
    # leak check: no non-T0 row may re-derive itself exactly
    assert all(r["rel_err"] > 0 for r in recs)
    t1 = [r["rel_err"] for r in recs if r["tier"] == "T1"]
    assert t1 and max(t1) <= 0.05          # T1 band
    t4 = [r for r in recs if r["tier"] == "T4"]
    for r in t4:                            # T4 = declared no-trust
        assert r["rule"] == "R6-v2-ridge"


def test_out_of_support_is_flagged_no_trust(full):
    # gap above the reference with no measured ratio: must be T4
    p = full.predict("Au", 100, 0.5, 1.6, 16)
    assert p["tier"] == "T4"
