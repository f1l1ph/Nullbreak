"""Tests for scripts/score_sweep008.py — CPU-only, no Docker, no sweep data.

sweep-008.jsonl is container-locked behind a running CMA and had not
run at the time this was written. Covers:
  (a) the module imports cleanly and its "no data yet" path returns 0
      without touching a real sweep-008.jsonl
  (b) gate_verdict() implements the frozen v3.1 pass/fail logic
      (data/t1_surrogate/sweep-008-hybrid-prereg.json "gate" block) for
      all-pass, one-leg-fail and median-only-fail synthetic cases.
"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import score_sweep008 as ss8                                  # noqa: E402


def _row(run_id, rel_err, pass_threshold, leg="T2 leg"):
    return {"run_id": run_id, "rel_err": rel_err,
            "pass_threshold": pass_threshold,
            "within_threshold": rel_err <= pass_threshold,
            "threshold_leg": leg}


def test_module_imports_and_frozen_prereg_readable():
    assert ss8.PREREG.exists()
    assert ss8.GATE_A_RID == "Au-10nm-lod1.0-hod1.0-w2-ny16"
    assert ss8.GATE_B_RID == "Si-10nm-lod1.0-hod1.0-w2"
    assert ss8.GATE_C_RID == "SiO2-25nm-lod0.5-hod1.6-w2-ny16"


def test_no_data_path_clean_exit(tmp_path, monkeypatch):
    # point OUT at a file that does not exist; must not touch the real sweep
    monkeypatch.setattr(ss8, "OUT", tmp_path / "sweep-008.jsonl")
    monkeypatch.setattr(ss8, "REPORT", tmp_path / "sweep-008-scoring.json")
    rc = ss8.main()
    assert rc == 0
    report = (tmp_path / "sweep-008-scoring.json").read_text()
    assert '"status": "no_data"' in report


def test_no_data_report_shape():
    r = ss8.no_data_report()
    assert r["status"] == "no_data"
    assert r["v31_gate"]["applies"] is False
    assert r["gates"] == {} and r["scoring"] == {} and r["best"] == {}


# --- gate_verdict(): frozen pass/fail logic on synthetic rows -------------
def test_gate_verdict_all_pass():
    rows = [_row("A", 0.01, 0.15), _row("B", 0.05, 0.12), _row("C", 0.06, 0.20)]
    v = ss8.gate_verdict(rows)
    assert v["applies"] is True
    assert v["pass"] is True
    assert v["verdict"] == "CONFIRMED"
    assert v["failing_rows"] == []
    assert v["median_trusted"] == 0.05


def test_gate_verdict_one_leg_fail():
    # C exceeds its OWN per-leg threshold -> leg fail regardless of median
    rows = [_row("A", 0.01, 0.15), _row("B", 0.05, 0.12),
            _row("C", 0.25, 0.20, leg="T2 R3 cross-material, hod >= 1.3")]
    v = ss8.gate_verdict(rows)
    assert v["applies"] is True
    assert v["pass"] is False
    assert v["failing_rows"] == ["C"]
    assert v["verdict"].startswith("LEG FAIL")
    assert "T2 R3 cross-material, hod >= 1.3" in v["verdict"]


def test_gate_verdict_median_only_fail():
    # every row within its OWN per-leg threshold, but median > 7%
    rows = [_row("A", 0.08, 0.15), _row("B", 0.09, 0.12), _row("C", 0.10, 0.20)]
    assert all(r["within_threshold"] for r in rows)
    v = ss8.gate_verdict(rows)
    assert v["applies"] is True
    assert v["pass"] is False
    assert v["failing_rows"] == []          # no single leg to blame
    assert v["verdict"].startswith("MEDIAN FAIL")
    assert v["median_trusted"] == 0.09


def test_gate_verdict_below_min_rows_pending():
    v = ss8.gate_verdict([_row("A", 0.01, 0.15)])
    assert v["applies"] is False
    assert v["pass"] is None
    assert v["verdict"].startswith("PENDING")


def test_gate_verdict_matches_frozen_thresholds():
    # replay the 3 frozen gate rows at exactly their pass_threshold boundary
    # (rel_err == threshold must PASS per "within threshold" <=, not <)
    rows = [_row("Au-10nm-lod1.0-hod1.0-w2-ny16", 0.15, 0.15,
                 "T2 R1b hod-matched lift"),
            _row("Si-10nm-lod1.0-hod1.0-w2", 0.05, 0.12,
                 "T2 R3 cross-material, hod <= 1.0"),
            _row("SiO2-25nm-lod0.5-hod1.6-w2-ny16", 0.05, 0.20,
                 "T2 R3 cross-material, hod >= 1.3")]
    v = ss8.gate_verdict(rows)
    assert v["pass"] is True
    assert v["verdict"] == "CONFIRMED"
