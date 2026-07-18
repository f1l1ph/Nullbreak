#!/usr/bin/env python3
"""sweep-008: T1 loop iter 5 — the v3.1 confirmation gate (T1-13).

Pre-registered by surrogate/src/surrogate/hybrid_v3.py --prereg8:
data/t1_surrogate/sweep-008-hybrid-prereg.json (frozen 2026-07-18,
BEFORE measurement, after the sweep-007 gate T1-fail re-derivation).
Grid = the 3 gate rows + their flats + one strategic flat:

  Si-10nm  lod1.0 hod1.0 ny8    gate B: the demoted cross-material R3 leg
                                 at its longest transfer (g=-0.699); if it
                                 lands, E/A ~ -7.65e-5 = 1.041x champion
  Au-10nm  lod1.0 hod1.0 ny16   gate A: champion G8 mesh ladder (no ny16
                                 exists at 10 nm) + first live R1b test
  SiO2-25nm lod0.5 hod1.6 ny16  gate C: corner-ratio material-dependence
                                 mapping (ordering hypothesis, thr 20%)
  Au-50nm  lod1.0 flat ny16     NO corr partner: seeds the L1a CMA-ES
                                 --verify-winner flat (find_flat scans
                                 sweep-008.jsonl once this lands)

Machinery = run_t1_sweep5 (run_one_t) exactly as sweeps 5-7. Deviations,
each pre-registered here:
- ny16 at 10 nm gap is unmeasured cost territory (smallest cell at that
  tier): own timeout 14400 s, exactly the sweep-007 rule for its 100 nm
  first (timeout_for pattern).
- Cost gate fires after the SINGLE ny8 corrugated row (this grid has
  only one; sweep-007 precedent for adapting the trigger count).
- Rows carry their frozen v3.1 prediction (v31_prereg annotation, NOT
  part of the config hash) so the audit scores in place.
- Cross-runner guard: refuses to start while the feasibility batch, the
  CMA, or any sweep owns the container (multi-actor lesson, 2026-07-18).

Gates: G1 (PFA-anchored band), G2 flat sign, G3 xi decay, G8 ny ladder
(Au-10 pair seeded from sweep-007 ny8). Grid frozen HERE (sweep-005
lesson). QI/F3: static configurations, no Ford-Roman bound applies.

Run:   python scripts/run_t1_sweep8.py            (resumable by run_id)
Check: python scripts/run_t1_sweep8.py --dry-run  (no Docker)

Output: data/t1_surrogate/sweep-008.jsonl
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
from run_feasibility_batch import container_busy            # noqa: E402

OUT = REPO / "data" / "t1_surrogate" / "sweep-008.jsonl"
PIDFILE = REPO / "data" / "t1_surrogate" / "sweep-008.pid"
PREREG = REPO / "data" / "t1_surrogate" / "sweep-008-hybrid-prereg.json"
SEEDS = [REPO / "data" / "t1_surrogate" / f"sweep-{s:03d}.jsonl"
         for s in (2, 3, 4, 5, 6, 7)]
G1_LO = 0.5
G8_TOL = 0.10

# frozen iter-5 grid (mat, gap_nm, lod, hod, ny) — flats precede their
# corrugated partners; the Au-50 ny16 flat is the CMA verify-winner seed
SWEEP8_GRID = [
    ("Si", 10, 1.0, 0.0, 8),
    ("Si", 10, 1.0, 1.0, 8),       # gate B
    ("Au", 50, 1.0, 0.0, 16),      # CMA verify seed (no corr partner)
    ("Au", 10, 1.0, 0.0, 16),
    ("Au", 10, 1.0, 1.0, 16),      # gate A (champion G8 ladder)
    ("SiO2", 25, 0.5, 0.0, 16),
    ("SiO2", 25, 0.5, 1.6, 16),    # gate C
]
N_NY8_CORR = sum(1 for g in SWEEP8_GRID if g[3] > 0 and g[4] == 8)

# planning aid (measured basis: sweep-007 — 10nm ny8 flat 184 s / corr
# 763 s; 25nm ny16 flat 825 s / corr 3600 s; ny16 ~ 4x ny8)
COST_S = {("flat", 8): 250, ("corr", 8): 850,
          ("flat", 16): 850, ("corr", 16): 3700}


def timeout_for(gap_nm, ny):
    if ny == 16 and gap_nm <= 10:
        return 14400          # smallest cell at this tier; cost unmeasured
    return {8: 7200, 16: 10800}[ny]


def g1_hi(hod):
    """PFA-anchored eta band ceiling (sweep-007 rule)."""
    return max(25.0, 1.3 * eta_pfa(hod / 2.0)) if hod > 0 else 25.0


def load_prereg_annotations():
    """(mat, gap, lod, hod, ny) -> frozen v3.1 prediction record."""
    if not PREREG.exists():
        return {}
    frozen = json.loads(PREREG.read_text())
    out = {}
    for r in frozen.get("rows_gate", []):
        key = (r["material"], r["gap_nm"], r["lam_over_d"],
               r["h_over_d"], r["ny_per_lam"])
        out[key] = {"eta_pred": r["eta_pred"],
                    "pass_threshold": r["pass_threshold"],
                    "rule": r["rule"], "threshold_leg": r["threshold_leg"]}
    return out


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
    rids = [rid_of(*g) for g in SWEEP8_GRID]
    assert len(rids) == len(set(rids)), "duplicate run_ids"
    prereg = load_prereg_annotations()
    total, problems = 0, []
    if not PREREG.exists():
        problems.append("frozen prereg missing (sweep-008-hybrid-prereg.json)")
    for (mat, gap, lod, hod, ny), rid in zip(SWEEP8_GRID, rids):
        min_gap = gap * (1 - hod / 2.0)
        assert min_gap >= 5.0 - 1e-9 and lod * gap / 2.0 >= 5.0 - 1e-9, rid
        est = COST_S[("corr" if hod > 0 else "flat", ny)]
        total += est
        if hod > 0.0:
            in_grid = any(g[:3] == (mat, gap, lod) and g[3] == 0.0
                          and g[4] == ny for g in SWEEP8_GRID)
            if (mat, gap, lod, ny) not in flat_cache and not in_grid:
                problems.append(f"{rid}: NO flat baseline at ny{ny}")
        p = prereg.get((mat, gap, lod, hod, ny))
        tag = (f"pred={p['eta_pred']:7.4f} thr<={p['pass_threshold']:.0%}"
               if p else "  (flat / no gate)")
        print(f"  {rid:44s} ny{ny:<3} timeout={timeout_for(gap, ny):>6}s "
              f"est~{est:>5}s min_gap={min_gap:5.1f}nm {tag}")
    n_gate = sum(1 for g in SWEEP8_GRID
                 if (g[0], g[1], g[2], g[3], g[4]) in prereg)
    print(f"plan: {len(rids)} rows, est total ~{total / 3600:.1f} h; "
          f"{n_gate}/3 frozen gate rows covered")
    print(f"G8 seed: Au-10 ny8 eta "
          f"{eta_by_ny.get(('Au', 10, 1.0, 1.0), {}).get(8, 'MISSING')}")
    busy = container_busy()
    if busy:
        print(f"note: container busy (pid {busy[0]}, {busy[1]}) — live run "
              "would refuse; dry-run unaffected")
    if problems:
        print("PROBLEMS:\n " + "\n ".join(problems))
        return 1
    print("dry-run OK — grid valid, prereg frozen, no Docker touched")
    return 0


def live_instance() -> int | None:
    try:
        pid = int(PIDFILE.read_text().strip())
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().decode()
        if "run_t1_sweep8" in cmd and pid != os.getpid():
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
        print(f"sweep-008 already running (pid {other}) — exiting; "
              "resumable once that instance is gone", flush=True)
        return 0
    busy = container_busy()
    if busy:
        print(f"container busy: pid {busy[0]} ({busy[1]}) — the feasibility "
              "batch / CMA owns the container. Exiting (resumable).", flush=True)
        return 2
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))

    prereg = load_prereg_annotations()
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

    for material, gap_nm, lod, hod, ny in SWEEP8_GRID:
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
               "protocol": r["protocol"], "status": "ok", "sweep": 8,
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        row["config_hash"] = hashlib.sha256(json.dumps(
            {k: row[k] for k in ("material", "gap_nm", "lam_over_d",
                                 "h_over_d", "nwave", "protocol")},
            sort_keys=True).encode()).hexdigest()[:16]
        p = prereg.get((material, gap_nm, lod, hod, ny))
        if p:
            row["v31_prereg"] = p     # annotation only; not hashed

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
                PIDFILE.unlink(missing_ok=True)
                return 2
    print("SWEEP-008 COMPLETE", flush=True)
    PIDFILE.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
