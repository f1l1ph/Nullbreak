"""Fast checks on the promoted Ir eps(i xi) reference (t1_ir_eps_ixi)."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from t1_ir_eps_ixi import (  # noqa: E402
    XI_C, build, eps_ir_fit, eps_ir_kk, scuff_material_block)
from t1_au_eps_ixi import eps_au_fit  # noqa: E402


def test_fit_static_limit_is_metallic():
    # Drude divergence at low xi: eps(i 1e13) huge, decreasing in xi
    xi = np.array([1e13, 1e14, 1e15, 1e16, 1e17])
    e = eps_ir_fit(xi)
    assert e[0] > 1e4
    assert np.all(np.diff(e) < 0)


def test_fit_tends_to_one():
    assert 0 < eps_ir_fit(np.array([1e20]))[0] - 1 < 1e-3


def test_fit_matches_kk_at_xic():
    grid, eps2, tail, _ = build("A")
    kk = eps_ir_kk(np.array([XI_C]), grid=grid, eps2=eps2, tail=tail)[0]
    assert abs(eps_ir_fit(np.array([XI_C]))[0] / kk - 1) < 0.006


def test_spine_b_within_band_at_xic():
    gA, e2A, tA, _ = build("A")
    gB, e2B, tB, _ = build("B")
    a = eps_ir_kk(np.array([XI_C]), grid=gA, eps2=e2A, tail=tA)[0]
    b = eps_ir_kk(np.array([XI_C]), grid=gB, eps2=e2B, tail=tB)[0]
    assert abs(b / a - 1) < 0.10


def test_ir_beats_au_below_crossing_only():
    # Ir dominates corrected Au in [~8.5e14, ~2.2e16] rad/s and loses above
    assert eps_ir_fit(np.array([3e15]))[0] > eps_au_fit(np.array([3e15]))[0]
    assert eps_ir_fit(np.array([1e16]))[0] > eps_au_fit(np.array([1e16]))[0]
    assert eps_ir_fit(np.array([3e16]))[0] < eps_au_fit(np.array([3e16]))[0]


def test_scuff_block_shape():
    blk = scuff_material_block()
    assert blk.startswith("MATERIAL IRIDIUM")
    assert blk.rstrip().endswith("ENDMATERIAL")
    assert "Eps(w)" in blk


def test_material_blocks_registration_pinned():
    # Palette ruling 2026-08-19: the registered block must be the VERBATIM
    # generator output, so a --fit refresh cannot silently diverge from it.
    from run_t1_sweep import MATERIAL_BLOCKS, MATERIAL_NAMES
    assert MATERIAL_BLOCKS["Ir"] == scuff_material_block()
    assert MATERIAL_NAMES["Ir"] == "Iridium"


def test_sphereplate_eps_ixi_matches_fit():
    # EPS_IXI is gated by `mat in MATERIAL_BLOCKS`, so every MATERIAL_BLOCKS
    # key needs a matching entry; pin it to the model of record (block
    # constants are 6 s.f., hence the loose-ish tolerance).
    from run_t1_sphereplate import EPS_IXI
    xi = np.geomspace(1e13, 1e18, 60)
    assert np.max(np.abs(EPS_IXI["Ir"](xi) / eps_ir_fit(xi) - 1)) < 1e-4


def test_lifshitz_ref_eps_matches_fit():
    from lifshitz_ref import EPS
    xi = np.geomspace(1e13, 1e18, 60)
    assert np.max(np.abs(EPS["Ir"](xi) / eps_ir_fit(xi) - 1)) < 1e-4
