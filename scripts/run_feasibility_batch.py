#!/usr/bin/env python3
"""T1-12 feasibility batch: F1-F5 free-form profile rows (Blueprint 40 L1a gate).

The first non-sinusoid Casimir rows ever run in this repo. Five profiles
at ONE coordinate -- (Au, 50 nm, lam/d = 1.0, ny8, w2), the champion
family's shape-lever sweet spot per docs/t1-levelset-design.md SS4 --
validate the adaptive profile mesher AND measure the squareness/duty
lever in five evals:

  F1 sinusoid  h/d=1.0                    generator regression vs eta=2.218
  F2 trapezoid h/d=1.0 f=0.5 a=85 r=5nm   squareness lever head-on
  F3 trapezoid h/d=1.0 f=0.3 a=85 r=5nm   duty direction, groove-heavy
  F4 trapezoid h/d=1.0 f=0.7 a=85 r=5nm   duty direction, ridge-heavy
  F5 sawtooth  h/d=1.0                    first asymmetric row (+ G9 probe)

Flat baseline: REUSED from sweep-002 (Au-50nm-lod1-hod0.0-w2, hash-matched;
the mapping is recorded per row as flat_source/flat_config_hash). Machinery
= run_t1_sweep2 (scuffgeo, MIN-GAP xi rule, GL-8, CC BZ) with the corrugated
mesh coming from foundry.profile_mesh instead of the sinusoid template --
for F1 the two are byte-identical, which is the point of the row.

Pre-registration: eta_pfa per profile + the decision rule are FROZEN in
data/t1_surrogate/feasibility-batch-prereg.json before any measurement
(written by --dry-run or on first live start; later runs verify the frozen
values instead of overwriting). Decision rule (encoded in decide()):
  - max(F2,F4) >= 1.20 x F1  ->  LAUNCH_L1a (shape lever is real)
  - F2 AND F4 within +/-10% of F1 -> PROBE_L2 (PFA-fraction intuition
    fails at lam/d=1; measure once at lam/d=2 before abandoning)
  - anything else -> INCONCLUSIVE (document either way)

Gates per row: G1 (PFA-anchored band, hi = max(25, 1.3*eta_pfa[profile])),
G3 xi decay, G-sin on F1, G-PFA on every corrugated row, G9 when the
mirrored sawtooth row is run (--with-g9 adds F5m; the counter-plate is
flat so eta must be mirror-invariant). Actual panel counts are recorded
per row from the meshed .msh (budget estimate is verified post-hoc).

GATING (T1-10): sweep-007 owns the container. Live runs refuse to start
while any sweep pidfile points at a live runner, and require an explicit
--go flag (Filip's go, per TASK_QUEUE).

Run:   python scripts/run_feasibility_batch.py --go           (resumable)
       python scripts/run_feasibility_batch.py --go --with-g9 (adds F5m)
Check: python scripts/run_feasibility_batch.py --dry-run      (no Docker)

Output: data/t1_surrogate/feasibility-batch.jsonl
"""
import hashlib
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
from run_t1_sweep2 import flat_ref_per_area                 # noqa: E402
from foundry import profile_mesh as pm                      # noqa: E402
from foundry.profile_mesh import (                          # noqa: E402
    sawtooth, sinusoid, trapezoid)

MATERIAL, GAP_NM, LOD, NY, NWAVE = "Au", 50, 1.0, 8, 2
OUT = REPO / "data" / "t1_surrogate" / "feasibility-batch.jsonl"
PREREG = REPO / "data" / "t1_surrogate" / "feasibility-batch-prereg.json"
PIDFILE = REPO / "data" / "t1_surrogate" / "feasibility-batch.pid"
SWEEP_JSONLS = sorted((REPO / "data" / "t1_surrogate").glob("sweep-00?.jsonl"))
FLAT_RID = "Au-50nm-lod1-hod0.0-w2"     # sweep-002 flat baseline for eta
G1_LO = 0.5
G8_TOL = 0.10

DECISION_RULE = ("max(F2,F4) >= 1.20*F1 -> LAUNCH_L1a; "
                 "F2 and F4 both within +/-10% of F1 -> PROBE_L2 "
                 "(one lam/d=2 probe); else INCONCLUSIVE")


