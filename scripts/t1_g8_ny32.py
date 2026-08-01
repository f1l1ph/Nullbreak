#!/usr/bin/env python3
"""T1-24: ny32 G8 ladder continuation on the run-001 CMA-ES champion.

Extends verify_winner's ny8->ny16 ladder (t1_cmaes.py) one tier further:
re-runs config_hash db34a8f080b2850f (params frozen in
data/t1_cmaes/run-001/winner_g8.json) at ny=32, epr=4 -- same
verify-tier corner resolution as the ny16 leg, so ny is the only
varying knob (T1-23 ruling's mandated follow-up, the sweep-004->005
precedent: a G8 FAIL gets one targeted finer-mesh confirm, not a
blocked pipeline).

No sweep has ever produced an Au/50nm/lod1 flat baseline at ny32 (or
run ANY trapezoid profile at ny32 -- unprecedented panel count for
this repo), so a flat32 baseline is measured first, same pattern as
verify_winner()'s "run one if missing."

PANEL_CAP_TOTAL=720 (foundry.profile_mesh) is exceeded at ny32 by BOTH
the flat baseline (768 panels) and the champion row (984 panels) -- the
cap was calibrated for the ny8/ny16 harness's RAM-safety needs and was
never sized for ny32 (sweep-005's own ny32 confirm used the older
run_t1_sweep2-style direct geo generator, which never had a panel-cap
gate at all -- see run_t1_sweep5.py). This script deliberately bypasses
that specific pre-Docker reject for these two rows (logged loudly),
matching the sweep-005 precedent that a single verify-tier row is not
the panel-budget gate's target.

Host safety: this box has OOM'd before at this same RAM+swap ceiling on
a comparable corner-mesh fineness (docs/t1-feasibility-batch.md "OOM
#1", 3.7 GB RAM + 4 GB swap = 7.7 GB total, exactly this host's
current capacity). The docker invocation caps container memory
(--memory/--memory-swap) so a blowup OOM-kills the CONTAINER, not the
host.

Run:  python scripts/t1_g8_ny32.py --go --out data/t1_cmaes/run-001
Check: python scripts/t1_g8_ny32.py --dry-run   (no Docker)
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
import run_t1_sweep2 as s2                                  # noqa: E402
from run_feasibility_batch import (                         # noqa: E402
    GAP_NM, LOD, MATERIAL, NWAVE, container_busy, find_flat)
from foundry import profile_mesh as pm                       # noqa: E402
from foundry.profile_mesh import sinusoid, trapezoid         # noqa: E402

NY = 32
EPR_VERIFY = 4          # same corner tier as the ny16 leg (t1_cmaes.EPR_VERIFY)
G8_TOL = 0.10
OUT_DIR_DEFAULT = REPO / "data" / "t1_cmaes" / "run-001"
PIDFILE = REPO / "data" / "t1_surrogate" / "t1-g8-ny32.pid"
# 12h cap either way (mirrors run_feasibility_batch.row_timeout's ceiling);
# ny32 cost projects 3.8-7.5h wall (docs/t1-sweep-005.md), well inside it.
TIMEOUT_S = 43200
# container memory ceiling: leaves ~400 MB host RAM headroom + ~1 GB swap
# headroom on this 3.7 GB RAM / 4 GB swap box (see module docstring).
DOCKER_MEM, DOCKER_MEMSWAP = "3300m", "7000m"


def _run_one_ny32(profile, physical_desc, workdir=None, timeout_s=TIMEOUT_S):
    """scuff-cas3D eval at NY/EPR_VERIFY, panel-budget gate INTENTIONALLY
    bypassed (see module docstring). Mirrors run_feasibility_batch.run_one_
    profile's Docker plumbing (cidfile kill-on-timeout, RSS instrumentation)
    with an added container memory cap.

    ``workdir``: if given, a PERSISTENT (not auto-deleted) host directory —
    lets a still-running or timed-out container's run.byXi/log be inspected
    for progress instead of vanishing with a tempdir on timeout."""
    d = GAP_NM / 1000.0
    lam = LOD * d
    lx = 2.0 * d
    corr_txt, meta = pm.profile_geo(profile, GAP_NM, NWAVE, NY,
                                    elems_per_r=EPR_VERIFY)
    if not meta["within_budget"]:
        print(f"  [{physical_desc}] panel budget EXCEEDED: "
              f"{meta['panels_total_est']} > {meta['panel_cap_total']} "
              "-- proceeding anyway (ny32 tier, see script docstring)")
    max_z_um = profile.max_z() * d
    xi_max = 6.0 / (d - max_z_um)          # MIN-GAP rule (generalized)
    nodes, w = np.polynomial.legendre.leggauss(s2.N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    w = 0.5 * xi_max * w

    t0 = time.monotonic()

    def _once(wd):
        (wd / "corr.geo").write_text(corr_txt)
        (wd / "flat.geo").write_text(pm.flat_geo(GAP_NM, LOD, NWAVE, NY))
        (wd / "plates.scuffgeo").write_text(s2.scuffgeo(MATERIAL, lx, d))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        inner = (
            "set -e; "
            "gmsh -2 corr.geo -format msh2 -o corr.msh >/dev/null 2>&1; "
            "gmsh -2 flat.geo -format msh2 -o flat.msh >/dev/null 2>&1; "
            "TV=''; test -x /usr/bin/time && TV='/usr/bin/time -v'; "
            "$TV scuff-cas3D --geometry plates.scuffgeo --Energy --XiFile xi.dat "
            f"--BZIMethod CC --BZIOrder {s2.BZI_ORDER} --FileBase run >log 2>&1")
        cid = wd / "cid"
        try:
            subprocess.run(
                ["docker", "run", "--rm", f"--cidfile={cid}",
                 f"--memory={DOCKER_MEM}", f"--memory-swap={DOCKER_MEMSWAP}",
                 "-v", f"{wd}:/work", "-w", "/work",
                 s2.SCUFF_IMAGE, "bash", "-lc", inner],
                check=True, timeout=timeout_s)
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError,
                KeyboardInterrupt):
            if cid.exists():
                subprocess.run(["docker", "kill", cid.read_text().strip()],
                               capture_output=True)
            raise
        peak_rss_gb = None
        log_txt = (wd / "log").read_text() if (wd / "log").exists() else ""
        mrss = re.search(r"Maximum resident set size \(kbytes\): (\d+)", log_txt)
        if mrss:
            peak_rss_gb = round(int(mrss.group(1)) / 1e6, 3)
        panels = {name: pm.count_msh_triangles((wd / f"{name}.msh").read_text())
                  for name in ("corr", "flat")}
        integrand = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                integrand[float(p[1])] = float(p[2])
        return integrand, panels, peak_rss_gb

    if workdir is not None:
        wd = Path(workdir)
        wd.mkdir(parents=True, exist_ok=True)
        integrand, panels, peak_rss_gb = _once(wd)
    else:
        with tempfile.TemporaryDirectory() as td:
            integrand, panels, peak_rss_gb = _once(Path(td))
    if len(integrand) != s2.N_XI:
        raise RuntimeError(f"expected {s2.N_XI} xi points, got {len(integrand)}")
    vals = [integrand[min(integrand, key=lambda g: abs(g - x))] for x in xi]
    energy = float(np.dot(w, vals))
    top_frac = abs(vals[-1]) / max(abs(v) for v in vals)
    wall_s = round(time.monotonic() - t0, 1)
    print(f"  [{physical_desc}] energy={energy:.6e} panels={panels} "
          f"peak_rss_gb={peak_rss_gb} xi_top_frac={top_frac:.2e} "
          f"wall_s={wall_s}")
    return {"energy_cell": energy, "xi_top_frac": top_frac, "wall_s": wall_s,
            "panels": panels, "peak_rss_gb": peak_rss_gb,
            "panels_total_est": meta["panels_total_est"],
            "panel_cap_total": meta["panel_cap_total"]}


def dry_run(out_dir) -> int:
    g8 = json.loads((out_dir / "winner_g8.json").read_text())
    physical = g8["params"]
    prof = trapezoid(physical["hod"], LOD, physical["f"], physical["alpha_deg"],
                     physical["r_nm"], GAP_NM)
    _t, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY, elems_per_r=EPR_VERIFY)
    print(f"champion ny32/epr{EPR_VERIFY}: panels={meta['panels_total_est']} "
          f"(cap {meta['panel_cap_total']}) cost_est_s={meta['cost_est_s']:.0f} "
          f"within_budget={meta['within_budget']}")
    flat = sinusoid(0.0, LOD)
    _t, meta = pm.profile_geo(flat, GAP_NM, NWAVE, NY, elems_per_r=EPR_VERIFY)
    print(f"flat32 baseline: panels={meta['panels_total_est']} "
          f"(cap {meta['panel_cap_total']}) cost_est_s={meta['cost_est_s']:.0f} "
          f"within_budget={meta['within_budget']}")
    flat32, src, _h = find_flat(MATERIAL, GAP_NM, LOD, NY)
    print(f"existing ny32 flat baseline in sweep JSONLs: "
          f"{'none' if flat32 is None else f'{flat32:.6e} ({src})'}")
    print(f"prior ladder: eta_ny8={g8['eta_ny8']:.4f} eta_ny16={g8['eta_ny16']:.4f}")
    print("dry-run OK — no Docker touched")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="T1-24 ny32 G8 ladder confirm")
    ap.add_argument("--out", type=Path, default=OUT_DIR_DEFAULT)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--go", action="store_true")
    ap.add_argument("--champion-timeout-s", type=int, default=TIMEOUT_S,
                    help="container timeout for the champion row only "
                         "(flat32 already measured in ~48min); the ny32 "
                         "champion row exceeded the default 43200s once "
                         "already, see winner_g8_ny32.json note")
    ap.add_argument("--champion-workdir", type=Path,
                    default=REPO / "data" / "t1_surrogate" /
                            "t1-24-ny32-champion-work",
                    help="persistent (non-tempdir) work dir for the "
                         "champion row so run.byXi/log survive a timeout "
                         "for progress inspection")
    args = ap.parse_args()

    if args.dry_run:
        return dry_run(args.out)
    if not args.go:
        print("REFUSING live run: pass --go once cleared (T1-24 dispatch).")
        return 2
    busy = container_busy()
    if busy:
        print(f"container busy: pid {busy[0]} ({busy[1]}) — exiting")
        return 2
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))
    try:
        out_dir = args.out
        g8 = json.loads((out_dir / "winner_g8.json").read_text())
        physical = g8["params"]
        prof = trapezoid(physical["hod"], LOD, physical["f"],
                         physical["alpha_deg"], physical["r_nm"], GAP_NM)

        flat32, flat32_src, _h = find_flat(MATERIAL, GAP_NM, LOD, NY)
        if flat32 is None:
            g8_ny32_path = out_dir / "winner_g8_ny32.json"
            if g8_ny32_path.exists():
                prior = json.loads(g8_ny32_path.read_text())
                if prior.get("flat32_energy"):
                    flat32 = prior["flat32_energy"]
                    flat32_src = prior.get("flat32_source", "prior-run")
        if flat32 is None:
            print(f"[{datetime.now(timezone.utc).isoformat(timespec='seconds')}] "
                  "measuring flat32 baseline (Au 50nm lod1 ny32, no prior "
                  "trapezoid/sinusoid has ever run at ny32) ...")
            flat_prof = sinusoid(0.0, LOD)
            r = _run_one_ny32(flat_prof, "flat32")
            flat32, flat32_src = r["energy_cell"], "run:t1-24-ny32-verify"
            assert flat32 < 0, "G2: flat energy must be negative"
        else:
            print(f"flat32 baseline reused: {flat32_src} E={flat32:.6e}")

        print(f"[{datetime.now(timezone.utc).isoformat(timespec='seconds')}] "
              f"measuring champion (config_hash db34a8f080b2850f) at ny32 "
              f"(timeout={args.champion_timeout_s}s, workdir="
              f"{args.champion_workdir}) ...")
        r32 = _run_one_ny32(prof, "champion-ny32",
                            workdir=args.champion_workdir,
                            timeout_s=args.champion_timeout_s)
        eta32 = r32["energy_cell"] / flat32

        dev_vs_ny16 = abs(eta32 - g8["eta_ny16"]) / g8["eta_ny16"]
        dev_vs_ny8 = abs(eta32 - g8["eta_ny8"]) / g8["eta_ny8"]
        verdict = {
            "params": physical,
            "eta_ny8": g8["eta_ny8"], "eta_ny16": g8["eta_ny16"],
            "eta_ny32": eta32,
            "flat32_source": flat32_src, "flat32_energy": flat32,
            "g8_dev_ny32_vs_ny16": dev_vs_ny16,
            "g8_dev_ny32_vs_ny8": dev_vs_ny8,
            "g8_tol": G8_TOL,
            "pass": bool(dev_vs_ny16 < G8_TOL),
            "peak_rss_gb": {"flat32": None if flat32_src != "run:t1-24-ny32-verify"
                            else r.get("peak_rss_gb"),
                            "champion_ny32": r32.get("peak_rss_gb")},
            "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        (out_dir / "winner_g8_ny32.json").write_text(
            json.dumps(verdict, indent=1) + "\n")
        print(f"G8 ladder ny32: eta_ny8={g8['eta_ny8']:.4f} "
              f"eta_ny16={g8['eta_ny16']:.4f} eta_ny32={eta32:.4f} "
              f"dev(vs ny16)={dev_vs_ny16:.1%} dev(vs ny8)={dev_vs_ny8:.1%} "
              f"-> {'PASS' if verdict['pass'] else 'FAIL'}")
        return 0 if verdict["pass"] else 1
    finally:
        PIDFILE.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
