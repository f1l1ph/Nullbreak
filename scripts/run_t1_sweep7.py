#!/usr/bin/env python3
"""sweep-007: T1 loop iter 4 — hybrid-v3 confirmation gate + push rows.

Pre-registered by scripts/t1_propose_sweep7.py:
data/t1_surrogate/sweep-007-predictions.json (gate values frozen
2026-07-15 in sweep-007-hybrid-prereg.json, BEFORE measurement).
Rows: 5 confirmation (Si-25 corner ny16, SiO2-25 hod1.0, Au-25 hod1.3
ny16, Au-40 corner ny16, Au-100 corner ny16 discriminator) + 2 push
(Au-10nm double-boundary reach; Au-50nm hod1.8 no-trust discriminator).

Machinery = run_t1_sweep5/6 (imported). Deviations, each pre-registered:
- G1 eta band is PFA-ANCHORED per row: hi = max(25, 1.3*eta_pfa(hod/2)).
  The legacy flat 25 would false-BUG the hod1.8 row, whose pre-reg
  interval [27.9, 89.3] sits above it; 1.3x PFA is the sweep-005 rule
  for "suspect".
- Cost gate fires after the FIRST TWO ny8 corrugated rows (this grid
  has only two; the sweep-005 trigger at three would never fire).
- ny16 at 100 nm gets its own timeout (14400 s): largest cell yet at
  that tier, cost unmeasured.
- The 10 nm rows are the smallest gap ever run through the ribbon
  protocol (xi_max = 6/min_gap = 1200 scuff units); the flat row's
  Lifshitz anchoring in the audit is the units gate (sweep-001 measured
  flats down to 10 nm, so the reference exists).

Gates: G1 (PFA-anchored band), G2 flat sign, G3 xi decay, G8 ny ladder
(+ g8_expected_transition annotation). Grid frozen HERE (not imported
from a proposer that later iterations rewrite — sweep-005 lesson).

Run:   python scripts/run_t1_sweep7.py            (resumable by run_id)
Check: python scripts/run_t1_sweep7.py --dry-run  (no Docker)

Output: data/t1_surrogate/sweep-007.jsonl
"""
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import run_t1_sweep2 as s2                                  # noqa: E402
from run_t1_sweep2 import eta_pfa, flat_ref_per_area        # noqa: E402
from run_t1_sweep5 import rid_of, run_one_t                 # noqa: E402

OUT = REPO / "data" / "t1_surrogate" / "sweep-007.jsonl"
PIDFILE = REPO / "data" / "t1_surrogate" / "sweep-007.pid"
SEEDS = [REPO / "data" / "t1_surrogate" / f"sweep-{s:03d}.jsonl"
         for s in (2, 3, 4, 5, 6)]
G1_LO = 0.5
G8_TOL = 0.10

# frozen iter-4 grid (mat, gap_nm, lod, hod, ny) — cheap ny8 block first;
# flats precede their corrugated rows; two flats reused from sweeps 4/6
SWEEP7_GRID = [
    ("SiO2", 25, 0.5, 0.0, 8),
    ("SiO2", 25, 0.5, 1.0, 8),
    ("Au", 10, 1.0, 0.0, 8),
    ("Au", 10, 1.0, 1.0, 8),
    ("Si", 25, 0.5, 0.0, 16),
    ("Si", 25, 0.5, 1.6, 16),
    ("Au", 25, 0.5, 1.3, 16),      # flat: sweep-006 Au-25 ny16
    ("Au", 40, 0.5, 0.0, 16),
    ("Au", 40, 0.5, 1.6, 16),
    ("Au", 50, 0.5, 1.8, 16),      # flat: sweep-004 Au-50-lod0.5 ny16
    ("Au", 100, 0.5, 0.0, 16),
    ("Au", 100, 0.5, 1.6, 16),
]
N_NY8_CORR = sum(1 for g in SWEEP7_GRID if g[3] > 0 and g[4] == 8)

COST_FLAT_S = {8: 400, 16: 900}
COST_CORR_S = {8: 950, 16: 3900}


def timeout_for(gap_nm, ny):
    if ny == 16 and gap_nm >= 100:
        return 14400          # largest cell at this tier; cost unmeasured
    return {8: 7200, 16: 10800}[ny]


def g1_hi(hod):
    """PFA-anchored eta band ceiling (pre-registered for hod 1.8)."""
    return max(25.0, 1.3 * eta_pfa(hod / 2.0)) if hod > 0 else 25.0


def slope(lod, hod):
    return np.pi * hod / lod


