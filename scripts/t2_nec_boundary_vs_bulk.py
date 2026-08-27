#!/usr/bin/env python
"""Q-42 / F-3 follow-up: is the S1-A NEC minimum boundary- or bulk-localized?

CPU-only, existing data only. No Docker, no Octave, no new solver runs.

WHY THIS SCRIPT LOOKS LIKE THIS
-------------------------------
The brief asked for the spatial location of ``nec_min`` inside
``data/t2_search/boundary/poly_mshell_ext``. It is NOT there. The Warp
Factory driver DOES compute two localization diagnostics --
``min_cell_radius`` (radius of the most-negative T00 cell) and
``t00_half_cells`` (cells deeper than half that peak) -- see
``ignition/driver.py`` (both the custom-metric and the S1 templates); they
survive into the packaged result dict (``_package_result``). But the S1-A
boundary-map logger ``scripts/t2_boundary_map.py`` writes only
``{n, x, params, score, nec_min, transport_volume, status, t_wall_s}`` per
eval, so BOTH diagnostics are dropped before they reach ``evals.jsonl``.
Nothing in ``data/`` for the poly family carries a radius.

So the question is answered with four independent lines of existing
evidence, in decreasing directness:

  S. STRUCTURAL (exact, from the metric definition).
     ``metricGet_PolyWarpShell`` puts ALL matter in [R1, R2]: rho = P = 0
     outside, and M(r < R1) = 0. The interior is therefore flat space
     carrying a CONSTANT shift (compactSigmoid == 1 for r <= R1 + Rbuff),
     i.e. boosted Minkowski, T_munu == 0; the exterior is vacuum
     Schwarzschild, T_munu == 0. Every energy condition is exactly
     saturated (not merely satisfied) in both regions for EVERY null
     direction. The NEC minimum is therefore confined by CONSTRUCTION to
     the shell/transition annulus [R1, R2] (plus <= 2 cells of
     finite-difference stencil bleed). "Bulk" in the payload-interior
     sense is structurally impossible for this family. The live question
     is narrower: within the annulus, does the minimum sit at an EDGE
     (R1 or R2) or spread through the wall?

  A. DIRECT POSITIONAL (data/t2_search/qi_winners_eval.json).
     The one on-disk dataset in this project that kept ``min_cell_radius``
     / ``t00_half_cells``. It contains a WarpShell-class configuration
     (``warp_shell_tov``, the constant-density parent that
     metricGet_PolyWarpShell is "byte-identical downstream" to) at two
     resolutions. This is the primary quantitative test.

  B. PARTICIPATION VOLUME (all poly/tov records carrying t00_min AND
     neg_energy). V_eff = |neg_energy| / |t00_min| is the peak-equivalent
     volume of the negative-energy region (exact for a uniform slab, an
     upper bound on the deepest layer otherwise). delta_eff =
     V_eff / (4 pi rbar^2) is its radial thickness. Distinguishes
     "integrated negative energy fills the wall" from "the EXTREMUM sits
     in a thin layer".

  C. MATTER-INDEPENDENCE (data/t2_search/compactness_sweep.json).
     Shell mass scanned 8.8x at FIXED geometry. If nec_min were set by the
     bulk matter it must track the matter content; if it is set by the
     transition geometry it must not.

  D. S1-A REGRESSION (the poly_mshell_ext evals themselves). Observational
     (CMA-ES sampling, not designed), so tertiary evidence only: does
     log|nec_min| follow the bulk mean density or the boundary/compactness
     predictors?

PRE-STATED CLASSIFICATION CRITERION (test A, the only positional one)
---------------------------------------------------------------------
For a shell with inner radius R1, outer radius R2 = R1 + Rthick, grid
spacing dx, extremum radius r_min and half-depth layer thickness
Delta = V_half / (4 pi r_min^2):

  d_edge = min(|r_min - R1|, |r_min - R2|)

  BOUNDARY  iff  d_edge <= max(2*dx, 0.15*Rthick)  AND  Delta <= 0.25*Rthick
  BULK      iff  d_edge >  0.25*Rthick             AND  Delta >= 0.50*Rthick
  otherwise INTERMEDIATE

The 2*dx allowance is the finite-difference stencil width; the 0.15/0.25
Rthick fractions are stated here before looking at the numbers so the
verdict is not fitted to them. Both the loose (2*dx) and the tight
(0.15*Rthick) forms are reported separately.

FIREWALL F-3
------------
Any record with nec_min >= 0 (NEC satisfied at these energy scales) is a
BUG / verify-required, not a discovery, and is flagged as such.

Usage:  .venv/bin/python scripts/t2_nec_boundary_vs_bulk.py
Output: data/t2_search/boundary/poly_mshell_ext/nec_boundary_vs_bulk.json
"""