def batch_rows(with_g9=False):
    """The frozen F1-F5 grid (rid, profile). --with-g9 appends the mirrored
    sawtooth F5m so g9_check() has its second measurement."""
    rows = [
        ("F1-sin-hod1.0", sinusoid(1.0, LOD)),
        ("F2-trap-f0.5-a85-r5", trapezoid(1.0, LOD, 0.5, 85.0, 5.0, GAP_NM)),
        ("F3-trap-f0.3-a85-r5", trapezoid(1.0, LOD, 0.3, 85.0, 5.0, GAP_NM)),
        ("F4-trap-f0.7-a85-r5", trapezoid(1.0, LOD, 0.7, 85.0, 5.0, GAP_NM)),
        ("F5-saw-rise0.75", sawtooth(1.0, LOD, gap_nm=GAP_NM)),
    ]
    if with_g9:
        rows.append(("F5m-saw-rise0.75-mirror",
                     sawtooth(1.0, LOD, gap_nm=GAP_NM).mirror()))
    return rows


def find_flat(material, gap_nm, lod, ny, extra=()):
    """Scan committed sweep JSONLs (+ extras) for a flat baseline at ny.
    Returns (energy, source_str, config_hash) or (None, None, None)."""
    for src in list(SWEEP_JSONLS) + [Path(p) for p in extra]:
        if not src.exists():
            continue
        for ln in src.read_text().splitlines():
            if not ln.strip():
                continue
            row = json.loads(ln)
            if (row.get("status") == "ok" and row.get("h_over_d") == 0.0
                    and row.get("material") == material
                    and row.get("gap_nm") == gap_nm
                    and row.get("lam_over_d") == lod
                    and row.get("nwave") == 2
                    and row.get("protocol", {}).get("ny_per_lam", 8) == ny):
                return (row["energy_cell_scuff"],
                        f"{src.name}:{row['run_id']}",
                        row.get("config_hash"))
    return None, None, None


def load_flat_baseline():
    """The hash-matched sweep-002 flat baseline for the batch coordinate."""
    return find_flat(MATERIAL, GAP_NM, LOD, NY)


def container_busy():
    """The T1-10 gate: any live sweep/batch runner owns the container."""
    for pid_path in sorted(PIDFILE.parent.glob("*.pid")):
        try:
            pid = int(pid_path.read_text().strip())
            if pid == os.getpid():
                continue
            cmd = Path(f"/proc/{pid}/cmdline").read_bytes().decode()
            if "run_t1_sweep" in cmd or "feasibility" in cmd or "t1_cmaes" in cmd:
                return pid, pid_path.name
        except (FileNotFoundError, ValueError, ProcessLookupError):
            continue
    return None


def row_timeout(cost_est_s):
    """Container timeout: 3x the N^2 planning estimate, floored at
    21.6 ks (6 h), capped at 43.2 ks (12 h). Raised 2026-07-21:
    too many ny8 ny16 rows timed out at the old 10.8 ks floor."""
    return int(min(43200, max(21600, 3 * cost_est_s)))


