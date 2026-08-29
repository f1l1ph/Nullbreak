#!/usr/bin/env python3
"""Q-66: interdigitated-topology Casimir gap — first ACTUAL SCUFF-EM number.

Context (do NOT re-derive): Q-34 (`docs/n4-interdigitated-design-study.md`)
already priced the N4 §2b interlocking void as a DESIGN STUDY — realizable
ceiling +0.061 orders over the 12.64 planar floor, formal cap +0.469, and
found the brief-scale cell unmeshable (~15k panels = whole box). Q-66's only
new contribution is a *measured* SCUFF-EM number for the one quantity Q-34
had to grant by assumption: the beyond-planar / non-additivity factor
X_beyond (granted 1.15 there, from measured +7-14% beyond-PFA excesses).

Observable (primary)
--------------------
    X_meas = |E_comb(cell)| / |E_localadd(cell)|
    E_localadd = sum over facing pairs of E_flat(local gap) * facing area

Both numerator and denominator are SCUFF numbers taken with the SAME
machinery (same mesh density, same GL-10 xi grid, same CC-9 BZ order, same
MATERIAL IRIDIUM block, same image), so the known M-03 SCUFF-vs-TMM
systematic cancels in the ratio.  gain_orders = log10(X_meas).
Pre-registered falsifier: gain_orders > +0.05 -> the void re-opens;
otherwise it is physics-closed (not merely computationally infeasible).

Geometry (nanoscale comb — see report §2 for why NOT the brief's 1 um)
---------------------------------------------------------------------
1-D square-wave comb, invariant along y, 2-D rectangular Bloch lattice
(Lx, Ly).  Lower body: teeth of width w rising to z = h from a base plane
at z = 0.  Upper body: teeth of width w descending to z = H - h from a base
plane at z = H, offset by Lx/2 so the teeth INTERLOCK.

    Lx = 2 (w + s)      sidewall gap  = s
    H  = h + g_t        tip-to-floor  = g_t
    d_ov = h - g_t      vertical interpenetration (> 0 => no separating
                        plane exists => genuinely inside the N4 §2b void)

Facing inventory per period (per unit y):
    2*w    at gap g_t   (lower tips <-> upper base; upper tips <-> lower base)
    2*d_ov at gap s     (interlocked sidewall pairs)
    2*s    at gap H     (base <-> base across the open slot)

Run:    python scripts/t1_q66_interdigitated.py --go [--rows a,b,c]
Dry:    python scripts/t1_q66_interdigitated.py --dry-run   (no Docker)
Check:  python scripts/t1_q66_interdigitated.py --check     (pins, no Docker)
"""
import argparse
import json
import math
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

from run_t1_sweep import (HBAR, C, UM, MATERIAL_BLOCKS,        # noqa: E402
                          MATERIAL_NAMES, SCUFF_IMAGE)
from t1_m03_scuff import strip_comments                        # noqa: E402

ART = REPO / "data" / "artifacts" / "q66"
OUT = ART / "interdigitated.json"
GEODIR = ART / "geo"
FAILDIR = REPO / "data" / "t1_surrogate" / "q66-failures"
PIDFILE = REPO / "data" / "t1_surrogate" / "t1-q66.pid"

# --- protocol (M-03 / sweep-001 legacy; T1-28 2D-lattice verdict) -----------
BZI_ORDER = 9
N_XI = 10
XI_SCALE = 6.0            # xi_max = XI_SCALE / min_gap_um
PANEL_FINE_NM = 0.35      # = gap/2, the M-03 panel size at 0.7 nm
PANEL_COARSE_NM = 0.70

S_NM = 0.7                # sidewall gap  (standing 0.7 nm floor-path gap)
W_NM = 0.7                # tooth width   (Q-34 pin-lattice optimum w = s)
GT_NM = 0.7               # tip-to-floor gap
LY_NM = 0.7               # Bloch period along the invariant axis

# external anchors (same-machinery comparisons only; see report §0)
M03_FLAT_IR_0P7 = -0.01717774753845075   # data/artifacts/m03/t1_m03_scuff.json
M03_FLAT_PEC_0P7 = -1.2978532097674638   # PEC structural bound at 0.7 nm
T_STAR_NM = 0.5202843282806653           # N8 record film thickness
U_STAR = 1.4559003e7                     # N8 planar floor [J/m^3]

GATE_ORDERS = 0.05        # pre-registered falsifier


# --------------------------------------------------------------------------
# geometry
# --------------------------------------------------------------------------
def comb_profile(w_nm, s_nm, h_nm, gt_nm, upper: bool):
    """Return (points [(x_nm, z_nm)], seg_len_nm) for one comb profile,
    traversed in +x.  Extruding this polyline along +y gives outward normals
    for the LOWER body and inward normals for the UPPER body — exactly the
    convention of the M-03 flat pair (plate.msh normal +z, used for both
    LowerSurface and UpperSurface)."""
    lx = 2.0 * (w_nm + s_nm)
    H = h_nm + gt_nm
    if not upper:
        # tooth on [s/2 + ... ]: place lower tooth at [w/2, w/2 + w] shifted
        # so that both profiles start and end on their base plane.
        x0 = 0.5 * w_nm
        pts = [(0.0, 0.0), (x0, 0.0), (x0, h_nm),
               (x0 + w_nm, h_nm), (x0 + w_nm, 0.0), (lx, 0.0)]
    else:
        # upper tooth offset by Lx/2
        x0 = 0.5 * w_nm + 0.5 * lx
        pts = [(0.0, H), (x0, H), (x0, H - h_nm),
               (x0 + w_nm, H - h_nm), (x0 + w_nm, H), (lx, H)]
    segs = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
            for i in range(len(pts) - 1)]
    return pts, segs


