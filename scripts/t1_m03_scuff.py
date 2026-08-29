#!/usr/bin/env python3
"""M-03 (Q-20): N8 0.7 nm Ir floor cell in scuff-cas3D.

Pre-registered in docs/t1-m03-scuff-prereg.md (FROZEN 2026-08-25) — do not
edit the predictions there after this runs. Protocol = sweep-001 legacy
(2D lattice, MESH_N=4, BZI CC-9, GL-10 xi on [0, 6/gap_um]) per the T1-28
verdict; MATERIAL blocks are comment-stripped (T1-ML retry root cause:
full-line '#' comment inside a MATERIAL block -> scuffgeo syntax error).

Rows (abort-on-QC-fail, cheapest first):
  R1 flat_pec_0p7   R2 flat_au_50   R3 flat_ir_0p7
  R4 film_ir_0p7_n4 R5 film_ir_0p7_n6

Run:   python scripts/t1_m03_scuff.py --go
Check: python scripts/t1_m03_scuff.py --dry-run   (no Docker)
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

from run_t1_sweep import (HBAR, C, UM, MATERIAL_BLOCKS, MATERIAL_NAMES,   # noqa: E402
                          SCUFF_IMAGE, plate_geo)
import run_t1_sweep as s1                                                 # noqa: E402
import t1_xi_rule as xr                                                   # noqa: E402
from run_feasibility_batch import container_busy                          # noqa: E402

PREREG_CALC = REPO / "data" / "artifacts" / "t1_m03_prereg_calc.json"
OUT = REPO / "data" / "artifacts" / "m03" / "t1_m03_scuff.json"
FAIL_DIR = REPO / "data" / "t1_surrogate" / "m03-failures"
PIDFILE = REPO / "data" / "t1_surrogate" / "t1-m03.pid"
T_STAR_NM = 0.5202843282806653
BZI_ORDER, N_XI = 9, 10

# frozen predictions (docs/t1-m03-scuff-prereg.md §3)
PREREG = {
    "flat_pec_0p7": {"E_ref": -1.263555e0, "pred": 1.0317, "ci": [0.9285, 1.1348]},
    "flat_au_50":   {"E_ref": -1.232487e-6, "pred": 1.0605, "ci": [0.9545, 1.1666]},
    "flat_ir_0p7":  {"E_ref": -2.777127e-2, "pred": 0.9598, "ci": [0.8638, 1.0558]},
    "film_ir_0p7_n4": {"E_ref": -1.883971e-2, "pred": 0.9767, "ci": [0.8790, 1.0744]},
    "film_ir_0p7_n6": {"E_ref": -1.883971e-2, "pred": 0.9767, "ci": None},
    "phi": {"pred": 0.6903, "ci": [0.6213, 0.7594]},
    "mesh_drift_ci": [0.90, 1.10],
    # A/B diagnostic (Au film t=25nm, gap 50nm; E_ref TMM dense):
    "ab_film_variant_A": {"E_ref": -1.160394e-6, "pred": 1.0620,
                          "ci": [0.9558, 1.1682]},
    "ab_film_variant_B": {"E_ref": -1.160394e-6, "pred": 1.0620,
                          "ci": [0.9558, 1.1682]},
    # v2 amendment (GL-32 xi; docs/t1-m03-scuff-prereg.md section 6):
    "flat_ir_0p7_gl32": {"E_ref": -2.777127e-2, "pred": 0.9631,
                         "ci": [0.8668, 1.0594]},
    "film_ir_0p7_n4_gl32": {"E_ref": -1.883971e-2, "pred": 0.9790,
                            "ci": [0.8811, 1.0768]},
    "film_ir_0p7_n6_gl32": {"E_ref": -1.883971e-2, "pred": 0.9790, "ci": None},
    # v3 corrected set (Q-33, docs/t1-m03-scuff-corrected-design.md; frozen
    # from scripts/t1_m03_corrected_calc.py ->
    # data/artifacts/m03_scuff_corrected/prereg_calc.json). GL-32 xi. Film
    # rows graded against the SCUFF-reference-state energy E_int + 2*E_self
    # (FIX 1); the far row exists so delta_v3 = E(0.7) - E(7.0) cancels the
    # self terms exactly (FIX 2) and phi becomes directly measurable.
    "flat_ir_0p7_v3": {"E_ref": -2.777127e-2, "pred": 1.0163,
                       "ci": [0.9147, 1.1179]},
    "film_ir_0p7_n4_v3": {"E_ref": -1.2007471e-1, "pred": 0.9771,
                          "ci": [0.8794, 1.0748]},
    "film_ir_far7_n4_v3": {"E_ref": -1.0127930e-1, "pred": 0.9876,
                           "ci": None},
    "film_ir_0p7_n6_v3": {"E_ref": -1.2007471e-1, "pred": 0.9771, "ci": None},
    "flat_ir_0p7_v3_cc11": {"E_ref": -2.777127e-2, "pred": 0.9984,
                            "ci": None},
    "flat_ir_0p7_v3_cc13": {"E_ref": -2.777127e-2, "pred": 0.9933,
                            "ci": None},
    "delta_v3": {"dE_ref": -1.8795415e-2, "pred": 0.9205,
                 "ci": [0.8285, 1.0126]},
    "phi_v3": {"pred": 0.6130, "ci": [0.5517, 0.6743], "phi_tmm": 0.6768},
    "bz_trend_v3": {"cc11_over_cc9": 0.9824, "cc13_over_cc9": 0.9774},
    # v4 corrected set (Q-67 protocol fix; scripts/t1_m03_v4_calc.py ->
    # data/artifacts/m03_scuff_v4/prereg_calc.json). FIX 1 + FIX 2 from v3
    # are unchanged; what changes is the xi NODE PLACEMENT: material-weighted
    # GL-10 (t1_xi_rule, rule="auto"), which keeps the PEC control on the
    # legacy grid bit-for-bit and moves every Ir row onto iridium's own
    # xi-weight. The far film row shares the near row's grid exactly, so the
    # slab self-energies still cancel in delta_v4.
    "flat_pec_0p7_v4": {"E_ref": -1.263555e0, "pred": 1.0317,
                        "ci": [0.9286, 1.1349]},
    "flat_ir_0p7_v4": {"E_ref": -2.777127e-2, "pred": 1.0374,
                       "ci": [0.9337, 1.1411]},
    "film_ir_far7_n4_v4": {"E_ref": -1.0127930e-1, "pred": 0.9966,
                           "ci": [0.8969, 1.0963]},
    "film_ir_0p7_n4_v4": {"E_ref": -1.2007471e-1, "pred": 0.9836,
                          "ci": [0.8853, 1.0820]},
    "film_ir_0p7_n6_v4": {"E_ref": -1.2007471e-1, "pred": 0.9836, "ci": None},
    "flat_ir_0p7_v4_cc11": {"E_ref": -2.777127e-2, "pred": 1.0108,
                            "ci": None},
    "flat_ir_0p7_v4_cc13": {"E_ref": -2.777127e-2, "pred": 1.0011,
                            "ci": None},
    "delta_v4": {"dE_ref": -1.8795415e-2, "pred": 0.9138,
                 "ci": [0.8224, 1.0052]},
    "phi_v4": {"pred": 0.5962, "ci": [0.5365, 0.6558], "phi_tmm": 0.6768},
    "bz_trend_v4": {"cc11_over_cc9": 0.9744, "cc13_over_cc9": 0.9650},
}

# v3 dispatch window (Q-29 schedule): S1-C3 2026-08-27 + S1-B through
# 2026-09-05 own the container; Q-32's queue ruling is "after both complete".
V3_NOT_BEFORE = "2026-09-06"

# name, material, gap_nm, film, mesh_n, timeout_s, aborting_qc, opts
ROW_SETS = {
    "v1": [
        ("flat_pec_0p7", "PEC", 0.7, False, 4, 3600, True, {}),
        ("flat_au_50", "Au", 50.0, False, 4, 3600, True, {}),
        ("flat_ir_0p7", "Ir", 0.7, False, 4, 3600, False, {}),
        ("film_ir_0p7_n4", "Ir", 0.7, True, 4, 7200, False, {}),
        ("film_ir_0p7_n6", "Ir", 0.7, True, 6, 14400, False, {}),
    ],
    # REGIONS-order diagnostic at a benign scale (Au films t=25nm, gap 50nm):
    # exactly one variant should land at pred 1.0620; the other is the
    # materials-inverted stack (expected ~2x: two 25nm Au-Au gaps).
    "ab": [
        ("ab_film_variant_A", "Au", 50.0, True, 4, 3600, False,
         {"variant": "A", "film_t_nm": 25.0}),
        ("ab_film_variant_B", "Au", 50.0, True, 4, 3600, False,
         {"variant": "B", "film_t_nm": 25.0}),
    ],
    # v2 (prereg amendment, GL-32 xi): variant filled from the A/B winner
    "v2": [
        ("flat_ir_0p7_gl32", "Ir", 0.7, False, 4, 10800, False, {"xi_n": 32}),
        ("film_ir_0p7_n4_gl32", "Ir", 0.7, True, 4, 21600, False, {"xi_n": 32}),
        ("film_ir_0p7_n6_gl32", "Ir", 0.7, True, 6, 43200, False, {"xi_n": 32}),
    ],
    # v3 (Q-32/Q-33 corrected run): GL-32 everywhere; far film row shares the
    # NEAR row's period (L = 1.4 nm) and xi grid so self terms cancel in the
    # difference; flat row aborts the set if outside its CI; CC-11/13 trend
    # rows are informational (largest surviving systematic, Q-19/Q-28 rank 3).
    "v3": [
        ("flat_ir_0p7_v3", "Ir", 0.7, False, 4, 10800, True, {"xi_n": 32}),
        ("film_ir_far7_n4_v3", "Ir", 7.0, True, 4, 21600, False,
         {"xi_n": 32, "period_um": 0.0014, "xi_max": 6.0 / 0.0007}),
        ("film_ir_0p7_n4_v3", "Ir", 0.7, True, 4, 21600, False, {"xi_n": 32}),
        ("film_ir_0p7_n6_v3", "Ir", 0.7, True, 6, 43200, False, {"xi_n": 32}),
        ("flat_ir_0p7_v3_cc11", "Ir", 0.7, False, 4, 21600, False,
         {"xi_n": 32, "bzi_order": 11}),
        ("flat_ir_0p7_v3_cc13", "Ir", 0.7, False, 4, 21600, False,
         {"xi_n": 32, "bzi_order": 13}),
    ],
    # v4 (Q-67 corrected run). Same rows as v3 plus the PEC control, but the
    # xi rule is chosen per material by t1_xi_rule (rule="auto"):
    #   flat_pec_0p7_v4  -> LEGACY GL-10, byte-identical container input to
    #                       the M-03 row of record (free regression check)
    #   every Ir row     -> material-weighted GL-10 (guard refuses legacy)
    # n_xi drops 32 -> 10 vs v3: the material rule is flat in n (0.9976 vs
    # 0.9785 for legacy GL-32 against the CC-9 Ir integrand), so the whole
    # set costs ~0.31x the container time of v3.
    "v4": [
        ("flat_pec_0p7_v4", "PEC", 0.7, False, 4, 3600, True,
         {"xi_rule": "auto"}),
        ("flat_ir_0p7_v4", "Ir", 0.7, False, 4, 7200, True,
         {"xi_rule": "auto"}),
        ("film_ir_far7_n4_v4", "Ir", 7.0, True, 4, 14400, False,
         {"xi_rule": "auto", "period_um": 0.0014,
          "xi_max": 6.0 / 0.0007, "weight_gap_nm": 0.7}),
        ("film_ir_0p7_n4_v4", "Ir", 0.7, True, 4, 14400, False,
         {"xi_rule": "auto"}),
        ("film_ir_0p7_n6_v4", "Ir", 0.7, True, 6, 28800, False,
         {"xi_rule": "auto"}),
        ("flat_ir_0p7_v4_cc11", "Ir", 0.7, False, 4, 14400, False,
         {"xi_rule": "auto", "bzi_order": 11}),
        ("flat_ir_0p7_v4_cc13", "Ir", 0.7, False, 4, 14400, False,
         {"xi_rule": "auto", "bzi_order": 13}),
    ],
}
OUT_BY_SET = {"v3": REPO / "data" / "artifacts" / "m03_scuff_corrected"
                     / "t1_m03_scuff_v3.json",
              "v4": REPO / "data" / "artifacts" / "m03_scuff_v4"
                     / "t1_m03_scuff_v4.json"}
ROWS = ROW_SETS["v1"]


def strip_comments(block: str) -> str:
    """Sanitize a MATERIAL block for scuff's parser: remove ALL '#' comments
    AND put one ';'-statement per line (the Ir block packs two assignments
    per line -> 'junk at end of line'; T1-ML/M-03 root causes)."""
    lines = []
    for ln in block.splitlines():
        core = ln.split("#", 1)[0].strip()
        if not core:
            continue
        if ";" in core:
            for stmt in core.split(";"):
                if stmt.strip():
                    lines.append("    " + stmt.strip() + ";")
        else:
            lines.append(core)
    return "\n".join(lines)


def scuffgeo(material: str, period_um: float, gap_um: float,
             film_t_um: float | None, variant: str = "A") -> str:
    lattice = (f"LATTICE\n\tVECTOR {period_um!r} 0.0\n"
               f"\tVECTOR 0.0 {period_um!r}\nENDLATTICE\n")
    if material == "PEC":
        assert film_t_um is None
        return lattice + (
            "OBJECT LowerPlate\n\tMESHFILE plate.msh\nENDOBJECT\n"
            f"OBJECT UpperPlate\n\tMESHFILE plate.msh\n"
            f"\tDISPLACED 0 0 {gap_um!r}\nENDOBJECT\n")
    name = MATERIAL_NAMES[material]
    mat = strip_comments(MATERIAL_BLOCKS[material])
    if film_t_um is None:
        return lattice + mat + f"""
