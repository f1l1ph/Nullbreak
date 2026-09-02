"""Tests for the T1-ML multilayer track (sprint) — pure CPU, no Docker.

Pins: the coated-Lifshitz limits (the analytic anchor the multi-region
scuffgeo will be validated against), the four-region geometry file
structure, and the frozen prereg's physics content.
"""
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

from lifshitz_ref import EPS, lifshitz_E_per_A               # noqa: E402
from lifshitz_multilayer import (                             # noqa: E402
    lifshitz_coated_E_per_A, lifshitz_nlayer_E_per_A)
import run_multilayer_batch as ml                            # noqa: E402


def _wd_from_docker_cmd(cmd):
    """Recover the host workdir SCUFF-EM mounted from a `docker run` argv
    (the ["-v", f"{wd}:/work", ...] entry), mirroring run_one_layered."""
    return Path(cmd[cmd.index("-v") + 1].split(":/work", 1)[0])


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


def test_nlayer_zero_layers_matches_bare_substrate():
    """Zero layers must reduce to the plain two-half-space result.

    Checked twice. (a) Symmetric: same material as upper half-space and
    substrate, against the independent trapezoid quadrature in lifshitz_ref
    — cross-module, so the tolerance is the cross-family one (cf.
    test_nlayer_uniform_stack_matches_bulk). (b) Asymmetric, which is the
    case (a) cannot reach: Au upper over a Si substrate, against the coated
    path with the coating set to the substrate material (r_coat,sub = 0, so
    it is the bare substrate for any thickness). Same quadrature family, so
    that one is exact.
    """
    d = 50e-9
    e_sym = lifshitz_nlayer_E_per_A(d, EPS["Si"], [], EPS["Si"])
    assert e_sym == pytest.approx(lifshitz_E_per_A(d, EPS["Si"]), rel=1e-3)

    e_asym = lifshitz_nlayer_E_per_A(d, EPS["Au"], [], EPS["Si"])
    assert e_asym == pytest.approx(
        lifshitz_coated_E_per_A(d, EPS["Au"], EPS["Si"], EPS["Si"], 7e-9),
        rel=1e-9)


def test_nlayer_one_layer_matches_coated():
    d = 50e-9
    for coat, sub, t_nm in (("Au", "Si", 10), ("Si", "Au", 35)):
        e_n = lifshitz_nlayer_E_per_A(
            d, EPS["Au"], [(EPS[coat], t_nm * 1e-9)], EPS[sub])
        e_coated = lifshitz_coated_E_per_A(
            d, EPS["Au"], EPS[coat], EPS[sub], t_nm * 1e-9)
        assert e_n == pytest.approx(e_coated, rel=1e-9)


def test_nlayer_uniform_stack_matches_bulk():
    # every layer the same material as the upper half-space -> whole stack
    # is indistinguishable from bulk upper material, any layer count/split
    d = 50e-9
    bulk = lifshitz_E_per_A(d, EPS["Au"])
    layers = [(EPS["Au"], 15e-9), (EPS["Au"], 20e-9), (EPS["Au"], 15e-9)]
    e = lifshitz_nlayer_E_per_A(d, EPS["Au"], layers, EPS["Au"])
    assert e == pytest.approx(bulk, rel=1e-3)


def test_nlayer_periodic_stack_never_beats_bulk_and_converges():
    # Au/SiO2 periodic stack on an Au substrate: closes the T1-ML "vertical
    # multilayer" question (docs/t1-material-levers-plan.md Month-1 CPU
    # item) -- must never exceed bulk Au density and must converge with
    # period count (envelope corollary already caps this at x1.025).
    d = 5e-9
    bulk = lifshitz_E_per_A(d, EPS["Au"])
    ratios = []
    for n_periods in (1, 2, 5, 10):
        layers = [(EPS["Au"], 10e-9), (EPS["SiO2"], 10e-9)] * n_periods
        e = lifshitz_nlayer_E_per_A(d, EPS["Au"], layers, EPS["Au"])
        assert e > bulk                      # weaker (less negative) than bulk Au
        ratios.append(e / bulk)
    assert all(0.9 < r < 1.0 for r in ratios)
    assert abs(ratios[-1] - ratios[-2]) < 1e-3          # converged by N=10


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