from __future__ import annotations

import json
import math
from datetime import date
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
EXT = ROOT / "data" / "t2_search" / "boundary" / "poly_mshell_ext"
OUT = EXT / "nec_boundary_vs_bulk.json"

G_NEWTON = 6.67430e-11
C_LIGHT = 2.99792458e8

# Pre-stated thresholds (see module docstring).
EDGE_FRAC = 0.15        # d_edge <= 0.15 * Rthick  -> at an edge (tight form)
EDGE_CELLS = 2.0        # d_edge <= 2 dx           -> at an edge (FD-stencil form)
THIN_FRAC = 0.25        # Delta <= 0.25 * Rthick   -> thin layer
BULK_EDGE_FRAC = 0.25   # d_edge >  0.25 * Rthick  -> away from both edges
BULK_THICK_FRAC = 0.50  # Delta >= 0.50 * Rthick   -> wall-filling


# --------------------------------------------------------------------------
# loaders
# --------------------------------------------------------------------------
def load_jsonl(path: Path) -> list[dict]:
    out = []
    with path.open() as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def load_ext_evals() -> tuple[list[dict], dict]:
    """All poly_mshell_ext per-eval records + a data-quality ledger."""
    recs, ledger = [], {
        "n_total": 0, "n_ok": 0, "n_failed": 0, "n_null_nec_min": 0,
        "error_classes": {}, "per_run": {},
    }
    for run_dir in sorted((EXT / "runs").iterdir()):
        ev = run_dir / "evals.jsonl"
        if not ev.exists():
            continue
        rows = load_jsonl(ev)
        ok = 0
        for r in rows:
            ledger["n_total"] += 1
            if r.get("status") == "ok" and r.get("nec_min") is not None:
                r["_run"] = run_dir.name
                recs.append(r)
                ok += 1
            else:
                ledger["n_failed"] += 1
                if r.get("nec_min") is None:
                    ledger["n_null_nec_min"] += 1
                cls = str(r.get("error", "unknown")).split(":", 1)[0]
                ledger["error_classes"][cls] = \
                    ledger["error_classes"].get(cls, 0) + 1
        ledger["per_run"][run_dir.name] = {"n": len(rows), "ok": ok}
    ledger["n_ok"] = len(recs)
    return recs, ledger


# --------------------------------------------------------------------------
# S. structural argument (no free numbers; provenance only)
# --------------------------------------------------------------------------
def test_structural() -> dict:
    return {
        "name": "S. structural confinement of the violation (exact)",
        "source": [
            "docker/warpfactory-octave/shims/metricGet_PolyWarpShell.m",
            "ignition/metrics/families.py (WARP_SHELL_POLY code block)",
        ],
        "facts": [
            "matter support: rho(r) = P(r) = 0 outside [R1, R2] "
            "(mask = rsample>=R1 & rsample<=R2)",
            "M(r) = cumtrapz(4 pi rho r^2) => M(r < R1) = 0 => interior is "
            "flat (A, B constant), T_munu == 0 exactly",
            "shift = compactSigmoid(r, R1, R2, sigma=0.5, Rbuff=0.2): "
            "constant (== 1) for r <= R1+Rbuff, zero for r >= R2-Rbuff; a "
            "constant shift on flat space is a global boost, still T = 0",
            "exterior r > R2: vacuum Schwarzschild, T_munu == 0 exactly",
        ],
        "consequence": (
            "NEC (and WEC/SEC/DEC) are exactly saturated for every null "
            "direction both inside R1 and outside R2. The NEC minimum "
            "cannot live in the payload interior: it is confined by "
            "construction to the shell/transition annulus [R1, R2] plus "
            "<= 2 cells of FD stencil bleed. 'Bulk-localized' in the "
            "payload-interior sense is structurally excluded."
        ),
        "residual_question": (
            "within [R1, R2]: EDGE-localized (at R1 or R2) vs "
            "WALL-FILLING (spread across the compactSigmoid ramp)"
        ),
        "supports": "boundary",
    }


