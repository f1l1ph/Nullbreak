"""Tests for the Phase-3 metric families (ignition/metrics/families.py).

Fast tests are physics-independent contract checks parametrized over the
FAMILIES registry (bounds sanity, normalized->physical mapping, the Octave
snippet/parameter emission contract) plus per-family regression expectations.

Slow tests run each family once in the real container at mid-bounds parameters
on a small grid (Ns=17) and assert the result shape + a finite, responsive
energy-condition map — the deep physics anchors (stock-Alcubierre and
stock-Lentz reduction points) are asserted where the family defines them.
"""

import shutil
import subprocess

import pytest

from ignition.driver import OCTAVE_IMAGE
from ignition.metrics.families import FAMILIES, evaluate_family

EXPECTED_FAMILIES = {"gen_alcubierre", "warp_shell", "warp_shell_tov",
                     "warp_shell_poly", "warp_shell_aniso", "lentz_smoothed",
                     "modified_time", "natario", "vdb_pocket",
                     "fell_heisenberg"}

ALL_FAMILIES = sorted(FAMILIES.values(), key=lambda f: f.name)


def _mid_params(family) -> dict:
    """Mid-bounds physical params + a small test grid."""
    ns = 17
    phys = family.to_physical([0.5] * len(family.param_names))
    return {"Ns": ns, "gridScale": family.reference["domain"] / (ns - 1),
            "v": family.reference["v"], **phys}


def test_registry_has_expected_families():
    assert set(FAMILIES) == EXPECTED_FAMILIES


@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_bounds_well_formed(family):
    # CMA-ES budget: <=4 params for the Phase-3 families; warp_shell_aniso
    # (Task W) is specified at 6 (EOS + anisotropy + smoothing knobs).
    assert 1 <= len(family.param_names) <= 6, "CMA-ES budget: <=6 params"
    for name, (lo, hi) in family.bounds.items():
        assert lo < hi, f"{family.name}.{name}: empty range"
    assert family.reference["v"] <= 1.0, "transport spec must stay subluminal"
    assert family.doc and family.code.strip()


@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_to_physical_maps_bounds(family):
    n = len(family.param_names)
    lo = family.to_physical([0.0] * n)
    hi = family.to_physical([1.0] * n)
    mid = family.to_physical([0.5] * n)
    for name in family.param_names:
        assert lo[name] == pytest.approx(family.bounds[name][0])
        assert hi[name] == pytest.approx(family.bounds[name][1])
        assert lo[name] < mid[name] < hi[name]
    with pytest.raises(ValueError):
        family.to_physical([0.5] * (n + 1))


@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_evaluate_family_contract(family):
    """evaluate_family forwards name, code, and full params to the driver."""
    seen = {}

    def stub(name, code, params):
        seen.update(name=name, code=code, params=params)
        return {"stub": True}

    params = _mid_params(family)
    out = evaluate_family(family, params, evaluate_custom=stub)
    assert out == {"stub": True}
    assert seen["name"] == family.name
    assert seen["code"] == family.code
    assert seen["params"] == params
    # missing physical param -> validation error before any evaluation
    missing = dict(params)
    del missing[family.param_names[0]]
    with pytest.raises(ValueError, match=family.param_names[0]):
        evaluate_family(family, missing, evaluate_custom=stub)


# --- fast: time-dependent solve support -------------------------------------------

def test_nt_validation():
    from ignition.driver import _valid_nt
    assert _valid_nt({}) == 1
    assert _valid_nt({"Nt": 1}) == 1
    assert _valid_nt({"Nt": 5}) == 5
    assert _valid_nt({"Nt": 7}) == 7
    for bad in (3, 4, 6, 0, -5):
        with pytest.raises(ValueError, match="Nt must be"):
            _valid_nt({"Nt": bad})


def test_static_only_family_refuses_time_dependent():
    ws = FAMILIES["warp_shell"]
    params = _mid_params(ws)
    params["Nt"] = 5
    with pytest.raises(ValueError, match="time-dependent"):
        evaluate_family(ws, params, evaluate_custom=lambda *a: {})
    # time-capable families pass validation with Nt=5
    ga = FAMILIES["gen_alcubierre"]
    p = _mid_params(ga)
    p["Nt"] = 5
    assert evaluate_family(ga, p, evaluate_custom=lambda *a: {"ok": 1}) == {"ok": 1}