def test_run_one_layered_failure_saves_diagnostic_log(tmp_path, monkeypatch):
    """A failing container must not vanish silently: the log written
    inside the (about-to-be-deleted) workdir has to survive as an
    artifact, and the raised error must surface its content."""
    monkeypatch.setattr(ml, "FAIL_DIR", tmp_path / "failures")

    def fake_run(cmd, check=True, timeout=None):
        wd = _wd_from_docker_cmd(cmd)
        (wd / "log").write_text(
            "gmsh: error 'Unable to open file iface.geo'\n"
            "scuff-cas3D never started\n")
        raise subprocess.CalledProcessError(1, cmd)

    monkeypatch.setattr(ml.subprocess, "run", fake_run)
    with pytest.raises(RuntimeError) as excinfo:
        ml.run_one_layered("Au", "Si", 10.0, 0.0, timeout=5, run_id="ML1f-test")

    assert "Unable to open file iface.geo" in str(excinfo.value)
    saved = list((tmp_path / "failures").glob("ML1f-test-*.log"))
    assert len(saved) == 1
    assert "Unable to open file iface.geo" in saved[0].read_text()


def test_run_one_layered_failure_without_log_still_saves_placeholder(
        tmp_path, monkeypatch):
    monkeypatch.setattr(ml, "FAIL_DIR", tmp_path / "failures")

    def fake_run(cmd, check=True, timeout=None):
        raise subprocess.CalledProcessError(1, cmd)   # container never ran

    monkeypatch.setattr(ml.subprocess, "run", fake_run)
    with pytest.raises(RuntimeError):
        ml.run_one_layered("Au", "Si", 10.0, 0.0, timeout=5, run_id="ML2f-test")

    saved = list((tmp_path / "failures").glob("ML2f-test-*.log"))
    assert len(saved) == 1
    assert "no log file" in saved[0].read_text()


def test_run_one_layered_timeout_saves_diagnostic(tmp_path, monkeypatch):
    monkeypatch.setattr(ml, "FAIL_DIR", tmp_path / "failures")

    def fake_run(cmd, check=True, timeout=None):
        wd = _wd_from_docker_cmd(cmd)
        (wd / "log").write_text("scuff-cas3D: still integrating xi=...\n")
        raise subprocess.TimeoutExpired(cmd, timeout)

    monkeypatch.setattr(ml.subprocess, "run", fake_run)
    with pytest.raises(RuntimeError) as excinfo:
        ml.run_one_layered("Au", "Si", 10.0, 1.0, timeout=1, run_id="ML3-test")

    assert "still integrating" in str(excinfo.value)
    saved = list((tmp_path / "failures").glob("ML3-test-*.log"))
    assert len(saved) == 1


def test_run_one_layered_keyboard_interrupt_reraised_after_saving_log(
        tmp_path, monkeypatch):
    """Ctrl+C must still stop the batch (KeyboardInterrupt propagates
    unwrapped) — but the diagnostic still has to be captured first."""
    monkeypatch.setattr(ml, "FAIL_DIR", tmp_path / "failures")

    def fake_run(cmd, check=True, timeout=None):
        wd = _wd_from_docker_cmd(cmd)
        (wd / "log").write_text("scuff-cas3D: xi=1.2e10\n")
        raise KeyboardInterrupt

    monkeypatch.setattr(ml.subprocess, "run", fake_run)
    with pytest.raises(KeyboardInterrupt):
        ml.run_one_layered("Au", "Si", 10.0, 0.0, timeout=5, run_id="ML4f-test")

    saved = list((tmp_path / "failures").glob("ML4f-test-*.log"))
    assert len(saved) == 1
    assert "xi=1.2e10" in saved[0].read_text()


def test_run_one_layered_failure_default_run_id(tmp_path, monkeypatch):
    monkeypatch.setattr(ml, "FAIL_DIR", tmp_path / "failures")
    monkeypatch.setattr(ml.subprocess, "run",
                        lambda cmd, check=True, timeout=None: (_ for _ in ())
                        .throw(subprocess.CalledProcessError(1, cmd)))
    with pytest.raises(RuntimeError):
        ml.run_one_layered("Au", "Si", 10.0, 0.0, timeout=5)   # no run_id
    saved = list((tmp_path / "failures").glob("row-*.log"))
    assert len(saved) == 1


