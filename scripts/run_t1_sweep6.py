#!/usr/bin/env python3
"""sweep-006: T1 loop iter 3 — 25 nm gap coverage + h/d=1.6 zone completion.

Pre-registered by scripts/t1_propose.py (iteration 3):
data/t1_surrogate/sweep-006-predictions.json. Axis decision (recorded
there with the numbers): PRIMARY = 25 nm gap coverage (the gap feature
is unfittable at n=1 trusted row — the v3 gate cannot pass without it;
hod {0.5, 1.3} discriminate the two L1 gap-coupling forms; the ny16
champion row upgrades the absolute record AND makes it trainable) =
h/d=1.6 zone completion (SiO2 + Si-lod0.25 corners at ny16: the v3
LOO failure is leave-out-the-only-example, needs >= 2 converged rows
per material); SECONDARY = Au 50nm lod0.25 hod1.0 ny16 (L2 gradient
mesh row). ny32 insurance EXCLUDED (EIG/hour too low); sphere-plate
EXCLUDED (queued as T1-07).

Machinery = run_t1_sweep5's (imported): same geo/scuffgeo/xi rule/gates,
per-tier timeouts. New here: flat baselines PRELOADED from sweep-005
where (material, gap, lod, ny) matches (identical protocol constants +
image — config-hash equality asserted in the audit), and G8 pairs whose
coarser partner is a known-soft ny8 at slope > 8 are annotated as
EXPECTED transitions (the sweep-005 audit rule: the flag indicts the
ny8 partner; don't re-litigate).

Gates (sweep-004/005 lineage):
 G1 non-zero + band 0.5 < eta < 25 -> BUG
 G2 flat sign (Lifshitz anchoring in the audit step)
 G3 xi decay: top-node fraction < 1e-3 -> QC_FLAG
 G8 mesh ladder: consecutive-ny eta pairs; dev >= 10% -> QC_FLAG
    (+ g8_expected_transition note when the coarser partner is soft ny8)
Cost gate: first 3 ny8 corrugated rows mean > 25 min -> abort (rc 2).

Run:   python scripts/run_t1_sweep6.py            (resumable by run_id)
Check: python scripts/run_t1_sweep6.py --dry-run  (no Docker)

Output: data/t1_surrogate/sweep-006.jsonl
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import run_t1_sweep2 as s2                                  # noqa: E402
from run_t1_sweep2 import eta_pfa, flat_ref_per_area        # noqa: E402
from run_t1_sweep5 import rid_of, run_one_t                 # noqa: E402
from t1_propose import SWEEP6_GRID, feasible, slope         # noqa: E402

OUT = REPO / "data" / "t1_surrogate" / "sweep-006.jsonl"
PIDFILE = REPO / "data" / "t1_surrogate" / "sweep-006.pid"
SEEDS = [REPO / "data" / "t1_surrogate" / f for f in
         ("sweep-002.jsonl", "sweep-003.jsonl", "sweep-004.jsonl",
          "sweep-005.jsonl")]
G1_LO, G1_HI = 0.5, 25.0
G8_TOL = 0.10

TIMEOUT = {8: 7200, 16: 10800}          # no ny32 rows this sweep
# planning aid (measured sweep-005 walls: flat ny8 357s / ny16 720-830s;
# corr ny8 800-1020s / ny16 3550-3610s)
COST_FLAT_S = {8: 400, 16: 850}
COST_CORR_S = {8: 1000, 16: 3800}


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
    rids = [rid_of(*g) for g in SWEEP6_GRID]
    assert len(rids) == len(set(rids)), "duplicate run_ids"
    total, problems = 0, []
    for (mat, gap, lod, hod, ny), rid in zip(SWEEP6_GRID, rids):
        assert feasible(gap, lod, hod), f"infeasible row {rid}"
        min_gap = gap * (1 - hod / 2.0)
        assert min_gap >= 5.0 - 1e-9 and lod * gap / 2.0 >= 5.0 - 1e-9, rid
        est = (COST_CORR_S if hod > 0 else COST_FLAT_S)[ny]
        total += est
        if hod > 0.0:
            in_grid = any(g[:3] == (mat, gap, lod) and g[3] == 0.0
                          and g[4] == ny for g in SWEEP6_GRID)
            if (mat, gap, lod, ny) not in flat_cache and not in_grid:
                problems.append(f"{rid}: NO flat baseline at ny{ny}")
        print(f"  {rid:42s} ny{ny:<3} timeout={TIMEOUT[ny]:>6}s "
              f"est~{est:>6}s min_gap={min_gap:.1f}nm")
    print(f"plan: {len(rids)} rows, est total ~{total/3600:.1f} h")
    print(f"seeded flats: {sorted(flat_cache)}")
    print(f"seeded eta ladder priors: "
          f"{ {k: v for k, v in eta_by_ny.items() if len(v) >= 1} }")
    if problems:
        print("PROBLEMS:\n " + "\n ".join(problems))
        return 1
    print("dry-run OK — grid valid, seeds present, no Docker touched")
    return 0


def live_instance() -> int | None:
    """Single-instance guard (T1-06 incident: dispatcher launched
    duplicates; a concurrent copy races on the JSONL + container)."""
    try:
        pid = int(PIDFILE.read_text().strip())
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().decode()
        if "run_t1_sweep6" in cmd and pid != os.getpid():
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
        print(f"sweep-006 already running (pid {other}) — exiting; "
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

    for material, gap_nm, lod, hod, ny in SWEEP6_GRID:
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
               "protocol": r["protocol"], "status": "ok", "sweep": 6,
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
                            if prev == 8 and slope(lod, hod) > 8.0:
                                row["g8_expected_transition"] = (
                                    "coarser partner is mesh-soft ny8 at "
                                    f"slope {slope(lod, hod):.1f} > 8 — "
                                    "flag indicts the ny8 value (sweep-005 "
                                    "audit rule), this row is best-available")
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
    print("SWEEP-006 COMPLETE", flush=True)
    PIDFILE.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
