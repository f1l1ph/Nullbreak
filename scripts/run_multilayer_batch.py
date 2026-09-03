#!/usr/bin/env python3
"""T1-ML: multilayer (coated-stack) Casimir batch — sprint track 1.

First multi-region SCUFF-EM rows in the repo. Lower plate = substrate
half-space + coating of thickness t with the standard sinusoid corrugation
etched into the coating; upper plate = flat Au. Four regions (Substrate |
Coating | Gap vacuum | UpperSlab), three surfaces (substrate-coating
interface, corrugated coating-vacuum, flat upper), 1D lattice, the exact
sweep-002 protocol otherwise (MIN-GAP xi rule, GL-8, CC BZ, w2).

Mean-plane convention: the corrugated surface oscillates +-h/2 about z=0
(as every sweep row); the interface plane sits at z_if = -(h/2 + t) in
BOTH the corrugated row and its flat baseline (t = coating remaining
under the deepest groove; flat stack therefore carries h/2 + t of
coating). The differential eta = E_corr/E_flat cancels edge and
discretization bias exactly as in the single-material protocol.

Physics hypothesis (pre-registered; the interesting one): a flat coated
stack can never beat bulk coating material (Lifshitz: 10 nm Au on Si =
0.948 of bulk Au at 50 nm — scripts/lifshitz_multilayer.py), but an
ETCHED coating puts substrate near the groove floors and metal at the
ridge tops — a lateral material contrast invisible to flat-stack theory.
The batch measures whether eta(coated, corrugated) escapes the
[eta(sub), eta(coat)] interval that a no-contrast picture predicts.

Gates: G1 (eta band from parent materials x1.3), G2-ML (each flat-stack
row's E vs the coated-Lifshitz anchor: sign + the stack RATIO to the
measured single-material flat rows — this validates the multi-region
scuffgeo plumbing before any corrugated row is trusted), G3 xi decay,
panel budget, peak-RSS + FIPPI telemetry (2026-07-18 lessons).

Prereg: data/t1_surrogate/multilayer-batch-prereg.json — frozen before
measurement: coated-Lifshitz flat E/A per stack + the eta interval
hypothesis per corrugated row. Never overwritten.

GATING: refuses live runs while any runner owns the container, and
without --go. Queue position: after the L1a chain (autopilot handles it).

Run:   python scripts/run_multilayer_batch.py --go        (resumable)
Check: python scripts/run_multilayer_batch.py --dry-run   (no Docker)

Output: data/t1_surrogate/multilayer-batch.jsonl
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
from run_t1_sweep import MATERIAL_BLOCKS, MATERIAL_NAMES    # noqa: E402
from lifshitz_ref import EPS, lifshitz_E_per_A              # noqa: E402
from lifshitz_multilayer import lifshitz_coated_E_per_A     # noqa: E402
from run_feasibility_batch import container_busy, row_timeout  # noqa: E402
from foundry import profile_mesh as pm                      # noqa: E402

MAT_UPPER = "Au"                       # champion-coordinate upper plate
GAP_NM, LOD, HOD, NY, NWAVE = 50, 1.0, 1.0, 8, 2
MIN_COAT_NM = pm.MIN_FEATURE_NM        # coating under grooves >= 5 nm
OUT = REPO / "data" / "t1_surrogate" / "multilayer-batch.jsonl"
PREREG = REPO / "data" / "t1_surrogate" / "multilayer-batch-prereg.json"
PIDFILE = REPO / "data" / "t1_surrogate" / "multilayer-batch.pid"
FAIL_DIR = REPO / "data" / "t1_surrogate" / "multilayer-batch-failures"
G1_LO = 0.5

# measured single-material eta anchors at (50 nm, lod 1, hod 1.0, ny8):
# the no-contrast interval hypothesis per coated row (sweep-002 truths)
ETA_PURE = {"Au": 2.217823816618929, "Si": 2.2405540102063317,
            "SiO2": None}   # SiO2 filled from sweep-002 at load time

# frozen ML grid: (rid_stub, coat, sub, t_nm). Each config runs its own
# flat-stack baseline first (same iface displacement), then the corr row.
ML_GRID = [
    ("ML1", "Au", "Si", 10.0),     # thin-metal coat: contrast head-on
    ("ML2", "Au", "Si", 20.0),     # skin-depth scan (c/wp ~ 22 nm)
    ("ML3", "Au", "SiO2", 10.0),   # weakest-coupler substrate contrast
    ("ML4", "Si", "Au", 10.0),     # inverted stack: dielectric spacer
]


def _sio2_eta():
    src = REPO / "data" / "t1_surrogate" / "sweep-002.jsonl"
    for ln in src.read_text().splitlines():
        r = json.loads(ln)
        if (r.get("run_id") == "SiO2-50nm-lod1-hod1.0-w2"
                and r.get("status") == "ok"):
            return r["eta"]
    return None


def scuffgeo_layered(coat, sub, lx_um, gap_um, iface_disp_um):
    """Four-region, three-surface periodic geometry. Meshes: corr.msh
    (coating-vacuum, profile about z=0), iface.msh (substrate-coating,
    displaced DOWN), flat.msh (upper, displaced UP by the gap)."""
    if coat == sub:
        raise ValueError("coat == sub is a bulk plate, not a stack")
    mats = []
    for m in dict.fromkeys((MAT_UPPER, coat, sub)):   # unique, ordered
        mats.append(MATERIAL_BLOCKS[m])
    lattice = f"LATTICE\n\tVECTOR {lx_um!r} 0.0\nENDLATTICE\n"
    # MATERIAL_BLOCKS entries carry no trailing newline: join with one,
    # else "ENDMATERIALMATERIAL ..." (the 2026-07-28 8/8 syntax error).
    return lattice + "\n".join(mats) + f"""