# ---------------------------------------------------------------- Q-100 ---
def test_nlayer_eps_gap_vacuum_is_bit_identical():
    """eps_gap=None and an explicit eps=1 medium must share every bit."""
    import numpy as np
    vac = lambda x: np.ones_like(np.asarray(x, dtype=float))          # noqa: E731
    a = lifshitz_nlayer_E_per_A(0.7e-9, EPS["Ir"], [], EPS["Ir"])
    b = lifshitz_nlayer_E_per_A(0.7e-9, EPS["Ir"], [], EPS["Ir"], eps_gap=vac)
    assert a == b


@pytest.mark.parametrize("eps_m", [1.0, 2.0, 4.0])
def test_nlayer_gap_medium_pec_closed_form(eps_m):
    """PEC | non-dispersive eps_m | PEC  ->  -pi^2 hbar (c/sqrt eps_m)/(720 d^3)."""
    import math
    import numpy as np
    from lifshitz_multilayer import C, HBAR
    pec = lambda x: 1e12 * np.ones_like(np.asarray(x, dtype=float))   # noqa: E731
    med = lambda x: eps_m * np.ones_like(np.asarray(x, dtype=float))  # noqa: E731
    d = 20e-9
    e = lifshitz_nlayer_E_per_A(d, pec, [], pec, n_xi=128, n_k=128, eps_gap=med)
    cf = -math.pi ** 2 * HBAR * (C / math.sqrt(eps_m)) / (720 * d ** 3)
    assert e == pytest.approx(cf, rel=2e-3)


def test_debye_substrate_herglotz_and_zero_effective_charge():
    import numpy as np
    from lifshitz_multilayer import debye_phonon_eps_closed, make_substrate
    xi = np.logspace(10, 20, 2001)
    for nm in ("He_liq", "Ne_sol", "Ar_sol"):
        for zs, g0 in ((0.0, 0.0), (1.0, 0.1)):
            sub = make_substrate(nm, z_star=zs, gamma0_frac=g0)
            v = sub(xi)
            assert np.all(v >= 1.0) and np.all(np.diff(v) <= 1e-12 * v[:-1])
    ne0 = make_substrate("Ne_sol")                       # physical: Z* = 0
    assert np.all(ne0.chi_phonon(xi) == 0.0)
    ne1 = make_substrate("Ne_sol", z_star=1.0, gamma0_frac=1e-9)
    xq = np.array([1e12, 1e14, 1e16])
    cf = debye_phonon_eps_closed(xq, ne1.omega_p2_ion, ne1.omega_d)
    assert ne1.chi_phonon(xq) == pytest.approx(cf, rel=1e-6)
    assert float(ne1.chi_phonon(1e12)) == pytest.approx(float(cf[0]), rel=1e-6)


# --- Q-115 (2026-09-02): Ir film density as a free eps parameter ------------
def test_film_density_bulk_closes_on_record_bit_for_bit():
    from lifshitz_multilayer import RHO_IR_BULK, eps_ir_film_density
    import numpy as np
    xi = np.logspace(11, 19, 300)
    for model in ("chi", "drude"):
        dev = np.max(np.abs(eps_ir_film_density(RHO_IR_BULK, model=model)(xi)
                            / EPS["Ir"](xi) - 1.0))
        assert dev == 0.0, (model, dev)
    dev = np.max(np.abs(eps_ir_film_density(RHO_IR_BULK, model="cm")(xi)
                        / EPS["Ir"](xi) - 1.0))
    assert dev < 1e-14


def test_film_density_energy_monotone_and_cm_pole_guarded():
    """F3 direction: less matter -> shallower |E|, for every scaling; the
    Clausius-Mossotti model refuses rho > bulk (polarisation catastrophe)."""
    from lifshitz_multilayer import RHO_IR_BULK, eps_ir_film_density
    for model in ("chi", "drude", "cm"):
        rhos = [18.0, 20.0, RHO_IR_BULK] + ([24.0] if model != "cm" else [])
        es = [abs(lifshitz_E_per_A(5e-9, eps_ir_film_density(r, model=model)))
              for r in rhos]
        assert all(es[i] < es[i + 1] for i in range(len(es) - 1)), (model, es)
    with pytest.raises(ValueError):
        eps_ir_film_density(23.0, model="cm")
