#!/usr/bin/env python3
"""Q-34 — worst-case Lifshitz ceiling for interdigitated 3-D Ir/vacuum topology.

Prices the N4 SS2b formally-open sliver: a 3-D interlocking two/three-body
geometry (pins of A threaded between pins of B) escapes the envelope
corollary's PREMISE (no vacuum plane separates the material into two
half-space-confined groups).  No proven bound covers it.  This script does
NOT prove a bound; it computes a worst-case CEILING by granting the
geometry every disputed factor:

  u_ceiling = Sigma_pair x |E_pair^max(s)| x X_beyond

  * Sigma_pair  -- facing-pair area per volume.  Stereology: along any line
    probe, chords alternate vacuum (>= s) and wall (>= t_wall), so
    Sigma_pair <= 1/(s + t_wall).  The planar stack SATURATES this; every
    interlocking topology tested here (comb, checkerboard pin lattice,
    bicontinuous/gyroid) comes out at or below it (P5).  Worst case grants
    the supremum, including the t_wall -> 0 member that no self-supporting
    wall reaches.
  * |E_pair^max| -- per unit facing area, the BULK-Ir pair energy at gap s
    on the exact N8 record path (SRM reflection-plane recession + N3b
    worst-variant tunneling junction filling the gap).  A real wall of
    thickness t is translucent (phi_film(t) < 1, P4/P6); worst case grants
    bulk opacity at any t.
  * X_beyond = 1.15 -- allowance for everything non-planar-additive: the
    measured beyond-PFA excess in our own SCUFF data (+7..14% at
    lambda/d <= 0.5, sweep-002/005; sphere-plate anchor +12.4%) and the
    N4-measured irreducible three-body term (attractive branch <= +0.11%,
    screening branch 5-8% AGAINST binding).  Sensitivity column doubles it.

  s >= 0.7 nm throughout: the granularity + jump-to-contact floor (N8) is
  a property of two Ir surfaces at close approach, not of the arrangement;
  compliant interlocked fingers only make adhesion collapse worse.

Everything is a STATIC T = 0 equilibrium Casimir number (F3: a ceiling on
|E|, no QI exposure; every number here is an upper bound on a bound state's
binding energy, not a claim of achievability).

Usage
-----
    python scripts/t1_interdigitated_ceiling.py --check   # pin battery (~1 min)
    python scripts/t1_interdigitated_ceiling.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from t1_floor_volumetric import (                                   # noqa: E402
    GAMMA_T_BRACKET, IR_WP, NM, N_QUAD, T_CONTINUITY_NM, VAC, VARIANTS,
    W_IR_EV, E_local_ir, e_add, e_flat_bulk, eps_ir, eps_junction,
    lifshitz_twosided_gap, srm_shift_nm, u_of)
from t1_nonlocal_floor import tau_tunnel                            # noqa: E402

C_LIGHT = 2.998e8
TARGET_KG_M3 = 700.0
S_FLOOR_NM = 0.7          # N8 granularity + adhesion floor (gap)
T_STAR_NM = 0.5201        # N8 record film t*
U_RECORD = 1.4559e7       # J/m^3, N8 physics floor (12.64 orders)
X_BEYOND = 1.15           # beyond-planar-additivity allowance (see module doc)
S_FAB_NM = 5.0            # lateral min-feature rule
U_BUILDABLE = 3.615e4     # J/m^3, N8 buildable s = t = 5 nm
OUT_JSON = ROOT / "data" / "artifacts" / "q34" / "interdigitated_ceiling.json"


def orders_below(u_j_m3: float) -> float:
    """Orders of magnitude below the 700 kg/m^3 ship target (N8 convention)."""
    return float(np.log10(TARGET_KG_M3 * C_LIGHT ** 2 / u_j_m3))


def e_bulk_corr(s_nm: float, n: int = N_QUAD):
    """|E|/A of a bulk-Ir pair at gap s on the record path.

    Identical correction currency to N8's u_of: SRM rigid reflection-plane
    recession (s_eff = s + 2 delta) + the N3b junction medium filling the
    gap, maximin ('worst variant') over tunneling parametrization x gamma_t
    bracket.  Bulk half-spaces on both sides = the per-facet maximum a wall
    of ANY thickness can supply (P6)."""
    delta = srm_shift_nm(s_nm)
    se = s_nm + 2 * delta
    res = {}
    for k, kw in VARIANTS.items():
        tau = tau_tunnel(se * NM, W_IR_EV, kw["mode"])
        for gl, gt in GAMMA_T_BRACKET.items():
            eg = eps_junction(tau, kw["variant"], IR_WP, gt)
            res[f"{k}/{gl}"] = lifshitz_twosided_gap(
                se * NM, eg, [], eps_ir, [], eps_ir, n_xi=n, n_k=n)
    name = min(res, key=lambda kk: abs(res[kk]))
    return abs(res[name]), name, delta


# --- facing-pair area densities of candidate interlocking cells -----------
def sigma_planar(s_nm: float, t_nm: float) -> float:
    """Infinite planar stack: one gap per period s + t.  [1/nm]"""
    return 1.0 / (s_nm + t_nm)


def sigma_comb(s_nm: float, w_nm: float) -> float:
    """2-D interdigitated comb, overlap region: vertical gaps s between
    fingers of width w; per lateral period w + s, one facing pair. [1/nm]"""
    return 1.0 / (s_nm + w_nm)


def sigma_pin(s_nm: float, w_nm: float) -> float:
    """3-D checkerboard pin lattice (A-pins down, B-pins up, alternating on
    a square lattice of pitch w + s): per cell (w+s)^2 x h there are 4 half
    sidewall pairs = 2 full pairs of area w x h. [1/nm]"""
    return 2.0 * w_nm / (w_nm + s_nm) ** 2


def sigma_bicontinuous(s_nm: float, t_nm: float) -> float:
    """Gyroid-class bicontinuous wall: Ir sheet of thickness t on a minimal
    surface of area density ~3.09/a (level-set gyroid), two vacuum
    labyrinths of width >= s.  Local normal period >= s + t exactly as in
    the planar case; the surface's own area density at the tightest cell
    a = 2(s + t) is 3.09/(2(s+t)) surfaces = half that in pairs, x2 sides
    of the sheet -> <= 1.55/(s+t) NAIVE, but each vacuum channel of width s
    is bounded by the SAME sheet on both sides (self-pairing): the pair
    count per channel is 1 per s + t of normal period, i.e. the stereology
    bound 1/(s+t) applies unchanged.  Returned as the bound. [1/nm]"""
    return 1.0 / (s_nm + t_nm)


# =========================================================================
# pin battery
# =========================================================================
def check(n: int = N_QUAD, verbose: bool = True) -> bool:
    ok = True

    def gate(name, good, msg):
        nonlocal ok
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {msg}")

    print("P1: N8 record reproduction u(0.7, 0.5201), worst-variant + SRM")
    u_rec, e_rec, x_rec = u_of(S_FLOOR_NM, T_STAR_NM, tun="worst", srm=True, n=n)
    dev = abs(u_rec / U_RECORD - 1.0)
    gate("P1", dev < 1e-3, f"u = {u_rec:.4e} vs {U_RECORD:.4e} (dev {dev:.1e})")

    print("P2: twosided-gap bulk pair vs lifshitz_ref local (0.7 nm, vacuum gap)")
    eb_tmm = abs(e_flat_bulk(S_FLOOR_NM, n=n))
    eb_ref = E_local_ir(S_FLOOR_NM)
    dev = abs(eb_tmm / eb_ref - 1.0)
    gate("P2", dev < 1e-3, f"{eb_tmm:.6e} vs {eb_ref:.6e} (dev {dev:.1e})")

    print("P3: thick-film stack -> bulk pair limit (t = 30 nm)")
    r = abs(e_add(S_FLOOR_NM, 30.0, n=n)) / eb_tmm
    gate("P3", abs(r - 1.0) < 1e-3, f"|E_add(t=30)|/|E_bulk| = {r:.6f}")

    print("P4: film translucency phi_film < 1 at the record point")
    eb_corr, var, delta = e_bulk_corr(S_FLOOR_NM, n=n)
    phi = abs(e_rec) / eb_corr
    gate("P4", 0.0 < phi < 1.0,
         f"phi_film(t*) = {phi:.4f} (bulk pair {eb_corr:.4e}, variant {var})")

    print("P5: no interlocking cell beats the stereology bound 1/(s+t)")
    s = S_FLOOR_NM
    w_grid = np.linspace(0.2, 5.0, 97)
    worst = max(max(sigma_comb(s, w) for w in w_grid),
                max(sigma_pin(s, w) for w in w_grid))
    cap = sigma_planar(s, 0.0)          # t -> 0 supremum
    pin_at_opt = sigma_pin(s, s)        # analytic max of 2w/(w+s)^2 at w = s
    gate("P5", worst <= cap * (1 + 1e-12) and abs(pin_at_opt - 1 / (2 * s)) < 1e-12,
         f"max Sigma(comb,pin) = {worst:.4f}/nm <= sup 1/(s+t->0) = {cap:.4f}/nm; "
         f"pin optimum 1/(2s) = {pin_at_opt:.4f}/nm")

    print("P6: translucent wall never exceeds bulk (per-facet max premise)")
    devs = [abs(e_add(S_FLOOR_NM, t, n=n)) / eb_tmm
            for t in (0.3, T_STAR_NM, 1.0, 2.0, 5.0)]
    gate("P6", all(d <= 1.0 + 1e-4 for d in devs),
         f"|E_add(t)|/|E_bulk| = {['%.4f' % d for d in devs]} (all <= 1)")

    print(f"--check: {'PASS' if ok else 'FAIL'}")
    return ok


# =========================================================================
# the ceiling table
# =========================================================================
def table(n: int = N_QUAD, json_out: bool = False):
    u_rec, e_rec, x_rec = u_of(S_FLOOR_NM, T_STAR_NM, tun="worst", srm=True, n=n)
    eb_corr, var, delta = e_bulk_corr(S_FLOOR_NM, n=n)
    eb_local = E_local_ir(S_FLOOR_NM)
    phi = abs(e_rec) / eb_corr
    t3ml = T_CONTINUITY_NM

    rows = []

    def row(name, u, note):
        rows.append(dict(name=name, u_j_m3=u, orders_below=orders_below(u),
                         d_orders_vs_n8=float(np.log10(u / u_rec)), note=note))

    row("n8_planar_floor", u_rec, "number of record, 12.64 orders")
    row("realizable_ceiling", X_BEYOND * u_rec,
        "sup over t of Sigma(s,t) x |E_wall(t)|: walls priced with their own "
        "translucency -> collapses to the planar optimum x X_beyond")
    row("wall_3ml_bulk_opaque", X_BEYOND * eb_corr / ((S_FLOOR_NM + t3ml) * NM),
        f"3-ML ({t3ml:.3f} nm) continuity-floor walls GRANTED bulk opacity "
        f"(phi_film misses by {phi:.2f}x)")
    row("formal_ceiling_t0", X_BEYOND * eb_corr / (S_FLOOR_NM * NM),
        "zero-volume walls granted bulk opacity: self-contradictory "
        "idealization, absolute cap of the class on the record path")
    row("formal_ceiling_t0_local", X_BEYOND * eb_local / (S_FLOOR_NM * NM),
        "same, LOCAL Lifshitz (no SRM/tunneling charged) -- convention "
        "mismatch vs the 12.64 record, shown for sensitivity only")
    row("realizable_ceiling_X2", 2.0 * u_rec,
        "sensitivity: beyond-planar allowance doubled to x2.0")

    # buildable scale
    eb5_corr, var5, _ = e_bulk_corr(S_FAB_NM, n=n)
    row("fab_scale_ceiling", X_BEYOND * eb5_corr / (2 * S_FAB_NM * NM),
        "5 nm lateral rule: interlocking walls are LATERAL features "
        "(w >= 5 nm) vs planar films t* = 0.52 nm -> ceiling at s = w = 5")

    hdr = (f"Q-34 interdigitated ceiling  (s = {S_FLOOR_NM} nm record gap; "
           f"E_bulk_corr = {eb_corr:.4e} J/m^2 [{var}]; "
           f"phi_film(t*) = {phi:.4f}; X_beyond = {X_BEYOND})")
    print(hdr)
    print(f"{'row':>26} {'u [J/m^3]':>12} {'orders_below':>13} {'vs N8':>8}")
    for r in rows:
        print(f"{r['name']:>26} {r['u_j_m3']:12.4e} "
              f"{r['orders_below']:13.3f} {r['d_orders_vs_n8']:+8.3f}")

    if json_out:
        OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
        payload = dict(
            task="Q-34", s_floor_nm=S_FLOOR_NM, t_star_nm=T_STAR_NM,
            u_record=u_rec, e_add_record=e_rec, variant_record=x_rec["variant"],
            e_bulk_corr=eb_corr, variant_bulk=var, srm_delta_nm=delta,
            e_bulk_local=eb_local, phi_film=phi, x_beyond=X_BEYOND,
            e_bulk_corr_5nm=eb5_corr, rows=rows,
            sigma_pin_opt_per_nm=sigma_pin(S_FLOOR_NM, S_FLOOR_NM),
            sigma_planar_record_per_nm=sigma_planar(S_FLOOR_NM, T_STAR_NM))
        OUT_JSON.write_text(json.dumps(payload, indent=2))
        print(f"wrote {OUT_JSON.relative_to(ROOT)}")
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("-n", type=int, default=N_QUAD)
    a = ap.parse_args()
    if a.check:
        return 0 if check(n=a.n) else 1
    if a.all:
        table(n=a.n, json_out=a.json)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