def test_nt_is_grid_key_not_param_def():
    """Nt must configure the grid, never leak into the Octave param defs."""
    from ignition.driver import _CUSTOM_TEMPLATE  # noqa: F401 (import guard)
    import ignition.driver as drv

    captured = {}

    def fake_run(script, image, timeout):
        captured["script"] = script
        raise RuntimeError("stop before docker")

    orig = drv._run_octave
    drv._run_octave = fake_run
    try:
        with pytest.raises(RuntimeError, match="stop before docker"):
            drv.evaluate_custom_metric(
                "x", "metric = 1;", {"Ns": 17, "gridScale": 1.0, "v": 0.1,
                                     "Nt": 5, "R_a": 6.0})
    finally:
        drv._run_octave = orig
    assert "Nt = 5;" in captured["script"]          # grid config line
    assert "Nt = 5.0;" not in captured["script"]    # not a float param def
    assert "R_a = 6.0;" in captured["script"]       # real params still emitted


# --- fast: warp_shell_aniso registration contract (Task W) ------------------------

def test_warp_shell_aniso_registered_with_six_params():
    """The anisotropic shell must expose exactly the 6 specified CMA-ES knobs,
    with the isotropic anchor (lambda=0) reachable inside the bounds and the
    shared knobs matching warp_shell_poly (additive family, same trade space)."""
    fam = FAMILIES["warp_shell_aniso"]
    assert fam.param_names == ("Mshell_an", "R1_an", "Rthick_an",
                               "Gamma_an", "lambda_an", "smoothF_an")
    assert len(fam.param_names) == 6
    lo, hi = fam.bounds["lambda_an"]
    assert lo <= 0.0 < hi, "isotropic anchor lambda=0 must be reachable"
    poly = FAMILIES["warp_shell_poly"]
    for shared, poly_name in [("Mshell_an", "Mshell_p"), ("R1_an", "R1_p"),
                              ("Rthick_an", "Rthick_p"), ("Gamma_an", "Gamma_p")]:
        assert fam.bounds[shared] == poly.bounds[poly_name]
    assert "metricGet_AnisoWarpShell" in fam.code
    assert not fam.time_dependent


# --- slow: one real container run per family -------------------------------------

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
@pytest.mark.parametrize("family", ALL_FAMILIES, ids=lambda f: f.name)
def test_family_smoke_real(family):
    """Family builds, solves, and produces a finite NEC map (Ns=17, ~10 s)."""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")
    if family.name == "vdb_pocket":
        pytest.skip("mid-bounds infeasible at Ns=17 by design (nesting "
                    "guards); S1 smoke lives in test_s1_vdb.py")

    result = evaluate_family(family, _mid_params(family))
    assert result["status"] == "ok"
    ec = result["energy_conditions"]
    for key in ("nec_min", "wec_min", "sec_min", "dec_min"):
        assert isinstance(ec[key], float)
    # Any genuinely warping metric at v=0.1 shows T00 structure on the grid.
    assert result["energy_density"]["min"] < 0 or result["energy_density"]["max"] > 0
    # Transport reporting (utility objective input): present and sane.
    assert result["transport"]["cells"] >= 0
    assert result["transport"]["volume"] == pytest.approx(
        result["transport"]["cells"]
        * (family.reference["domain"] / (17 - 1)) ** 3
    )


@pytest.mark.slow
def test_natario_zero_expansion_signature():
    """Natario's defining property: solenoidal shift => Eulerian expansion
    theta -> 0 in the continuum. Assert max|theta| is far below stock
    Alcubierre's (same R, sigma, v, grid) and SHRINKS with resolution —
    no hard threshold (grid theta is FD truncation, exactly 0 analytically).
    (~15 s: 4 small solves + getScalars.)"""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    import ignition.driver as drv
    fam = FAMILIES["natario"]
    results = {}
    for ns in (17, 21):
        gs = 30.0 / (ns - 1)
        script = f"""
addpath('/opt/warpfactory-octave-shims');
addpath(genpath('/opt/warp-factory'));
Ns={ns}; gs={gs!r}; v=0.1; Nt=1; m=1;
gridSize=[1,Ns,Ns,Ns];
wc=[1,(Ns+1)/2*gs,(Ns+1)/2*gs,(Ns+1)/2*gs]; gsc=[1,gs,gs,gs];
R_n=6.0; sig_n=0.5;
{fam.code}
nat = metric;
metric_alc = metricGet_Alcubierre(gridSize, wc, 0.1, 6.0, 0.5, gsc);
[te_n,~,~] = getScalars(nat);
[te_a,~,~] = getScalars(metric_alc);
out.nat_theta = max(abs(te_n(:)));
out.alc_theta = max(abs(te_a(:)));
printf('@@@JSON_START@@@\\n%s\\n@@@JSON_END@@@\\n', jsonencode(out));
"""
        results[ns] = drv._run_octave(script, OCTAVE_IMAGE, 600)

    for ns, r in results.items():
        # far below Alcubierre's physical expansion at the same grid
        assert r["nat_theta"] < 0.3 * r["alc_theta"], (
            f"Ns={ns}: Natario theta {r['nat_theta']:.2e} not << "
            f"Alcubierre {r['alc_theta']:.2e}")
    # and converging toward the analytic zero with resolution
    assert results[21]["nat_theta"] < results[17]["nat_theta"]