def run_one_profile(profile, material=MATERIAL, gap_nm=GAP_NM, lod=LOD,
                    ny=NY, nwave=NWAVE, timeout=10800,
                    elems_per_r=pm.ELEMS_PER_R):
    """One SCUFF-EM eval of a profile row. Physics = run_t1_sweep2.run_one
    (MIN-GAP xi rule generalized to xi_max = 6/(d - max_z), GL-8, CC BZ);
    the corrugated mesh comes from profile_mesh. Records actual panel
    counts from the generated .msh files. ``elems_per_r`` is the corner
    resolution knob (T1-12a cost advisory: 2 = search tier, 4 = verify)."""
    d = gap_nm / 1000.0
    lam = lod * d
    lx = 2.0 * d
    corr_txt, meta = pm.profile_geo(profile, gap_nm, nwave, ny,
                                    elems_per_r=elems_per_r)
    if not meta["within_budget"]:
        raise RuntimeError(f"panel budget: est {meta['panels_total_est']} > "
                           f"cap {meta['panel_cap_total']} — reject pre-Docker")
    max_z_um = profile.max_z() * d
    xi_max = 6.0 / (d - max_z_um)          # MIN-GAP rule (generalized)
    nodes, w = np.polynomial.legendre.leggauss(s2.N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    w = 0.5 * xi_max * w

    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        (wd / "corr.geo").write_text(corr_txt)
        (wd / "flat.geo").write_text(pm.flat_geo(gap_nm, lod, nwave, ny))
        (wd / "plates.scuffgeo").write_text(s2.scuffgeo(material, lx, d))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        # peak-RSS instrumentation (2026-07-18 OOM incident: scuff-cas3D
        # hit 2.4+ GB at ~400 panels — the periodic-GF interpolation
        # tables scale with the FINEST mesh element, not panel count;
        # every row records its peak so a measured RAM gate can be built)
        inner = (
            "set -e; "
            "gmsh -2 corr.geo -format msh2 -o corr.msh >/dev/null 2>&1; "
            "gmsh -2 flat.geo -format msh2 -o flat.msh >/dev/null 2>&1; "
            "TV=''; test -x /usr/bin/time && TV='/usr/bin/time -v'; "
            "$TV scuff-cas3D --geometry plates.scuffgeo --Energy --XiFile xi.dat "
            f"--BZIMethod CC --BZIOrder {s2.BZI_ORDER} --FileBase run >log 2>&1")
        # --cidfile + kill-on-failure: a killed docker CLIENT does not stop
        # the container (2026-07-18: a timed-out F4 left scuff running for
        # hours against a deleted bind-mount)
        cid = wd / "cid"
        try:
            subprocess.run(["docker", "run", "--rm", f"--cidfile={cid}",
                            "-v", f"{wd}:/work", "-w", "/work",
                            s2.SCUFF_IMAGE, "bash", "-lc", inner],
                           check=True, timeout=timeout)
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
        # mesh-quality telemetry: FIPPI irregularity warnings flag slivers
        scuff_warnings = log_txt.count("panel integration irregularities")
        panels = {name: pm.count_msh_triangles((wd / f"{name}.msh").read_text())
                  for name in ("corr", "flat")}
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
            "panels": panels, "peak_rss_gb": peak_rss_gb,
            "scuff_warnings": scuff_warnings, "mesh_meta": meta,
            "protocol": {"nwave": nwave, "ny_per_lam": ny, "nx": pm.NX,
                         "lx_um": lx, "bzi": s2.BZI_ORDER, "n_xi": s2.N_XI,
                         "xi_max": xi_max, "image": s2.SCUFF_IMAGE,
                         "mesher": "profile_mesh-v1",
                         "profile": profile.describe()}}


def config_hash_of(row):
    return hashlib.sha256(json.dumps(
        {k: row[k] for k in ("material", "gap_nm", "lam_over_d", "nwave",
                             "profile", "protocol")},
        sort_keys=True).encode()).hexdigest()[:16]


def g1_hi(profile):
    """PFA-anchored eta band ceiling (sweep-007 rule, per-profile PFA)."""
    return max(25.0, 1.3 * profile.eta_pfa())


def prereg_payload(rows):
    payload = {"coordinate": {"material": MATERIAL, "gap_nm": GAP_NM,
                              "lam_over_d": LOD, "ny": NY, "nwave": NWAVE},
               "decision_rule": DECISION_RULE, "rows": {}}
    for rid, prof in rows:
        _txt, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY)
        payload["rows"][rid] = {
            "profile": prof.describe(), "eta_pfa": round(prof.eta_pfa(), 6),
            "panels_total_est": meta["panels_total_est"],
            "cost_est_s": meta["cost_est_s"]}
    return payload