REGION UpperSlab MATERIAL {name}
REGION Gap       MATERIAL Vacuum
REGION LowerSlab MATERIAL {name}
SURFACE LowerSurface
\tMESHFILE plate.msh
\tREGIONS LowerSlab Gap
ENDOBJECT
SURFACE UpperSurface
\tMESHFILE plate.msh
\tREGIONS UpperSlab Gap
\tDISPLACED 0 0 {gap_um!r}
ENDOBJECT
"""
    return lattice + mat + f"""
REGION Below     MATERIAL Vacuum
REGION LowerFilm MATERIAL {name}
REGION Gap       MATERIAL Vacuum
REGION UpperFilm MATERIAL {name}
REGION Above     MATERIAL Vacuum
SURFACE LowerBottom
\tMESHFILE plate.msh
\tREGIONS {'LowerFilm Below' if variant == 'A' else 'Below LowerFilm'}
\tDISPLACED 0 0 {-float(film_t_um)!r}
ENDOBJECT
SURFACE LowerTop
\tMESHFILE plate.msh
\tREGIONS LowerFilm Gap
ENDOBJECT
SURFACE UpperBottom
\tMESHFILE plate.msh
\tREGIONS UpperFilm Gap
\tDISPLACED 0 0 {gap_um!r}
ENDOBJECT
SURFACE UpperTop
\tMESHFILE plate.msh
\tREGIONS {'UpperFilm Above' if variant == 'A' else 'Above UpperFilm'}
\tDISPLACED 0 0 {float(gap_um + film_t_um)!r}
ENDOBJECT
"""


def any_live_pidfile():
    """Stricter than container_busy(): ANY live pid in data/t1_surrogate/
    (the S1/Octave harness pidfiles don't match container_busy's cmdline
    patterns; the v3 window opens only after S1-C3 + S1-B, Q-29)."""
    for p in sorted(PIDFILE.parent.glob("*.pid")):
        try:
            pid = int(p.read_text().strip())
            if pid != os.getpid() and Path(f"/proc/{pid}").exists():
                return p.name, pid
        except (FileNotFoundError, ValueError):
            continue
    return None


def save_failure_log(wd: Path, name: str) -> Path:
    txt = ""
    for f in ("log", "scuff.stdout"):
        p = wd / f
        if p.exists():
            txt += f"===== {f} =====\n" + p.read_text()
    if not txt:
        txt = "(no log files — container exited before writing any)\n"
    FAIL_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    dst = FAIL_DIR / f"{name}-{ts}.log"
    dst.write_text(txt)
    return dst


def build_grid(name, material, gap_nm, film, xi_n=N_XI, film_t_nm=T_STAR_NM,
               xi_max=None, xi_rule="legacy", weight_gap_nm=None,
               guard=True, **_ignored):
    """The row's xi grid + its pre-flight guard (Q-67 fix (a) and (b)).

    xi_rule="legacy" reproduces the inherited GL-n on [0, 6/gap_um] bit for
    bit; "auto" keeps that grid only if the guard passes on it (PEC does),
    otherwise places the nodes by the material's own xi-weight."""
    gap_um = gap_nm / 1000.0
    if xi_max is None:
        xi_max = 6.0 / gap_um
    return xr.build(material, gap_um, xi_n, xi_max_scuff=xi_max,
                    rule=xi_rule,
                    film_t_um=(film_t_nm / 1000.0) if film else None,
                    weight_gap_um=(None if weight_gap_nm is None
                                   else weight_gap_nm / 1000.0),
                    with_guard=guard, label=name)