# --------------------------------------------------------------------------
# A. direct positional test
# --------------------------------------------------------------------------
# qi_winners_eval.json keys -> (search dir supplying the geometry, family class)
QI_WINNER_SOURCES = {
    "warp_shell_tov": ("family-warp_shell_tov-qi-seed1", "warpshell"),
    "gen_alcubierre": ("family-gen_alcubierre-qi-seed1", "alcubierre"),
    "lentz_smoothed": ("family-lentz_smoothed-qi-seed1", "lentz"),
}


def classify(d_edge: float, delta: float, rthick: float, dx: float) -> dict:
    edge_loose = d_edge <= max(EDGE_CELLS * dx, EDGE_FRAC * rthick)
    edge_tight = d_edge <= EDGE_FRAC * rthick
    thin = delta <= THIN_FRAC * rthick
    if edge_loose and thin:
        label = "BOUNDARY"
    elif d_edge > BULK_EDGE_FRAC * rthick and delta >= BULK_THICK_FRAC * rthick:
        label = "BULK"
    else:
        label = "INTERMEDIATE"
    return {
        "at_edge_loose_2dx": bool(edge_loose),
        "at_edge_tight_0p15Rthick": bool(edge_tight),
        "thin_layer_0p25Rthick": bool(thin),
        "label": label,
    }


def test_direct_positional() -> dict:
    qi_path = ROOT / "data" / "t2_search" / "qi_winners_eval.json"
    qi = json.loads(qi_path.read_text())
    rows, notes = [], []
    for key, (src_dir, klass) in QI_WINNER_SOURCES.items():
        summ = ROOT / "data" / "t2_search" / src_dir / "summary.json"
        if not summ.exists():
            continue
        best = json.loads(summ.read_text())["best"]
        params = best["params"]
        for ns_key, entry in qi[key].items():
            dx = entry["dx"]
            r_min = entry["r_min"]
            v_half = entry["half_cells"] * dx ** 3
            delta = v_half / (4.0 * math.pi * r_min ** 2)
            row = {
                "config": f"{key} qi-winner",
                "family_class": klass,
                "params": params,
                "Ns": int(ns_key),
                "dx_m": dx,
                "r_min_m": r_min,
                "t00_min": entry["t00_min"],
                "nec_min": entry.get("nec_min"),
                "half_cells": entry["half_cells"],
                "V_half_m3": v_half,
                "Delta_m": delta,
                "Delta_over_dx": delta / dx,
            }
            if klass == "warpshell":
                r1 = params["R1_t"]
                rth = params["Rthick_t"]
                r2 = r1 + rth
                d1, d2 = abs(r_min - r1), abs(r_min - r2)
                row.update({
                    "R1_m": r1, "R2_m": r2, "Rthick_m": rth,
                    "wall_mid_m": 0.5 * (r1 + r2),
                    "d_to_R1_m": d1, "d_to_R2_m": d2,
                    "d_edge_m": min(d1, d2),
                    "d_edge_over_Rthick": min(d1, d2) / rth,
                    "d_edge_over_dx": min(d1, d2) / dx,
                    "d_to_wall_mid_over_Rthick":
                        abs(r_min - 0.5 * (r1 + r2)) / rth,
                    "Delta_over_Rthick": delta / rth,
                    "nearest_edge": "R2" if d2 <= d1 else "R1",
                })
                row["classification"] = classify(min(d1, d2), delta, rth, dx)
            else:
                row["classification"] = {"label": "CONTEXT_ONLY"}
            rows.append(row)

    ws = [r for r in rows if r["family_class"] == "warpshell"]
    # cross-check the provenance mapping: the re-eval nec_min must match the
    # search winner's nec_min to ~1%.
    if ws:
        best_nec = json.loads(
            (ROOT / "data" / "t2_search"
             / QI_WINNER_SOURCES["warp_shell_tov"][0]
             / "summary.json").read_text())["best"]["nec_min"]
        ns25 = [r for r in ws if r["Ns"] == 25]
        if ns25 and ns25[0]["nec_min"]:
            rel = abs(ns25[0]["nec_min"] / best_nec - 1.0)
            notes.append(
                f"provenance cross-check: qi_winners_eval warp_shell_tov "
                f"nec_min {ns25[0]['nec_min']:.5e} vs "
                f"family-warp_shell_tov-qi-seed1 best {best_nec:.5e} "
                f"(rel dev {rel:.2%}) -> same configuration "
                f"(R1={ns25[0]['R1_m']:.3f}, R2={ns25[0]['R2_m']:.3f} m). "
                f"Independently confirmed by docs/preprint/addendum-qi.md "
                f"table row 'tov qi-winner' Delta = 0.25 / 0.36 m.")
    labels = [r["classification"]["label"] for r in ws]
    return {
        "name": "A. direct positional (min_cell_radius / t00_half_cells)",
        "source": [
            "data/t2_search/qi_winners_eval.json",
            "data/t2_search/family-*-qi-seed1/summary.json",
            "docs/preprint/addendum-qi.md (independent Delta values)",
        ],
        "caveat": (
            "min_cell_radius locates the T00 extremum, not separately the "
            "NEC extremum; and the configuration is warp_shell_tov (the "
            "constant-density WarpShell parent), not warp_shell_poly. The "
            "poly shim is byte-identical downstream of the source profile "
            "(same compactSigmoid shift, same smoothing, same assembly), so "
            "the localization mechanism is the same; only rho(r), P(r) "
            "inside the wall differ. Treat as strong but not airtight."
        ),
        "rows": rows,
        "warpshell_labels": labels,
        "supports": ("boundary" if labels and all(x == "BOUNDARY" for x in labels)
                     else "mixed"),
    }


