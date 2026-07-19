"""S1-B tests: vdb_pocket family, S1 driver template, demand objective.

Implements the test plan of docs/s1-vdb-design.md §2.3 + §3. Fast tests are
container-free (registration contract, template plumbing via a captured
script, demand-score PENALTY paths and barrier shape, V_min threading).
Slow tests are the design doc's container anchors 1-4 — the first container
work at the first free window per ADR-004: amp=0 bit-identity vs stock
Alcubierre, the v=0 B-sector closed form, exact lambda-scaling of proper
totals, and proper-volume payload plumbing.
"""

import math
import shutil
import subprocess

import pytest

import ignition.driver as drv
from ignition.driver import OCTAVE_IMAGE, _package_result_s1
from ignition.metrics.families import FAMILIES, evaluate_family
from ignition.search import (PAYLOAD_MIN_CELLS, PENALTY, VOLUME_BARRIER,
                             demand_score, make_objective, run_search)

VDB = FAMILIES["vdb_pocket"]

# Container-feasible parameter points (guards: pocket+neck nesting inside
# f=1 with a 2*dx buffer; wall tail closed before the box face).
ANCHOR_PARAMS = {"R_v": 9.0, "sig_v": 1.0, "amp_v": 0.0,
                 "Rp_frac": 0.15, "sigp_v": 0.85}          # Ns=21, domain 30
SCALED_PARAMS = {"R_v": 9.0, "sig_v": 1.0, "amp_v": 3.0,
                 "Rp_frac": 0.30, "sigp_v": 0.85}          # Ns=33, domain 30


def _grid(ns, domain, v, **phys):
    return {"Ns": ns, "gridScale": domain / (ns - 1), "v": v, **phys}


# --- fast: registration + template contract ---------------------------------------

def test_vdb_registered_per_design():
    assert VDB.param_names == ("R_v", "sig_v", "amp_v", "Rp_frac", "sigp_v")
    lo, hi = VDB.bounds["amp_v"]
    assert lo == 0.0 < hi, "anchor amp_v=0 must be reachable"
    assert VDB.template == "s1"
    assert VDB.time_dependent
    # [DECISION] adopted from the design doc: Ns=33 reference (two-scale
    # geometry needs the resolution; sig bounds derived at dx=0.9375).
    assert VDB.reference == {"Ns": 33, "domain": 30.0, "v": 0.1}
    # THE trap (doc §1.2): covariant shift must carry B^2.
    assert "-B2*v*fs" in VDB.code
    assert "shapeFunction_Alcubierre" in VDB.code
    # v1 infeasible handling: Octave error() -> driver exception -> PENALTY.
    assert VDB.code.count("error(") == 2


def test_vdb_dispatches_to_s1_template():
    captured = {}

    def fake_run(script, image, timeout):
        captured["script"] = script
        raise RuntimeError("stop before docker")

    orig = drv._run_octave
    drv._run_octave = fake_run
    try:
        with pytest.raises(RuntimeError, match="stop before docker"):
            evaluate_family(VDB, _grid(33, 30.0, 0.1, **SCALED_PARAMS))
    finally:
        drv._run_octave = orig
    script = captured["script"]
    # S1 outputs present
    for marker in ("neg_energy_proper", "payload_cells", "face_shift_max",
                   "neck_cells", "payload_volume_proper"):
        assert marker in script, f"S1 template output missing: {marker}"
    # family params emitted; grid keys not leaked as param defs
    assert "R_v = 9.0;" in script
    assert "Rp_frac = 0.3;" in script
    # extra-out hook defaults to empty (token substituted away)
    assert "%EXTRA_OUT%" not in script


def test_legacy_template_untouched_by_s1():
    """Legacy families keep the byte-identical validated path (no S1 block)."""
    captured = {}

    def fake_run(script, image, timeout):
        captured["script"] = script
        raise RuntimeError("stop before docker")

    ga = FAMILIES["gen_alcubierre"]
    orig = drv._run_octave
    drv._run_octave = fake_run
    try:
        with pytest.raises(RuntimeError, match="stop before docker"):
            evaluate_family(ga, _grid(17, 30.0, 0.1, R_a=6.0, sig_a=0.5,
                                      w_a=0.0, asym_a=0.0))
    finally:
        drv._run_octave = orig
    assert "neg_energy_proper" not in captured["script"]
    assert ga.template == "legacy"


