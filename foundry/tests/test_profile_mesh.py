"""Unit tests for foundry.profile_mesh (T1-12) — pure CPU, no Docker.

The load-bearing checks:
- the sinusoid path is BYTE-IDENTICAL to the validated run_t1_sweep2.geo
  generator (the F1 regression row reruns the exact measured geometry);
- eta_pfa[profile] reproduces the sweep-002 closed form for sinusoids and
  the design-doc square-wave limit for near-square trapezoids;
- adaptive sampling refines fillet corners to <= r/elems_per_r spacing;
- infeasible trapezoids raise instead of silently clipping (constraints
  live in the parameterization);
- the mirror transform is geometry-faithful (G9's second measurement).
"""
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "foundry" / "src"))
sys.path.insert(0, str(REPO / "scripts"))

from foundry import profile_mesh as pm                       # noqa: E402
from foundry.profile_mesh import (                           # noqa: E402
    fourier, sawtooth, sinusoid, trapezoid)
import run_t1_sweep2 as s2                                   # noqa: E402


# --- legacy bit-identity -------------------------------------------------------
def test_legacy_sinusoid_geo_bit_identical():
    for lam, nwave, lx, amp in [(0.05, 2, 0.1, 0.025), (0.2, 2, 0.1, 0.0),
                                (0.0125, 2, 0.05, 0.011249999999999998)]:
        assert (pm._legacy_sinusoid_geo(lam, nwave, lx, amp)
                == s2.geo(lam, nwave, lx, amp))


def test_legacy_bit_identical_at_ny16(monkeypatch):
    monkeypatch.setattr(s2, "NY_PER_LAM", 16)
    assert (pm._legacy_sinusoid_geo(0.05, 2, 0.1, 0.025, ny_per_lam=16)
            == s2.geo(0.05, 2, 0.1, 0.025))


def test_profile_geo_sinusoid_uses_legacy_path():
    txt, meta = pm.profile_geo(sinusoid(1.0, 1.0), 50, nwave=2, ny=8)
    d = 50 / 1000.0
    assert txt == s2.geo(1.0 * d, 2, 2.0 * d, (1.0 * d) / 2.0)
    assert meta["path"] == "legacy"
    assert meta["panels_total_est"] == 192      # 96 corr + 96 flat (ny8, w2)


# --- eta_pfa -------------------------------------------------------------------
def test_eta_pfa_sinusoid_matches_closed_form():
    for hod in (0.2, 0.5, 1.0, 1.6):
        assert sinusoid(hod, 1.0).eta_pfa() == pytest.approx(
            s2.eta_pfa(hod / 2.0), rel=1e-4)


def test_eta_pfa_square_wave_limit():
    # design-doc table: ideal square (h/d=1, duty .5) -> 4.148; a long-period
    # near-vertical trapezoid with small fillets must approach it from below
    sq = trapezoid(1.0, 4.0, 0.5, 89.9, 5.0, 50.0)
    assert 3.95 < sq.eta_pfa() < 4.148
    # and beat the sinusoid decisively (the shape lever)
    assert sq.eta_pfa() > 1.7 * sinusoid(1.0, 4.0).eta_pfa()


def test_eta_pfa_duty_ordering():
    # more ridge at min gap -> larger PFA integral
    f3 = trapezoid(1.0, 1.0, 0.3, 85.0, 5.0, 50.0).eta_pfa()
    f2 = trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0).eta_pfa()
    f4 = trapezoid(1.0, 1.0, 0.7, 85.0, 5.0, 50.0).eta_pfa()
    assert f3 < f2 < f4


# --- geometric validity --------------------------------------------------------
def test_trapezoid_bounds_and_min_gap():
    t = trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0)
    y, z = t.dense()
    assert z.max() <= 0.5 + 1e-9 and z.min() >= -0.5 - 1e-9
    assert np.all(np.diff(y) >= -1e-12)          # monotone in y
    assert y[0] == 0.0 and y[-1] == pytest.approx(t.lod)
    assert z[0] == pytest.approx(z[-1], abs=1e-9)  # periodic seam
    ok, det = pm.validate_constraints(t, 50.0)
    assert ok and det["min_gap_nm"] == pytest.approx(25.0, abs=0.5)