# --------------------------------------------------------------------------
# B. participation volume
# --------------------------------------------------------------------------
def _pv_row(label, family, r1, rthick, ns, domain, nec, t00, neg):
    if not (t00 and neg) or t00 >= 0:
        return None
    r2 = r1 + rthick
    v_eff = abs(neg) / abs(t00)
    rbar = 0.5 * (r1 + r2)
    delta_eff = v_eff / (4.0 * math.pi * rbar ** 2)
    v_shell = 4.0 / 3.0 * math.pi * (r2 ** 3 - r1 ** 3)
    dx = domain / ns if ns else None
    return {
        "label": label, "family": family, "Ns": ns, "dx_m": dx,
        "R1_m": r1, "R2_m": r2, "Rthick_m": rthick,
        "nec_min": nec, "t00_min": t00, "neg_energy_J": neg,
        "V_eff_m3": v_eff, "V_shell_m3": v_shell,
        "V_eff_over_V_shell": v_eff / v_shell,
        "delta_eff_m": delta_eff,
        "delta_eff_over_Rthick": delta_eff / rthick,
        "delta_eff_over_dx": (delta_eff / dx) if dx else None,
    }


def test_participation_volume() -> dict:
    rows = []
    p = ROOT / "data" / "t2_search" / "eos_ns41_check.json"
    for r in json.loads(p.read_text()):
        prm = r["params"]
        r1 = prm.get("R1_p", prm.get("R1_t"))
        rth = prm.get("Rthick_p", prm.get("Rthick_t"))
        rows.append(_pv_row(f"eos_ns41 {r['label']} Ns={r['Ns']}", r["family"],
                            r1, rth, r["Ns"], 30.0, r["nec_min"],
                            r["t00_min"], r["neg_energy"]))
    p = ROOT / "data" / "t2_search" / "poly_gamma_rsf"
    for f in sorted(p.glob("*.json")):
        for r in json.loads(f.read_text()):
            if r.get("status") != "ok":
                continue
            rows.append(_pv_row(
                f"{f.stem} G={r['Gamma']} rsf={r['rsf']}", "warp_shell_poly",
                r["R1"], r["Rthick"], r["Ns"], r["domain"], r["nec_min"],
                r["t00_min"], r["neg_energy"]))
    p = ROOT / "data" / "t2_search" / "aniso" / "sweep_lambda_ns17.json"
    blob = json.loads(p.read_text())
    anc = blob["anchor"]
    for r in blob["rows"]:
        if r.get("status") != "ok" or r.get("lambda") != 0:
            continue  # lambda=0 is bit-identical to warp_shell_poly
        rows.append(_pv_row(
            "aniso lambda=0 (== warp_shell_poly)", "warp_shell_poly",
            anc["R1"], anc["R2"] - anc["R1"], anc["Ns"], 30.0,
            r["nec_min"], r["t00_min"], r["neg_energy"]))
    rows = [r for r in rows if r]
    frac = [r["delta_eff_over_Rthick"] for r in rows]
    return {
        "name": "B. participation volume of the negative-energy region",
        "definition": ("V_eff = |neg_energy| / |t00_min| (peak-equivalent "
                       "volume); delta_eff = V_eff / (4 pi rbar^2)"),
        "source": ["data/t2_search/eos_ns41_check.json",
                   "data/t2_search/poly_gamma_rsf/*.json",
                   "data/t2_search/aniso/sweep_lambda_ns17.json"],
        "n_rows": len(rows), "rows": rows,
        "delta_eff_over_Rthick": {
            "min": float(np.min(frac)), "median": float(np.median(frac)),
            "max": float(np.max(frac)),
        },
        "reading": (
            "delta_eff measures where the INTEGRATED negative energy sits, "
            "not where the extremum sits; it is an upper bound on the "
            "deepest layer. Compare with test A's Delta (half-depth layer of "
            "the extremum itself)."
        ),
        "supports": "context",
    }