def _fake_raw(**over):
    raw = {
        "Ns": 33, "Nt": 1, "gridScale": 0.9375, "v": 0.1,
        "t00_min": -1e40, "t00_max": 1e39, "total_energy": -1e42,
        "neg_energy": -2e42, "nec_min": -1e40, "wec_min": -1e40,
        "sec_min": -1e40, "dec_min": -1e40, "min_cell_radius": 9.0,
        "t00_half_cells": 40, "transport_cells": 500, "transport_volume": 412.0,
        "neg_energy_proper": -3e42, "pos_energy_proper": 1e42,
        "total_energy_proper": -2e42, "payload_cells": 123,
        "payload_volume_proper": 260.0, "face_shift_max": 1e-6,
        "face_gamma_dev": 1e-7, "neck_cells": 300, "wall_cells": 900,
    }
    raw.update(over)
    return raw


def test_package_result_s1_shape():
    res = _package_result_s1("vdb_pocket", {"v": 0.1}, _fake_raw())
    assert res["proper_energy"] == {"negative": -3e42, "positive": 1e42,
                                    "total": -2e42}
    assert res["payload"] == {"cells": 123, "volume_proper": 260.0}
    assert res["faces"] == {"shift_max": 1e-6, "gamma_dev": 1e-7}
    assert res["support"] == {"neck_cells": 300, "wall_cells": 900}
    # legacy shape preserved (cross-family comparability)
    assert res["transport"]["cells"] == 500
    assert res["energy_density"]["negative"] == -2e42


# --- fast: demand objective --------------------------------------------------------

def _s1_result(neg_proper=-1e42, cells=100, vol=200.0, shift=0.0, gdev=0.0):
    return _package_result_s1("vdb_pocket", {"v": 0.1}, _fake_raw(
        neg_energy_proper=neg_proper, payload_cells=cells,
        payload_volume_proper=vol, face_shift_max=shift,
        face_gamma_dev=gdev))


def test_demand_score_feasible_is_log_neg_proper():
    s = demand_score(_s1_result(neg_proper=-1e42, vol=200.0), v_min=100.0)
    assert s == pytest.approx(42.0, abs=0.01)
    # monotone in |E-_proper| (test plan item 5: objective plumbing)
    assert demand_score(_s1_result(neg_proper=-1e40, vol=200.0), 100.0) < s
    # positive-only proper "negative" cannot go below zero score
    assert demand_score(_s1_result(neg_proper=0.0, vol=200.0), 100.0) == 0.0


def test_demand_score_penalty_paths():
    # F6: payload below the 27-cell resolvability floor
    assert demand_score(_s1_result(cells=PAYLOAD_MIN_CELLS - 1), 100.0) == PENALTY
    assert demand_score(_s1_result(cells=PAYLOAD_MIN_CELLS), 100.0) < PENALTY
    # F2: in-run face gates
    assert demand_score(_s1_result(shift=2e-3), 100.0) == PENALTY
    assert demand_score(_s1_result(gdev=2e-3), 100.0) == PENALTY


def test_demand_score_graded_volume_barrier():
    at = demand_score(_s1_result(vol=100.0), v_min=100.0)
    dec = demand_score(_s1_result(vol=10.0), v_min=100.0)
    # graded, not a cliff: exactly VOLUME_BARRIER points per decade
    assert dec - at == pytest.approx(VOLUME_BARRIER)
    # barrier dominates any feasible score (~40-47): no optimum below V_min
    huge = demand_score(_s1_result(neg_proper=-1e47, vol=100.0), 100.0)
    assert dec > huge


def test_make_objective_demand_requires_v_min():
    with pytest.raises(ValueError, match="V_min"):
        make_objective(evaluate=lambda f, p: _s1_result(), family=VDB,
                       objective="demand")