def load_seeds():
    flat_cache, eta_by_ny = {}, {}
    for src in SEEDS:
        if not src.exists():
            continue
        for ln in src.read_text().splitlines():
            row = json.loads(ln)
            g8 = (row["status"] == "QC_FLAG"
                  and str(row.get("bug", "")).startswith("G8:"))
            if not (row["status"] == "ok" or g8) or row["nwave"] != 2:
                continue
            ny = row.get("protocol", {}).get("ny_per_lam", 8)
            key = (row["material"], row["gap_nm"], row["lam_over_d"])
            if row["h_over_d"] == 0.0 and row["status"] == "ok":
                flat_cache[(*key, ny)] = row["energy_cell_scuff"]
            elif "eta" in row:
                eta_by_ny.setdefault((*key, row["h_over_d"]), {})[ny] = row["eta"]
    return flat_cache, eta_by_ny


def dry_run(flat_cache, eta_by_ny) -> int:
    rids = [rid_of(*g) for g in SWEEP7_GRID]
    assert len(rids) == len(set(rids)), "duplicate run_ids"
    total, problems = 0, []
    for (mat, gap, lod, hod, ny), rid in zip(SWEEP7_GRID, rids):
        min_gap = gap * (1 - hod / 2.0)
        assert min_gap >= 5.0 - 1e-9 and lod * gap / 2.0 >= 5.0 - 1e-9, rid
        est = (COST_CORR_S if hod > 0 else COST_FLAT_S)[ny]
        total += est
        if hod > 0.0:
            in_grid = any(g[:3] == (mat, gap, lod) and g[3] == 0.0
                          and g[4] == ny for g in SWEEP7_GRID)
            if (mat, gap, lod, ny) not in flat_cache and not in_grid:
                problems.append(f"{rid}: NO flat baseline at ny{ny}")
        print(f"  {rid:44s} ny{ny:<3} timeout={timeout_for(gap, ny):>6}s "
              f"est~{est:>5}s min_gap={min_gap:5.1f}nm "
              f"G1_hi={g1_hi(hod):6.1f}")
    print(f"plan: {len(rids)} rows, est total ~{total/3600:.1f} h "
          f"(ny8 corr rows for the cost gate: {N_NY8_CORR})")
    print(f"seeded flats: {len(flat_cache)} "
          f"(need Au-25 ny16: {('Au', 25, 0.5, 16) in flat_cache}, "
          f"Au-50 ny16: {('Au', 50, 0.5, 16) in flat_cache})")
    if problems:
        print("PROBLEMS:\n " + "\n ".join(problems))
        return 1
    print("dry-run OK — grid valid, seeds present, no Docker touched")
    return 0


def live_instance() -> int | None:
    try:
        pid = int(PIDFILE.read_text().strip())
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().decode()
        if "run_t1_sweep7" in cmd and pid != os.getpid():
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
        print(f"sweep-007 already running (pid {other}) — exiting; "
              "resumable once that instance is gone", flush=True)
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

    for material, gap_nm, lod, hod, ny in SWEEP7_GRID:
        rid = rid_of(material, gap_nm, lod, hod, ny)
        if rid in done:
            print(f"skip {rid}", flush=True)
            continue
        s2.NY_PER_LAM = ny
        r = run_one_t(material, gap_nm, lod, hod, nwave=2,
                      timeout=timeout_for(gap_nm, ny))
        row = {"run_id": rid, "git_sha": git_sha, "material": material,
               "gap_nm": gap_nm, "lam_over_d": lod, "h_over_d": hod,
               "nwave": 2, "geometry_id": 1,
               "energy_cell_scuff": r["energy_cell"],
               "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
               "protocol": r["protocol"], "status": "ok", "sweep": 7,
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
                hi = g1_hi(hod)
                row["g1_band"] = [G1_LO, hi]
                if r["energy_cell"] == 0.0 or not (G1_LO < eta < hi):
                    row["status"] = "BUG"
                    row["bug"] = f"G1 failed: eta={eta!r} (band {G1_LO}-{hi:.0f})"
                else:
                    ref = flat_ref_per_area(material, gap_nm * 1e-9)
                    row["energy_per_area_J_m2_est"] = eta * ref
                    row["energy_density_J_m3_est"] = eta * ref / (gap_nm * 1e-9)
                    ladder = eta_by_ny.setdefault(
                        (material, gap_nm, lod, hod), {})
                    ladder[ny] = eta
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
                                    "flag indicts the ny8 value, this row "
                                    "is best-available")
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
            if len(costs) == N_NY8_CORR \
                    and np.mean(costs) / 60.0 > s2.COST_GATE_MIN:
                print(f"COST GATE ABORT: mean {np.mean(costs)/60:.1f} min "
                      f"> {s2.COST_GATE_MIN} min — re-plan", flush=True)
                return 2
    print("SWEEP-007 COMPLETE", flush=True)
    PIDFILE.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