def write_or_verify_prereg(rows):
    """Freeze eta_pfa predictions BEFORE measurement; verify if frozen."""
    payload = prereg_payload(rows)
    if PREREG.exists():
        frozen = json.loads(PREREG.read_text())
        for rid, pred in payload["rows"].items():
            old = frozen["rows"].get(rid)
            if old and abs(old["eta_pfa"] - pred["eta_pfa"]) > 1e-6:
                raise SystemExit(f"prereg mismatch for {rid}: frozen eta_pfa "
                                 f"{old['eta_pfa']} vs computed {pred['eta_pfa']}"
                                 " — the generator changed after freezing")
        return frozen, False
    payload["frozen_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    PREREG.parent.mkdir(parents=True, exist_ok=True)
    PREREG.write_text(json.dumps(payload, indent=1) + "\n")
    return payload, True


def decide(etas: dict):
    """The pre-registered decision rule. etas maps F-rid prefix ('F1'..) to
    measured eta. Returns (flag, detail)."""
    f1, f2, f4 = etas["F1"], etas["F2"], etas["F4"]
    best = max(f2, f4)
    detail = {"F1": f1, "F2": f2, "F4": f4, "best_trap_over_sin": best / f1,
              "rule": DECISION_RULE}
    if best >= 1.20 * f1:
        return "LAUNCH_L1a", {**detail,
                              "verdict": "shape lever is real — launch the "
                                         "L1a CMA-ES (scripts/t1_cmaes.py)"}
    if abs(f2 - f1) / f1 <= 0.10 and abs(f4 - f1) / f1 <= 0.10:
        return "PROBE_L2", {**detail,
                            "verdict": "PFA-fraction intuition fails for "
                                       "squared profiles at lam/d=1 — measure "
                                       "once at lam/d=2 before abandoning"}
    return "INCONCLUSIVE", {**detail,
                            "verdict": "between the pre-registered bands — "
                                       "document and re-plan"}


def dry_run(with_g9=False) -> int:
    rows = batch_rows(with_g9)
    rids = [rid for rid, _ in rows]
    assert len(rids) == len(set(rids)), "duplicate run_ids"
    prereg, fresh = write_or_verify_prereg(rows)
    flat, flat_src, flat_hash = load_flat_baseline()
    total, problems = 0, []
    for rid, prof in rows:
        ok, cdet = pm.validate_constraints(prof, GAP_NM)
        if not ok:
            problems.append(f"{rid}: {cdet['violation']}")
        _txt, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY)
        if not meta["within_budget"]:
            problems.append(f"{rid}: panel budget {meta['panels_total_est']} "
                            f"> {meta['panel_cap_total']}")
        total += meta["cost_est_s"]
        print(f"  {rid:28s} eta_pfa={prof.eta_pfa():7.4f} "
              f"panels~{meta['panels_total_est']:>4} "
              f"cost~{meta['cost_est_s']:>6.0f}s "
              f"timeout={row_timeout(meta['cost_est_s'])}s "
              f"min_gap={cdet['min_gap_nm']:.1f}nm "
              f"slope={cdet['max_slope']:.1f}")
    print(f"plan: {len(rows)} rows, est total ~{total / 3600:.1f} h "
          f"(N^2 panel-scaling estimate; the design's ~1.4 h assumed "
          f"ny8-like panel counts — corner-resolved trapezoids carry more)")
    print(f"prereg: {'FROZEN NOW' if fresh else 'verified vs frozen'} "
          f"({PREREG.name})")
    if flat is None:
        problems.append(f"NO flat baseline {FLAT_RID} in sweep-002")
    else:
        print(f"flat baseline: {flat_src} E={flat:.6e} hash={flat_hash}")
    busy = container_busy()
    if busy:
        print(f"note: container busy (pid {busy[0]}, {busy[1]}) — live run "
              "would refuse; dry-run unaffected")
    if problems:
        print("PROBLEMS:\n " + "\n ".join(problems))
        return 1
    print("dry-run OK — profiles valid, prereg frozen, no Docker touched")
    return 0


