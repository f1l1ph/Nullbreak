#!/usr/bin/env python3
"""T1 PEC-limit rerun of the run-001 champion: diffraction vs dispersion.

Pre-registered in `docs/t1-pec-limit-prereg.md` (2026-08-02). DO NOT edit
the predictions there after this runs.

The question: our reported beyond-PFA factor g = eta/eta_pfa = 0.311 at the
champion bundles TWO mechanisms, because eta_pfa uses PEC 1/gap^3 scaling
while eta is measured on real Au:

    g  =  [eta_pfa,mat / eta_pfa]  x  [eta / eta_pfa,mat]
          \____ dispersion ____/     \____ diffraction __/
                  0.183                      1.700

Running the SAME profile in the PEC limit sets the dispersion factor to 1
by construction, so the measured g_PEC isolates the diffraction factor.

    PREDICTION (frozen): g_PEC = eta_PEC / eta_pfa = 1.70 [1.3, 2.2]
    i.e. ABOVE 1 -- the champion BEATS PFA once material dispersion is
    removed. The 2026-07-23 report's attribution of g<1 to diffractive
    screening predicts g_PEC ~ 0.3-0.5 instead; these are cleanly
    distinguishable.

Two rows, both at the verify tier (ny=16, epr=4), Au champion geometry:
  1. PEC flat baseline  (h/d = 0)  -- needed to form eta_PEC
  2. PEC champion trapezoid

ONE-CONTAINER RULE: refuses to start while any sweep/CMA-ES runner owns
the container, and (unless --force) while run-002 has not yet written its
summary.json.

Run:   python scripts/t1_pec_limit.py --go
Check: python scripts/t1_pec_limit.py --dry-run      (no Docker)
"""
import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

from run_feasibility_batch import (container_busy, row_timeout,   # noqa: E402
                                   run_one_profile)
from foundry import profile_mesh as pm                            # noqa: E402
from foundry.profile_mesh import sinusoid, trapezoid              # noqa: E402

# run-001 champion, config_hash db34a8f080b2850f (winner_g8.json)
CHAMPION = {"hod": 1.79415427644803, "f": 0.4073392126256632,
            "alpha_deg": 88.7254760043042, "r_nm": 5.371571770592348}
GAP_NM, LOD, NWAVE, NY, EPR = 50.0, 1.0, 2, 16, 4
MATERIAL = "PEC"
RUN002_GATE = REPO / "data" / "t1_cmaes" / "run-002" / "summary.json"
OUT = REPO / "data" / "t1_cmaes" / "run-001" / "pec_limit.json"

# frozen pre-registration (docs/t1-pec-limit-prereg.md)
PREREG = {
    "eta_pfa_pec": 271.921,          # Profile.eta_pfa(), PEC 1/gap^3 scaling
    "eta_pfa_mat_au": 49.722,        # material-aware PFA, Au
    "eta_au_ny16": 84.541,           # measured, winner_g8.json
    "g_au_bundled": 0.3109,
    "predicted_diffraction_factor": 1.700,
    "predicted_g_pec": 1.700,
    "predicted_g_pec_ci": [1.3, 2.2],
    "predicted_eta_pec": 462.3,      # 1.700 * 271.921
    "predicted_eta_pec_ci": [353.5, 598.2],
    "falsifier": "g_pec < 1.0 refutes the dispersion-dominates reading and "
                 "restores the 2026-07-23 diffractive-screening attribution",
    "qc_flat_ratio_expected": 2.813,  # E_flat_PEC / E_flat_Au at 50 nm = 1/rho
    "qc_flat_ratio_tol": 0.10,
    "flat_au_ny16_energy": -0.3710409790605803,   # winner_g8.json flat16
}


def profiles():
    champ = trapezoid(CHAMPION["hod"], LOD, CHAMPION["f"],
                      CHAMPION["alpha_deg"], CHAMPION["r_nm"], GAP_NM)
    return sinusoid(0.0, LOD), champ


def gate(force: bool) -> None:
    busy = container_busy()
    if busy:
        raise SystemExit(f"container owned by pid {busy[0]} ({busy[1]}) — "
                         "one-container rule; wait for it to finish")
    if not force and not RUN002_GATE.exists():
        raise SystemExit(f"{RUN002_GATE} does not exist yet — run-002 still "
                         "owns the container. Use --force to override.")


