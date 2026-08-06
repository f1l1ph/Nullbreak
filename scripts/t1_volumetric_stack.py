#!/usr/bin/env python3
"""N2 / Q-queue: periodic-stack volumetric optimum u = |E|/(s+t).

Mission metric is J/m^3, not J/m^2 per gap (theorist 2026-08-05 §N2). A
macroscopic volume is tiled by periods [Au film t | vacuum gap s]. The
energy per period per area of the infinite periodic stack is, by the
standard thermodynamic-limit argument (E_N/N -> E_add as N -> inf, surface
terms vanishing per period),

    E_add(s,t) = E[ Au(t) slab | gap s | semi-infinite periodic stack ]

i.e. the energy of bringing one more plate from infinity onto the growing
stack — which the TMM evaluates exactly, multiple-scattering and
through-film coupling to ALL deeper plates included. Then

    u(s,t)   = |E_add| / (s + t)         volumetric density, J/m^3
    phi(s,t) = E_add / E_flat,bulk(s)    per-gap degradation factor <= 1

and the design question is whether u has an interior optimum t* (thin-film
coupling loss vs volume saving) or is monotone.

Needs layers on BOTH sides of the gap; `lifshitz_nlayer_E_per_A` only
layers the lower side, so this script carries a two-sided generalization
of the same bottom-up Airy recursion (kept local to avoid editing the
shared module mid-flight; pinned against the one-sided function by P1).

Pins (--check):
  P1 two-sided with empty upper layers == one-sided nlayer (machine prec.)
  P2 thick slab | s | bulk Au == bulk pair E_flat (both routes)
  P3 semi-infinite-stack truncation M converged (M=6/12/24)
  P4 envelope gate: |E_add| <= |E_flat,Au(s)| * 1.02 for all t (grouping
     argument, pure-Au pair => envelope is bulk Au). Violation = BUG (F3).

Model-of-record eps (Drude Au) — Task-A interband caveat applies to
absolute values; structure (t*, monotonicity) is the payload.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lifshitz_multilayer import _fresnel, lifshitz_nlayer_E_per_A  # noqa: E402
from lifshitz_ref import EPS                                       # noqa: E402

HBAR, C = 1.0546e-34, 2.998e8
NM = 1e-9
C_LIGHT = 2.998e8

VAC = lambda xi: 1.0 + 0.0 * np.asarray(xi)                        # noqa: E731

T_GRID_NM = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0,
             7.0, 10.0, 15.0, 20.0, 30.0, 50.0]
S_GRID_NM = [5.0, 10.0, 25.0, 50.0]
M_PERIODS = 24          # truncation of the semi-infinite stack (P3-gated:
                        # worst case s=5/t=1 dev vs M=48 is 1.0e-6)


def _stack_r(eps_seq, kap_seq, thick, x):
    """Reduced (r_TM, r_TE) of vacuum -> layered stack, bottom-up Airy.

    eps_seq/kap_seq: [vacuum] + layers + [substrate]; thick: per layer."""
    n = len(thick)
    r_tm, r_te = _fresnel(eps_seq[n], eps_seq[n + 1],
                          kap_seq[n], kap_seq[n + 1])
    for i in range(n - 1, -1, -1):
        ri_tm, ri_te = _fresnel(eps_seq[i], eps_seq[i + 1],
                                kap_seq[i], kap_seq[i + 1])
        ex = np.exp(-2.0 * kap_seq[i + 1] * thick[i])
        r_tm = (ri_tm + r_tm * ex) / (1.0 + ri_tm * r_tm * ex)
        r_te = (ri_te + r_te * ex) / (1.0 + ri_te * r_te * ex)
    return r_tm, r_te


def lifshitz_twosided_E_per_A(d_m, layers_up, eps_up_sub,
                              layers_lo, eps_lo_sub, n_xi=64, n_k=64):
    """upper sub | layers_up (gap-facing last... ordered from the gap
    outward) | vacuum gap d | layers_lo (gap-facing first) | lower sub.

    Both layer lists ordered starting at the gap. Empty upper list +
    eps_up_sub reduces to lifshitz_nlayer_E_per_A (pin P1)."""
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C / (2 * d_m)) * u / (1 - u)
    dxi = (C / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    total = 0.0
    for x, dx in zip(xi, dxi):
        kap = x / C + kap_extra

        def seqs(layers, sub):
            eps_seq = [1.0] + [fn(x) for fn, _ in layers] + [sub(x)]
            kap_seq = [kap] + [np.sqrt(kap ** 2 + (e - 1.0) * (x / C) ** 2)
                               for e in eps_seq[1:]]
            return eps_seq, kap_seq, [t for _, t in layers]

        r_up = _stack_r(*seqs(layers_up, eps_up_sub), x)
        r_lo = _stack_r(*seqs(layers_lo, eps_lo_sub), x)
        ex = np.exp(-2.0 * kap * d_m)
        integ = (np.log1p(-r_up[0] * r_lo[0] * ex)
                 + np.log1p(-r_up[1] * r_lo[1] * ex))
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def periodic_lower(s_nm, t_nm, m=M_PERIODS):
    """Semi-infinite [Au(t)|vac(s)] stack: m periods, Au-terminated."""
    layers = []
    for _ in range(m):
        layers.append((EPS["Au"], t_nm * NM))
        layers.append((VAC, s_nm * NM))
    return layers  # substrate: bulk Au


def e_add(s_nm, t_nm, m=M_PERIODS, n=64):
    """Top Au(t) slab (vacuum above) | gap s | semi-infinite stack."""
    return lifshitz_twosided_E_per_A(
        s_nm * NM, [(EPS["Au"], t_nm * NM)], VAC,
        periodic_lower(s_nm, t_nm, m), EPS["Au"], n_xi=n, n_k=n)


def e_flat_bulk(s_nm, n=64):
    return lifshitz_nlayer_E_per_A(s_nm * NM, EPS["Au"], [], EPS["Au"],
                                   n_xi=n, n_k=n)


def check(n=64):
    ok = True

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b)
        stat = "ok" if dev < rtol else "FAIL"
        if dev >= rtol:
            ok = False
        print(f"  [{stat}] {name}: {a:.6e} vs {b:.6e}  (dev {dev:.2e})")

    print("P1: empty upper layers == one-sided nlayer (s=5, lower=Si slab)")
    a = lifshitz_twosided_E_per_A(5 * NM, [], EPS["Au"],
                                  [(EPS["Si"], 10 * NM)], VAC, n, n)
    b = lifshitz_nlayer_E_per_A(5 * NM, EPS["Au"], [(EPS["Si"], 10 * NM)],
                                VAC, n_xi=n, n_k=n)
    gate("one-sided-pin", a, b, 1e-12)

    print("P2: thick slab | s | bulk Au == bulk pair (s=5, t=500nm)")
    a = lifshitz_twosided_E_per_A(5 * NM, [(EPS["Au"], 500 * NM)], VAC,
                                  [], EPS["Au"], n, n)
    gate("bulk-limit", a, e_flat_bulk(5, n), 1e-4)

    print("P3: stack truncation M (s=5, t=1nm — worst coupling case)")
    e12, e24, e48 = (e_add(5, 1.0, m, n) for m in (12, 24, 48))
    gate("M=12 vs M=48", e12, e48, 1e-4)
    gate("M=24 vs M=48", e24, e48, 1e-5)

    print("P4: envelope gate |E_add| <= |E_flat,Au(s)|*1.02, all (s,t)")
    for s in S_GRID_NM:
        cap = abs(e_flat_bulk(s, n)) * 1.02
        worst_t, worst = max(((t, abs(e_add(s, t, M_PERIODS, n)))
                              for t in (0.5, 2.0, 10.0, 50.0)),
                             key=lambda p: p[1])
        stat = "ok" if worst <= cap else "FAIL"
        if worst > cap:
            ok = False
        print(f"  [{stat}] s={s}: max|E_add| {worst:.4e} (t={worst_t})"
              f" <= cap {cap:.4e}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--json", type=Path, default=None)
    args = ap.parse_args()
    if args.check:
        return 0 if check(args.n) else 1

    rows = []
    print(f"# periodic [Au(t)|vac(s)] stack; model-of-record eps (Drude Au);"
          f" M={M_PERIODS}, n={args.n}")
    print(f"{'s':>4} {'t':>6} | {'E_add':>11} {'phi':>7} {'u [J/m3]':>11} "
          f"{'rho [kg/m3]':>11}")
    for s in S_GRID_NM:
        ef = e_flat_bulk(s, args.n)
        for t in T_GRID_NM:
            e = e_add(s, t, M_PERIODS, args.n)
            uu = abs(e) / ((s + t) * NM)
            rows.append(dict(s_nm=s, t_nm=t, E_add=e, phi=e / ef,
                             u_J_m3=uu, rho_kg_m3=uu / C_LIGHT ** 2))
            print(f"{s:4.0f} {t:6.2f} | {e:11.4e} {e / ef:7.4f} "
                  f"{uu:11.4e} {uu / C_LIGHT ** 2:11.4e}")
    if args.json:
        args.json.write_text(json.dumps(rows, indent=1))
        print(f"# wrote {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