def test_trapezoid_infeasible_raises():
    with pytest.raises(ValueError):              # r below the 5 nm fab floor
        trapezoid(1.0, 1.0, 0.5, 85.0, 2.0, 50.0)
    with pytest.raises(ValueError):              # C2: 10 nm lateral floor
        trapezoid(1.0, 1.0, 0.1, 85.0, 5.0, 50.0)
    with pytest.raises(ValueError):              # shallow wall eats the period
        trapezoid(1.6, 1.0, 0.5, 62.0, 5.0, 50.0)
    with pytest.raises(ValueError):              # fillet does not fit
        trapezoid(1.0, 1.0, 0.5, 85.0, 20.0, 50.0)


def test_vertical_sidewall_supported():
    t = trapezoid(1.0, 1.0, 0.5, 90.0, 5.0, 50.0)
    assert t.eta_pfa() > trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0).eta_pfa()
    y, _z = t.dense()
    assert np.all(np.diff(y) >= -1e-12)


def test_sawtooth_asymmetric_mirror():
    saw = sawtooth(1.0, 1.0)
    mir = saw.mirror()
    assert mir.eta_pfa() == pytest.approx(saw.eta_pfa(), rel=1e-9)
    y, z = saw.dense()
    ym, zm = mir.dense()
    probe = 0.2 * saw.lod
    assert np.interp(probe, y, z) != pytest.approx(
        np.interp(probe, ym, zm), abs=1e-3)      # genuinely different curve
    # mirror twice == identity (sampled)
    y2, z2 = mir.mirror().dense()
    assert np.interp(probe, y2, z2) == pytest.approx(
        np.interp(probe, y, z), abs=1e-6)


def test_fourier_k1_matches_sinusoid_family():
    fo = fourier([0.5], 1.0, gap_nm=50.0)
    assert fo.hod == pytest.approx(1.0, rel=1e-4)
    assert fo.eta_pfa() == pytest.approx(sinusoid(1.0, 1.0).eta_pfa(), rel=1e-3)


def test_fourier_gauge_and_cutoffs():
    with pytest.raises(ValueError):
        fourier([(0.3, 0.5)], 1.0)               # phi_1 != 0
    with pytest.raises(ValueError):
        fourier([0.1] * 6, 1.0)                  # K > 5
    with pytest.raises(ValueError):
        fourier([0.1] * 5, 0.5, gap_nm=50.0)     # lam/K < 10 nm


# --- adaptive sampling ---------------------------------------------------------
def test_corner_refinement_spacing():
    t = trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0)
    y, z, lc = pm.sample_profile(t, ny=8, gap_nm=50.0)
    seg = np.sqrt(np.diff(y) ** 2 + np.diff(z) ** 2)
    r_g = 5.0 / 50.0
    # elements inside fillet regions (|z| near h/2, curvature zone) must be
    # <= r/4; identify them as the shortest-spacing population
    assert seg.min() <= r_g / 4 + 1e-9
    # every arc contributes >= ELEMS_PER_R elements: 4 fillets * 4 = 16 short
    assert int(np.sum(seg <= r_g / 4 + 1e-9)) >= 4 * pm.ELEMS_PER_R
    # flats stay at the coarse base spacing (no useless refinement)
    assert seg.max() >= 0.8 * (t.lod / 8)


def test_sliver_merge_kills_degenerate_segments():
    # the 2026-07-18 F4 incident: duty 0.7 leaves a 0.73 nm residual
    # straight between fillet tangents; sampled as its own element it
    # produced degenerate panels and a >10x scuff slowdown (FIPPI
    # irregularities). The merge pass must remove it at epr=2.
    t = trapezoid(1.0, 1.0, 0.7, 85.0, 5.0, 50.0)
    y, z, _lc = pm.sample_profile(t, ny=8, elems_per_r=2, gap_nm=50.0)
    seg_nm = np.sqrt(np.diff(y) ** 2 + np.diff(z) ** 2) * 50.0
    eps_nm = 0.5 * pm.MIN_FEATURE_NM / 2         # merge floor at epr=2
    assert seg_nm.min() >= eps_nm
    assert y[0] == 0.0 and y[-1] == pytest.approx(t.lod)  # endpoints kept
    # profiles WITHOUT slivers are untouched by the merge (F2/F3 landed
    # rows must stay reproducible)
    for f in (0.3, 0.5):
        tt = trapezoid(1.0, 1.0, f, 85.0, 5.0, 50.0)
        yy, zz, _ = pm.sample_profile(tt, ny=8, elems_per_r=2, gap_nm=50.0)
        ss = np.sqrt(np.diff(yy) ** 2 + np.diff(zz) ** 2) * 50.0
        assert ss.min() >= eps_nm