def run_row(name, material, gap_nm, film, mesh_n, timeout,
            xi_n=N_XI, variant="A", film_t_nm=T_STAR_NM,
            period_um=None, xi_max=None, bzi_order=None,
            xi_rule="legacy", weight_gap_nm=None, guard=True):
    gap_um = gap_nm / 1000.0
    if period_um is None:
        period_um = 2.0 * gap_um
    film_t_um = film_t_nm / 1000.0 if film else None
    if xi_max is None:
        xi_max = 6.0 / gap_um
    if bzi_order is None:
        bzi_order = BZI_ORDER
    grid = build_grid(name, material, gap_nm, film, xi_n, film_t_nm, xi_max,
                      xi_rule, weight_gap_nm, guard)
    xi, w = grid["xi"], grid["w"]
    gd = grid.get("guard")
    if guard and gd is not None and not gd["ok"]:
        raise RuntimeError(
            f"{name}: PRE-FLIGHT GUARD REFUSED this row before any container "
            f"time was spent (Q-67 protocol fix). Reasons: "
            + "; ".join(gd["reasons"]))

    geo = plate_geo(period_um).replace(f"N = {s1.MESH_N};", f"N = {mesh_n};")
    assert f"N = {mesh_n};" in geo
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        (wd / "plate.geo").write_text(geo)
        (wd / "plates.scuffgeo").write_text(
            scuffgeo(material, period_um, gap_um, film_t_um, variant))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        inner = (
            "set -e; "
            "gmsh -2 plate.geo -format msh2 -o plate.msh >>log 2>&1; "
            "TV=''; test -x /usr/bin/time && TV='/usr/bin/time -v'; "
            "$TV scuff-cas3D --geometry plates.scuffgeo --Energy "
            f"--XiFile xi.dat --BZIMethod CC --BZIOrder {bzi_order} "
            "--FileBase run >>log 2>&1")
        cid = wd / "cid"
        try:
            subprocess.run(["docker", "run", "--rm", f"--cidfile={cid}",
                            "-v", f"{wd}:/work", "-w", "/work",
                            SCUFF_IMAGE, "bash", "-lc", inner],
                           check=True, timeout=timeout)
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError,
                KeyboardInterrupt) as e:
            if cid.exists():
                subprocess.run(["docker", "kill", cid.read_text().strip()],
                               capture_output=True)
            dst = save_failure_log(wd, name)
            if isinstance(e, KeyboardInterrupt):
                raise
            raise RuntimeError(
                f"{name}: {type(e).__name__}; log saved to {dst}; tail:\n"
                + dst.read_text()[-800:]) from e
        log_txt = (wd / "log").read_text() if (wd / "log").exists() else ""
        mrss = re.search(r"Maximum resident set size \(kbytes\): (\d+)", log_txt)
        warn = log_txt.count("panel integration irregularities")
        integrand = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                integrand[float(p[1])] = float(p[2])
    if len(integrand) != xi_n:
        raise RuntimeError(f"{name}: expected {xi_n} xi points, got "
                           f"{len(integrand)}")
    vals = []
    for x in xi:
        key = min(integrand, key=lambda g: abs(g - x))
        if abs(key - x) / x > 1e-4:
            raise RuntimeError(f"{name}: no integrand for node {x}")
        vals.append(integrand[key])
    energy_cell = float(np.dot(w, vals))
    e_per_area = energy_cell / period_um ** 2 * (HBAR * C / UM ** 3)
    return {"energy_cell_scuff": energy_cell,
            "energy_per_area_J_m2": e_per_area,
            "xi_top_frac": abs(vals[-1]) / max(abs(v) for v in vals),
            "scuff_warnings": warn,
            "peak_rss_gb": round(int(mrss.group(1)) / 1e6, 3) if mrss else None,
            "wall_s": round(time.monotonic() - t0, 1),
            "protocol": {"period_um": period_um, "mesh_n": mesh_n,
                         "bzi_order": bzi_order, "n_xi": xi_n,
                         "regions_variant": variant,
                         "xi_max": xi_max, "film_t_um": film_t_um,
                         "xi_rule": grid["rule_used"],
                         "weight_gap_nm": weight_gap_nm,
                         "xi_nodes_scuff": [float(x) for x in xi],
                         "guard": gd,
                         "lattice": "2D", "image": SCUFF_IMAGE}}