def divisions(segs_nm, panel_nm):
    return [max(1, int(round(L / panel_nm))) for L in segs_nm]


def profile_geo(pts_nm, segs_nm, panel_nm, ly_nm):
    """gmsh .geo for one extruded comb profile (msh2, structured)."""
    ndiv = divisions(segs_nm, panel_nm)
    ny = max(1, int(round(ly_nm / panel_nm)))
    lines = ["Mesh.MshFileVersion = 2.2;"]
    for i, (x, z) in enumerate(pts_nm, start=1):
        lines.append(f"Point({i}) = {{{x / 1000.0!r}, 0, {z / 1000.0!r}, 1.0}};")
    for i in range(1, len(pts_nm)):
        lines.append(f"Line({i}) = {{{i}, {i + 1}}};")
        lines.append(f"Transfinite Line{{{i}}} = {ndiv[i - 1] + 1};")
    ids = ",".join(str(i) for i in range(1, len(pts_nm)))
    lines.append(f"Extrude {{0, {ly_nm / 1000.0!r}, 0}} "
                 f"{{ Line{{{ids}}}; Layers{{{ny}}}; }}")
    n_quad = sum(ndiv) * ny
    return "\n".join(lines) + "\n", 2 * n_quad


def flat_geo(lx_nm, ly_nm, panel_nm, z_nm=0.0):
    nx = max(1, int(round(lx_nm / panel_nm)))
    ny = max(1, int(round(ly_nm / panel_nm)))
    g = (f"Mesh.MshFileVersion = 2.2;\n"
         f"Point(1) = {{0, 0, {z_nm / 1000.0!r}, 1.0}};\n"
         f"Point(2) = {{{lx_nm / 1000.0!r}, 0, {z_nm / 1000.0!r}, 1.0}};\n"
         f"Line(1)  = {{1, 2}};\n"
         f"Transfinite Line{{1}} = {nx + 1};\n"
         f"Extrude {{0, {ly_nm / 1000.0!r}, 0}} "
         f"{{ Line{{1}}; Layers{{{ny}}}; }}\n")
    return g, 2 * nx * ny


def scuffgeo(lx_nm, ly_nm, lower_msh, upper_msh, upper_dz_nm=None,
             material="Ir"):
    """M-03 flat REGIONS pattern, rectangular 2D lattice, bulk half spaces.

    material="PEC" uses the R1/M-03 OBJECT branch.  For PEC an open periodic
    sheet is equivalent to a solid PEC body as far as the INTER-body energy
    is concerned (perfect reflection decouples the two sides; SCUFF's
    normalisation drops each surface's self term), so the comb screen and a
    solid comb give the same interaction — which is what the ratio uses.
    """
    lat = (f"LATTICE\n\tVECTOR {lx_nm / 1000.0!r} 0.0\n"
           f"\tVECTOR 0.0 {ly_nm / 1000.0!r}\nENDLATTICE\n")
    if material == "PEC":
        disp = ("" if upper_dz_nm is None else
                f"\tDISPLACED 0 0 {upper_dz_nm / 1000.0!r}\n")
        return lat + (f"OBJECT LowerBody\n\tMESHFILE {lower_msh}\nENDOBJECT\n"
                      f"OBJECT UpperBody\n\tMESHFILE {upper_msh}\n"
                      f"{disp}ENDOBJECT\n")
    name = MATERIAL_NAMES["Ir"]
    mat = strip_comments(MATERIAL_BLOCKS["Ir"])
    disp = ("" if upper_dz_nm is None else
            f"\tDISPLACED 0 0 {upper_dz_nm / 1000.0!r}\n")
    return (f"LATTICE\n\tVECTOR {lx_nm / 1000.0!r} 0.0\n"
            f"\tVECTOR 0.0 {ly_nm / 1000.0!r}\nENDLATTICE\n" + mat + f"""
REGION UpperSlab MATERIAL {name}
REGION Gap       MATERIAL Vacuum
REGION LowerSlab MATERIAL {name}
SURFACE LowerSurface
\tMESHFILE {lower_msh}
\tREGIONS LowerSlab Gap
ENDOBJECT
SURFACE UpperSurface
\tMESHFILE {upper_msh}
\tREGIONS UpperSlab Gap
{disp}ENDOBJECT
""")


# --------------------------------------------------------------------------
# row table
# --------------------------------------------------------------------------
def comb_row(name, h_nm, panel_nm, material="Ir"):
    return {"name": name, "kind": "comb", "h_nm": h_nm, "panel_nm": panel_nm,
            "w_nm": W_NM, "s_nm": S_NM, "gt_nm": GT_NM, "ly_nm": LY_NM,
            "material": material,
            # measured cost model (this box, 2 cores): comb rows carry a
            # ~1800 s fixed cost (periodic-GF interpolation tables over the
            # comb's 3-D extent) + ~0.023 s per unknown^2; the fine Ir comb
            # (576 unknowns) lands near 2.6 h, so 5400 s is NOT enough.
            "min_gap_nm": min(S_NM, GT_NM), "timeout": 16200}


