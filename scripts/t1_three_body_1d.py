#!/usr/bin/env python3
"""N4 / Q-1: 1D three-body superadditivity test (A | g | C(t) | g | B).

Question (theorist report 2026-08-05 §N4, TASK_QUEUE Q-1): with two outer
half-spaces A, B and an interior slab C of thickness t, is the total
assembly energy superadditive over the pairwise sum — and what is the sign
and size of the irreducible three-body term?

Decomposition (all per unit area, negative = binding):

    E_full(t)  = E of [A vs the fixed stack C(t)|g|B] at gap g
                 (lifshitz_nlayer_E_per_A with an interior vacuum layer)
    E_AC(t)    = E of [A vs isolated slab C(t)] at gap g
    E_CB(t)    = E of [B vs isolated slab C(t)] at gap g
    E_AB(t)    = E of [A vs B] across vacuum at distance 2g + t

    E_tot(t)   = E_full + E_CB          total three-body assembly energy
    dE_queue   = E_tot - (E_AC + E_CB)  = E_full - E_AC
                 (queue's superadditivity: what B-behind-C buys A)
    dE_3       = E_tot - (E_AC + E_CB + E_AB) = E_full - E_AC - E_AB
                 (irreducible three-body term; > 0 means the genuine
                  3-body correction WEAKENS binding — screening)

Volumetric teaser for N2: u(t) = |E_tot| / (2g + t).

Pins (--check): (1) t -> thick reproduces the A|g|C-bulk two-body energy;
(2) interior vacuum gap -> thick reproduces the isolated-slab energy;
(3) t -> 0 collapses dE_3 -> 0 (C vanishes, pure A-B pair at 2g);
(4) per-gap envelope gate: |E_full| <= |E_flat,env_pair(g)| * 1.02
    (quadrature-class tolerance) - by the grouping argument {C,B} is one
    body confined to the lower half-space, so the arrangement-agnostic
    envelope corollary caps the A-side gap. A violation is a BUG (F3-static
    convention), not a discovery.

Materials: model-of-record eps(i xi) from scripts/lifshitz_ref.py
(Drude Au - see the Task-A caveat in the report: absolute numbers are
Drude-conditioned; signs and structure are the payload here).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lifshitz_multilayer import lifshitz_nlayer_E_per_A          # noqa: E402
from lifshitz_ref import EPS                                     # noqa: E402

VAC = lambda xi: 1.0 + 0.0 * np.asarray(xi)                      # noqa: E731

NM = 1e-9
T_GRID_NM = [1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 7.0, 10.0, 15.0, 20.0, 30.0, 50.0]
G_GRID_NM = [5.0, 10.0, 25.0]

# Envelope-pair ceilings vs bulk-Au flat, per docs/t1-lateral-contrast-design.md
# §2 (full palette col and Au/SiO2 col; Au/Si == full palette at these gaps
# since SiO2 never enters the envelope, envelope-review F3).
ENV_FACTOR = {
    ("Au", "Au"): {5.0: 1.0, 10.0: 1.0, 25.0: 1.0},
    ("Au", "Si"): {5.0: 1.3036, 10.0: 1.2242, 25.0: 1.1028},
    ("Au", "SiO2"): {5.0: 1.0249, 10.0: 1.0126, 25.0: 1.0018},
    ("Si", "Si"): {5.0: 1.3036, 10.0: 1.2242, 25.0: 1.1028},
    ("Si", "SiO2"): {5.0: 1.3036, 10.0: 1.2242, 25.0: 1.1028},
}


def e_pair_flat(g_nm, m_up, m_lo, n=64):
    return lifshitz_nlayer_E_per_A(g_nm * NM, EPS[m_up], [], EPS[m_lo],
                                   n_xi=n, n_k=n)


def e_full(g_nm, t_nm, m_out_up, m_c, m_out_lo, n=64):
    """A | g | C(t) | g | B  (A upper half-space, B lower half-space)."""
    return lifshitz_nlayer_E_per_A(
        g_nm * NM, EPS[m_out_up],
        [(EPS[m_c], t_nm * NM), (VAC, g_nm * NM)], EPS[m_out_lo],
        n_xi=n, n_k=n)


def e_slab(g_nm, t_nm, m_half, m_c, n=64):
    """half-space | g | C(t) slab | vacuum behind."""
    return lifshitz_nlayer_E_per_A(g_nm * NM, EPS[m_half],
                                   [(EPS[m_c], t_nm * NM)], VAC,
                                   n_xi=n, n_k=n)


def sweep(m_out, n=64):
    rows = []
    for g in G_GRID_NM:
        for mc in ("Au", "Si", "SiO2"):
            for t in T_GRID_NM:
                ef = e_full(g, t, m_out, mc, m_out, n)
                eac = e_slab(g, t, m_out, mc, n)
                eab = e_pair_flat(2 * g + t, m_out, m_out, n)
                etot = ef + eac                      # E_CB == E_AC (A == B)
                rows.append(dict(
                    g_nm=g, C=mc, t_nm=t, E_full=ef, E_AC=eac, E_AB=eab,
                    E_tot=etot,
                    dE_queue=ef - eac,
                    dE3=ef - eac - eab,
                    u_J_m3=abs(etot) / ((2 * g + t) * NM)))
    return rows


def check(n=64, tol=2e-3):
    """Pins + envelope gate; exit nonzero on failure."""
    ok = True

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b)
        stat = "ok" if dev < rtol else "FAIL"
        if dev >= rtol:
            ok = False
        print(f"  [{stat}] {name}: {a:.6e} vs {b:.6e}  (dev {dev:.2e})")

    print("P1: thick C reproduces two-body A|g|C_bulk (g=5, C=Si, t=400nm)")
    gate("full-vs-bulk", e_full(5, 400, "Au", "Si", "Au", n),
         e_pair_flat(5, "Au", "Si", n), tol)

    print("P2: thick interior vacuum reproduces isolated slab (g=5, t=10)")
    thick_vac = lifshitz_nlayer_E_per_A(
        5 * NM, EPS["Au"], [(EPS["Si"], 10 * NM), (VAC, 2000 * NM)],
        EPS["Au"], n_xi=n, n_k=n)
    gate("slab-limit", thick_vac, e_slab(5, 10, "Au", "Si", n), tol)

    print("P3: t->0 kills the three-body term (g=5, C=Si, t=0.01nm)")
    d3 = (e_full(5, 0.01, "Au", "Si", "Au", n)
          - e_slab(5, 0.01, "Au", "Si", n)
          - e_pair_flat(10.01, "Au", "Au", n))
    rel = abs(d3) / abs(e_pair_flat(10.01, "Au", "Au", n))
    stat = "ok" if rel < 5e-3 else "FAIL"
    ok &= rel < 5e-3
    print(f"  [{stat}] |dE3|/|E_AB| at t->0: {rel:.2e}")

    print("P4: per-gap envelope gate on E_full (grouping argument)")
    for g in G_GRID_NM:
        e_au = e_pair_flat(g, "Au", "Au", n)
        for mc in ("Au", "Si", "SiO2"):
            cap = abs(e_au) * ENV_FACTOR[tuple(sorted(("Au", mc)))][g] * 1.02
            worst = max(abs(e_full(g, t, "Au", mc, "Au", n))
                        for t in (2.0, 10.0, 50.0))
            stat = "ok" if worst <= cap else "FAIL"
            if worst > cap:
                ok = False
            print(f"  [{stat}] g={g} C={mc}: max|E_full| {worst:.4e}"
                  f" <= cap {cap:.4e}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--outer", default="Au", choices=["Au", "Si"])
    ap.add_argument("--json", type=Path, default=None)
    args = ap.parse_args()

    if args.check:
        return 0 if check(args.n) else 1

    rows = sweep(args.outer, args.n)
    print(f"# outer plates: {args.outer}/{args.outer}; model-of-record eps "
          f"(Drude Au); n_xi=n_k={args.n}")
    print(f"{'g':>4} {'C':>5} {'t':>5} | {'E_tot':>11} {'dE_queue':>11} "
          f"{'dE3':>11} {'dE3/E_tot':>9} {'u [J/m3]':>10}")
    for r in rows:
        print(f"{r['g_nm']:4.0f} {r['C']:>5} {r['t_nm']:5.1f} | "
              f"{r['E_tot']:11.4e} {r['dE_queue']:11.4e} {r['dE3']:11.4e} "
              f"{r['dE3'] / r['E_tot']:9.4f} {r['u_J_m3']:10.4e}")
    if args.json:
        args.json.write_text(json.dumps(rows, indent=1))
        print(f"# wrote {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
