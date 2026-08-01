"""Tests for the T1-12 runners (feasibility batch + L1a CMA-ES) — no Docker.

Covers the CPU-side machinery the live runs depend on: the pre-registered
decision rule, the frozen eta_pfa predictions, conditional bounds
squashing, config-hash identity, the penalty paths (infeasible geometry,
panel budget, G1), and cache-backed resume of the CMA loop with a stubbed
evaluator standing in for SCUFF-EM.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "foundry" / "src"))
sys.path.insert(0, str(REPO / "scripts"))

import run_feasibility_batch as rfb                          # noqa: E402
import t1_cmaes as tc                                        # noqa: E402
from foundry import profile_mesh as pm                       # noqa: E402


# --- feasibility batch ---------------------------------------------------------
def test_batch_rows_unique_and_valid():
    rows = rfb.batch_rows(with_g9=True)
    rids = [rid for rid, _ in rows]
    assert len(rids) == len(set(rids)) == 6
    for _rid, prof in rows:
        ok, _det = pm.validate_constraints(prof, rfb.GAP_NM)
        assert ok
        _txt, meta = pm.profile_geo(prof, rfb.GAP_NM, rfb.NWAVE, rfb.NY)
        assert meta["within_budget"]


def test_prereg_values():
    payload = rfb.prereg_payload(rfb.batch_rows())
    rows = payload["rows"]
    assert rows["F1-sin-hod1.0"]["eta_pfa"] == pytest.approx(2.3094, abs=2e-3)
    assert 3.2 < rows["F2-trap-f0.5-a85-r5"]["eta_pfa"] < 4.148
    # design SS4: PFA favours ridge-heavy; groove-heavy under F1's PFA
    assert (rows["F4-trap-f0.7-a85-r5"]["eta_pfa"]
            > rows["F2-trap-f0.5-a85-r5"]["eta_pfa"]
            > rows["F3-trap-f0.3-a85-r5"]["eta_pfa"])
    assert payload["decision_rule"] == rfb.DECISION_RULE


def test_flat_baseline_is_sweep002_hash_matched():
    energy, src, chash = rfb.load_flat_baseline()
    assert energy == pytest.approx(-0.3688445467099374)
    assert src == "sweep-002.jsonl:Au-50nm-lod1-hod0.0-w2"
    assert chash == "277c95973edcf428"


def test_decision_rule_branches():
    flag, det = rfb.decide({"F1": 2.2, "F2": 2.9, "F4": 2.4})
    assert flag == "LAUNCH_L1a" and det["best_trap_over_sin"] > 1.2
    flag, _ = rfb.decide({"F1": 2.2, "F2": 2.25, "F4": 2.1})
    assert flag == "PROBE_L2"
    flag, _ = rfb.decide({"F1": 2.2, "F2": 2.5, "F4": 2.0})  # +13.6%: between
    assert flag == "INCONCLUSIVE"
    # boundary: exactly 20% up launches
    flag, _ = rfb.decide({"F1": 2.0, "F2": 2.4, "F4": 2.0})
    assert flag == "LAUNCH_L1a"


def test_row_timeout_floors_and_caps():
    # floors raised 2026-07-21 (Mike): 21.6 ks floor / 43.2 ks cap after
    # deep-hod evals timed out at the old 10.8 ks floor
    assert rfb.row_timeout(950) == 21600
    assert rfb.row_timeout(6000) == 21600
    assert rfb.row_timeout(10000) == 30000
    assert rfb.row_timeout(50000) == 43200


def test_dry_run_green(tmp_path, monkeypatch):
    monkeypatch.setattr(rfb, "PREREG", tmp_path / "prereg.json")
    assert rfb.dry_run(with_g9=True) == 0
    frozen = json.loads((tmp_path / "prereg.json").read_text())
    assert "F5-saw-rise0.75" in frozen["rows"]
    # a second dry-run verifies instead of overwriting
    assert rfb.dry_run(with_g9=True) == 0


def test_prereg_mismatch_aborts(tmp_path, monkeypatch):
    monkeypatch.setattr(rfb, "PREREG", tmp_path / "prereg.json")
    rfb.write_or_verify_prereg(rfb.batch_rows())
    frozen = json.loads((tmp_path / "prereg.json").read_text())
    frozen["rows"]["F1-sin-hod1.0"]["eta_pfa"] = 9.9
    (tmp_path / "prereg.json").write_text(json.dumps(frozen))
    with pytest.raises(SystemExit):
        rfb.write_or_verify_prereg(rfb.batch_rows())


# --- CMA-ES machinery ----------------------------------------------------------
def test_to_physical_bounds_and_conditioning():
    lo = tc.to_physical([0, 0, 0, 0])
    hi = tc.to_physical([1, 1, 1, 1])
    assert lo["hod"] == 0.2 and hi["hod"] == 1.8
    assert lo["f"] == 0.28 and hi["f"] == 0.8
    assert hi["alpha_deg"] == pytest.approx(89.5)
    # conditional bounds: every parameter set inside its envelope
    rng = np.random.default_rng(7)
    feasible = 0
    for _ in range(300):
        p = tc.to_physical(rng.uniform(size=4))
        assert 0.2 <= p["hod"] <= 1.8 and 0.28 <= p["f"] <= 0.8
        assert 60.0 <= p["alpha_deg"] <= 89.5
        assert 5.0 <= p["r_nm"] <= 15.0
        try:
            tc.make_profile(p)
            feasible += 1
        except ValueError:
            pass
    assert feasible / 300 > 0.5      # squashing keeps the box mostly buildable
    assert isinstance(tc.to_physical([0.3] * 4)["r_nm"], float)  # json-safe


def test_config_hash_stable_and_sensitive():
    p = tc.to_physical([0.5] * 4)
    assert tc.config_hash(p) == tc.config_hash(dict(p))
    p2 = dict(p, hod=p["hod"] + 1e-3)
    assert tc.config_hash(p2) != tc.config_hash(p)
    assert tc.config_hash(p, ny=16) != tc.config_hash(p)   # mesh tier counts


def _stub_evaluate(profile, physical, ny=8, calls=None):
    """Deterministic fake SCUFF: eta = 0.9 * eta_pfa (inside every gate)."""
    if calls is not None:
        calls.append(physical)
    eta = 0.9 * profile.eta_pfa()
    return {"energy_cell": eta * -0.3688445467099374, "xi_top_frac": 1e-6,
            "wall_s": 0.0, "panels": {"corr": 0, "flat": 0}, "protocol": {}}


def test_run_search_with_stub(tmp_path):
    calls = []
    summary = tc.run_search(
        max_evals=8, seed=1, out_dir=tmp_path, popsize=4,
        evaluate=lambda pr, ph, ny=8: _stub_evaluate(pr, ph, ny, calls),
        flat_energy=-0.3688445467099374)
    assert summary["n_evals"] == 8
    best = summary["best"]
    assert best is not None and best["score"] == pytest.approx(-best["eta"])
    assert best["eta"] == pytest.approx(0.9 * best["eta_pfa_profile"])
    assert "u_J_m3" in best and best["u_J_m3"] < 0
    evals = [json.loads(ln) for ln in
             (tmp_path / "evals.jsonl").read_text().splitlines()]
    assert sum(1 for e in evals if "meta" in e) == 1
    assert sum(1 for e in evals if "config_hash" in e) == 8
    assert json.loads((tmp_path / "summary.json").read_text())["best"]["eta"] \
        == pytest.approx(best["eta"])


def test_resume_continues_es_checkpoint_no_replay(tmp_path):
    """A crash mid-run must not re-derive completed evals by replaying the
    ask sequence from x0 (the old bug: a replayed eval whose outcome flips
    on retry forks the trajectory silently). Resuming should pick up the
    checkpointed CMA-ES state and only evaluate what's still missing."""
    calls1 = []
    budget = [4]

    def evaluate_then_crash(pr, ph, ny=8):
        if len(calls1) >= budget[0]:
            raise KeyboardInterrupt("simulated crash")
        calls1.append(ph)
        return _stub_evaluate(pr, ph, ny)

    with pytest.raises(KeyboardInterrupt):
        tc.run_search(max_evals=8, seed=3, out_dir=tmp_path, popsize=4,
                      evaluate=evaluate_then_crash, flat_energy=-0.37)
    assert (tmp_path / "es_state.pkl").exists()
    n_before_crash = len(calls1)
    assert 0 < n_before_crash < 8

    calls2 = []
    summary = tc.run_search(
        max_evals=8, seed=3, out_dir=tmp_path, popsize=4,
        evaluate=lambda pr, ph, ny=8: _stub_evaluate(pr, ph, ny, calls2),
        flat_energy=-0.37)
    # resume must not re-derive the pre-crash evals: at most the still-
    # missing ones get a Docker call (some may be geometry-infeasible and
    # never reach evaluate() at all), and none of them repeat a pre-crash
    # config (that would mean the ask sequence replayed instead of
    # continuing from the checkpointed CMA-ES state).
    assert 0 < len(calls2) <= 8 - n_before_crash
    assert not any(c in calls1 for c in calls2)
    assert summary["n_evals"] == 8
    # the interrupted generation's own not-yet-told evals may get
    # re-derived once more on resume (cheap: only ever the CPU-only
    # geometry-error ones, since a completed real eval is cached under
    # "ok" and skipped) -- that's a harmless re-logged duplicate, the
    # project's own standing dedupe-by-config_hash convention, NOT the
    # trajectory-forking bug being fixed here. The real invariant is the
    # unique-config count, which must land exactly on the budget.
    evals = [json.loads(ln) for ln in
             (tmp_path / "evals.jsonl").read_text().splitlines()]
    hashes = [e["config_hash"] for e in evals if "config_hash" in e]
    assert len(set(hashes)) == 8


