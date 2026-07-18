#!/usr/bin/env python3
"""T1-12a recommended (b): F1-F5 at epr=2, then F2 at epr=4.

Pass --dry-run to preview without Docker.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

from foundry import profile_mesh as pm
from run_feasibility_batch import (
    GAP_NM, LOD, MATERIAL, NWAVE, NY, OUT, PREREG,
    batch_rows, find_flat, load_flat_baseline, run_one_profile,
    row_timeout, write_or_verify_prereg, config_hash_of, g1_hi, decide,
)
from run_t1_sweep2 import flat_ref_per_area

DRY = "--dry-run" in sys.argv

def write_row(out_path, row):
    with open(out_path, "a") as fh:
        fh.write(json.dumps(row) + "\n")

# --- Step 1: F1-F5 at epr=2 ---
pm.ELEMS_PER_R = 2
print("=" * 60, flush=True)
print(f"PHASE 1: Feasibility batch at elems_per_r={pm.ELEMS_PER_R}", flush=True)
print("=" * 60, flush=True)

rows = batch_rows()
write_or_verify_prereg(rows)
flat, flat_src, flat_hash = load_flat_baseline()
if flat is None or flat == 0.0:
    raise SystemExit("missing/zero flat baseline — abort")

git_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO,
                         capture_output=True, text=True).stdout.strip()
OUT.parent.mkdir(parents=True, exist_ok=True)

done, etas = set(), {}
if OUT.exists():
    for ln in OUT.read_text().splitlines():
        row = json.loads(ln)
        done.add(row["run_id"])
        if row["status"] in ("ok", "QC_FLAG") and "eta" in row:
            etas[row["run_id"].split("-")[0]] = row["eta"]

for rid, prof in rows:
    if rid in done:
        print(f"  skip {rid} (already done)", flush=True)
        continue
    _txt, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY,
                                elems_per_r=pm.ELEMS_PER_R)
    cost_s = meta["cost_est_s"]
    panels = meta["panels_total_est"]
    eta_pfa = prof.eta_pfa()
    to_s = row_timeout(cost_s)
    print(f"  {rid:28s} eta_pfa={eta_pfa:7.4f} panels~{panels:>4} "
          f"cost~{cost_s:>6.0f}s timeout={to_s}s", flush=True)
    if DRY:
        continue
    try:
        r = run_one_profile(prof, timeout=to_s, elems_per_r=pm.ELEMS_PER_R)
    except Exception as exc:  # noqa: BLE001 — one bad row must not kill the batch
        print(f"  -> ROW FAILED ({type(exc).__name__}: {exc}) — continuing "
              "(row stays pending for the next resume)", flush=True)
        continue
    row = {"run_id": rid, "git_sha": git_sha, "material": MATERIAL,
           "gap_nm": GAP_NM, "lam_over_d": LOD, "nwave": NWAVE,
           "geometry_id": 2, "profile": prof.describe(),
           "energy_cell_scuff": r["energy_cell"],
           "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
           "panels": r["panels"], "protocol": {**r["protocol"],
               "elems_per_r": pm.ELEMS_PER_R},
           "flat_source": flat_src, "flat_config_hash": flat_hash,
           "status": "ok", "batch": "feasibility-recommended",
           "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    row["config_hash"] = config_hash_of(row)
    eta = r["energy_cell"] / flat
    row["eta"] = eta
    row["eta_pfa_profile"] = eta_pfa
    hi = g1_hi(prof)
    row["g1_band"] = [0.5, hi]
    if r["energy_cell"] == 0.0 or not (0.5 < eta < hi):
        row["status"] = "BUG"
        row["bug"] = f"G1 failed: eta={eta!r} (band 0.5-{hi:.1f})"
    else:
        ref = flat_ref_per_area(MATERIAL, GAP_NM * 1e-9)
        row["energy_per_area_J_m2_est"] = eta * ref
        row["energy_density_J_m3_est"] = eta * ref / (GAP_NM * 1e-9)
        ok_gpfa, det = pm.g_pfa_check(prof, eta)
        row["g_pfa"] = det
        if not ok_gpfa:
            row["status"] = "QC_FLAG"
            row["bug"] = f"G-PFA: eta/eta_pfa={det['ratio']:.3f} > {det['suspect_above']}"
        if rid.startswith("F1"):
            ok_gsin, sdet = pm.g_sin_check(eta)
            row["g_sin"] = sdet
            if not ok_gsin:
                row["status"] = "BUG"
                row["bug"] = (f"G-sin: eta={eta:.4f} vs {sdet['ref']} "
                              f"(dev {sdet['dev']:.1%})")
    if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
        row["status"] = "QC_FLAG"
        row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"
    write_row(OUT, row)
    if row["status"] in ("ok", "QC_FLAG"):
        etas[rid.split("-")[0]] = eta
    print(f"  -> [{row['status']}] eta={eta:.4f} ({r['wall_s']}s, "
          f"panels {r['panels']})", flush=True)
    if rid.startswith("F1") and row["status"] == "BUG":
        print("FABORT: F1 generator regression failed", flush=True)
        raise SystemExit(1)

if DRY:
    total_s = sum(pm.profile_geo(p, GAP_NM, NWAVE, NY,
                                 elems_per_r=2)[1]["cost_est_s"]
                  for _, p in rows)
    print(f"plan: {len(rows)} rows at epr=2, est ~{total_s/3600:.1f} h", flush=True)
    # also show Phase 2 cost
    f2_prof = [p for r, p in rows if r == "F2-trap-f0.5-a85-r5"][0]
    _, f2m = pm.profile_geo(f2_prof, GAP_NM, NWAVE, NY, elems_per_r=4)
    print(f"plan: F2-epr4 ~{f2m['cost_est_s']/3600:.1f} h", flush=True)
    print(f"total est ~{(total_s + f2m['cost_est_s'])/3600:.1f} h", flush=True)
    print("dry-run OK — no Docker touched", flush=True)
    raise SystemExit(0)

print(f"PHASE 1 COMPLETE — {len([r for r in rows if r[0] in {k.split('-')[0] for k in etas}])}/{len(rows)} rows", flush=True)

# --- Step 2: F2 repeat at epr=4 ---
pm.ELEMS_PER_R = 4
print("=" * 60, flush=True)
print(f"PHASE 2: F2 repeat at elems_per_r={pm.ELEMS_PER_R} (corner-mesh error)", flush=True)
print("=" * 60, flush=True)

for rid, prof in rows:
    if rid != "F2-trap-f0.5-a85-r5":
        continue
    if "F2-epr4" in done:
        print(f"  skip F2-epr4 (already done)", flush=True)
        break
    _txt, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY,
                                elems_per_r=pm.ELEMS_PER_R)
    to_s = row_timeout(meta["cost_est_s"])
    print(f"  F2-epr4 eta_pfa={prof.eta_pfa():.4f} "
          f"panels~{meta['panels_total_est']} "
          f"cost~{meta['cost_est_s']:.0f}s timeout={to_s}s", flush=True)
    try:
        r = run_one_profile(prof, timeout=to_s, elems_per_r=pm.ELEMS_PER_R)
    except Exception as exc:  # noqa: BLE001 — epr4 ladder is best-effort
        print(f"  -> F2-epr4 FAILED ({type(exc).__name__}: {exc}) — the epr2 "
              "decision stands PROVISIONALLY, corner-mesh ladder deferred "
              "(T1-12a contingency)", flush=True)
        break
    eta = r["energy_cell"] / flat
    row = {"run_id": "F2-epr4", "git_sha": git_sha, "material": MATERIAL,
           "gap_nm": GAP_NM, "lam_over_d": LOD, "nwave": NWAVE,
           "geometry_id": 2, "profile": prof.describe(),
           "energy_cell_scuff": r["energy_cell"],
           "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
           "panels": r["panels"], "protocol": {**r["protocol"],
               "elems_per_r": pm.ELEMS_PER_R},
           "flat_source": flat_src, "flat_config_hash": flat_hash,
           "status": "ok", "batch": "feasibility-recommended-epr4",
           "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    row["config_hash"] = config_hash_of(row)
    row["eta"] = eta
    row["eta_pfa_profile"] = prof.eta_pfa()
    hi = g1_hi(prof)
    row["g1_band"] = [0.5, hi]
    if r["energy_cell"] == 0.0 or not (0.5 < eta < hi):
        row["status"] = "BUG"
        row["bug"] = f"G1 failed: eta={eta!r} (band 0.5-{hi:.1f})"
    else:
        ref = flat_ref_per_area(MATERIAL, GAP_NM * 1e-9)
        row["energy_per_area_J_m2_est"] = eta * ref
        row["energy_density_J_m3_est"] = eta * ref / (GAP_NM * 1e-9)
        ok_gpfa, det = pm.g_pfa_check(prof, eta)
        row["g_pfa"] = det
        if not ok_gpfa:
            row["status"] = "QC_FLAG"
            row["bug"] = f"G-PFA: eta/eta_pfa={det['ratio']:.3f} > {det['suspect_above']}"
    if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
        row["status"] = "QC_FLAG"
        row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"
    write_row(OUT, row)
    epr2_eta = etas.get("F2")
    etas["F2"] = eta  # overwrite with epr=4 value for decision
    print(f"  -> [{row['status']}] eta={eta:.4f} ({r['wall_s']}s, "
          f"panels {r['panels']})", flush=True)
    if epr2_eta is not None:
        dev = abs(eta - epr2_eta) / epr2_eta
        status = "OK" if dev < 0.05 else "WARN"
        print(f"  Corner-mesh: epr4={eta:.4f} vs epr2={epr2_eta:.4f} "
              f"(dev {dev:.1%}) [{status}]", flush=True)
    break  # only F2

print("PHASE 2 COMPLETE", flush=True)

# --- Step 3: Decision ---
print("=" * 60, flush=True)
if all(k in etas for k in ("F1", "F2", "F4")):
    flag, detail = decide(etas)
    dp = OUT.parent / "feasibility-decision.json"
    dp.write_text(json.dumps(
        {"flag": flag, "detail": detail, "etas": etas,
         "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
        indent=1) + "\n")
    print(f"DECISION: {flag}", flush=True)
    print(f"  {detail['verdict']}", flush=True)
    if flag == "LAUNCH_L1a":
        print("NEXT: python scripts/t1_cmaes.py --go "
              "--out data/t1_cmaes/run-001 --seed 1", flush=True)
else:
    print("Decision deferred: missing F1/F2/F4 eta values", flush=True)

print("FEASIBILITY BATCH (RECOMMENDED) COMPLETE", flush=True)