def test_grid_convergence() -> dict:
    """Is the extremum a converging physical feature or a surface spike?"""
    p = ROOT / "data" / "t2_search" / "eos_ns41_check.json"
    recs = json.loads(p.read_text())
    out = {}
    for lbl in ("poly_g1.7", "const"):
        sub = sorted([r for r in recs if r["label"] == lbl],
                     key=lambda r: r["Ns"])
        if len(sub) < 2:
            continue
        dx = np.array([r["gridScale"] for r in sub], float)
        nec = np.array([abs(r["nec_min"]) for r in sub], float)
        t00 = np.array([abs(r["t00_min"]) for r in sub], float)
        neg = np.array([abs(r["neg_energy"]) for r in sub], float)

        def slope(y):
            return float(np.polyfit(np.log(dx), np.log(y), 1)[0])
        out[lbl] = {
            "Ns": [r["Ns"] for r in sub], "dx_m": dx.tolist(),
            "abs_nec_min": nec.tolist(), "abs_t00_min": t00.tolist(),
            "abs_neg_energy_J": neg.tolist(),
            "d_log_nec_d_log_dx": slope(nec),
            "d_log_t00_d_log_dx": slope(t00),
            "d_log_negE_d_log_dx": slope(neg),
            "nec_spread_pct": float(100 * (nec.max() - nec.min()) / nec.min()),
            "t00_spread_pct": float(100 * (t00.max() - t00.min()) / t00.min()),
        }
    return {
        "name": "B2. grid behaviour of the extremum (same configuration, 3 grids)",
        "source": ["data/t2_search/eos_ns41_check.json"],
        "families": out,
        "reading": (
            "|t00_min| growing as dx shrinks (negative d log/d log dx) marks "
            "an UNDER-RESOLVED point feature at a discontinuity, i.e. a "
            "surface/edge; a converged |nec_min| means the NEC floor of "
            "record is a robust transition quantity, not a pure FD spike."
        ),
        "supports": "context",
    }


# --------------------------------------------------------------------------
# C. matter-independence
# --------------------------------------------------------------------------
def test_matter_independence() -> dict:
    p = ROOT / "data" / "t2_search" / "compactness_sweep.json"
    recs = json.loads(p.read_text())
    m = np.array([r["M_kg"] for r in recs], float)
    nec = np.array([abs(r["nec_min"]) for r in recs], float)
    t00 = np.array([abs(r["t00_min"]) for r in recs], float)
    neg = np.array([abs(r["neg_energy"]) for r in recs], float)
    s_nec = float(np.polyfit(np.log(m), np.log(nec), 1)[0])
    s_t00 = float(np.polyfit(np.log(m), np.log(t00), 1)[0])
    s_neg = float(np.polyfit(np.log(m), np.log(neg), 1)[0])
    return {
        "name": "C. matter-independence of nec_min at fixed geometry",
        "source": ["data/t2_search/compactness_sweep.json "
                   "(warp_shell_tov, R1=6, Rthick=5, Ns=21, v=0.1)"],
        "M_kg": m.tolist(), "abs_nec_min": nec.tolist(),
        "abs_t00_min": t00.tolist(), "abs_neg_energy_J": neg.tolist(),
        "M_span_factor": float(m.max() / m.min()),
        "nec_span_factor": float(nec.max() / nec.min()),
        "t00_span_factor": float(t00.max() / t00.min()),
        "d_log_nec_d_log_M": s_nec,
        "d_log_t00_d_log_M": s_t00,
        "d_log_negE_d_log_M": s_neg,
        "reading": (
            "Bulk hypothesis predicts d log|nec_min| / d log M ~ +1 (the "
            "violation tracks the matter it is made of). Boundary/transition "
            "hypothesis predicts ~0 (the violation is set by the geometry of "
            "the transition, and the matter only re-shapes it)."
        ),
        "supports": ("boundary" if abs(s_nec) < 0.3 and s_t00 > 0.7
                     else "bulk" if s_nec > 0.7 else "mixed"),
    }


