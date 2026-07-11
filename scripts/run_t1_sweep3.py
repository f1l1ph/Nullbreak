#!/usr/bin/env python3
"""sweep-003: targeted diffraction-regime rows for the eta material-coupling gap.

Follow-up to docs/t1-eta-transfer.md: eta is near-material-universal except
SiO2 at lam/d <= 1 (15-45% deviation from Au's eta). This sweep adds the
4-6 rows that analysis called for — SiO2 in and around the diffraction
regime plus Si controls — at grid points where matching Au rows exist in
sweep-002, so every new row extends the universal-eta floor table directly.

Grid (all 50 nm gap, nwave=2, same protocol constants as sweep-002):
  SiO2 lam/d=0.5: flat + h/d {0.5, 1.0}   (deep diffraction, the gap)
  SiO2 lam/d=2:   flat + h/d {0.5, 1.0}   (where does universality turn on?)
  Si   lam/d=0.5: flat + h/d {0.5, 1.0}   (control: does Si stay universal?)

= 6 corrugated + 3 flat baselines. Reuses run_t1_sweep2's validated
machinery (ribbon geometry, MIN-GAP xi rule, G1/G2/G3 gates, cost gate);
G5 (PFA anchor) never applies here (lam/d < 4). Output:
data/t1_surrogate/sweep-003.jsonl, resumable by run_id.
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
from run_t1_sweep2 import (COST_GATE_MIN, flat_ref_per_area,  # noqa: E402
                           run_one)

OUT = REPO / "data" / "t1_surrogate" / "sweep-003.jsonl"

GRID = []
for mat, lod in (("SiO2", 0.5), ("SiO2", 2), ("Si", 0.5)):
    GRID.append((mat, 50, lod, 0.0))
    for hod in (0.5, 1.0):
        GRID.append((mat, 50, lod, hod))


def main() -> int:
    git_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO,
                             capture_output=True, text=True).stdout.strip()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    done, flat_cache, costs = set(), {}, []
    if OUT.exists():
        for ln in OUT.read_text().splitlines():
            row = json.loads(ln)
            done.add(row["run_id"])
            if row["status"] == "ok" and row["h_over_d"] == 0.0:
                flat_cache[(row["material"], row["gap_nm"],
                            row["lam_over_d"], row["nwave"])] = \
                    row["energy_cell_scuff"]

    for material, gap_nm, lod, hod in GRID:
        nwave = 2
        rid = f"{material}-{gap_nm}nm-lod{lod}-hod{hod}-w{nwave}"
        if rid in done:
            print(f"skip {rid}", flush=True)
            continue
        r = run_one(material, gap_nm, lod, hod, nwave)
        row = {"run_id": rid, "git_sha": git_sha, "material": material,
               "gap_nm": gap_nm, "lam_over_d": lod, "h_over_d": hod,
               "nwave": nwave, "geometry_id": 1,
               "energy_cell_scuff": r["energy_cell"],
               "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
               "protocol": r["protocol"], "status": "ok", "sweep": 3,
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        row["config_hash"] = hashlib.sha256(json.dumps(
            {k: row[k] for k in ("material", "gap_nm", "lam_over_d",
                                 "h_over_d", "nwave", "protocol")},
            sort_keys=True).encode()).hexdigest()[:16]

        key = (material, gap_nm, lod, nwave)
        if hod == 0.0:
            flat_cache[key] = r["energy_cell"]
            assert r["energy_cell"] < 0, "G2: flat ribbon energy must be negative"
            row["g2_units_gate"] = "sign checked (Lifshitz band anchored in sweep-002)"
        else:
            flat = flat_cache.get(key)
            if flat is None or flat == 0.0:
                row["status"] = "BUG"
                row["bug"] = "missing/zero flat baseline (G1 precondition)"
            else:
                eta = r["energy_cell"] / flat
                row["eta"] = eta
                if r["energy_cell"] == 0.0 or not (0.5 < eta < 5.0):
                    row["status"] = "BUG"
                    row["bug"] = f"G1 failed: eta={eta!r}"
                ref = flat_ref_per_area(material, gap_nm * 1e-9)
                row["energy_per_area_J_m2_est"] = (eta * ref
                                                   if row["status"] == "ok" else None)
        if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
            row["status"] = "QC_FLAG"
            row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"

        with OUT.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        tag = row.get("eta")
        print(f"{rid}: E={r['energy_cell']:.5e}"
              + (f" eta={tag:.4f}" if tag else "")
              + f" [{row['status']}] ({r['wall_s']}s)", flush=True)

        if hod > 0:
            costs.append(r["wall_s"])
            if len(costs) == 3 and np.mean(costs) / 60.0 > COST_GATE_MIN:
                print(f"COST GATE ABORT: mean {np.mean(costs)/60:.1f} min "
                      f"> {COST_GATE_MIN} min", flush=True)
                return 2
    print("SWEEP-003 COMPLETE", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
