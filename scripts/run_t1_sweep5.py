#!/usr/bin/env python3
"""sweep-005: T1 loop iter 2 — mesh ladder + 25 nm gap + lod=0.25 corner.

Pre-registered by scripts/t1_propose.py (iteration 2):
data/t1_surrogate/sweep-005-predictions.json. Axis decision (recorded
there with the numbers): PRIMARY = ny mesh-convergence ladder at the
h/d=1.6 corner (T1-03 unlock path: h/d>=1.6 truth is mesh-soft, G8
+23.7%, untrainable until converged) + Si ny16 probe (is the measured
Si>Au ranking inversion physics or mesh?); SECONDARY = 25 nm gap
feasibility rows (gap-extrapolation axis: ref(Au,25nm) = 5.03x
ref(Au,50nm) — the absolute-E/A objective); TERTIARY = the
lam/d=0.25 x h/d=1.6 corner pair (gradient-sign test, own G8 pair).
h/d >= 2.0 REJECTED analytically (d-h/2 >= 5 nm forbids it at every
gap); sphere-plate EXCLUDED (queued separately as T1-07).

Reuses run_t1_sweep2's validated machinery (geo/scuffgeo/xi rule/gates)
via import; the ONLY deviation is a per-row container timeout, because
the mandated ny=32 row projects to 3.8-7.5 h wall (> sweep-002's
hard-coded 7200 s). run_one_t below is s2.run_one with the timeout
threaded through — same physics, same protocol dict.

Gates (sweep-004 lineage):
 G1 non-zero + band 0.5 < eta < 25 -> BUG
 G2 flat sign (Lifshitz anchoring in the audit step)
 G3 xi decay: top-node fraction < 1e-3 -> QC_FLAG
 G8 mesh ladder: consecutive-ny eta pairs; dev >= 10% -> QC_FLAG
    (seeded cross-sweep: Au(0.5,1.6) ny16=14.2307, Si(0.5,1.6) ny8=12.4452)
Cost gate: first 3 ny8 corrugated rows mean > 25 min -> abort (rc 2).

Run:   python scripts/run_t1_sweep5.py            (resumable by run_id)
Check: python scripts/run_t1_sweep5.py --dry-run  (no Docker: validate
       grid feasibility, seeds, rid uniqueness, print plan + cost)

Output: data/t1_surrogate/sweep-005.jsonl
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import run_t1_sweep2 as s2                                  # noqa: E402
from run_t1_sweep2 import eta_pfa, flat_ref_per_area        # noqa: E402
from t1_propose import feasible                             # noqa: E402

# Archived iteration-2 grid (was t1_propose.SWEEP5_GRID; the proposer has
# moved on to iteration 3 / SWEEP6_GRID — this sweep is complete and its
# grid is frozen here for resume/reproduction).
SWEEP5_GRID = [
    ("Au", 25, 0.5, 0.0, 8),
    ("Au", 25, 0.5, 1.0, 8),
    ("Au", 25, 0.5, 1.6, 8),
    ("Au", 50, 0.25, 1.6, 8),
    ("Au", 50, 0.25, 0.0, 16),
    ("Au", 50, 0.25, 1.6, 16),
    ("Si", 50, 0.5, 0.0, 16),
    ("Si", 50, 0.5, 1.6, 16),
    ("Au", 50, 0.5, 0.0, 32),
    ("Au", 50, 0.5, 1.6, 32),
]

OUT = REPO / "data" / "t1_surrogate" / "sweep-005.jsonl"
PIDFILE = REPO / "data" / "t1_surrogate" / "sweep-005.pid"
SEEDS = [REPO / "data" / "t1_surrogate" / f for f in
         ("sweep-002.jsonl", "sweep-003.jsonl", "sweep-004.jsonl")]
G1_LO, G1_HI = 0.5, 25.0
G8_TOL = 0.10

# per-tier container timeouts (s); ny32 corrugated projects 13.6-27 ks
TIMEOUT = {8: 7200, 16: 10800, 32: 28800}
# planning aid (measured basis: flat ny8 239s / ny16 744s; corr ny8 ~1000s /
# ny16 3400s; ny32 = 4-8x ny16 from N^2 assembly / N^3 LU scaling)
COST_FLAT_S = {8: 250, 16: 800, 32: 3000}
COST_CORR_S = {8: 1000, 16: 3400, 32: 20000}


def rid_of(material, gap_nm, lod, hod, ny):
    base = f"{material}-{gap_nm}nm-lod{lod}-hod{hod}-w2"
    return base if ny == 8 else f"{base}-ny{ny}"


def run_one_t(material, gap_nm, lam_over_d, h_over_d, nwave=2, timeout=7200):
    """s2.run_one with the container timeout threaded through (ny32 rows
    exceed the 7200 s literal in run_t1_sweep2). Physics identical: same
    geo/scuffgeo generators, MIN-GAP xi rule, GL-8, CC BZ integration."""
    d = gap_nm / 1000.0
    lam, h = lam_over_d * d, h_over_d * d
    lx = 2.0 * d
    xi_max = 6.0 / (d - h / 2.0)          # MIN-GAP rule
    nodes, w = np.polynomial.legendre.leggauss(s2.N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    w = 0.5 * xi_max * w

    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        (wd / "corr.geo").write_text(s2.geo(lam, nwave, lx, h / 2.0))
        (wd / "flat.geo").write_text(s2.geo(lam, nwave, lx, 0.0))
        (wd / "plates.scuffgeo").write_text(s2.scuffgeo(material, lx, d))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        inner = (
            "set -e; "
            "gmsh -2 corr.geo -format msh2 -o corr.msh >/dev/null 2>&1; "
            "gmsh -2 flat.geo -format msh2 -o flat.msh >/dev/null 2>&1; "
            "scuff-cas3D --geometry plates.scuffgeo --Energy --XiFile xi.dat "
            f"--BZIMethod CC --BZIOrder {s2.BZI_ORDER} --FileBase run >log 2>&1")
        subprocess.run(["docker", "run", "--rm", "-v", f"{wd}:/work", "-w",
                        "/work", s2.SCUFF_IMAGE, "bash", "-lc", inner],
                       check=True, timeout=timeout)
        integrand = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                integrand[float(p[1])] = float(p[2])
    if len(integrand) != s2.N_XI:
        raise RuntimeError(f"expected {s2.N_XI} xi points, got {len(integrand)}")
    vals = [integrand[min(integrand, key=lambda g: abs(g - x))] for x in xi]
    energy = float(np.dot(w, vals))
    top_frac = abs(vals[-1]) / max(abs(v) for v in vals)  # G3
    return {"energy_cell": energy, "xi_top_frac": top_frac,
            "wall_s": round(time.monotonic() - t0, 1),
            "protocol": {"nwave": nwave, "ny_per_lam": s2.NY_PER_LAM,
                         "nx": s2.NX, "lx_um": lx, "bzi": s2.BZI_ORDER,
                         "n_xi": s2.N_XI, "xi_max": xi_max,
                         "image": s2.SCUFF_IMAGE}}


def load_seeds():
    """Flat baselines (mat,gap,lod,ny)->E and eta ladder priors from
    committed sweeps (identical protocol constants + image)."""
    flat_cache, eta_by_ny = {}, {}
    for src in SEEDS:
        if not src.exists():
            continue
        for ln in src.read_text().splitlines():
            row = json.loads(ln)
            if row["status"] != "ok" or row["nwave"] != 2:
                continue
            ny = row.get("protocol", {}).get("ny_per_lam", 8)
            key = (row["material"], row["gap_nm"], row["lam_over_d"])
            if row["h_over_d"] == 0.0:
                flat_cache[(*key, ny)] = row["energy_cell_scuff"]
            elif "eta" in row:
                eta_by_ny.setdefault((*key, row["h_over_d"]), {})[ny] = row["eta"]
    return flat_cache, eta_by_ny


def dry_run(flat_cache, eta_by_ny) -> int:
    rids = [rid_of(*g) for g in SWEEP5_GRID]
    assert len(rids) == len(set(rids)), "duplicate run_ids"
    total, problems = 0, []
    for (mat, gap, lod, hod, ny), rid in zip(SWEEP5_GRID, rids):
        assert feasible(gap, lod, hod), f"infeasible row {rid}"
        d_nm = gap
        min_gap = d_nm * (1 - hod / 2.0)
        assert min_gap >= 5.0 - 1e-9 and lod * d_nm / 2.0 >= 5.0 - 1e-9, rid
        est = (COST_CORR_S if hod > 0 else COST_FLAT_S)[ny]
        total += est
        # every corrugated row must find its flat baseline (seeded or earlier
        # in this grid)
        if hod > 0.0:
            in_grid = any(g[:3] == (mat, gap, lod) and g[3] == 0.0
                          and g[4] == ny for g in SWEEP5_GRID)
            if (mat, gap, lod, ny) not in flat_cache and not in_grid:
                problems.append(f"{rid}: NO flat baseline at ny{ny}")
        print(f"  {rid:42s} ny{ny:<3} timeout={TIMEOUT[ny]:>6}s "
              f"est~{est:>6}s min_gap={min_gap:.1f}nm")
    print(f"plan: {len(rids)} rows, est total ~{total/3600:.1f} h "
          f"(ny32 row is the wide bar: 3.8-7.5 h)")
    print(f"seeded flats: {sorted(flat_cache)}")
    print(f"seeded eta ladder priors: "
          f"{ {k: v for k, v in eta_by_ny.items() if len(v) >= 1} }")
    if problems:
        print("PROBLEMS:\n " + "\n ".join(problems))
        return 1
    print("dry-run OK — grid valid, seeds present, no Docker touched")
    return 0


def live_instance() -> int | None:
    """Single-instance guard: sequential sweep, one JSONL, one container
    at a time — a concurrent copy races on all three (2026-07-12: the
    dispatcher launched 3 duplicates at T1-06 dispatch)."""
    try:
        pid = int(PIDFILE.read_text().strip())
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().decode()
        if "run_t1_sweep5" in cmd and pid != os.getpid():
            return pid
    except (FileNotFoundError, ValueError, ProcessLookupError):
        pass
    return None


def main() -> int:
    flat_cache, eta_by_ny = load_seeds()
    if "--dry-run" in sys.argv:
        return dry_run(flat_cache, eta_by_ny)

    other = live_instance()
    if other is not None:
        print(f"sweep-005 already running (pid {other}) — exiting; "
              "the sweep is resumable once that instance is gone", flush=True)
        return 0
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))

    git_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO,
                             capture_output=True, text=True).stdout.strip()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    done, costs = set(), []
    if OUT.exists():
        for ln in OUT.read_text().splitlines():
            row = json.loads(ln)
            done.add(row["run_id"])
            ny = row.get("protocol", {}).get("ny_per_lam", 8)
            if row["status"] == "ok" and row["h_over_d"] == 0.0:
                flat_cache[(row["material"], row["gap_nm"],
                            row["lam_over_d"], ny)] = row["energy_cell_scuff"]
            elif row["status"] in ("ok", "QC_FLAG") and "eta" in row:
                eta_by_ny.setdefault(
                    (row["material"], row["gap_nm"], row["lam_over_d"],
                     row["h_over_d"]), {})[ny] = row["eta"]

    for material, gap_nm, lod, hod, ny in SWEEP5_GRID:
        rid = rid_of(material, gap_nm, lod, hod, ny)
        if rid in done:
            print(f"skip {rid}", flush=True)
            continue
        s2.NY_PER_LAM = ny  # protocol dict records the effective value
        r = run_one_t(material, gap_nm, lod, hod, nwave=2,
                      timeout=TIMEOUT[ny])
        row = {"run_id": rid, "git_sha": git_sha, "material": material,
               "gap_nm": gap_nm, "lam_over_d": lod, "h_over_d": hod,
               "nwave": 2, "geometry_id": 1,
               "energy_cell_scuff": r["energy_cell"],
               "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
               "protocol": r["protocol"], "status": "ok", "sweep": 5,
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        row["config_hash"] = hashlib.sha256(json.dumps(
            {k: row[k] for k in ("material", "gap_nm", "lam_over_d",
                                 "h_over_d", "nwave", "protocol")},
            sort_keys=True).encode()).hexdigest()[:16]

        key = (material, gap_nm, lod, ny)
        if hod == 0.0:
            flat_cache[key] = r["energy_cell"]
            assert r["energy_cell"] < 0, "G2: flat ribbon energy must be negative"
            row["g2_units_gate"] = "sign checked (Lifshitz anchoring in audit)"
        else:
            flat = flat_cache.get(key)
            if flat is None or flat == 0.0:
                row["status"] = "BUG"
                row["bug"] = "missing/zero flat baseline (G1 precondition)"
            else:
                eta = r["energy_cell"] / flat
                row["eta"] = eta
                row["eta_pfa_ref"] = eta_pfa(hod / 2.0)
                if r["energy_cell"] == 0.0 or not (G1_LO < eta < G1_HI):
                    row["status"] = "BUG"
                    row["bug"] = f"G1 failed: eta={eta!r}"
                else:
                    ref = flat_ref_per_area(material, gap_nm * 1e-9)
                    row["energy_per_area_J_m2_est"] = eta * ref
                    row["energy_density_J_m3_est"] = eta * ref / (gap_nm * 1e-9)
                    ladder = eta_by_ny.setdefault(
                        (material, gap_nm, lod, hod), {})
                    ladder[ny] = eta
                    # G8: compare against the largest coarser ny available
                    coarser = [n for n in ladder if n < ny]
                    if coarser:
                        prev = max(coarser)
                        dev = abs(ladder[ny] - ladder[prev]) / ladder[prev]
                        row["g8_mesh_dev"] = dev
                        row["g8_pair"] = f"ny{prev}->ny{ny}"
                        if dev >= G8_TOL:
                            row["status"] = "QC_FLAG"
                            row["bug"] = (f"G8: eta ny{ny} vs ny{prev} dev "
                                          f"{dev:.1%} >= {G8_TOL:.0%}")
        if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
            row["status"] = "QC_FLAG"
            row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"

        with OUT.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        tag = row.get("eta")
        print(f"{rid}: E={r['energy_cell']:.5e}"
              + (f" eta={tag:.4f}" if tag else "")
              + f" [{row['status']}] ({r['wall_s']}s)", flush=True)

        if hod > 0 and ny == 8:
            costs.append(r["wall_s"])
            if len(costs) == 3 and np.mean(costs) / 60.0 > s2.COST_GATE_MIN:
                print(f"COST GATE ABORT: mean {np.mean(costs)/60:.1f} min "
                      f"> {s2.COST_GATE_MIN} min — re-plan", flush=True)
                return 2
    print("SWEEP-005 COMPLETE", flush=True)
    PIDFILE.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