REGION UpperSlab MATERIAL {MATERIAL_NAMES[MAT_UPPER]}
REGION Gap       MATERIAL Vacuum
REGION Coating   MATERIAL {MATERIAL_NAMES[coat]}
REGION Substrate MATERIAL {MATERIAL_NAMES[sub]}
SURFACE CorrSurface
\tMESHFILE corr.msh
\tREGIONS Coating Gap
ENDOBJECT
SURFACE IfaceSurface
\tMESHFILE iface.msh
\tREGIONS Substrate Coating
\tDISPLACED 0 0 {-float(iface_disp_um)!r}
ENDOBJECT
SURFACE UpperSurface
\tMESHFILE flat.msh
\tREGIONS UpperSlab Gap
\tDISPLACED 0 0 {float(gap_um)!r}
ENDOBJECT
"""


def stack_params(t_nm, hod=HOD, gap_nm=GAP_NM):
    """Geometry numbers shared by a config's flat + corr rows."""
    d_um = gap_nm / 1000.0
    iface_disp_um = (hod / 2.0) * d_um + t_nm / 1000.0
    return d_um, iface_disp_um


def _save_failure_log(wd, run_id):
    """Copy the container log out of a doomed TemporaryDirectory before
    cleanup. Returns the saved path (log content may be empty if the
    container never got far enough to write anything)."""
    log_txt = (wd / "log").read_text() if (wd / "log").exists() else (
        "(no log file — container exited before writing one)\n")
    FAIL_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    diag_path = FAIL_DIR / f"{run_id or 'row'}-{ts}.log"
    diag_path.write_text(log_txt)
    return diag_path, log_txt