def preflight(rows_spec) -> int:
    """Q-67 fix (b): validate every row's xi rule BEFORE any container time.

    Seconds of CPU. A refusal here is the whole point: the M-03 run of
    2026-08-25 spent ~5 h of container time on rows this check rejects."""
    print("pre-flight xi-rule guard (no Docker):")
    ok, grids = True, {}
    for name, mat, gap, film, mesh_n, timeout, ab, opts in rows_spec:
        g = build_grid(name, mat, gap, film,
                       xi_n=opts.get("xi_n", N_XI),
                       film_t_nm=opts.get("film_t_nm", T_STAR_NM),
                       xi_max=opts.get("xi_max"),
                       xi_rule=opts.get("xi_rule", "legacy"),
                       weight_gap_nm=opts.get("weight_gap_nm"),
                       guard=True)
        grids[name] = g
        gd = g["guard"]
        ok &= bool(gd is None or gd["ok"])
        print(f"  {name:<22} rule={g['rule_used']:<9} "
              f"below={gd['weight_below_lowest_node']:.4f} "
              f"quad={gd['quad_factor_vs_dense_planar']:.5f} "
              f"xi_lo={gd['xi_lowest_eV']:.3f} eV "
              f"({gd['xi_lowest_scuff']:.2f} scuff)  "
              f"{'PASS' if gd['ok'] else 'REFUSE'}")
        for r in gd["reasons"]:
            print(f"      -> {r}")
    # FIX-2 precondition: the two-gap pair must share the grid exactly
    for near, far in (("film_ir_0p7_n4_v3", "film_ir_far7_n4_v3"),
                      ("film_ir_0p7_n4_v4", "film_ir_far7_n4_v4")):
        if {near, far} <= grids.keys():
            same = (np.array_equal(grids[near]["xi"], grids[far]["xi"])
                    and np.array_equal(grids[near]["w"], grids[far]["w"]))
            ok &= bool(same)
            print(f"  two-gap pair shares the xi grid exactly: "
                  f"{'YES' if same else 'NO — self terms will NOT cancel'}")
    print(f"pre-flight: {'ALL ROWS OK' if ok else 'REFUSED — fix the rule'}")
    return 0 if ok else 1