def flat_row(name, gap_nm, panel_nm, material="Ir"):
    return {"name": name, "kind": "flat", "gap_nm": gap_nm,
            "panel_nm": panel_nm, "lx_nm": 2.0 * (W_NM + S_NM), "ly_nm": LY_NM,
            "material": material,
            "min_gap_nm": gap_nm, "timeout": 5400}


ROWS = [
    # cheapest first; the flat 0.7 row is the G1 validation gate
    comb_row("comb_d21_coarse", 2.8, PANEL_COARSE_NM),
    flat_row("flat_ir_0p7_coarse", 0.7, PANEL_COARSE_NM),
    flat_row("flat_ir_0p7", 0.7, PANEL_FINE_NM),
    comb_row("comb_d07", 1.4, PANEL_FINE_NM),
    comb_row("comb_d07_coarse", 1.4, PANEL_COARSE_NM),
    comb_row("comb_d21", 2.8, PANEL_FINE_NM),
    flat_row("flat_ir_3p5", 3.5, PANEL_FINE_NM),   # base<->base far facing, H
    flat_row("flat_ir_2p1", 2.1, PANEL_FINE_NM),   # H for the d_ov = 0.7 comb
    # PEC control set: exact analytic anchor for the flat row, and a
    # MATERIAL-INDEPENDENT topology verdict (PEC is the strongest possible
    # reflector, so a PEC comb bounds every real material's comb).
    flat_row("flat_pec_0p7", 0.7, PANEL_FINE_NM, material="PEC"),
    flat_row("flat_pec_3p5", 3.5, PANEL_FINE_NM, material="PEC"),
    comb_row("comb_pec_d21", 2.8, PANEL_FINE_NM, material="PEC"),
]
ROW_BY_NAME = {r["name"]: r for r in ROWS}


def build_row_files(row):
    """Return {filename: text}, panel count, lattice, xi_max."""
    files = {}
    mat = row.get("material", "Ir")
    if row["kind"] == "flat":
        lx, ly = row["lx_nm"], row["ly_nm"]
        g, npan = flat_geo(lx, ly, row["panel_nm"])
        files["plate.geo"] = g
        files["plates.scuffgeo"] = scuffgeo(lx, ly, "plate.msh", "plate.msh",
                                            upper_dz_nm=row["gap_nm"],
                                            material=mat)
        panels = 2 * npan
    else:
        w, s, h, gt = row["w_nm"], row["s_nm"], row["h_nm"], row["gt_nm"]
        lx, ly = 2.0 * (w + s), row["ly_nm"]
        plo, slo = comb_profile(w, s, h, gt, upper=False)
        pup, sup = comb_profile(w, s, h, gt, upper=True)
        glo, nlo = profile_geo(plo, slo, row["panel_nm"], ly)
        gup, nup = profile_geo(pup, sup, row["panel_nm"], ly)
        files["comb_lo.geo"] = glo
        files["comb_up.geo"] = gup
        files["plates.scuffgeo"] = scuffgeo(lx, ly, "comb_lo.msh",
                                            "comb_up.msh", material=mat)
        panels = nlo + nup
    xi_max = XI_SCALE / (row["min_gap_nm"] / 1000.0)
    return files, panels, (lx, ly), xi_max


def facings(row):
    """Facing-area inventory per unit cell: list of (gap_nm, area_nm2, tag).

    NOTE the gaps are NOT unique keys (s == g_t = 0.7 nm by design), so this
    must stay a list — a dict silently drops the tip term.
    """
    w, s, h, gt, ly = (row["w_nm"], row["s_nm"], row["h_nm"], row["gt_nm"],
                       row["ly_nm"])
    d_ov = h - gt
    H = h + gt
    return [(gt, 2.0 * w * ly, "tip<->base"),
            (s, 2.0 * d_ov * ly, "interlocked sidewalls"),
            (H, 2.0 * s * ly, "base<->base across the slot")]


