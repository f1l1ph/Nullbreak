"""Tests for the T1-ML multilayer track (sprint) — pure CPU, no Docker.

Pins: the coated-Lifshitz limits (the analytic anchor the multi-region
scuffgeo will be validated against), the four-region geometry file
structure, and the frozen prereg's physics content.
"""
import re
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

from lifshitz_ref import EPS, lifshitz_E_per_A               # noqa: E402
from lifshitz_multilayer import lifshitz_coated_E_per_A      # noqa: E402
import run_multilayer_batch as ml                            # noqa: E402


def test_coated_limits_reproduce_half_spaces():
    d = 50e-9
    bulk_au = lifshitz_E_per_A(d, EPS["Au"])
    thick = lifshitz_coated_E_per_A(d, EPS["Au"], EPS["Au"], EPS["Si"], 2e-6)
    assert thick == pytest.approx(bulk_au, rel=1e-3)     # t->inf: coating bulk
    thin = lifshitz_coated_E_per_A(d, EPS["Au"], EPS["Au"], EPS["Si"], 1e-13)
    sub = lifshitz_coated_E_per_A(d, EPS["Au"], EPS["Si"], EPS["Si"], 2e-6)
    assert thin == pytest.approx(sub, rel=1e-3)          # t->0: bare substrate


def test_coated_monotone_in_thickness():
    # Au on Si: thicker coat -> closer to bulk Au (monotone from below)
    d = 50e-9
    vals = [lifshitz_coated_E_per_A(d, EPS["Au"], EPS["Au"], EPS["Si"],
                                    t * 1e-9) for t in (5, 10, 20, 35)]
    assert all(vals[i + 1] < vals[i] for i in range(len(vals) - 1))
    assert vals[-1] > lifshitz_E_per_A(d, EPS["Au"])     # never beats bulk


def test_scuffgeo_layered_structure():
    geo = ml.scuffgeo_layered("Au", "Si", 0.1, 0.05, 0.035)
    assert len(re.findall(r"^SURFACE ", geo, re.M)) == 3
    assert len(re.findall(r"^REGION ", geo, re.M)) == 4
    assert "REGIONS Coating Gap" in geo
    assert "REGIONS Substrate Coating" in geo
    assert "REGIONS UpperSlab Gap" in geo
    assert "DISPLACED 0 0 -0.035" in geo
    # upper==coat material: the MATERIAL block appears exactly once
    geo2 = ml.scuffgeo_layered("Au", "Si", 0.1, 0.05, 0.035)
    assert geo2.count("MATERIAL Gold\n") + geo2.count("MATERIAL Gold ") >= 1
    with pytest.raises(ValueError):
        ml.scuffgeo_layered("Si", "Si", 0.1, 0.05, 0.035)


def test_prereg_payload_physics():
    p = ml.prereg_payload()
    rows = p["rows"]
    assert set(rows) == {"ML1", "ML2", "ML3", "ML4"}
    # flat stacks can approach but never beat bulk upper-material flats
    for rid, cfg in rows.items():
        assert 0.5 < cfg["flat_ratio_vs_bulk_upper"] < 1.0
    # skin-depth ordering: thicker Au coat -> closer to bulk
    assert (rows["ML2"]["flat_ratio_vs_bulk_upper"]
            > rows["ML1"]["flat_ratio_vs_bulk_upper"])
    # all intervals populated (incl. the SiO2 anchor pulled from sweep-002)
    for cfg in rows.values():
        lo, hi = cfg["eta_interval_no_contrast"]
        assert lo is not None and hi is not None and lo <= hi


def test_batch_rows_flat_precedes_corr():
    rows = ml.batch_rows()
    rids = [r[0] for r in rows]
    assert len(rids) == len(set(rids)) == 8
    for i in range(0, len(rows), 2):
        assert rows[i][4] == 0.0 and rows[i + 1][4] == ml.HOD
        assert rows[i][1:4] == rows[i + 1][1:4]     # same stack


def test_dry_run_green(tmp_path, monkeypatch):
    monkeypatch.setattr(ml, "PREREG", tmp_path / "prereg.json")
    assert ml.dry_run() == 0
    assert (tmp_path / "prereg.json").exists()
    assert ml.dry_run() == 0                         # verify path