def test_make_objective_demand_threads_v_min_and_records_s1():
    seen = {}

    def stub(family, params):
        seen.update(params=params)
        return _s1_result(neg_proper=-1e42, cells=100, vol=260.0)

    ref = {**VDB.reference, "V_min": 100.0}
    objective, records = make_objective(evaluate=stub, family=VDB,
                                        reference=ref, objective="demand")
    score = objective([0.5] * 5)
    assert score == pytest.approx(42.0, abs=0.01)
    # V_min stays in the reference/meta; it must never leak into driver params
    assert "V_min" not in seen["params"]
    rec = records[0]
    assert rec["payload_volume_proper"] == 260.0
    assert rec["payload_cells"] == 100
    assert rec["neg_energy_proper"] == -1e42
    assert rec["face_shift_max"] == 0.0


def test_run_search_demand_stubbed(tmp_path):
    summary = run_search(
        max_evals=8, seed=1, out_dir=tmp_path / "run",
        evaluate=lambda f, p: _s1_result(), family=VDB,
        reference={**VDB.reference, "V_min": 100.0}, objective="demand")
    assert summary["n_failed"] == 0
    assert summary["meta"]["objective"] == "demand"
    assert summary["meta"]["reference"]["V_min"] == 100.0
    assert summary["best"]["score"] == pytest.approx(42.0, abs=0.01)
    assert summary["below_baseline"] is None  # no cached demand baseline


def test_infeasible_params_penalized_not_fatal():
    """v1 infeasible handling: Octave error() surfaces as a failed eval ->
    PENALTY record, search continues (the proven T2 crash-region pattern)."""
    def exploding(family, params):
        raise RuntimeError("vdb_pocket: pocket+neck does not nest inside the "
                           "f=1 interior")

    objective, records = make_objective(
        evaluate=exploding, family=VDB,
        reference={**VDB.reference, "V_min": 100.0}, objective="demand")
    assert objective([0.5] * 5) == PENALTY
    assert records[0]["status"] == "error"
    assert "nest" in records[0]["error"]


# --- slow: container anchors (design doc §2.3, falsifier F1) ----------------------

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


def _preamble(ns, domain, v):
    gs = domain / (ns - 1)
    return f"""
addpath('/opt/warpfactory-octave-shims');
addpath(genpath('/opt/warp-factory'));
Ns={ns}; gs={gs!r}; v={v!r}; Nt=1; m=1;
gridSize=[1,Ns,Ns,Ns];
wc=[1,(Ns+1)/2*gs,(Ns+1)/2*gs,(Ns+1)/2*gs]; gsc=[1,gs,gs,gs];
"""


@pytest.mark.slow
def test_vdb_anchor_amp0_bit_identical():
    """F1 anchor 1: amp_v=0 (B == 1 exactly) must reproduce stock
    metricGet_Alcubierre bit-for-bit (max tensor dev 0.0) — the modified_time
    precedent, enabled by reusing WF's own shapeFunction_Alcubierre. (~30 s)"""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    p = ANCHOR_PARAMS
    defs = "\n".join(f"{k} = {v!r};" for k, v in p.items())
    script = _preamble(21, 30.0, 0.1) + defs + VDB.code + f"""
vdb = metric;
alc = metricGet_Alcubierre(gridSize, wc, v, {p['R_v']!r}, {p['sig_v']!r}, gsc);
maxd = 0;
for mu=1:4, for nu=1:4
  maxd = max(maxd, max(abs(vdb.tensor{{mu,nu}}(:) - alc.tensor{{mu,nu}}(:))));
end, end
out.max_tensor_dev = maxd;
printf('@@@JSON_START@@@\\n%s\\n@@@JSON_END@@@\\n', jsonencode(out));
"""
    raw = drv._run_octave(script, OCTAVE_IMAGE, 900)
    assert raw["max_tensor_dev"] == 0.0


