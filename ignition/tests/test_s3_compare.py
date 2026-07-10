"""Tests for the common-grid S3 comparison protocol (ignition/s3.py).

Fast tests use stub evaluators (no Docker) to pin the verdict logic: common
grid actually shared between the two metrics, strictly-below semantics, the
all-resolutions robustness rule, and run-dir candidate loading.

The slow test runs the real 4-solve comparison (2 metrics x 2 resolutions) in
Docker and asserts *invariants* (both metrics violate NEC; scores finite;
verdict is a bool) — the verdict's direction is a physics result, not a test
expectation.
"""

import json
import shutil
import subprocess

import pytest

from ignition.driver import OCTAVE_IMAGE
from ignition.s3 import load_candidate_from_run, s3_compare


def _stub(nec_by_family):
    """Evaluator stub: per-family NEC minimum, everything else quiet."""
    calls = []

    def evaluate(family, params):
        calls.append((family, dict(params)))
        nec = nec_by_family[family]
        return {
            "energy_conditions": {"nec_min": nec, "wec_min": nec,
                                  "sec_min": 0.0, "dec_min": 0.0},
            "energy_density": {"min": nec, "max": 0.0, "total": 0.0,
                               "negative": nec},
            "total_energy": 0.0,
        }

    return evaluate, calls


CAND = {"R": 5.0, "sigma": 0.5}


def test_common_grid_is_actually_common(tmp_path):
    evaluate, calls = _stub({"alcubierre": -1e40, "lentz": -1e42})
    s3_compare(CAND, resolutions=(25, 33), evaluate=evaluate,
               out_path=tmp_path / "s3.json")

    assert len(calls) == 4  # 2 metrics x 2 resolutions
    by_ns = {}
    for family, params in calls:
        by_ns.setdefault(params["Ns"], {})[family] = params
    for ns, fams in by_ns.items():
        assert set(fams) == {"alcubierre", "lentz"}
        # identical grid + v for both metrics at each resolution
        for key in ("Ns", "gridScale", "v"):
            assert fams["alcubierre"][key] == fams["lentz"][key]

    report = json.loads((tmp_path / "s3.json").read_text())
    assert report["verdict_below_lentz"] is True
    assert all(r["margin"] > 0 for r in report["resolutions"])


def test_verdict_requires_all_resolutions():
    # Candidate wins at Ns=25 but loses at Ns=33 -> verdict False (not robust).
    def flipping(family, params):
        if family == "lentz":
            nec = -1e42
        else:  # candidate: fine grid suddenly much worse than Lentz
            nec = -1e40 if params["Ns"] == 25 else -1e44
        return {
            "energy_conditions": {"nec_min": nec, "wec_min": 0.0,
                                  "sec_min": 0.0, "dec_min": 0.0},
            "energy_density": {"min": nec, "max": 0.0, "total": 0.0,
                               "negative": 0.0},
            "total_energy": 0.0,
        }

    report = s3_compare(CAND, resolutions=(25, 33), evaluate=flipping)
    assert report["resolutions"][0]["candidate_below"] is True
    assert report["resolutions"][1]["candidate_below"] is False
    assert report["verdict_below_lentz"] is False


def test_utility_verdict_when_transport_reported():
    # Candidate: milder violation but small payload; Lentz: worse violation,
    # big payload -> violation verdict and utility verdict DISAGREE.
    def evaluate_with_vol(family, params):
        nec = -1e40 if family == "alcubierre" else -1e42
        vol = 100.0 if family == "alcubierre" else 5000.0
        return {
            "energy_conditions": {"nec_min": nec, "wec_min": nec,
                                  "sec_min": 0.0, "dec_min": 0.0},
            "energy_density": {"min": nec, "max": 0.0, "total": 0.0,
                               "negative": nec},
            "total_energy": 0.0,
            "transport": {"cells": int(vol), "volume": vol},
        }

    report = s3_compare(CAND, resolutions=(25,), evaluate=evaluate_with_vol)
    row = report["resolutions"][0]
    assert report["verdict_below_lentz"] is True          # 40 < 42 log-units
    assert row["candidate"]["utility_score"] == pytest.approx(row["candidate"]["score"] / 100.0)
    # per-m^3 the big-payload Lentz wins: 42/5000 < 40/100
    assert report["verdict_below_lentz_utility"] is False
    assert row["margin_utility"] < 0