def main() -> int:
    with_g9 = "--with-g9" in sys.argv
    if "--dry-run" in sys.argv:
        return dry_run(with_g9)
    if "--go" not in sys.argv:
        print("REFUSING live run: the feasibility batch is gated on "
              "sweep-007 completion + Filip's go (TASK_QUEUE T1-12). "
              "Pass --go once cleared, or --dry-run to validate.")
        return 2
    busy = container_busy()
    if busy:
        print(f"container busy: pid {busy[0]} ({busy[1]}) — sweep-007 owns "
              "the container until it completes. Exiting (resumable).")
        return 2
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))

    rows = batch_rows(with_g9)
    write_or_verify_prereg(rows)
    flat, flat_src, flat_hash = load_flat_baseline()
    if flat is None or flat == 0.0:
        print(f"missing/zero flat baseline {FLAT_RID} — abort")
        return 1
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
            print(f"skip {rid}", flush=True)
            continue
        _txt, meta = pm.profile_geo(prof, GAP_NM, NWAVE, NY)
        r = run_one_profile(prof, timeout=row_timeout(meta["cost_est_s"]))
        row = {"run_id": rid, "git_sha": git_sha, "material": MATERIAL,
               "gap_nm": GAP_NM, "lam_over_d": LOD, "nwave": NWAVE,
               "geometry_id": 2, "profile": prof.describe(),
               "energy_cell_scuff": r["energy_cell"],
               "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
               "panels": r["panels"], "peak_rss_gb": r.get("peak_rss_gb"),
               "protocol": r["protocol"],
               "flat_source": flat_src, "flat_config_hash": flat_hash,
               "status": "ok", "batch": "feasibility-1",
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        row["config_hash"] = config_hash_of(row)

        eta = r["energy_cell"] / flat
        row["eta"] = eta
        row["eta_pfa_profile"] = prof.eta_pfa()
        hi = g1_hi(prof)
        row["g1_band"] = [G1_LO, hi]
        if r["energy_cell"] == 0.0 or not (G1_LO < eta < hi):
            row["status"] = "BUG"
            row["bug"] = f"G1 failed: eta={eta!r} (band {G1_LO}-{hi:.1f})"
        else:
            ref = flat_ref_per_area(MATERIAL, GAP_NM * 1e-9)
            row["energy_per_area_J_m2_est"] = eta * ref
            row["energy_density_J_m3_est"] = eta * ref / (GAP_NM * 1e-9)
            ok, det = pm.g_pfa_check(prof, eta)
            row["g_pfa"] = det
            if not ok:
                row["status"] = "QC_FLAG"
                row["bug"] = (f"G-PFA: eta/eta_pfa={det['ratio']:.3f} > "
                              f"{det['suspect_above']}")
            if rid.startswith("F1"):
                ok, det = pm.g_sin_check(eta)
                row["g_sin"] = det
                if not ok:
                    row["status"] = "BUG"
                    row["bug"] = (f"G-sin: eta={eta:.4f} vs {det['ref']} "
                                  f"(dev {det['dev']:.1%}) — generator "
                                  "regression FAILED")
            if rid.startswith("F5m") and "F5" in etas:
                ok, det = pm.g9_check(etas["F5"], eta)
                row["g9"] = det
                if not ok:
                    row["status"] = "BUG"
                    row["bug"] = f"G9 mirror dev {det['dev']:.1%} > {det['tol']:.0%}"
        if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
            row["status"] = "QC_FLAG"
            row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"

        with OUT.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        if row["status"] in ("ok", "QC_FLAG"):
            etas[rid.split("-")[0]] = eta
        print(f"{rid}: E={r['energy_cell']:.5e} eta={eta:.4f} "
              f"[{row['status']}] ({r['wall_s']}s, "
              f"panels {r['panels']})", flush=True)
        if rid.startswith("F1") and row["status"] == "BUG":
            print("F1 generator regression failed — aborting the batch "
                  "(non-sinusoid rows are untrustworthy)", flush=True)
            PIDFILE.unlink(missing_ok=True)
            return 1

    if all(k in etas for k in ("F1", "F2", "F4")):
        flag, detail = decide(etas)
        decision_path = OUT.parent / "feasibility-decision.json"
        decision_path.write_text(json.dumps(
            {"flag": flag, "detail": detail, "etas": etas,
             "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")},
            indent=1) + "\n")
        print(f"DECISION: {flag} — {detail['verdict']}", flush=True)
    print("FEASIBILITY BATCH COMPLETE", flush=True)
    PIDFILE.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
