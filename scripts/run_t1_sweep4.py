#!/usr/bin/env python3
"""sweep-004: T1 loop iter 1 — domain expansion toward the surrogate's push.

The v2 eta-ridge optimum sits ON the measured-box boundary (Au, 50 nm,
lam/d=0.5, h/d=1.0) with eta rising toward small lam/d and large h/d.
This sweep measures the expansion grid pre-registered by t1_propose.py
(data/t1_surrogate/sweep-004-predictions.json): h/d in {1.3, 1.6} and
lam/d=0.25, all manufacturable (min local gap >= 10 nm, min lateral
feature >= 6.25 nm at 50 nm gap).

Reuses run_t1_sweep2's validated machinery. Deltas from sweep-002:
 - G1 band widened to 0.5 < eta < 25: v2 predicts eta up to 9.4 at
   h/d=1.6 and the PFA ceiling there is eta_pfa(0.8) ~ 17; the old <5
   band would flag physical results. Zero-energy failure mode unchanged.
 - G8 mesh probe: the steepest new point (Au, lam/d=0.5, h/d=1.6,
   max slope pi*h/lam ~ 10) re-run at ny_per_lam=16 (own flat baseline,
   same-mesh differential); eta must be stable to <10% or the row set
   at that corner is QC_FLAGged.
 - Flat baselines with identical protocol are seeded from
   sweep-002/003 JSONL instead of re-run (same constants, same image).

Output: data/t1_surrogate/sweep-004.jsonl (resumable by run_id).
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import run_t1_sweep2 as s2  # noqa: E402
from run_t1_sweep2 import eta_pfa, flat_ref_per_area, run_one  # noqa: E402

OUT = REPO / "data" / "t1_surrogate" / "sweep-004.jsonl"
SEEDS = [REPO / "data" / "t1_surrogate" / f for f in
         ("sweep-002.jsonl", "sweep-003.jsonl")]
G1_LO, G1_HI = 0.5, 25.0
G8_TOL = 0.10

# (material, gap_nm, lam_over_d, h_over_d, ny_per_lam) — flats before corr
GRID = [
    ("Au", 50, 0.25, 0.0, 8),
    ("Au", 50, 0.25, 0.5, 8),
    ("Au", 50, 0.25, 1.0, 8),
    ("Au", 50, 0.5, 1.3, 8),
    ("Au", 50, 0.5, 1.6, 8),
    ("Au", 50, 1, 1.3, 8),
    ("Au", 50, 1, 1.6, 8),
    ("Si", 50, 0.5, 1.6, 8),
    ("SiO2", 50, 0.5, 1.6, 8),
    # G8 mesh-convergence probe pair (differential at doubled y-resolution)
    ("Au", 50, 0.5, 0.0, 16),
    ("Au", 50, 0.5, 1.6, 16),
]


def rid_of(material, gap_nm, lod, hod, ny):
    base = f"{material}-{gap_nm}nm-lod{lod}-hod{hod}-w2"
    return base if ny == 8 else f"{base}-ny{ny}"


def main() -> int:
    git_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO,
                             capture_output=True, text=True).stdout.strip()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    done, flat_cache, costs = set(), {}, []
    # seed flat baselines from prior sweeps (identical protocol constants)
    for src in SEEDS:
        for ln in src.read_text().splitlines():
            row = json.loads(ln)
            if (row["status"] == "ok" and row["h_over_d"] == 0.0
                    and row["nwave"] == 2):
                flat_cache[(row["material"], row["gap_nm"],
                            row["lam_over_d"], 8)] = row["energy_cell_scuff"]
    if OUT.exists():
        for ln in OUT.read_text().splitlines():
            row = json.loads(ln)
            done.add(row["run_id"])
            if row["status"] == "ok" and row["h_over_d"] == 0.0:
                flat_cache[(row["material"], row["gap_nm"], row["lam_over_d"],
                            row["protocol"]["ny_per_lam"])] = \
                    row["energy_cell_scuff"]

    eta_by_ny = {}  # (mat,gap,lod,hod) -> {ny: eta} for G8
    for material, gap_nm, lod, hod, ny in GRID:
        rid = rid_of(material, gap_nm, lod, hod, ny)
        if rid in done:
            print(f"skip {rid}", flush=True)
            continue
        s2.NY_PER_LAM = ny  # protocol dict records the effective value
        r = run_one(material, gap_nm, lod, hod, nwave=2)
        row = {"run_id": rid, "git_sha": git_sha, "material": material,
               "gap_nm": gap_nm, "lam_over_d": lod, "h_over_d": hod,
               "nwave": 2, "geometry_id": 1,
               "energy_cell_scuff": r["energy_cell"],
               "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
               "protocol": r["protocol"], "status": "ok", "sweep": 4,
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        row["config_hash"] = hashlib.sha256(json.dumps(
            {k: row[k] for k in ("material", "gap_nm", "lam_over_d",
                                 "h_over_d", "nwave", "protocol")},
            sort_keys=True).encode()).hexdigest()[:16]

        key = (material, gap_nm, lod, ny)
        if hod == 0.0:
            flat_cache[key] = r["energy_cell"]
            assert r["energy_cell"] < 0, "G2: flat ribbon energy must be negative"
            row["g2_units_gate"] = "sign checked (Lifshitz band anchored sweep-002)"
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
                    eta_by_ny.setdefault((material, gap_nm, lod, hod), {})[ny] = eta
        if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
            row["status"] = "QC_FLAG"
            row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"
        # G8: mesh convergence at the steep corner
        pair = eta_by_ny.get((material, gap_nm, lod, hod), {})
        if len(pair) == 2:
            dev = abs(pair[16] - pair[8]) / pair[8]
            row["g8_mesh_dev"] = dev
            if dev >= G8_TOL:
                row["status"] = "QC_FLAG"
                row["bug"] = f"G8: eta ny16 vs ny8 dev {dev:.1%} >= {G8_TOL:.0%}"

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
    print("SWEEP-004 COMPLETE", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