def test_utility_verdict_none_without_transport():
    evaluate, _ = _stub({"alcubierre": -1e40, "lentz": -1e42})
    report = s3_compare(CAND, resolutions=(25,), evaluate=evaluate)
    assert report["verdict_below_lentz_utility"] is None
    assert report["resolutions"][0]["margin_utility"] is None


def test_tie_is_not_strictly_below():
    evaluate, _ = _stub({"alcubierre": -1e40, "lentz": -1e40})
    report = s3_compare(CAND, resolutions=(25,), evaluate=evaluate)
    assert report["verdict_below_lentz"] is False  # strict inequality


def test_candidate_validation():
    evaluate, _ = _stub({"alcubierre": -1e40, "lentz": -1e42})
    with pytest.raises(ValueError, match="sigma"):
        s3_compare({"R": 5.0}, evaluate=evaluate)


def test_load_candidate_from_run(tmp_path):
    (tmp_path / "summary.json").write_text(json.dumps(
        {"best": {"params": {"R": 5.58, "sigma": 0.262}, "score": 121.9}}))
    assert load_candidate_from_run(tmp_path) == {"R": 5.58, "sigma": 0.262}

    (tmp_path / "summary.json").write_text(json.dumps({"best": None}))
    with pytest.raises(ValueError, match="no successful best"):
        load_candidate_from_run(tmp_path)


def test_custom_reference_family():
    """ref_family replaces stock Lentz as the comparison side."""
    from ignition.metrics.families import FAMILIES

    tov = FAMILIES["warp_shell_tov"]
    champ = FAMILIES["lentz_smoothed"]
    calls = []

    def fam_eval(fam, params):
        calls.append(fam.name)
        nec = -1e40 if fam.name == "warp_shell_tov" else -5e39
        return {
            "energy_conditions": {"nec_min": nec, "wec_min": nec,
                                  "sec_min": 0.0, "dec_min": 0.0},
            "energy_density": {"min": nec, "max": 0.0, "total": 0.0,
                               "negative": nec},
            "total_energy": 0.0,
            "transport": {"cells": 100, "volume": 100.0},
        }

    cand = {"Mshell_t": 9e26, "R1_t": 6.0, "Rthick_t": 4.0, "smoothF_t": 100.0}
    ref = {"scaleL_c": 5.0, "smoothS_c": 0.42, "ar_c": 1.77}
    report = s3_compare(cand, resolutions=(25,), family=tov,
                        evaluate_fam=fam_eval,
                        ref_family=champ, ref_params=ref)
    assert calls == ["warp_shell_tov", "lentz_smoothed"]
    assert report["reference_family"] == "lentz_smoothed"
    assert report["reference_params"] == ref
    # challenger violates MORE than the champion reference -> not below
    assert report["verdict_below_lentz"] is False

    with pytest.raises(ValueError, match="together"):
        s3_compare(cand, family=tov, evaluate_fam=fam_eval, ref_family=champ)


# --- slow: real common-grid comparison (Docker + Warp Factory) -------------------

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
def test_s3_compare_real(tmp_path):
    """Real 4-solve comparison (~1 min). Asserts invariants, not the verdict."""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    report = s3_compare(
        {"R": 5.0, "sigma": 0.5},
        resolutions=(17, 25),  # small grids: plumbing + physics invariants
        out_path=tmp_path / "s3.json",
    )
    assert isinstance(report["verdict_below_lentz"], bool)
    for row in report["resolutions"]:
        # Both metrics genuinely violate NEC on any grid (R3 ground truth)...
        assert row["candidate"]["nec_min"] < 0
        assert row["lentz"]["nec_min"] < 0
        # ...and scores are finite, ordered consistently with the margin.
        assert row["margin"] == pytest.approx(
            row["lentz"]["score"] - row["candidate"]["score"])
    assert (tmp_path / "s3.json").exists()