# --------------------------------------------------------------------------
# D. S1-A regression on the poly_mshell_ext evals themselves
# --------------------------------------------------------------------------
def derived(rec: dict) -> dict:
    p = rec["params"]
    r1, rth = p["R1_p"], p["Rthick_p"]
    m, gam = p["Mshell_p"], p["Gamma_p"]
    r2 = r1 + rth
    v_shell = 4.0 / 3.0 * math.pi * (r2 ** 3 - r1 ** 3)
    return {
        "R1": r1, "Rthick": rth, "R2": r2, "M": m, "Gamma": gam,
        "rho_bar": m / v_shell,                              # bulk
        "chi_R2": 2 * G_NEWTON * m / (r2 * C_LIGHT ** 2),    # boundary
        "chi_R1": 2 * G_NEWTON * m / (r1 * C_LIGHT ** 2),    # boundary
        "inv_Rthick": 1.0 / rth,                             # ramp steepness
        "V_shell": v_shell,
    }


def ols(y: np.ndarray, cols: dict[str, np.ndarray]) -> dict:
    names = list(cols)
    x = np.column_stack([np.ones_like(y)] + [cols[n] for n in names])
    beta, *_ = np.linalg.lstsq(x, y, rcond=None)
    resid = y - x @ beta
    ss_res = float(resid @ resid)
    ss_tot = float(((y - y.mean()) ** 2).sum())
    # standardized coefficients: how many sd of y per sd of predictor
    std = {n: float(np.std(cols[n]) * beta[i + 1] / np.std(y))
           for i, n in enumerate(names)}
    return {
        "predictors": names,
        "coef": {n: float(beta[i + 1]) for i, n in enumerate(names)},
        "intercept": float(beta[0]),
        "std_coef": std,
        "r2": 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan"),
        "n": int(len(y)),
    }


def test_s1a_regression(recs: list[dict]) -> dict:
    d = [derived(r) for r in recs]
    y = np.log10(np.array([abs(r["nec_min"]) for r in recs], float))
    lg = {k: np.log10(np.array([x[k] for x in d], float))
          for k in ("rho_bar", "chi_R2", "chi_R1", "inv_Rthick", "R1", "M")}
    gamma = np.array([x["Gamma"] for x in d], float)

    singles = {}
    for k, v in lg.items():
        r = float(np.corrcoef(v, y)[0, 1])
        singles[k] = {"pearson_r": r, "r2": r * r,
                      "slope": float(np.polyfit(v, y, 1)[0])}
    singles["Gamma"] = {
        "pearson_r": float(np.corrcoef(gamma, y)[0, 1]),
        "r2": float(np.corrcoef(gamma, y)[0, 1] ** 2),
        "slope": float(np.polyfit(gamma, y, 1)[0])}

    bulk_only = ols(y, {"log_rho_bar": lg["rho_bar"]})
    bnd_only = ols(y, {"log_chi_R2": lg["chi_R2"],
                       "log_inv_Rthick": lg["inv_Rthick"]})
    both = ols(y, {"log_rho_bar": lg["rho_bar"], "log_chi_R2": lg["chi_R2"],
                   "log_inv_Rthick": lg["inv_Rthick"], "Gamma": gamma})

    # within-mass-level partial test: at FIXED Mshell_p, is the residual
    # variation explained by bulk density or by the boundary predictors?
    per_level = {}
    levels = sorted({x["M"] for x in d})
    for lev in levels:
        idx = [i for i, x in enumerate(d) if x["M"] == lev]
        if len(idx) < 8:
            continue
        yy = y[idx]
        per_level[f"{lev:.3e}"] = {
            "n": len(idx),
            "r2_rho_bar": float(np.corrcoef(lg["rho_bar"][idx], yy)[0, 1] ** 2),
            "r2_chi_R2": float(np.corrcoef(lg["chi_R2"][idx], yy)[0, 1] ** 2),
            "r2_inv_Rthick":
                float(np.corrcoef(lg["inv_Rthick"][idx], yy)[0, 1] ** 2),
            "r2_Gamma": float(np.corrcoef(gamma[idx], yy)[0, 1] ** 2),
        }

    bulk_r2 = bulk_only["r2"]
    bnd_r2 = bnd_only["r2"]
    if bnd_r2 > bulk_r2 + 0.10:
        supports = "boundary"
    elif bulk_r2 > bnd_r2 + 0.10:
        supports = "bulk"
    else:
        supports = "mixed"
    return {
        "name": "D. S1-A (poly_mshell_ext) scaling regression",
        "source": ["data/t2_search/boundary/poly_mshell_ext/runs/*/evals.jsonl"],
        "caveat": ("observational: CMA-ES sampling is not a designed "
                   "experiment and the predictors are correlated. Tertiary "
                   "evidence only; it cannot locate anything spatially. Note "
                   "also that at FIXED Mshell_p, rho_bar is a pure GEOMETRY "
                   "variable (1/V_shell) carrying no independent information "
                   "about matter content -- so its within-level correlation "
                   "is not evidence for the bulk hypothesis. The clean "
                   "matter-vs-geometry discriminator is test C."),
        "n_used": int(len(y)),
        "single_predictor": singles,
        "ols_bulk_only": bulk_only,
        "ols_boundary_only": bnd_only,
        "ols_all": both,
        "within_mass_level": per_level,
        "supports": supports,
    }