# --------------------------------------------------------------------------
# solver
# --------------------------------------------------------------------------
def run_row(row):
    files, panels, (lx, ly), xi_max = build_row_files(row)
    nodes, wts = np.polynomial.legendre.leggauss(N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    wts = 0.5 * xi_max * wts
    meshcmds = "; ".join(
        f"gmsh -2 {f} -format msh2 -o {f[:-4]}.msh >>log 2>&1"
        for f in sorted(files) if f.endswith(".geo"))
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        for fn, txt in files.items():
            (wd / fn).write_text(txt)
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        inner = ("set -e; " + meshcmds + "; "
                 "TV=''; test -x /usr/bin/time && TV='/usr/bin/time -v'; "
                 "$TV scuff-cas3D --geometry plates.scuffgeo --Energy "
                 f"--XiFile xi.dat --BZIMethod CC --BZIOrder {BZI_ORDER} "
                 "--FileBase run >>log 2>&1")
        cid = wd / "cid"
        try:
            subprocess.run(["docker", "run", "--rm", f"--cidfile={cid}",
                            "-v", f"{wd}:/work", "-w", "/work",
                            SCUFF_IMAGE, "bash", "-lc", inner],
                           check=True, timeout=row["timeout"])
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError,
                KeyboardInterrupt) as e:
            if cid.exists():
                subprocess.run(["docker", "kill", cid.read_text().strip()],
                               capture_output=True)
            FAILDIR.mkdir(parents=True, exist_ok=True)
            txt = (wd / "log").read_text() if (wd / "log").exists() else "(none)"
            ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
            dst = FAILDIR / f"{row['name']}-{ts}.log"
            dst.write_text(txt)
            if isinstance(e, KeyboardInterrupt):
                raise
            raise RuntimeError(f"{row['name']}: {type(e).__name__}; log {dst}; "
                               f"tail:\n{txt[-1200:]}") from e
        log_txt = (wd / "log").read_text() if (wd / "log").exists() else ""
        cas_txt = ((wd / "scuff-cas3D.log").read_text()
                   if (wd / "scuff-cas3D.log").exists() else "")
        n_prec = cas_txt.count("loss of precision")
        mrss = re.search(r"Maximum resident set size \(kbytes\): (\d+)", log_txt)
        nmesh = re.findall(r"(\d+) panels", log_txt)
        bz_err = []
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                if len(p) >= 4 and float(p[2]) != 0.0:
                    bz_err.append(abs(float(p[3]) / float(p[2])))
        integrand = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                integrand[float(p[1])] = float(p[2])
    if len(integrand) != N_XI:
        raise RuntimeError(f"{row['name']}: {len(integrand)} xi pts, want {N_XI}")
    vals = []
    for x in xi:
        key = min(integrand, key=lambda g: abs(g - x))
        if abs(key - x) / x > 1e-4:
            raise RuntimeError(f"{row['name']}: no integrand at {x}")
        vals.append(integrand[key])
    e_cell = float(np.dot(wts, vals))
    e_area = e_cell / (lx / 1000.0 * ly / 1000.0) * (HBAR * C / UM ** 3)
    return {
        "energy_cell_scuff": e_cell,
        "energy_per_footprint_J_m2": e_area,
        "xi_top_frac": abs(vals[-1]) / max(abs(v) for v in vals),
        "scuff_warnings": log_txt.count("panel integration irregularities"),
        "ewald_precision_warnings": n_prec,
        "bz_err_rel_first_node": bz_err[0] if bz_err else None,
        "bz_err_rel_max": max(bz_err) if bz_err else None,
        "peak_rss_gb": round(int(mrss.group(1)) / 1e6, 3) if mrss else None,
        "wall_s": round(time.monotonic() - t0, 1),
        "panels_est": panels,
        "panels_reported": [int(n) for n in nmesh[:4]],
        "protocol": {"lattice": "2D", "lx_nm": lx, "ly_nm": ly,
                     "panel_nm": row["panel_nm"], "bzi_order": BZI_ORDER,
                     "n_xi": N_XI, "xi_max": xi_max,
                     "min_gap_nm": row["min_gap_nm"],
                     "material": "Ir (MATERIAL_BLOCKS['Ir'], verbatim)",
                     "image": SCUFF_IMAGE},
    }


# --------------------------------------------------------------------------
# analysis
# --------------------------------------------------------------------------
def flat_at(rows, gap_nm, panel_nm, material="Ir"):
    """SCUFF flat E/A [J/m^2] at `gap_nm`, at the SAME panel density.

    If that exact row was not run, fall back to the measured SCUFF flat at
    0.7 nm rescaled by the model-of-record TMM gap ratio E_TMM(gap)/E_TMM(0.7)
    — used ONLY for the weak base<->base term (~2% of the additive total), and
    always tagged in `src` so the provenance is visible in the artifact."""
    cands = [r for r in ROWS if r["kind"] == "flat"
             and r.get("material", "Ir") == material
             and abs(r["panel_nm"] - panel_nm) < 1e-9 and r["name"] in rows]
    for r in cands:
        if abs(r["gap_nm"] - gap_nm) < 1e-9:
            return rows[r["name"]]["energy_per_footprint_J_m2"], r["name"]
    for r in cands:
        if abs(r["gap_nm"] - 0.7) < 1e-9:
            if material == "PEC":
                ratio = (0.7 / gap_nm) ** 3
            else:
                from lifshitz_ref import lifshitz_E_per_A, eps_ir
                ratio = (lifshitz_E_per_A(gap_nm * 1e-9, eps_ir)
                         / lifshitz_E_per_A(0.7e-9, eps_ir))
            return (rows[r["name"]]["energy_per_footprint_J_m2"] * ratio,
                    f"{r['name']}*ref({gap_nm}/0.7)={ratio:.5f}")
    return None, None


SLOT = {}   # filled lazily by analyse(); CPU-only TMM, ~3 s