def dry_run(rows_spec) -> int:
    print("M-03 rows (2D lattice, comment-stripped MATERIAL blocks):")
    for name, mat, gap, film, mesh_n, timeout, ab, opts in rows_spec:
        p = PREREG[name]
        geo = scuffgeo(mat, opts.get("period_um", 2.0 * gap / 1000.0),
                       gap / 1000.0,
                       opts.get("film_t_nm", T_STAR_NM) / 1000.0 if film
                       else None, opts.get("variant", "A"))
        n_surf = geo.count("SURFACE ") + geo.count("OBJECT ") // 1
        print(f"  {name:<15} {mat:<3} gap={gap}nm mesh_n={mesh_n} "
              f"timeout={timeout}s abort_qc={ab} pred={p['pred']} ci={p['ci']} "
              f"opts={opts} "
              f"surfaces/objects={geo.count('MESHFILE')} "
              f"lattice_vectors={geo.count('VECTOR')}")
        assert geo.count("VECTOR") == 2, "2D lattice required (T1-28)"
        assert "#" not in geo, "comments must be stripped (T1-ML)"
    if PREREG_CALC.exists():
        calc = json.loads(PREREG_CALC.read_text())
        for name in ("flat_pec_0p7", "flat_au_50", "flat_ir_0p7"):
            key = {"flat_pec_0p7": "flat_pec_0p7", "flat_au_50": "flat_au_50",
                   "flat_ir_0p7": "flat_ir_0p7"}[name]
            assert abs(calc["rows"][key]["E_ref_J_m2"] - PREREG[name]["E_ref"]) \
                / abs(PREREG[name]["E_ref"]) < 1e-4, f"E_ref mismatch {name}"
        print("  E_ref values match t1_m03_prereg_calc.json")
    busy = container_busy()
    print(f"  container: {'BUSY ' + str(busy) if busy else 'free'}")
    print(f"  prereg: docs/t1-m03-scuff-prereg.md (P1-P6 frozen)")
    return 0