def test_resume_mismatched_params_refuses(tmp_path):
    tc.run_search(max_evals=4, seed=3, out_dir=tmp_path, popsize=4,
                  evaluate=lambda pr, ph, ny=8: _stub_evaluate(pr, ph, ny),
                  flat_energy=-0.37)
    with pytest.raises(SystemExit):
        tc.run_search(max_evals=8, seed=3, out_dir=tmp_path, popsize=4,
                      evaluate=lambda pr, ph, ny=8: _stub_evaluate(pr, ph, ny),
                      flat_energy=-0.37)


def test_objective_penalty_paths(tmp_path):
    cache = {}
    objective, records = tc.make_objective(
        -0.37, tmp_path / "e.jsonl", cache,
        evaluate=lambda pr, ph, ny=8: _stub_evaluate(pr, ph, ny))
    # x mapping to an unbuildable sliver (r floor does not fit): PENALTY
    bad = None
    rng = np.random.default_rng(0)
    for _ in range(500):
        x = rng.uniform(size=4)
        try:
            tc.make_profile(tc.to_physical(x))
        except ValueError:
            bad = x
            break
    assert bad is not None
    assert objective(bad) == tc.PENALTY
    assert records[-1]["status"] == "error"
    # a feasible point scores -eta
    good = [0.5, 0.5, 0.9, 0.1]
    score = objective(good)
    assert score < 0 and records[-1]["status"] in ("ok", "QC_FLAG")


def test_objective_g1_guard(tmp_path):
    def sign_flipped(profile, physical, ny=8):
        return {"energy_cell": +0.1, "xi_top_frac": 1e-6, "wall_s": 0.0}
    objective, records = tc.make_objective(
        -0.37, tmp_path / "e.jsonl", {}, evaluate=sign_flipped)
    assert objective([0.5, 0.5, 0.9, 0.1]) == tc.PENALTY
    assert "G1" in records[-1]["error"]