def test_sample_endpoints_and_lc():
    t = trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0)
    y, z, lc = pm.sample_profile(t, ny=8, gap_nm=50.0)
    assert y[0] == 0.0 and y[-1] == pytest.approx(t.lod)
    assert len(lc) == len(y) and np.all(lc > 0)


def test_smooth_profile_adaptive_density():
    fo = fourier([0.5], 1.0, gap_nm=50.0)
    y, z, lc = pm.sample_profile(fo, ny=8, gap_nm=50.0)
    assert len(y) - 1 >= 8                        # at least the ny base
    crest = np.abs(np.interp(0.5 * (y[1:] + y[:-1]), *fo.dense())) > 0.4
    seg = np.sqrt(np.diff(y) ** 2 + np.diff(z) ** 2)
    assert seg[crest].mean() < seg[~crest].mean()  # refined where curved


# --- geo generation + budget ---------------------------------------------------
def test_spline_geo_structure_and_budget():
    t = trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0)
    txt, meta = pm.profile_geo(t, 50, nwave=2, ny=8)
    assert meta["path"] == "spline" and meta["within_budget"]
    assert f"Spline(1)={{1:{meta['n_pts']}}};" in txt
    assert txt.count("Point(") == meta["n_pts"]
    assert "Extrude {Lx,0,0}{ Line{1}; Layers{Nx}; }" in txt
    assert "np.float64" not in txt                # the sphereplate !r trap
    assert meta["panels_corr_est"] == 2 * pm.NX * meta["n_elem_corr"]
    assert meta["panels_total_est"] <= pm.PANEL_CAP_TOTAL
    # two periods tiled: y must span [0, 2*lod*d] micron
    d = 50 / 1000.0
    last_pt = txt.split("Point(")[-1]
    assert float(last_pt.split(",")[1]) == pytest.approx(2 * t.lod * d)


def test_budget_flags_oversized_mesh():
    t = trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0)
    _txt, meta = pm.profile_geo(t, 50, nwave=2, ny=64)
    assert not meta["within_budget"]


# --- gates ---------------------------------------------------------------------
def test_g_sin_check():
    ok, det = pm.g_sin_check(2.218)
    assert ok and det["dev"] == pytest.approx(0.0)
    ok, _ = pm.g_sin_check(2.218 * 1.04)
    assert ok
    ok, det = pm.g_sin_check(2.218 * 1.2)
    assert not ok and det["gate"] == "G-sin"


def test_g_pfa_check():
    t = trapezoid(1.0, 1.0, 0.5, 85.0, 5.0, 50.0)
    ok, det = pm.g_pfa_check(t, 0.95 * t.eta_pfa())
    assert ok and det["ratio"] < 1.0
    ok, _ = pm.g_pfa_check(t, 1.5 * t.eta_pfa())   # above the 1.3x band
    assert not ok
    ok, _ = pm.g_pfa_check(t, -1.0)                # sign flip is never ok
    assert not ok


def test_g9_check():
    ok, det = pm.g9_check(1.54, 1.55)
    assert ok and det["dev"] < 0.01
    ok, _ = pm.g9_check(1.54, 1.90)
    assert not ok


def test_count_msh_triangles():
    msh = ("$MeshFormat\n2.2 0 8\n$EndMeshFormat\n$Elements\n3\n"
           "1 2 2 0 1 1 2 3\n2 2 2 0 1 2 3 4\n3 1 2 0 1 1 2\n"
           "$EndElements\n")
    assert pm.count_msh_triangles(msh) == 2