def grade(rows: dict) -> dict:
    g = {}
    for name in rows:
        p = PREREG[name]
        ratio = rows[name]["energy_per_area_J_m2"] / p["E_ref"]
        # G3 is a LEGACY-RULE gate: it asks whether the top of a
        # [0, 6c/s] grid is deep enough in the tail.  Under the
        # material-weighted rule the highest node is the 98.7 % weight
        # quantile by construction, so the diagnostic sits ~5e-3 and the
        # 1e-3 threshold is meaningless (Q-67 fix; the CPU-side
        # weight_above_highest_node in the guard replaces it).
        rule = rows[name].get("protocol", {}).get("xi_rule", "legacy")
        gd = rows[name].get("protocol", {}).get("guard")
        thr = 1e-3 if rule == "legacy" else 2e-2
        g3 = bool(rows[name]["xi_top_frac"] < thr)
        if rule != "legacy" and gd is not None:
            g3 = g3 and bool(gd["weight_above_highest_node"]
                             <= xr.MAX_WEIGHT_ABOVE)
        g[name] = {"ratio_vs_ref": ratio,
                   "ci_hit": (None if p["ci"] is None else
                              bool(p["ci"][0] <= ratio <= p["ci"][1])),
                   "g3_ok": g3, "g3_threshold": thr, "xi_rule": rule,
                   "guard_ok": (None if gd is None else gd["ok"]),
                   "warnings": rows[name]["scuff_warnings"]}
    for tag, num, den in (("phi", "film_ir_0p7_n4", "flat_ir_0p7"),
                          ("phi_gl32", "film_ir_0p7_n4_gl32", "flat_ir_0p7_gl32")):
        if num in rows and den in rows:
            phi = (rows[num]["energy_per_area_J_m2"]
                   / rows[den]["energy_per_area_J_m2"])
            lo, hi = PREREG["phi"]["ci"]
            g[tag] = {"value": phi, "pred": PREREG["phi"]["pred"],
                      "ci_hit": bool(lo <= phi <= hi)}
    for tag, num, den in (("mesh_drift", "film_ir_0p7_n6", "film_ir_0p7_n4"),
                          ("mesh_drift_gl32", "film_ir_0p7_n6_gl32",
                           "film_ir_0p7_n4_gl32"),
                          ("mesh_drift_v3", "film_ir_0p7_n6_v3",
                           "film_ir_0p7_n4_v3"),
                          ("mesh_drift_v4", "film_ir_0p7_n6_v4",
                           "film_ir_0p7_n4_v4")):
        if num in rows and den in rows:
            drift = (rows[num]["energy_per_area_J_m2"]
                     / rows[den]["energy_per_area_J_m2"])
            lo, hi = PREREG["mesh_drift_ci"]
            g[tag] = {"value": drift, "ci_hit": bool(lo <= drift <= hi)}
    # v3/v4 FIX-2 observables: gap-differenced film energy (self terms cancel
    # exactly because the far row shares the near row's xi grid) and the
    # directly-measured phi
    for v, near, far, flat in (("v3", "film_ir_0p7_n4_v3",
                                "film_ir_far7_n4_v3", "flat_ir_0p7_v3"),
                               ("v4", "film_ir_0p7_n4_v4",
                                "film_ir_far7_n4_v4", "flat_ir_0p7_v4")):
        if {near, far} <= rows.keys():
            d_e = (rows[near]["energy_per_area_J_m2"]
                   - rows[far]["energy_per_area_J_m2"])
            p = PREREG[f"delta_{v}"]
            ratio = d_e / p["dE_ref"]
            g[f"delta_{v}"] = {"dE_J_m2": d_e, "ratio_vs_ref": ratio,
                               "pred": p["pred"],
                               "ci_hit": bool(p["ci"][0] <= ratio
                                              <= p["ci"][1]),
                               "grids_identical": _same_grid(rows, near, far)}
            if flat in rows:
                phi = d_e / rows[flat]["energy_per_area_J_m2"]
                p = PREREG[f"phi_{v}"]
                g[f"phi_{v}"] = {"value": phi, "pred": p["pred"],
                                 "phi_tmm": p["phi_tmm"],
                                 "ci_hit": bool(p["ci"][0] <= phi
                                                <= p["ci"][1])}
        # BZ-order trend on the flat row (informational, non-blocking)
        if flat in rows:
            for tag, key in (("cc11_over_cc9", f"{flat}_cc11"),
                             ("cc13_over_cc9", f"{flat}_cc13")):
                if key in rows:
                    g.setdefault(f"bz_trend_{v}", {})[tag] = {
                        "value": (rows[key]["energy_per_area_J_m2"]
                                  / rows[flat]["energy_per_area_J_m2"]),
                        "pred": PREREG[f"bz_trend_{v}"][tag]}
    return g