def dry_run() -> int:
    flat, champ = profiles()
    print(f"material={MATERIAL} gap={GAP_NM}nm lod={LOD} ny={NY} epr={EPR}")
    print(f"champion s_min = {(1 - champ.max_z()) * GAP_NM:.4f} nm  "
          f"eta_pfa = {champ.eta_pfa():.3f}")
    total = 0
    for name, prof in (("flat", flat), ("champion", champ)):
        _txt, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY, elems_per_r=EPR)
        total += meta["cost_est_s"]
        print(f"  {name:<9} panels_est={meta['panels_total_est']:>4} "
              f"within_budget={meta['within_budget']} "
              f"cost_est_s={meta['cost_est_s']:.0f} "
              f"timeout={row_timeout(meta['cost_est_s'])}s")
    print(f"  total cost_est {total:.0f}s (~{total / 3600:.1f} h dielectric-"
          "equivalent; PEC halves the unknown count, so expect less)")
    print(f"  run-002 gate: {'OPEN' if RUN002_GATE.exists() else 'CLOSED'}")
    print(f"  container: {'BUSY' if container_busy() else 'free'}")
    print(f"\nprediction (frozen): g_pec = {PREREG['predicted_g_pec']} "
          f"{PREREG['predicted_g_pec_ci']}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--go", action="store_true", help="live Docker run")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true",
                    help="bypass the run-002 summary.json gate")
    args = ap.parse_args()
    if args.dry_run or not args.go:
        return dry_run()

    gate(args.force)
    flat, champ = profiles()
    result = {"prereg": PREREG, "material": MATERIAL, "gap_nm": GAP_NM,
              "lod": LOD, "ny": NY, "elems_per_r": EPR, "params": CHAMPION,
              "started": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    rows = {}
    for name, prof in (("flat_pec", flat), ("champion_pec", champ)):
        _txt, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY, elems_per_r=EPR)
        t0 = time.monotonic()
        r = run_one_profile(prof, material=MATERIAL, gap_nm=GAP_NM, lod=LOD,
                            ny=NY, nwave=NWAVE,
                            timeout=row_timeout(meta["cost_est_s"]),
                            elems_per_r=EPR)
        r["wall_s"] = round(time.monotonic() - t0, 1)
        rows[name] = r
        print(f"{name}: energy_cell={r['energy_cell']:.8g} "
              f"wall_s={r['wall_s']} panels={r.get('panels')}")
        OUT.write_text(json.dumps({**result, "rows": rows}, indent=2) + "\n")

    e_flat, e_champ = rows["flat_pec"]["energy_cell"], rows["champion_pec"]["energy_cell"]
    eta_pec = e_champ / e_flat
    g_pec = eta_pec / PREREG["eta_pfa_pec"]
    qc_ratio = e_flat / PREREG["flat_au_ny16_energy"]
    lo, hi = PREREG["predicted_g_pec_ci"]
    result.update({
        "rows": rows, "eta_pec": eta_pec, "g_pec": g_pec,
        "qc_flat_ratio": qc_ratio,
        "qc_flat_ratio_pass": bool(
            abs(qc_ratio - PREREG["qc_flat_ratio_expected"])
            / PREREG["qc_flat_ratio_expected"] < PREREG["qc_flat_ratio_tol"]),
        "prereg_hit": bool(lo <= g_pec <= hi),
        "prereg_direction_hit": bool(g_pec > 1.0),
        "finished": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(f"\neta_PEC = {eta_pec:.3f}   g_PEC = {g_pec:.4f}  "
          f"(predicted {PREREG['predicted_g_pec']} {PREREG['predicted_g_pec_ci']})")
    print(f"QC flat ratio {qc_ratio:.3f} vs {PREREG['qc_flat_ratio_expected']} "
          f"-> {'PASS' if result['qc_flat_ratio_pass'] else 'FAIL'}")
    print(f"prereg CI hit: {result['prereg_hit']}; "
          f"direction (g>1) hit: {result['prereg_direction_hit']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