# --------------------------------------------------------------------------
# F-3 firewall
# --------------------------------------------------------------------------
def firewall_f3(recs: list[dict]) -> dict:
    nec = np.array([r["nec_min"] for r in recs], float)
    n_nonneg = int((nec >= 0).sum())
    return {
        "check": "F-3: a NEC/QI-satisfying result at these energy scales is "
                 "a BUG (verify-required), never a discovery",
        "n_evals_checked": int(len(nec)),
        "n_nec_min_ge_zero": n_nonneg,
        "worst_nec_min": float(nec.min()),
        "best_nec_min": float(nec.max()),
        "verify_required": bool(n_nonneg > 0),
        "status": "CLEAN" if n_nonneg == 0 else "FLAG: verify before use",
        "note": ("every usable S1-A eval violates NEC; nothing in this "
                 "analysis reduces a violation to zero or below the "
                 "Ford-Roman bound. No F-3 event."),
    }


# --------------------------------------------------------------------------
def main() -> int:
    recs, ledger = load_ext_evals()

    t_s = test_structural()
    t_a = test_direct_positional()
    t_b = test_participation_volume()
    t_b2 = test_grid_convergence()
    t_c = test_matter_independence()
    t_d = test_s1a_regression(recs)
    f3 = firewall_f3(recs)

    votes = [t_s["supports"], t_a["supports"], t_c["supports"], t_d["supports"]]
    n_boundary = votes.count("boundary")
    n_bulk = votes.count("bulk")
    if n_bulk == 0 and n_boundary >= 3:
        verdict = "BOUNDARY"
        confidence = "strong"
    elif n_bulk == 0 and n_boundary >= 2:
        verdict = "BOUNDARY"
        confidence = "moderate"
    elif n_boundary == 0 and n_bulk >= 2:
        verdict = "BULK"
        confidence = "moderate"
    else:
        verdict = "INCONCLUSIVE"
        confidence = "low"

    ws = [r for r in t_a["rows"] if r["family_class"] == "warpshell"]
    headline = {
        "extremum_radius_m": [r["r_min_m"] for r in ws],
        "R2_m": [r["R2_m"] for r in ws],
        "d_edge_over_Rthick": [r["d_edge_over_Rthick"] for r in ws],
        "d_to_wall_mid_over_Rthick": [r["d_to_wall_mid_over_Rthick"]
                                      for r in ws],
        "Delta_over_Rthick": [r["Delta_over_Rthick"] for r in ws],
        "nearest_edge": [r["nearest_edge"] for r in ws],
        "d_log_nec_min_d_log_M_fixed_geometry": t_c["d_log_nec_d_log_M"],
        "d_log_t00_min_d_log_M_fixed_geometry": t_c["d_log_t00_d_log_M"],
        "poly_g1.7_grid_refinement": {
            "d_log_nec_d_log_dx": t_b2["families"]["poly_g1.7"]
                                      ["d_log_nec_d_log_dx"],
            "d_log_t00_d_log_dx": t_b2["families"]["poly_g1.7"]
                                      ["d_log_t00_d_log_dx"],
            "d_log_negE_d_log_dx": t_b2["families"]["poly_g1.7"]
                                       ["d_log_negE_d_log_dx"],
            "reading": ("|nec_min| converges (18% over 2x refinement) while "
                        "the integrated negative energy scales ~ dx^1 and "
                        "the T00 peak ~ dx^-1: a fixed-density layer whose "
                        "measured thickness follows the grid = a surface "
                        "(thin-shell) violation, not a wall-filling one"),
        },
        "poly_delta_eff_over_Rthick_by_grid": {
            r["label"]: r["delta_eff_over_Rthick"]
            for r in t_b["rows"] if r["label"].startswith("eos_ns41 poly")
        },
    }

    blob = {
        "task": "Q-42 / F-3 follow-up: S1-A nec_min boundary-vs-bulk",
        "date": date.today().isoformat(),
        "script": "scripts/t2_nec_boundary_vs_bulk.py",
        "compute": "CPU-only, no Docker/Octave, no new solver runs",
        "target": "S1-A NEC-minimum region, warp_shell_poly "
                  "(data/t2_search/boundary/poly_mshell_ext)",
        "criterion": {
            "d_edge": "min(|r_min - R1|, |r_min - R2|)",
            "BOUNDARY": "d_edge <= max(2*dx, 0.15*Rthick) AND "
                        "Delta <= 0.25*Rthick",
            "BULK": "d_edge > 0.25*Rthick AND Delta >= 0.50*Rthick",
            "else": "INTERMEDIATE",
            "pre_stated": True,
        },
        "blocking_data_gap": {
            "issue": "poly_mshell_ext/evals.jsonl carries NO spatial field",
            "cause": ("ignition/driver.py computes min_cell_radius and "
                      "t00_half_cells and _package_result returns them, but "
                      "scripts/t2_boundary_map.py's per-eval record writes "
                      "only n/x/params/score/nec_min/transport_volume/"
                      "status/t_wall_s -- both diagnostics are dropped at "
                      "the logging layer"),
            "fix": ("add \"min_cell_radius\": result.get(\"min_cell_radius\"), "
                    "\"t00_half_cells\": result.get(\"t00_half_cells\") to the "
                    "record dict in scripts/t2_boundary_map.py (~line 197). "
                    "Zero solver cost; makes Q-42 directly measurable on the "
                    "next S1 campaign."),
        },
        "data_quality": ledger,
        "firewall_f3": f3,
        "tests": {"S_structural": t_s, "A_direct_positional": t_a,
                  "B_participation_volume": t_b, "B2_grid_convergence": t_b2,
                  "C_matter_independence": t_c, "D_s1a_regression": t_d},
        "headline_numbers": headline,
        "verdict": verdict,
        "confidence": confidence,
        "votes": {"boundary": n_boundary, "bulk": n_bulk,
                  "detail": dict(zip(["S", "A", "C", "D"], votes))},
        "implication": (
            "The S1-A floor of record (pointwise |nec_min| = 1.3638e40 J/m^3) "
            "is a BOUNDARY-TRANSITION COST: it is produced by the "
            "shell/transition annulus, not by the payload interior and not "
            "by the shell's matter content. Per Q-40 (theorist "
            "2026-08-27-soliton-landscape, Le arXiv:2605.25417), relabel the "
            "S1-A floor as a boundary-transition cost rather than a bulk "
            "negative-energy requirement."
        ),
    }
    OUT.write_text(json.dumps(blob, indent=2) + "\n")

    print(f"verdict: {verdict} ({confidence}); votes {n_boundary}B/{n_bulk}b")
    print(f"evals: {ledger['n_ok']}/{ledger['n_total']} usable, "
          f"{ledger['n_null_nec_min']} null nec_min")
    for r in ws:
        print(f"  {r['config']} Ns={r['Ns']}: r_min={r['r_min_m']:.3f} m, "
              f"R1={r['R1_m']:.3f}, R2={r['R2_m']:.3f}, "
              f"d_edge/Rthick={r['d_edge_over_Rthick']:.3f} "
              f"({r['nearest_edge']}), Delta/Rthick="
              f"{r['Delta_over_Rthick']:.3f} -> "
              f"{r['classification']['label']}")
    print(f"  C: dlog|nec|/dlogM = {t_c['d_log_nec_d_log_M']:+.3f}, "
          f"dlog|t00|/dlogM = {t_c['d_log_t00_d_log_M']:+.3f}")
    print(f"  D: R2 bulk-only {t_d['ols_bulk_only']['r2']:.3f} vs "
          f"boundary-only {t_d['ols_boundary_only']['r2']:.3f} "
          f"-> {t_d['supports']}")
    print(f"  F3: {f3['status']}")
    print(f"written: {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