def run_one_layered(coat, sub, t_nm, hod, timeout=10800, run_id=None):
    """One SCUFF eval of a coated row (hod=0 -> the flat-stack baseline).
    Hardened per the 2026-07-18 incidents: cidfile kill, peak RSS,
    FIPPI warning count."""
    d = GAP_NM / 1000.0
    lam = LOD * d
    lx = 2.0 * d
    _d, iface = stack_params(t_nm)
    amp = (hod * d) / 2.0
    xi_max = 6.0 / (d - amp)               # MIN-GAP rule (amp=0 for flats)
    nodes, w = np.polynomial.legendre.leggauss(s2.N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    w = 0.5 * xi_max * w

    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        (wd / "corr.geo").write_text(
            pm._legacy_sinusoid_geo(lam, NWAVE, lx, amp, NY))
        (wd / "iface.geo").write_text(pm.flat_geo(GAP_NM, LOD, NWAVE, NY))
        (wd / "flat.geo").write_text(pm.flat_geo(GAP_NM, LOD, NWAVE, NY))
        (wd / "plates.scuffgeo").write_text(
            scuffgeo_layered(coat, sub, lx, d, iface))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        inner = (
            "set -e; "
            "gmsh -2 corr.geo -format msh2 -o corr.msh >log 2>&1; "
            "gmsh -2 iface.geo -format msh2 -o iface.msh >>log 2>&1; "
            "gmsh -2 flat.geo -format msh2 -o flat.msh >>log 2>&1; "
            "TV=''; test -x /usr/bin/time && TV='/usr/bin/time -v'; "
            "$TV scuff-cas3D --geometry plates.scuffgeo --Energy --XiFile xi.dat "
            f"--BZIMethod CC --BZIOrder {s2.BZI_ORDER} --FileBase run >>log 2>&1")
        cid = wd / "cid"
        try:
            subprocess.run(["docker", "run", "--rm", f"--cidfile={cid}",
                            "-v", f"{wd}:/work", "-w", "/work",
                            s2.SCUFF_IMAGE, "bash", "-lc", inner],
                           check=True, timeout=timeout)
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as exc:
            if cid.exists():
                subprocess.run(["docker", "kill", cid.read_text().strip()],
                               capture_output=True)
            diag_path, log_txt = _save_failure_log(wd, run_id)
            raise RuntimeError(
                f"{type(exc).__name__}: {exc} — container log saved to "
                f"{diag_path}\n--- log tail ---\n{log_txt[-2000:]}") from exc
        except KeyboardInterrupt:
            if cid.exists():
                subprocess.run(["docker", "kill", cid.read_text().strip()],
                               capture_output=True)
            _save_failure_log(wd, run_id)
            raise
        log_txt = (wd / "log").read_text() if (wd / "log").exists() else ""
        mrss = re.search(r"Maximum resident set size \(kbytes\): (\d+)",
                         log_txt)
        peak_rss_gb = round(int(mrss.group(1)) / 1e6, 3) if mrss else None
        scuff_warnings = log_txt.count("panel integration irregularities")
        panels = {n: pm.count_msh_triangles((wd / f"{n}.msh").read_text())
                  for n in ("corr", "iface", "flat")}
        integrand = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                integrand[float(p[1])] = float(p[2])
    if len(integrand) != s2.N_XI:
        raise RuntimeError(f"expected {s2.N_XI} xi points, got {len(integrand)}")
    vals = [integrand[min(integrand, key=lambda g: abs(g - x))] for x in xi]
    energy = float(np.dot(w, vals))
    top_frac = abs(vals[-1]) / max(abs(v) for v in vals)
    return {"energy_cell": energy, "xi_top_frac": top_frac,
            "wall_s": round(time.monotonic() - t0, 1), "panels": panels,
            "peak_rss_gb": peak_rss_gb, "scuff_warnings": scuff_warnings,
            "protocol": {"nwave": NWAVE, "ny_per_lam": NY, "nx": pm.NX,
                         "lx_um": lx, "bzi": s2.BZI_ORDER, "n_xi": s2.N_XI,
                         "xi_max": xi_max, "image": s2.SCUFF_IMAGE,
                         "stack": {"upper": MAT_UPPER, "coat": coat,
                                   "sub": sub, "t_nm": t_nm,
                                   "iface_disp_um": iface}}}


def eta_interval(coat, sub):
    """The no-contrast hypothesis interval from parent-material etas."""
    vals = [v for v in (ETA_PURE.get(coat), ETA_PURE.get(sub))
            if v is not None]
    return (min(vals), max(vals)) if len(vals) == 2 else (None, None)


def prereg_payload():
    if ETA_PURE["SiO2"] is None:
        ETA_PURE["SiO2"] = _sio2_eta()
    rows = {}
    d_m = GAP_NM * 1e-9
    for rid, coat, sub, t_nm in ML_GRID:
        if t_nm < MIN_COAT_NM - 1e-9:
            raise ValueError(f"{rid}: coating {t_nm} nm < {MIN_COAT_NM} floor")
        t_flat_m = (HOD / 2.0) * d_m + t_nm * 1e-9   # flat-row coat thickness
        e_flat = lifshitz_coated_E_per_A(
            d_m, EPS[MAT_UPPER], EPS[coat], EPS[sub], t_flat_m)
        lo, hi = eta_interval(coat, sub)
        rows[rid] = {
            "stack": {"upper": MAT_UPPER, "coat": coat, "sub": sub,
                      "t_nm": t_nm},
            "flat_E_per_A_lifshitz_J_m2": e_flat,
            "flat_ratio_vs_bulk_upper": e_flat / lifshitz_E_per_A(
                d_m, EPS[MAT_UPPER]),
            "eta_interval_no_contrast": [lo, hi],
            "hypothesis": ("eta outside [lo, hi] (beyond mesh tolerance) "
                           "= the lateral ridge/groove material contrast "
                           "is a real lever the flat-stack theory misses"),
        }
    return {"coordinate": {"upper": MAT_UPPER, "gap_nm": GAP_NM,
                           "lam_over_d": LOD, "h_over_d": HOD, "ny": NY,
                           "nwave": NWAVE,
                           "convention": "mean-plane; iface fixed at "
                                         "-(h/2 + t) in flat AND corr"},
            "rows": rows,
            "g2_ml": "each flat-stack row: sign negative AND the measured "
                     "stack/bulk-Au flat ratio within 20% of the coated-"
                     "Lifshitz ratio (validates multi-region plumbing)"}


def write_or_verify_prereg():
    payload = prereg_payload()
    if PREREG.exists():
        frozen = json.loads(PREREG.read_text())
        for rid, pred in payload["rows"].items():
            old = frozen["rows"].get(rid)
            if old and abs(old["flat_E_per_A_lifshitz_J_m2"]
                           - pred["flat_E_per_A_lifshitz_J_m2"]) \
                    > 1e-6 * abs(pred["flat_E_per_A_lifshitz_J_m2"]):
                raise SystemExit(f"prereg mismatch for {rid} — the Lifshitz "
                                 "reference changed after freezing")
        return frozen, False
    payload["frozen_utc"] = datetime.now(timezone.utc).isoformat(
        timespec="seconds")
    PREREG.parent.mkdir(parents=True, exist_ok=True)
    PREREG.write_text(json.dumps(payload, indent=1) + "\n")
    return payload, True


def batch_rows():
    """(run_id, coat, sub, t_nm, hod) — flat baseline precedes its corr."""
    rows = []
    for rid, coat, sub, t_nm in ML_GRID:
        rows.append((f"{rid}f-{coat}{t_nm:g}on{sub}-flat", coat, sub,
                     t_nm, 0.0))
        rows.append((f"{rid}-{coat}{t_nm:g}on{sub}-hod{HOD:g}", coat, sub,
                     t_nm, HOD))
    return rows


COST_EST_S = 2100      # 288 panels, N^2 from 950 s @ 192 (both row kinds)


def dry_run() -> int:
    rows = batch_rows()
    rids = [r[0] for r in rows]
    assert len(rids) == len(set(rids)), "duplicate run_ids"
    prereg, fresh = write_or_verify_prereg()
    problems = []
    for rid, coat, sub, t_nm, hod in rows:
        d_um, iface = stack_params(t_nm)
        geo = scuffgeo_layered(coat, sub, 2 * d_um, d_um, iface)
        assert len(re.findall(r"^SURFACE ", geo, re.M)) == 3
        assert len(re.findall(r"^REGION ", geo, re.M)) == 4
        stub = rid.split("-")[0].rstrip("f")
        lo, hi = prereg["rows"][stub]["eta_interval_no_contrast"]
        print(f"  {rid:32s} iface@-{iface * 1000:5.1f}nm est~{COST_EST_S}s "
              f"panels~288+meta "
              + (f"eta_hyp=[{lo:.3f},{hi:.3f}]" if hod > 0 and lo else ""))
    total = len(rows) * COST_EST_S
    print(f"plan: {len(rows)} rows (~{total / 3600:.1f} h), prereg "
          f"{'FROZEN NOW' if fresh else 'verified vs frozen'}")
    for rid, cfg in prereg["rows"].items():
        print(f"  {rid}: flat Lifshitz {cfg['flat_E_per_A_lifshitz_J_m2']:.4e}"
              f" J/m^2 = {cfg['flat_ratio_vs_bulk_upper']:.3f}x bulk-Au flat")
    busy = container_busy()
    if busy:
        print(f"note: container busy (pid {busy[0]}, {busy[1]}) — live run "
              "would refuse; dry-run unaffected")
    if problems:
        print("PROBLEMS:\n " + "\n ".join(problems))
        return 1
    print("dry-run OK — stacks valid, prereg frozen, no Docker touched")
    return 0


def main() -> int:
    if "--dry-run" in sys.argv:
        return dry_run()
    if "--go" not in sys.argv:
        print("REFUSING live run: T1-ML is queued behind the L1a chain "
              "(autopilot dispatches it). Pass --go once the container is "
              "yours, or --dry-run to validate.")
        return 2
    busy = container_busy()
    if busy:
        print(f"container busy: pid {busy[0]} ({busy[1]}) — exiting "
              "(resumable).")
        return 2
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))

    ETA_PURE["SiO2"] = _sio2_eta()
    prereg, _ = write_or_verify_prereg()
    git_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO,
                             capture_output=True, text=True).stdout.strip()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    done, flat_cache = set(), {}
    if OUT.exists():
        for ln in OUT.read_text().splitlines():
            row = json.loads(ln)
            done.add(row["run_id"])
            if row["status"] == "ok" and row["h_over_d"] == 0.0:
                st = row["protocol"]["stack"]
                flat_cache[(st["coat"], st["sub"], st["t_nm"])] = \
                    row["energy_cell_scuff"]

    d_m = GAP_NM * 1e-9
    bulk_flat_ref = lifshitz_E_per_A(d_m, EPS[MAT_UPPER])
    for rid, coat, sub, t_nm, hod in batch_rows():
        if rid in done:
            print(f"skip {rid}", flush=True)
            continue
        try:
            r = run_one_layered(coat, sub, t_nm, hod,
                                timeout=row_timeout(COST_EST_S), run_id=rid)
        except Exception as exc:  # noqa: BLE001
            print(f"{rid}: ROW FAILED ({type(exc).__name__}: {exc}) — "
                  "continuing", flush=True)
            continue
        stub = rid.split("-")[0].rstrip("f")
        row = {"run_id": rid, "git_sha": git_sha, "material": f"{coat}/{sub}",
               "gap_nm": GAP_NM, "lam_over_d": LOD, "h_over_d": hod,
               "nwave": NWAVE, "geometry_id": 3,
               "energy_cell_scuff": r["energy_cell"],
               "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
               "panels": r["panels"], "peak_rss_gb": r["peak_rss_gb"],
               "scuff_warnings": r["scuff_warnings"],
               "protocol": r["protocol"], "status": "ok",
               "batch": "multilayer-1",
               "timestamp": datetime.now(timezone.utc).isoformat(
                   timespec="seconds")}
        row["config_hash"] = hashlib.sha256(json.dumps(
            {k: row[k] for k in ("material", "gap_nm", "lam_over_d",
                                 "h_over_d", "nwave", "protocol")},
            sort_keys=True).encode()).hexdigest()[:16]

        if hod == 0.0:
            flat_cache[(coat, sub, t_nm)] = r["energy_cell"]
            pred = prereg["rows"][stub]
            # G2-ML: sign + stack/bulk ratio vs the coated-Lifshitz anchor
            if r["energy_cell"] >= 0:
                row["status"] = "BUG"
                row["bug"] = "G2-ML: flat stack energy must be negative"
            else:
                lif_ratio = pred["flat_ratio_vs_bulk_upper"]
                row["g2_ml_lifshitz_ratio"] = lif_ratio
                row["note"] = ("stack/bulk flat ratio checked against "
                               "coated Lifshitz in the audit (needs the "
                               "measured bulk flat at the same mesh)")
        else:
            flat = flat_cache.get((coat, sub, t_nm))
            if flat is None or flat == 0.0:
                row["status"] = "BUG"
                row["bug"] = "missing/zero flat-stack baseline"
            else:
                eta = r["energy_cell"] / flat
                row["eta"] = eta
                pred = prereg["rows"][stub]
                lo, hi = pred["eta_interval_no_contrast"]
                row["eta_interval_no_contrast"] = [lo, hi]
                band_hi = max(25.0, 1.3 * hi) if hi else 25.0
                if r["energy_cell"] == 0.0 or not (G1_LO < eta < band_hi):
                    row["status"] = "BUG"
                    row["bug"] = f"G1 failed: eta={eta!r}"
                else:
                    row["energy_per_area_J_m2_est"] = (
                        eta * pred["flat_E_per_A_lifshitz_J_m2"])
                    row["energy_density_J_m3_est"] = \
                        row["energy_per_area_J_m2_est"] / d_m
                    if lo is not None and not (lo * 0.95 <= eta <= hi * 1.05):
                        row["contrast_flag"] = (
                            f"eta {eta:.4f} OUTSIDE the no-contrast "
                            f"interval [{lo:.3f}, {hi:.3f}] — lateral "
                            "material contrast is live (or a bug: audit)")
        if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
            row["status"] = "QC_FLAG"
            row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"

        with OUT.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        tag = row.get("eta")
        print(f"{rid}: E={r['energy_cell']:.5e}"
              + (f" eta={tag:.4f}" if tag else "")
              + f" [{row['status']}] ({r['wall_s']}s, "
              f"rss={r['peak_rss_gb']}GB, warn={r['scuff_warnings']})",
              flush=True)
    print("MULTILAYER BATCH COMPLETE", flush=True)
    PIDFILE.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