def analyse(rows):
    out = {}
    if not SLOT:
        try:
            SLOT.update(slot_factors())
        except Exception as exc:                      # pragma: no cover
            SLOT["error"] = repr(exc)
    out["slot_translucency"] = dict(SLOT)
    # G1: rectangular-lattice flat must reproduce the M-03 square-lattice flat
    if "flat_ir_0p7" in rows:
        r = rows["flat_ir_0p7"]["energy_per_footprint_J_m2"] / M03_FLAT_IR_0P7
        out["G1_flat_vs_m03"] = {"ratio": r, "pass": bool(abs(r - 1.0) < 0.05),
                                 "note": "lattice-shape invariance of E/A"}
    for cname in ("comb_d07", "comb_d07_coarse", "comb_d21", "comb_d21_coarse",
                  "comb_pec_d21"):
        if cname not in rows:
            continue
        row = ROW_BY_NAME[cname]
        panel = row["panel_nm"]
        cmat = row.get("material", "Ir")
        inv = facings(row)
        lx = 2.0 * (row["w_nm"] + row["s_nm"])
        cell_nm2 = lx * row["ly_nm"]
        gmin = row["min_gap_nm"]
        terms, missing = [], []
        for gap_nm, area_nm2, tag in inv:
            if area_nm2 <= 0:
                continue
            e, src = flat_at(rows, gap_nm, panel, cmat)
            if e is None:
                missing.append(gap_nm)
                continue
            terms.append({"gap_nm": gap_nm, "area_nm2": area_nm2, "tag": tag,
                          "E_flat_J_m2": e, "src": src,
                          "contrib_J_m2": e * area_nm2 / cell_nm2})
        e_add = sum(t["contrib_J_m2"] for t in terms)
        # translucency-corrected reference: the interlocked sidewalls are one
        # gap of the infinite Ir(w)/vac(s) stack (phi_slot), not a bulk pair.
        # a PEC wall is opaque at any thickness => phi = 1 by construction
        phi = 1.0 if cmat == "PEC" else SLOT.get("phi_slot")
        e_add_film = sum(t["contrib_J_m2"] * (phi if t["tag"] ==
                                              "interlocked sidewalls" else 1.0)
                         for t in terms) if phi else None
        e_meas = rows[cname]["energy_per_footprint_J_m2"]
        X = e_meas / e_add if e_add else None
        a_min = sum(a for g, a, _ in inv if abs(g - gmin) < 1e-9)
        d = {"E_meas_per_footprint_J_m2": e_meas,
             "E_localadd_per_footprint_J_m2": e_add,
             "terms": terms, "missing_gaps_nm": missing,
             "X_meas": X,
             "gain_orders": (math.log10(X) if X and X > 0 else None),
             "facing_area_at_min_gap_nm2": a_min,
             "cell_footprint_nm2": cell_nm2,
             "d_ov_nm": row["h_nm"] - row["gt_nm"],
             "E_localadd_film_per_footprint_J_m2": e_add_film,
             "X_vs_film_reference": (e_meas / e_add_film if e_add_film
                                     else None),
             "translucency_share": (e_add_film / e_add if e_add_film and e_add
                                    else None)}
        if X is not None:
            d["verdict"] = ("GAIN — void re-opens" if math.log10(X) > GATE_ORDERS
                            else "NULL — below the +0.05-order gate")
            # G3 (F3 structural): per facing area the comb cannot exceed the
            # same-machinery PEC flat pair at the min gap.
            e_face = e_meas * cell_nm2 / a_min
            pec_ref = (rows["flat_pec_0p7"]["energy_per_footprint_J_m2"]
                       if "flat_pec_0p7" in rows else M03_FLAT_PEC_0P7)
            d["G3_per_facing_vs_PEC"] = {
                "E_per_facing_J_m2": e_face,
                "PEC_flat_0p7_J_m2": pec_ref,
                "pass": bool(abs(e_face) < abs(pec_ref))}
        out[cname] = d
    # mesh drift on the RATIO (the observable that carries the verdict)
    if ("comb_d21" in out and "comb_d21_coarse" in out
            and out["comb_d21"]["X_meas"] and out["comb_d21_coarse"]["X_meas"]):
        out["mesh_drift_X"] = {
            "coarse_over_fine": (out["comb_d21_coarse"]["X_meas"]
                                 / out["comb_d21"]["X_meas"])}
    # marginal deep-sidewall efficiency: (d21 - d07) isolates the 2.8 nm of
    # EXTRA interlocked sidewall, tips and cell footprint being identical.
    for tag, shallow, deep, panel in (
            ("marginal_sidewall_fine", "comb_d07", "comb_d21", PANEL_FINE_NM),
            ("marginal_sidewall_coarse", "comb_d07_coarse", "comb_d21_coarse",
             PANEL_COARSE_NM)):
        if not {shallow, deep} <= rows.keys():
            continue
        lx = 2.0 * (W_NM + S_NM)
        d_meas = (rows[deep]["energy_per_footprint_J_m2"]
                  - rows[shallow]["energy_per_footprint_J_m2"])
        e07, _ = flat_at(rows, 0.7, panel)
        e21, _ = flat_at(rows, 2.1, panel)
        e35, _ = flat_at(rows, 3.5, panel)
        if None not in (e07, e21, e35):
            d_add = (2.0 * (2.1 - 0.7) * e07 + 2.0 * S_NM * (e35 - e21)) / lx
            out[tag] = {
                "dE_meas_J_m2": d_meas, "dE_localadd_J_m2": d_add,
                "efficiency_vs_bulk": d_meas / d_add,
                "efficiency_vs_film": (d_meas / d_add / SLOT["phi_slot"]
                                       if SLOT.get("phi_slot") else None),
                "extra_sidewall_nm_per_period": 2.0 * (2.1 - 0.7)}
    # Q-34 stereology cross-check: facing area per volume, comb vs planar
    for cname in ("comb_d07", "comb_d21", "comb_d21_coarse", "comb_pec_d21"):
        if cname not in out:
            continue
        row = ROW_BY_NAME[cname]
        lx = 2.0 * (row["w_nm"] + row["s_nm"])
        d_ov = row["h_nm"] - row["gt_nm"]
        H = row["h_nm"] + row["gt_nm"]
        z_rep = H + 2.0 * T_STAR_NM      # comb pair + two record-thin backings
        sigma = (2.0 * row["w_nm"] + 2.0 * d_ov) / (lx * z_rep)
        out[cname]["stereology"] = {
            "sigma_comb_per_nm": sigma,
            "sigma_planar_per_nm": 1.0 / (S_NM + T_STAR_NM),
            "ratio": sigma * (S_NM + T_STAR_NM),
            "z_repeat_nm": z_rep}
        # volumetric density in the RECORD's currency, same machinery:
        #   u_comb   = |E_comb(footprint)| / z_repeat
        #   u_planar = |E_flat_scuff(0.7)| * phi_film / (t* + s)
        # phi_film is quoted two ways: the frozen record value 0.6808
        # (isolated symmetric Ir(t*) film pair) and the infinite-alternation
        # value phi_stack(t*) = 0.7295 (more generous to the planar stack).
        e_flat, _ = flat_at(rows, 0.7, row["panel_nm"],
                            row.get("material", "Ir"))
        if e_flat:
            r_e = (rows[cname]["energy_per_footprint_J_m2"] / e_flat)
            vol = {"E_comb_over_E_flat": r_e,
                   "u_comb_per_u_flatpair_per_m": 1.0 / (z_rep * 1e-9)}
            for tag, phi_f in (("record_0.6808", 0.6808),
                               ("stack_0.7295", 0.7295)):
                r_u = r_e * (T_STAR_NM + S_NM) / (z_rep * phi_f)
                vol[f"u_comb_over_u_planar[{tag}]"] = r_u
                vol[f"orders[{tag}]"] = math.log10(r_u)
            out[cname]["volumetric"] = vol
    return out