@pytest.mark.slow
def test_time_dependent_constraint_invariance():
    """T00 (a constraint equation, purely spatial derivatives) must be
    bit-identical between the static slice and a live-time solve — the free
    correctness check for the time-coordinate convention. NEC may shift
    slightly (live T^ij) but must stay violated. (~20 s)"""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    from ignition.driver import evaluate_metric
    ns = 17
    base = {"Ns": ns, "gridScale": 30.0 / (ns - 1), "v": 0.1,
            "R": 6.0, "sigma": 0.5}
    static = evaluate_metric("alcubierre", base)
    live = evaluate_metric("alcubierre", {**base, "Nt": 5})

    assert live["grid"]["Nt"] == 5 and static["grid"]["Nt"] == 1
    # Constraint invariance: T00 identical to machine precision.
    assert live["energy_density"]["min"] == pytest.approx(
        static["energy_density"]["min"], rel=1e-12)
    assert live["energy_density"]["total"] == pytest.approx(
        static["energy_density"]["total"], rel=1e-12)
    # NEC still violated; live differs from static only at the percent level.
    assert live["energy_conditions"]["nec_min"] < 0
    assert live["energy_conditions"]["nec_min"] == pytest.approx(
        static["energy_conditions"]["nec_min"], rel=0.05)


@pytest.mark.slow
def test_warp_shell_aniso_lambda0_reduction():
    """lambda=0 must reproduce metricGet_PolyWarpShell at the Task-W anchor
    (Gamma=1.7, R1=6, Rthick=5, M=2e27) to MACHINE PRECISION: the anisotropy
    term +2*lambda*P/r is exactly zero, so every metric tensor component and
    radial profile must match bit-for-bit (max abs deviation == 0.0).
    (~60 s: two full TOV shell builds at Ns=17.)"""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    import ignition.driver as drv
    ns = 17
    gs = 30.0 / (ns - 1)
    script = f"""
addpath('/opt/warpfactory-octave-shims');
addpath(genpath('/opt/warp-factory'));
Ns={ns}; gs={gs!r}; v=0.1;
gridSize=[1,Ns,Ns,Ns];
wc=[1,(Ns+1)/2*gs,(Ns+1)/2*gs,(Ns+1)/2*gs]; gsc=[1,gs,gs,gs];
[mp,~] = metricGet_PolyWarpShell (gridSize,wc,2e27,6,11,0.2,0.5,500,v,gsc,1.7,400);
[ma,~] = metricGet_AnisoWarpShell(gridSize,wc,2e27,6,11,0.2,0.5,500,v,gsc,1.7,0.0,400);
maxd=0;
for mu=1:4, for nu=1:4
  maxd=max(maxd, max(abs(mp.tensor{{mu,nu}}(:)-ma.tensor{{mu,nu}}(:))));
end, end
out.max_tensor_dev = maxd;
out.max_A_dev = max(abs(mp.params.A - ma.params.A));
out.max_B_dev = max(abs(mp.params.B - ma.params.B));
out.max_P_dev = max(abs(mp.params.P - ma.params.P));
printf('@@@JSON_START@@@\\n%s\\n@@@JSON_END@@@\\n', jsonencode(out));
"""
    raw = drv._run_octave(script, OCTAVE_IMAGE, 900)
    assert raw["max_tensor_dev"] == 0.0
    assert raw["max_A_dev"] == 0.0
    assert raw["max_B_dev"] == 0.0
    assert raw["max_P_dev"] == 0.0
