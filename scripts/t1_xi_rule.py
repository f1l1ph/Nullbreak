#!/usr/bin/env python3
"""Q-67 protocol fix: material-weighted xi quadrature + pre-flight weight guard.

WHY THIS EXISTS
---------------
The M-03 SCUFF re-run of 2026-08-25 missed its flat-Ir prereg by a factor
0.6185.  Q-28 (forensics) and Q-67 (diagnostics) both traced ~98 % of that
miss to the *runner's own xi rule*: GL-10 Gauss-Legendre on [0, 6c/s],
inherited unchanged from the PEC validation work.  At s = 0.7 nm that
interval is [0, 1691 eV] and its lowest node sits at 22.07 eV -- while
**82.9 %** of iridium's xi-weight lies BELOW that node (PEC: 8.6 %).  The
rule was validated on the one material whose xi-integrand is scale-free and
then applied to one for which it is not.

  report: data/research/agent_reports/theorist/2026-09-12-q67-m03-diagnostics.md
          (sections 4b, 4e, 5, 6)
  report: data/research/agent_reports/theorist/2026-08-26-m03-floor-forensics.md
          (section 5.4: the two fixes the film rows additionally need)

WHAT THIS MODULE IMPLEMENTS
---------------------------
(a) MATERIAL-WEIGHTED NODE PLACEMENT.  Nodes are placed by the *target
    material's own* xi-weight, not by a fixed fraction of 6c/s.  Concretely:
    let g(xi) = |dE/dxi| of the planar (Lifshitz/TMM) reference for the row's
    own material, gap, film thickness and reference state, and let
    u(xi) = W(xi)/W(inf) be its normalised cumulative weight.  Substituting
    u for xi,

        int f(xi) dxi = int  [ f(xi(u)) * W_tot / g(xi(u)) ] du,   u in [0,1]

    and GL-n is applied in u.  If f were exactly proportional to g the
    transformed integrand would be constant and the rule exact for any n; in
    practice f/g is the slowly varying ratio (SCUFF BZ+mesh)/(planar model),
    so a small n suffices.  Cross-validated below against the *2D-periodic
    CC-9 BZ integrand* -- i.e. the actual SCUFF quantity, not the integrand
    the rule was built from.

(b) PRE-FLIGHT WEIGHT GUARD.  Seconds of CPU, zero Docker.  For a proposed
    (nodes, weights) it reports
      - the fraction of the material's xi-weight BELOW the lowest node,
      - the fraction ABOVE the highest node,
      - the rule's own quadrature factor against a dense planar reference,
      - the lowest node in scuff frequency units (low-frequency BEM caution).
    It REFUSES the row if weight_below > MAX_WEIGHT_BELOW (0.10, the Q-67
    recommendation) or |quad_factor - 1| > MAX_QUAD_DEV (0.02).  Run against
    the M-03 configuration as frozen it fires on flat_ir_0p7 (82.9 % below,
    factor 0.629) and passes flat_pec_0p7 (8.6 %, factor 0.9999) -- i.e. it
    would have caught M-03 before 5 h of container time.

(c) helper for the TWO-GAP DIFFERENCE (see t1_m03_corrected_calc.py FIX 2):
    `shared` grids force the far row onto the near row's nodes AND weights so
    the gap-independent slab self-energies cancel exactly in E(s) - E(s_far).

BIT-EXACTNESS CONTRACT
----------------------
`build(..., rule="auto")` returns the LEGACY grid, computed by the legacy
arithmetic in scuff units, whenever the guard passes.  PEC at 0.7 nm passes,
so the corrected protocol reproduces the existing GL-10 PEC row bit for bit
(pinned by foundry/tests/test_xi_rule.py and by --check gate P1 here).

CLI
---
  python scripts/t1_xi_rule.py --check       # pins, ~40 s, no Docker
  python scripts/t1_xi_rule.py --preflight   # guard table for the M-03 rows
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

import t1_m03_floor_forensics as fx                                 # noqa: E402
from t1_m03_floor_forensics import C, HBAR, F_planar, _cc_nodes     # noqa: E402

UM = 1e-6
XI_SCUFF = C / UM            # scuff frequency unit (3e14 rad/s), run_t1_sweep
HBAR_EVS = 6.582119569e-16
NM = 1e-9

# --- pre-registered guard thresholds (Q-67 section 4e / the PROTOCOL ASK) ---
MAX_WEIGHT_BELOW = 0.10      # "> ~10 % of the xi-weight below the lowest node"
MAX_WEIGHT_ABOVE = 0.02      # symmetric top-side companion (G3 already covers)
MAX_QUAD_DEV = 0.02          # |rule/dense - 1| on the planar reference
NODE_MIN_SCUFF_WARN = 0.5    # lowest node ever run on record: 1.57 (Au, 50 nm)
NODE_MIN_SCUFF_REFUSE = 0.05

# --- weight-density grid (matches E_planar_dense's own quadrature) ---
N_DENSE = 600                # xi samples for the weight/CDF
N_K = 6000                   # radial k samples per xi (= E_planar_dense)
SPAN_HI = 5.0                # top of the weight grid, in units of 6c/s
SPAN_LO = 1e-7               # bottom, same units


# =========================================================================
# xi-weight of the planar reference
# =========================================================================
def planar_xi_density(mat, gap_m, t_m=None, self_term=False,
                      xi_max_si=None, n_dense=N_DENSE, n_k=N_K):
    """(xs, dens): dE/dxi of the planar reference on a log grid, SI.

    `self_term` selects SCUFF's reference state (all surfaces infinitely
    separated) for four-surface film rows -- the quantity SCUFF actually
    returns, hence the weight the nodes must be placed against."""
    if xi_max_si is None:
        xi_max_si = 6.0 / gap_m * C
    xs = np.geomspace(xi_max_si * SPAN_LO, xi_max_si * SPAN_HI, n_dense)
    ks = np.geomspace(1e-6 / gap_m, 400.0 / gap_m, n_k)
    dens = np.array([
        integrate.trapezoid(F_planar(ks, 0.0, x, mat, gap_m, t_m, self_term)
                            * ks, ks) / (4.0 * np.pi ** 2) for x in xs])
    return xs, dens


def _dens_fn(mat, gap_m, t_m=None, self_term=False, n_k=N_K):
    def g(xi):
        ks = np.geomspace(1e-6 / gap_m, 400.0 / gap_m, n_k)
        return integrate.trapezoid(
            F_planar(ks, 0.0, xi, mat, gap_m, t_m, self_term) * ks,
            ks) / (4.0 * np.pi ** 2)
    return g


# =========================================================================
# node placement
# =========================================================================
def legacy_grid(xi_max_scuff: float, n_xi: int):
    """The runner's inherited rule, in scuff units, byte-for-byte.

    Do not 'clean up' this arithmetic: reproducing the recorded PEC row
    bit-for-bit is a validation gate (foundry/tests/test_xi_rule.py)."""
    nodes, w = np.polynomial.legendre.leggauss(n_xi)
    xi = 0.5 * xi_max_scuff * (nodes + 1.0)
    w = 0.5 * xi_max_scuff * w
    return xi, w


def material_grid(n_xi: int, xs, dens):
    """GL-n in the material's own cumulative-weight coordinate (SI in, SI out).

    Returns (xi, w) with sum_i w_i * dE/dxi(xi_i) ~= int dE/dxi dxi."""
    wgt = np.abs(dens)
    if not np.all(wgt > 0):
        raise ValueError("xi-weight not strictly positive; importance map "
                         "undefined (sign-indefinite integrand?)")
    cum = integrate.cumulative_trapezoid(wgt, xs, initial=0.0)
    tot = float(cum[-1])
    u = cum / tot
    nodes, wq = np.polynomial.legendre.leggauss(n_xi)
    xi = np.interp(0.5 * (nodes + 1.0), u, xs)
    # dxi/du = W_tot / g(xi); evaluate g by interpolation on the same grid
    # that defined the map so that sum w_i g_i == W_tot to grid accuracy
    w = 0.5 * wq * tot / np.interp(xi, xs, wgt)
    return xi, w


# =========================================================================
# the pre-flight guard
# =========================================================================
def guard(xi_si, w_si, mat, gap_m, t_m=None, self_term=False,
          xs=None, dens=None, label=""):
    """Cheap (~1 s) validation of a proposed xi rule.  No Docker, no solver.

    Returns a dict; `ok` False means: do not spend container time on this row."""
    if xs is None:
        xs, dens = planar_xi_density(mat, gap_m, t_m, self_term)
    wgt = np.abs(dens)
    cum = integrate.cumulative_trapezoid(wgt, xs, initial=0.0)
    tot = float(cum[-1])
    below = float(np.interp(xi_si[0], xs, cum) / tot)
    above = float(1.0 - np.interp(xi_si[-1], xs, cum) / tot)
    g = _dens_fn(mat, gap_m, t_m, self_term)
    dense = float(HBAR * integrate.trapezoid(dens, xs))
    rule = float(HBAR * np.dot(w_si, [g(x) for x in xi_si]))
    quad = rule / dense
    lo_scuff = float(xi_si[0] / XI_SCUFF)
    reasons = []
    if below > MAX_WEIGHT_BELOW:
        reasons.append(f"{below:.1%} of the xi-weight is below the lowest "
                       f"node (max {MAX_WEIGHT_BELOW:.0%})")
    if above > MAX_WEIGHT_ABOVE:
        reasons.append(f"{above:.1%} of the xi-weight is above the highest "
                       f"node (max {MAX_WEIGHT_ABOVE:.0%})")
    if abs(quad - 1.0) > MAX_QUAD_DEV:
        reasons.append(f"rule integrates the planar reference to {quad:.4f} "
                       f"(max dev {MAX_QUAD_DEV:.0%})")
    if lo_scuff < NODE_MIN_SCUFF_REFUSE:
        reasons.append(f"lowest node {lo_scuff:.3f} scuff units is below the "
                       f"low-frequency floor {NODE_MIN_SCUFF_REFUSE}")
    return {
        "label": label, "material": mat, "gap_nm": gap_m / NM,
        "film_t_nm": None if t_m is None else t_m / NM,
        "self_term": bool(self_term), "n_xi": len(xi_si),
        "weight_below_lowest_node": below,
        "weight_above_highest_node": above,
        "quad_factor_vs_dense_planar": quad,
        "E_dense_planar_J_m2": dense,
        "xi_lowest_eV": float(xi_si[0] * HBAR_EVS),
        "xi_highest_eV": float(xi_si[-1] * HBAR_EVS),
        "xi_lowest_scuff": lo_scuff,
        "low_freq_caution": bool(lo_scuff < NODE_MIN_SCUFF_WARN),
        "ok": not reasons, "reasons": reasons,
    }


# =========================================================================
# the public entry point used by the runner
# =========================================================================
def build(mat, gap_um, n_xi, xi_max_scuff=None, rule="auto",
          film_t_um=None, self_term=None, weight_gap_um=None,
          with_guard=True, label=""):
    """Return the xi grid for one SCUFF row, in SCUFF UNITS.

    rule = "legacy"   : GL-n on [0, 6/gap_um] (the inherited rule, unchanged)
           "material" : GL-n in the material's own cumulative-weight coordinate
           "auto"     : legacy if the guard passes on it, else material
                        (this is what makes PEC bit-identical, see module doc)

    weight_gap_um pins the weight (hence the nodes) to a DIFFERENT gap than
    the row's own -- used by the far row of a two-gap difference pair so that
    the self-energy terms cancel exactly.
    """
    gap_m = gap_um * UM
    t_m = None if film_t_um is None else film_t_um * UM
    if self_term is None:
        self_term = t_m is not None
    if xi_max_scuff is None:
        xi_max_scuff = 6.0 / gap_um
    w_gap_m = gap_m if weight_gap_um is None else weight_gap_um * UM
    out = {"rule_requested": rule, "n_xi": n_xi,
           "xi_max_scuff": xi_max_scuff,
           "weight_gap_nm": w_gap_m / NM}

    if rule == "legacy" and not with_guard:
        xi, w = legacy_grid(xi_max_scuff, n_xi)
        out.update(rule_used="legacy", xi=xi, w=w, guard=None)
        return out

    if mat == "PEC":
        xs, dens = planar_xi_density("PEC", w_gap_m, None, False)
    else:
        xs, dens = planar_xi_density(mat, w_gap_m, t_m, self_term)

    if rule in ("legacy", "auto"):
        xi_l, w_l = legacy_grid(xi_max_scuff, n_xi)
        g_l = guard(xi_l * XI_SCUFF, w_l * XI_SCUFF, mat, w_gap_m, t_m,
                    self_term, xs, dens, label=label + " [legacy]")
        if rule == "legacy" or g_l["ok"]:
            out.update(rule_used="legacy", xi=xi_l, w=w_l, guard=g_l)
            return out
        out["guard_legacy"] = g_l

    xi_si, w_si = material_grid(n_xi, xs, dens)
    g_m = guard(xi_si, w_si, mat, w_gap_m, t_m, self_term, xs, dens,
                label=label + " [material]")
    out.update(rule_used="material", xi=xi_si / XI_SCUFF,
               w=w_si / XI_SCUFF, guard=g_m)
    return out


def shared(spec_near, n_xi, rule="auto", **kw):
    """Grid for a two-gap difference pair: both rows use the NEAR row's grid.

    spec_near = (mat, gap_um, film_t_um).  The self terms are gap-independent
    and identical node-by-node, so they cancel exactly in the difference
    (t1_m03_corrected_calc.py FIX 2)."""
    mat, gap_um, t_um = spec_near
    return build(mat, gap_um, n_xi, rule=rule, film_t_um=t_um,
                 weight_gap_um=gap_um, **kw)


# =========================================================================
# cross-validation against the actual SCUFF quantity (CC-9 BZ integrand)
# =========================================================================
def bz_integrand(xi, mat, gap_m, t_m=None, self_term=False, L=None,
                 cc_order=9, nsh=8):
    """Per-xi integrand of the runner's full protocol: 2D Clenshaw-Curtis
    BZ sum with 17 folded shells per axis (E_scuff_model, one xi)."""
    if L is None:
        L = 2.0 * gap_m
    kb, g = np.pi / L, 2.0 * np.pi / L
    x, w = _cc_nodes(cc_order)
    ms = np.arange(-nsh, nsh + 1)
    gy = kb * x[:, None] + ms[None, :] * g
    wy = (kb * w)[:, None]
    tot = 0.0
    for i in range(cc_order):
        for m in ms:
            kx = kb * x[i] + m * g
            tot += (kb * w[i]) * float(np.sum(
                wy * F_planar(kx, gy, xi, mat, gap_m, t_m, self_term)))
    return tot / (4.0 * np.pi ** 2) / (2.0 * np.pi)


def bz_quad_factor(xi_si, w_si, mat, gap_m, t_m=None, self_term=False,
                   L=None, cc_order=9, n_dense=400):
    """How well a rule integrates the BZ integrand it will actually meet.

    This is the honest test: the rule is built from the PLANAR weight and
    graded against the 2D-periodic integrand SCUFF returns."""
    xi_max = 6.0 / gap_m * C
    xd = np.geomspace(xi_max * SPAN_LO, xi_max * SPAN_HI, n_dense)
    bd = np.array([bz_integrand(x, mat, gap_m, t_m, self_term, L, cc_order)
                   for x in xd])
    dense = HBAR * integrate.trapezoid(bd, xd)
    rule = HBAR * np.dot(w_si, [bz_integrand(x, mat, gap_m, t_m, self_term,
                                             L, cc_order) for x in xi_si])
    return float(rule / dense), float(dense)


# =========================================================================
# pins
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, cond, extra=""):
        nonlocal ok
        ok &= bool(cond)
        if verbose:
            print(f"  [{'PASS' if cond else 'FAIL'}] {name}{extra}")

    # P1 -- BIT-EXACT legacy reproduction through the new code path.
    for xi_max, n in ((6.0 / 0.0007, 10), (6.0 / 0.05, 10), (6.0 / 0.0007, 32)):
        nodes, w0 = np.polynomial.legendre.leggauss(n)
        ref_xi = 0.5 * xi_max * (nodes + 1.0)
        ref_w = 0.5 * xi_max * w0
        gi, gw = legacy_grid(xi_max, n)
        gate(f"P1 legacy_grid bit-exact (xi_max={xi_max:.1f}, n={n})",
             np.array_equal(gi, ref_xi) and np.array_equal(gw, ref_w))

    # P2 -- auto keeps PEC on the legacy grid => the recorded PEC row is
    #       reproduced bit for bit, nodes AND weights AND the xi.dat text.
    b = build("PEC", 0.0007, 10, rule="auto", label="flat_pec_0p7")
    ref_xi, ref_w = legacy_grid(6.0 / 0.0007, 10)
    txt_new = "\n".join(f"{x:.10e}" for x in b["xi"]) + "\n"
    txt_ref = "\n".join(f"{x:.10e}" for x in ref_xi) + "\n"
    gate("P2 auto rule on PEC 0.7 nm == legacy, bit-exact",
         b["rule_used"] == "legacy" and np.array_equal(b["xi"], ref_xi)
         and np.array_equal(b["w"], ref_w) and txt_new == txt_ref,
         f" (guard below={b['guard']['weight_below_lowest_node']:.4f}, "
         f"quad={b['guard']['quad_factor_vs_dense_planar']:.4f})")

    # P3 -- the guard FIRES on the M-03 flat-Ir row as it was actually run
    gi, gw = legacy_grid(6.0 / 0.0007, 10)
    gI = guard(gi * XI_SCUFF, gw * XI_SCUFF, "Ir", 0.7 * NM)
    gate("P3 guard refuses M-03 flat_ir_0p7 as run (GL-10)",
         (not gI["ok"]) and gI["weight_below_lowest_node"] > 0.8,
         f" (below={gI['weight_below_lowest_node']:.4f}, "
         f"quad={gI['quad_factor_vs_dense_planar']:.4f})")

    # P4 -- Q-67 section 4b numbers reproduce (0.829 / 0.086; 0.6292 / 1.0001)
    gP = guard(gi * XI_SCUFF, gw * XI_SCUFF, "PEC", 0.7 * NM)
    gate("P4a weight below lowest node: Ir 82.9 %, PEC 8.6 % (Q-67 4b)",
         abs(gI["weight_below_lowest_node"] - 0.829) < 0.01
         and abs(gP["weight_below_lowest_node"] - 0.086) < 0.005)
    gate("P4b GL-10 quadrature factor: Ir 0.6292, PEC 1.0001 (Q-67 4b)",
         abs(gI["quad_factor_vs_dense_planar"] - 0.6292) < 0.002
         and abs(gP["quad_factor_vs_dense_planar"] - 1.0001) < 0.002,
         f" (Ir {gI['quad_factor_vs_dense_planar']:.4f}, "
         f"PEC {gP['quad_factor_vs_dense_planar']:.4f})")

    # P5 -- material rule passes its own guard on the flat-Ir floor row
    bI = build("Ir", 0.0007, 10, rule="auto", label="flat_ir_0p7")
    gate("P5 material rule passes the guard on flat Ir 0.7 nm",
         bI["rule_used"] == "material" and bI["guard"]["ok"]
         and abs(bI["guard"]["quad_factor_vs_dense_planar"] - 1.0) < 5e-3,
         f" (quad={bI['guard']['quad_factor_vs_dense_planar']:.5f}, "
         f"lowest node {bI['guard']['xi_lowest_eV']:.3f} eV / "
         f"{bI['guard']['xi_lowest_scuff']:.2f} scuff)")

    # P6 -- two-gap difference: shared grid, self terms cancel node-by-node
    t_um = fx.N8_T_STAR / 1000.0
    near = shared(("Ir", 0.0007, t_um), 10)
    far = build("Ir", 0.007, 10, xi_max_scuff=near["xi_max_scuff"],
                rule=near["rule_used"], film_t_um=t_um,
                weight_gap_um=0.0007, with_guard=False)
    same = (np.array_equal(near["xi"], far["xi"])
            and np.array_equal(near["w"], far["w"]))
    gn = _dens_fn("Ir", 0.7 * NM, t_um * UM, True)
    gf = _dens_fn("Ir", 7.0 * NM, t_um * UM, True)
    xi_si = near["xi"] * XI_SCUFF
    w_si = near["w"] * XI_SCUFF
    d_rule = HBAR * float(np.dot(w_si, [gn(x) - gf(x) for x in xi_si]))
    xs, _ = planar_xi_density("Ir", 0.7 * NM, t_um * UM, True)
    d_dense = HBAR * float(integrate.trapezoid(
        [gn(x) - gf(x) for x in xs], xs))
    gate("P6 two-gap pair shares the grid exactly", same)
    gate("P6b differenced (self-free) energy integrates to 1.000",
         abs(d_rule / d_dense - 1.0) < 5e-3,
         f" (factor {d_rule / d_dense:.5f}, dE_dense {d_dense:.6e} J/m2)")

    # P7 -- honest cross-validation: the rule is built from the PLANAR weight
    #       and graded against the 2D-periodic CC-9 integrand SCUFF returns.
    #       (The legacy PEC row scores 0.991 here / 0.9925 against an 800-pt
    #       dense reference, not 0.9999: the planar-reference factor the
    #       guard reports understates the BZ integrand's own xi-structure by
    #       ~0.8 %.  Inside MAX_QUAD_DEV, well inside the 2.7 % mesh
    #       systematic, and recorded here rather than hidden.  n_dense=200
    #       keeps this pin at a few seconds; the reference's own trapezoid
    #       error is ~0.1 % and common to every row.)
    for mat, gap, t_m, st, floor in (("PEC", 0.7 * NM, None, False, 0.990),
                                     ("Ir", 0.7 * NM, None, False, 0.995)):
        b = build(mat, gap / UM, 10, rule="auto", label=mat)
        f_new, _ = bz_quad_factor(b["xi"] * XI_SCUFF, b["w"] * XI_SCUFF,
                                  mat, gap, t_m, st, n_dense=200)
        gate(f"P7 {mat}: rule integrates the CC-9 BZ integrand >= {floor}",
             f_new > floor, f" (factor {f_new:.5f}, rule {b['rule_used']})")
    # P7c -- and the rule it replaces does not (this is the M-03 miss itself)
    gi, gw = legacy_grid(6.0 / 0.0007, 10)
    f_old, _ = bz_quad_factor(gi * XI_SCUFF, gw * XI_SCUFF, "Ir", 0.7 * NM,
                              n_dense=200)
    gate("P7c legacy GL-10 on Ir integrates the BZ integrand to ~0.58",
         f_old < 0.65, f" (factor {f_old:.5f})")

    if verbose:
        print(f"check: {'ALL PASS' if ok else 'FAILURES PRESENT'}")
    return ok


# =========================================================================
# CLI
# =========================================================================
M03_PREFLIGHT = [
    # label, mat, gap_um, film_t_um, n_xi, rule
    ("flat_pec_0p7   (v1 as run)", "PEC", 0.0007, None, 10, "legacy"),
    ("flat_au_50     (v1 as run)", "Au", 0.05, None, 10, "legacy"),
    ("flat_ir_0p7    (v1 as run)", "Ir", 0.0007, None, 10, "legacy"),
    ("film_ir_0p7_n4 (v1 as run)", "Ir", 0.0007, fx.N8_T_STAR / 1000, 10,
     "legacy"),
    ("flat_ir_0p7    (v2 GL-32)", "Ir", 0.0007, None, 32, "legacy"),
    ("film_ir_0p7_n4 (v3 GL-32)", "Ir", 0.0007, fx.N8_T_STAR / 1000, 32,
     "legacy"),
    ("flat_pec_0p7   (v4 auto)", "PEC", 0.0007, None, 10, "auto"),
    ("flat_au_50     (v4 auto)", "Au", 0.05, None, 10, "auto"),
    ("flat_ir_0p7    (v4 auto)", "Ir", 0.0007, None, 10, "auto"),
    ("film_ir_0p7_n4 (v4 auto)", "Ir", 0.0007, fx.N8_T_STAR / 1000, 10,
     "auto"),
]


def preflight(out_path=None) -> dict:
    print("pre-flight xi-rule guard (no Docker, planar reference)\n")
    print(f"{'row':<28} {'rule':<9} {'below':>7} {'above':>9} {'quad':>8} "
          f"{'xi_lo/eV':>9} {'ok':>5}")
    res = {}
    for label, mat, gap_um, t_um, n, rule in M03_PREFLIGHT:
        b = build(mat, gap_um, n, rule=rule, film_t_um=t_um, label=label)
        g = b["guard"]
        res[label] = {"rule_used": b["rule_used"], **g}
        print(f"{label:<28} {b['rule_used']:<9} "
              f"{g['weight_below_lowest_node']:7.4f} "
              f"{g['weight_above_highest_node']:9.2e} "
              f"{g['quad_factor_vs_dense_planar']:8.4f} "
              f"{g['xi_lowest_eV']:9.3f} {'PASS' if g['ok'] else 'REFUSE':>5}")
        for r in g["reasons"]:
            print(f"    -> {r}")
    if out_path:
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        Path(out_path).write_text(json.dumps(res, indent=2) + "\n")
        print(f"\nwrote {out_path}")
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--preflight", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.preflight:
        preflight(args.out)
        return 0
    return 0 if check() else 1


if __name__ == "__main__":
    raise SystemExit(main())