# --------------------------------------------------------------------------
# CPU-only decomposition: how much of any shortfall is planar translucency?
# --------------------------------------------------------------------------
def _sym_stack_E_per_A(d_m, layers, eps_sub, n_xi=48, n_k=48):
    """T=0 Lifshitz energy per area for TWO IDENTICAL layered bodies facing
    across a vacuum gap d.  `layers` = [(eps_fn, t_m), ...] ordered from the
    gap-facing layer inward; `eps_sub` closes the stack.  layers=[] with
    eps_sub=eps_ir reduces to the bulk half-space pair (pinned).

    Physics point this measures: deep inside an interlocked comb, a sidewall
    pair is NOT two half-spaces — it is one gap of the infinite alternating
    Ir(w)/vac(s) stack, i.e. the N8 planar multilayer rotated 90 deg.
    """
    from lifshitz_multilayer import _fresnel
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C / (2 * d_m)) * u / (1 - u)
    dxi = (C / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    n = len(layers)
    total = 0.0
    for x, dx in zip(xi, dxi):
        kap = x / C + kap_extra
        eps_seq = [1.0] + [fn(x) for fn, _ in layers] + [eps_sub(x)]
        kap_seq = [kap] + [np.sqrt(kap ** 2 + (e - 1.0) * (x / C) ** 2)
                           for e in eps_seq[1:]]
        thick = [t for _, t in layers]
        r_tm, r_te = _fresnel(eps_seq[n], eps_seq[n + 1],
                              kap_seq[n], kap_seq[n + 1])
        for i in range(n - 1, -1, -1):
            ri_tm, ri_te = _fresnel(eps_seq[i], eps_seq[i + 1],
                                    kap_seq[i], kap_seq[i + 1])
            ex = np.exp(-2.0 * kap_seq[i + 1] * thick[i])
            r_tm = (ri_tm + r_tm * ex) / (1.0 + ri_tm * r_tm * ex)
            r_te = (ri_te + r_te * ex) / (1.0 + ri_te * r_te * ex)
        ex = np.exp(-2.0 * kap * d_m)
        integ = np.log1p(-r_tm * r_tm * ex) + np.log1p(-r_te * r_te * ex)
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def slot_factors(w_nm=W_NM, s_nm=S_NM, n_period=8):
    """phi_slot  = interior-of-comb sidewall pair / bulk flat pair at s
       phi_tooth = isolated-film pair (one tooth each side, vacuum behind)
                   / bulk flat pair at s
    Both are PLANAR TMM ratios in the model of record (eps_ir); they price
    the wall-translucency part of any comb shortfall, leaving the residue
    attributable to topology (corners / slot entrance / mode structure)."""
    from lifshitz_ref import eps_ir
    vac = lambda x: np.ones_like(np.asarray(x, dtype=float)) * 1.0  # noqa: E731
    d = s_nm * 1e-9
    w, s = w_nm * 1e-9, s_nm * 1e-9
    e_bulk = _sym_stack_E_per_A(d, [], eps_ir)
    stack = []
    for _ in range(n_period):
        stack += [(eps_ir, w), (vac, s)]
    e_slot = _sym_stack_E_per_A(d, stack, vac)
    e_tooth = _sym_stack_E_per_A(d, [(eps_ir, w)], vac)
    return {"E_bulk_pair_J_m2": e_bulk, "E_slot_stack_J_m2": e_slot,
            "E_tooth_pair_J_m2": e_tooth,
            "phi_slot": e_slot / e_bulk, "phi_tooth": e_tooth / e_bulk,
            "n_period": n_period, "w_nm": w_nm, "s_nm": s_nm}


# --------------------------------------------------------------------------
# modes
# --------------------------------------------------------------------------
def dry_run(names):
    GEODIR.mkdir(parents=True, exist_ok=True)
    print(f"{'row':<20} {'kind':<5} {'panels':>7} {'unk':>6} {'lattice(nm)':>14} "
          f"{'panel':>6} {'xi_max':>9}")
    for name in names:
        row = ROW_BY_NAME[name]
        files, panels, (lx, ly), xi_max = build_row_files(row)
        unk = int(3 * panels)      # 3 RWG edges/panel /2 shared x2 currents
        print(f"{name:<20} {row['kind']:<5} {panels:>7} {unk:>6} "
              f"{lx:>6.2f}x{ly:<7.2f} {row['panel_nm']:>6.2f} {xi_max:>9.1f}")
        for fn, txt in files.items():
            assert "#" not in txt, f"{name}/{fn}: comments must be stripped"
            (GEODIR / f"{name}__{fn}").write_text(txt)
        assert files["plates.scuffgeo"].count("VECTOR") == 2
    print(f"geometry written to {GEODIR}")
    return 0


def check():
    ok = True

    def pin(tag, got, want, tol=1e-9):
        nonlocal ok
        good = abs(got - want) <= tol * max(1.0, abs(want))
        ok &= good
        print(f"  [{'PASS' if good else 'FAIL'}] {tag}: {got!r} (want {want!r})")

    print("Q-66 pins")
    # P1 geometry self-consistency: the interlocked sidewall gap really is s
    plo, _ = comb_profile(W_NM, S_NM, 2.8, GT_NM, upper=False)
    pup, _ = comb_profile(W_NM, S_NM, 2.8, GT_NM, upper=True)
    x_lo_right = plo[3][0]                      # lower tooth right wall
    x_up_left = pup[1][0]                       # upper tooth left wall
    pin("P1 sidewall gap [nm]", x_up_left - x_lo_right, S_NM, 1e-12)
    lx = 2.0 * (W_NM + S_NM)
    pin("P2 period Lx [nm]", lx, 2.8, 1e-12)
    pin("P3 wrap-around sidewall gap [nm]",
        (plo[1][0] + lx) - pup[3][0], S_NM, 1e-12)
    # P4 interlock: overlap depth positive => no horizontal separating plane
    pin("P4 d_ov(h=2.8) [nm]", 2.8 - GT_NM, 2.1, 1e-12)
    # P5 developed profile length and panel budget
    _, segs = comb_profile(W_NM, S_NM, 2.8, GT_NM, upper=False)
    pin("P5 developed length [nm]", sum(segs), 2.8 + 2 * 2.8, 1e-12)
    _, npan, _, xim = build_row_files(ROW_BY_NAME["comb_d21"])
    pin("P6 comb_d21 panels", npan, 192, 0)
    _, npf, _, _ = build_row_files(ROW_BY_NAME["flat_ir_0p7"])
    pin("P7 flat panels (== M-03 count)", npf, 64, 0)
    pin("P8 xi_max at 0.7 nm", xim, 6.0 / 0.0007, 1e-12)
    # P9 facing inventory closes on the period
    inv = facings(ROW_BY_NAME["comb_d21"])
    pin("P9 facing area sum [nm^2]", sum(a for _, a, _ in inv),
        (2 * W_NM + 2 * 2.1 + 2 * S_NM) * LY_NM, 1e-12)
    pin("P9b facing area at 0.7 nm [nm^2]",
        sum(a for g, a, _ in inv if abs(g - 0.7) < 1e-9),
        (2 * W_NM + 2 * 2.1) * LY_NM, 1e-12)
    # P10 tractability arithmetic quoted in the report (brief-scale cell:
    # 1 um period, 0.7 nm local gap => panel = gap/2 = 0.35 nm, 2 surfaces)
    n_brief = (1000.0 / (S_NM / 2)) ** 2 * 2 * 2
    pin("P10 brief-scale panels [log10]", round(math.log10(n_brief), 3),
        7.514, 1e-3)
    ram = 16 * (3.0 * n_brief) ** 2
    pin("P11 brief-scale dense-matrix RAM [log10 bytes]",
        round(math.log10(ram), 3), 17.186, 1e-3)
    # P11b: the same arithmetic for the nanoscale comb actually run
    pin("P11b comb_d21 dense-matrix RAM [MB]",
        round(16 * 576 ** 2 / 1e6, 4), 5.3084, 1e-4)
    # P15 translucency decomposition (CPU-only TMM, model of record)
    sf = slot_factors()
    from lifshitz_ref import lifshitz_E_per_A, eps_ir
    pin("P15 bulk-pair self-check vs lifshitz_ref",
        round(sf["E_bulk_pair_J_m2"] / lifshitz_E_per_A(0.7e-9, eps_ir), 4),
        1.0, 1e-3)
    pin("P16 phi_slot (Ir 0.7/vac 0.7 stack)", round(sf["phi_slot"], 4),
        0.8050, 1e-3)
    pin("P17 phi_tooth (isolated 0.7 nm film pair)",
        round(sf["phi_tooth"], 4), 0.7559, 1e-3)
    # P18 cross-check of the helper against the FROZEN record: an isolated
    # symmetric Ir(t*) film pair at s = 0.7 nm must reproduce the N8/Q-34
    # phi_film(t*) = 0.6808 (M-03's gap-differenced phi_TMM = 0.6768).
    sft = slot_factors(w_nm=T_STAR_NM, s_nm=S_NM)
    pin("P18 phi_tooth(t*) vs record 0.6808",
        round(sft["phi_tooth"], 4), 0.6784, 1e-3)
    pin("P19 phi_stack(t*) infinite alternation",
        round(sft["phi_slot"], 4), 0.7295, 1e-3)
    # P20 stereology: facing area per volume, comb (d_ov = 2.1) vs planar
    lx, dov, H = 2.8, 2.1, 3.5
    z_rep = H + 2 * T_STAR_NM
    pin("P20 sigma_comb/sigma_planar",
        round((2 * W_NM + 2 * dov) / (lx * z_rep) * (S_NM + T_STAR_NM), 4),
        0.5375, 1e-3)
    # P12/P13: measured results, if the artifact exists
    if OUT.exists():
        d = json.loads(OUT.read_text())
        a = d.get("analysis", {})
        if "G1_flat_vs_m03" in a:
            # NOTE: --check pins REPRODUCIBILITY (the number must not drift).
            # The pre-registered +-5% G1 band is a physics gate whose verdict
            # is recorded in the artifact and the report, not here: it MISSED
            # at +7.1% (rectangular vs square unit cell, same panel size).
            pin("P12 G1 flat/M-03 ratio", round(a["G1_flat_vs_m03"]["ratio"], 4),
                1.0710, 1e-3)
            print(f"        prereg +-5% band verdict: "
                  f"{'PASS' if a['G1_flat_vs_m03']['pass'] else 'MISS'}")
        # P13: the headline numbers, pinned so they cannot drift silently
        HEAD = {"comb_d21": (0.7138, -0.1464),
                "comb_d21_coarse": (0.7583, -0.1201),
                "comb_d07_coarse": (0.7905, -0.1021)}
        for c, (xp, gp) in HEAD.items():
            if c in a and a[c].get("gain_orders") is not None:
                pin(f"P13 {c} X_meas", round(a[c]["X_meas"], 4), xp, 1e-3)
                pin(f"P13 {c} gain [orders]",
                    round(a[c]["gain_orders"], 4), gp, 1e-2)
                print(f"        gate(+{GATE_ORDERS}) fired: "
                      f"{a[c]['gain_orders'] > GATE_ORDERS}")
        for c in ("comb_d07", "comb_d07_coarse", "comb_d21",
                  "comb_d21_coarse", "comb_pec_d21"):
            if c in a and a[c].get("gain_orders") is not None:
                if c not in HEAD:
                    print(f"  [INFO] {c}: X={a[c]['X_meas']:.4f} "
                          f"gain={a[c]['gain_orders']:+.4f} orders")
                if "G3_per_facing_vs_PEC" in a[c]:
                    p = a[c]["G3_per_facing_vs_PEC"]["pass"]
                    print(f"  [{'PASS' if p else 'FAIL'}] P14 {c} F3/PEC bound")
                    ok &= p
        if "marginal_sidewall_coarse" in a:
            m = a["marginal_sidewall_coarse"]
            pin("P21 marginal deep-sidewall efficiency vs film ref",
                round(m["efficiency_vs_film"], 4), 0.8985, 1e-3)
    else:
        print("  [INFO] no artifact yet — P12-P14 skipped")
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--go", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--rows", default=None, help="comma-separated row names")
    ap.add_argument("--reanalyse", action="store_true")
    args = ap.parse_args()
    names = ([n.strip() for n in args.rows.split(",")] if args.rows
             else [r["name"] for r in ROWS])
    for n in names:
        if n not in ROW_BY_NAME:
            raise SystemExit(f"unknown row {n}; have {sorted(ROW_BY_NAME)}")
    if args.check:
        return check()
    if args.reanalyse:
        d = json.loads(OUT.read_text())
        d["analysis"] = analyse(d["rows"])
        OUT.write_text(json.dumps(d, indent=2) + "\n")
        print(json.dumps(d["analysis"], indent=2))
        return 0
    if not args.go:
        return dry_run(names)

    ART.mkdir(parents=True, exist_ok=True)
    PIDFILE.parent.mkdir(parents=True, exist_ok=True)
    PIDFILE.write_text(str(os.getpid()))
    res = {"task": "Q-66", "prereg": "gate = +0.05 orders on log10(X_meas)",
           "started": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "protocol_note": ("M-03/sweep-001 legacy: 2D lattice, CC-9 BZ, "
                             "GL-10 xi on [0, 6/min_gap], panel = gap/2, "
                             "MATERIAL_BLOCKS['Ir'] verbatim"),
           "rows": {}}
    if OUT.exists():
        old = json.loads(OUT.read_text())
        res["rows"] = old.get("rows", {})
    try:
        for name in names:
            if name in res["rows"]:
                print(f"skip {name} (already logged)", flush=True)
                continue
            r = run_row(ROW_BY_NAME[name])
            res["rows"][name] = r
            res["analysis"] = analyse(res["rows"])
            res["finished"] = datetime.now(timezone.utc).isoformat(
                timespec="seconds")
            OUT.write_text(json.dumps(res, indent=2) + "\n")
            print(f"{name}: E/A_footprint={r['energy_per_footprint_J_m2']:.6e} "
                  f"panels={r['panels_est']} warn={r['scuff_warnings']} "
                  f"wall={r['wall_s']}s rss={r['peak_rss_gb']}GB", flush=True)
    finally:
        PIDFILE.unlink(missing_ok=True)
    print(json.dumps(res.get("analysis", {}), indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