@pytest.mark.slow
def test_vdb_bsector_closed_form():
    """F1 anchor 2: v=0 time-symmetric slice — WF T00 vs the Hamiltonian-
    constraint closed form rho_E = -(c^4/2piG) psi^-5 lap(psi), psi = B^1/2.
    Validates the B-sector (gamma assembly + conformal curvature) completely
    independently of the shift; L2 <= 5% interior, the R3 pattern. The L2
    itself verifies the prefactor numerically (a factor-2 slip => L2 ~ 1).
    (~2-4 min: Ns=41 static solve.)"""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    phys = {**SCALED_PARAMS, "Rp_frac": 0.32}
    extra = """
% B-sector closed form: psi = B^(1/2); 3-D del2 = lap/6.
psi = sqrt(1 + amp_v*0.5*(1 - tanh(sigp_v*(r - Rp_frac*R_v))));
lap = 6 * del2(psi, gs);
rho_an = -(c()^4 / (2*pi*G())) .* psi.^(-5) .* lap;
keep = false(size(T00)); keep(3:end-2, 3:end-2, 3:end-2) = true;
big = abs(rho_an) > 1e-3*max(abs(rho_an(:)));
msk = keep & big;
out.bsec_l2 = norm(T00(msk) - rho_an(msk)) / norm(rho_an(msk));
out.bsec_n = sum(msk(:));
"""
    res = drv.evaluate_custom_metric_s1(
        "vdb_pocket", VDB.code, _grid(41, 30.0, 0.0, **phys),
        timeout=1800, extra_out=extra)
    assert res["status"] == "ok"
    assert res["raw"]["bsec_n"] > 100, "comparison mask degenerate"
    assert res["raw"]["bsec_l2"] <= 0.05, (
        f"B-sector closed form L2 {res['raw']['bsec_l2']:.3f} > 5% — check "
        "the gamma assembly / conformal prefactor")


@pytest.mark.slow
def test_vdb_lambda_scaling():
    """F1 anchor 3: exact lambda-scaling — same shape at lambda in {1,2}
    (all lengths and the box doubled, same Ns): G ~ 1/lambda^2, densities
    ~ 1/lambda^2, proper TOTALS ~ lambda. Continuum identity, and on the
    grid the scaled config is the SAME discrete problem, so the ratio should
    be near machine; 5% is the doc's generous gate. (~2-3 min.)"""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    lam1 = evaluate_family(VDB, _grid(33, 30.0, 0.1, **SCALED_PARAMS))
    scaled = {"R_v": SCALED_PARAMS["R_v"] * 2, "sig_v": SCALED_PARAMS["sig_v"] / 2,
              "amp_v": SCALED_PARAMS["amp_v"], "Rp_frac": SCALED_PARAMS["Rp_frac"],
              "sigp_v": SCALED_PARAMS["sigp_v"] / 2}
    lam2 = evaluate_family(VDB, _grid(33, 60.0, 0.1, **scaled))
    for key in ("negative", "total"):
        e1 = lam1["proper_energy"][key]
        e2 = lam2["proper_energy"][key]
        assert e2 / e1 == pytest.approx(2.0, rel=0.05), (
            f"proper {key} energy must scale ~ lambda: {e1:.3e} -> {e2:.3e}")


@pytest.mark.slow
def test_vdb_proper_volume_plumbing():
    """F1/F6 plumbing: mean proper-volume weight over the payload must sit
    between 1 (flat) and (1+amp)^3 (deep pocket), and near the deep-pocket
    value when the payload is pocket-dominated. Coarse-grid gate; tightens
    on the F3 ladder. (~1-2 min.)"""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    res = evaluate_family(VDB, _grid(33, 30.0, 0.1, **SCALED_PARAMS))
    assert res["payload"]["cells"] >= PAYLOAD_MIN_CELLS
    dv = (30.0 / 32) ** 3
    wbar = res["payload"]["volume_proper"] / (res["payload"]["cells"] * dv)
    bmax3 = (1 + SCALED_PARAMS["amp_v"]) ** 3
    assert 1.0 < wbar <= bmax3 * 1.01
    assert wbar > 0.5 * bmax3, (
        f"payload should be pocket-dominated: mean weight {wbar:.1f} vs "
        f"B_max^3 {bmax3:.1f}")
    # F3 bookkeeping present and non-degenerate
    assert res["support"]["neck_cells"] > 0
    assert res["support"]["wall_cells"] > 0