def _same_grid(rows, a, b) -> bool | None:
    """FIX-2 precondition: the two gaps must have been integrated on the
    IDENTICAL xi grid, or the slab self-energies do not cancel."""
    na = rows[a].get("protocol", {}).get("xi_nodes_scuff")
    nb = rows[b].get("protocol", {}).get("xi_nodes_scuff")
    if na is None or nb is None:
        return None
    return na == nb


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--go", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--resume", action="store_true",
                    help="keep rows already in the output JSON, run the rest")
    ap.add_argument("--set", default="v1", choices=sorted(ROW_SETS),
                    help="row set to run")
    ap.add_argument("--variant", default=None, choices=["A", "B"],
                    help="film REGIONS variant override (v2 rows)")
    ap.add_argument("--force", action="store_true",
                    help="bypass the v3/v4 not-before/pidfile window gate")
    ap.add_argument("--preflight", action="store_true",
                    help="Q-67 xi-rule guard only: seconds of CPU, no Docker")
    args = ap.parse_args()
    rows_spec = ROW_SETS[args.set]
    if args.variant:
        rows_spec = [(n, m, gp, f, mn, to, ab,
                      {**o, **({"variant": args.variant} if f else {})})
                     for n, m, gp, f, mn, to, ab, o in rows_spec]
    if args.preflight:
        return preflight(rows_spec)
    if args.dry_run or not args.go:
        rc = dry_run(rows_spec)
        preflight(rows_spec)          # informational here; blocking under --go
        return rc

    busy = container_busy()
    if busy:
        raise SystemExit(f"container owned by pid {busy[0]} ({busy[1]})")
    # Q-67 fix (b): never spend container time on a row whose xi rule the
    # cheap guard already rejects.
    if preflight(rows_spec) != 0 and not args.force:
        raise SystemExit("pre-flight xi-rule guard refused a row; --force "
                         "overrides (and records the refusal in the artifact)")
    out_path = OUT_BY_SET.get(args.set, OUT)
    if args.set in ("v3", "v4") and not args.force:
        today = datetime.now(timezone.utc).date().isoformat()
        if today < V3_NOT_BEFORE:
            raise SystemExit(f"v3 window opens {V3_NOT_BEFORE} (after S1-C3 "
                             f"+ S1-B, Q-29 schedule); today {today}. "
                             "--force overrides.")
        live = any_live_pidfile()
        if live:
            raise SystemExit(f"live pidfile {live[0]} (pid {live[1]}) — "
                             "the box is owned; --force overrides.")
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    result = {"prereg": {"v3": "docs/t1-m03-scuff-corrected-design.md",
                         "v4": "data/research/agent_reports/theorist/"
                               "2026-08-30-q67-m03-protocol-fix.md"}.get(
                             args.set, "docs/t1-m03-scuff-prereg.md"),
              "t_star_nm": T_STAR_NM,
              "started": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    rows, aborted = {}, None
    if args.resume and out_path.exists():
        rows = json.loads(out_path.read_text()).get("rows", {})
        print(f"resume: keeping {sorted(rows)}", flush=True)
    try:
        for name, mat, gap, film, mesh_n, timeout, aborting, opts in rows_spec:
            if name in rows:
                continue
            r = run_row(name, mat, gap, film, mesh_n, timeout, **opts)
            rows[name] = r
            result.update({"rows": rows, "grades": grade(rows)})
            out_path.write_text(json.dumps(result, indent=2) + "\n")
            gr = result["grades"][name]
            print(f"{name}: E/A={r['energy_per_area_J_m2']:.6e} "
                  f"ratio={gr['ratio_vs_ref']:.4f} ci_hit={gr['ci_hit']} "
                  f"warn={r['scuff_warnings']} wall={r['wall_s']}s "
                  f"rss={r['peak_rss_gb']}GB", flush=True)
            if aborting and gr["ci_hit"] is False:
                aborted = f"{name} outside CI (aborting QC gate)"
                break
    finally:
        PIDFILE.unlink(missing_ok=True)
    result.update({"rows": rows, "grades": grade(rows), "aborted": aborted,
                   "finished": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    out_path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"\naborted: {aborted}")
    print(json.dumps(result["grades"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
