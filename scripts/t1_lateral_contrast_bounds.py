#!/usr/bin/env python3
"""CPU-only brackets for T1-ML's lateral-contrast question (no Docker).

Question: can in-plane (lateral) Au/Si/SiO2 patterning of a plate face beat
the best homogeneous palette plate? Companion analysis + pre-registration:
docs/t1-lateral-contrast-design.md.

Computes, on the validated lifshitz_ref log-grid trapezoid quadrature:

  A. asymmetric flat-pair energies E_AB(d) for all palette pairs — the
     cross terms of the large-period (additive/PFA) limit, where any
     laterally patterned pair is an area-weighted CONVEX COMBINATION of
     {E_AA, E_BB, E_AB} and its supremum is therefore the best pure pair;
  B. the bulk Si-vs-Au crossover gap d* (Si wins below, Au above);
  C. the EMT-laminate hypothetical: symmetric plates of the Wiener
     arithmetic-mean mixture eps_f = f*eps_A + (1-f)*eps_B, swept over
     fill f and gap — a rigorous UPPER bracket on any homogenized lateral
     composite (Wiener: eps_eff <= arithmetic componentwise; |E| is
     monotone in eps pointwise per Kenneth-Klich Lemma B.1, checked
     numerically here). The harmonic mean is the matching lower bracket.
  D. the buildability overlay: min feature 5 nm => period >= 10 nm, vs
     the EMT validity requirement (gap >~ 100x period, Hu et al. JAP 134,
     093102 (2023)) — where C could pay, it is unreachable;
  E. the per-gap envelope ceiling |E_flat,env(d)| (eps_env = pointwise max
     over the palette) — the rigorous cap on ANY palette arrangement,
     lateral included, at that gap;
  F. chi-scaling monotonicity spot checks (the Step-2 premise).

--check exits non-zero unless: symmetric pairs reproduce lifshitz_ref to
1e-12 relative (last-ulp float non-associativity allowed); no cross pair
exceeds its better parent (near the Si/Au crossover it may dip below BOTH
parents — real physics, not gated); every mixture respects its envelope
ceiling; every envelope ceiling dominates its best bulk; chi-scaling
monotonicity holds. Same "a violating row is a bug" convention as G-CA.
"""
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lifshitz_ref import C, EPS, HBAR, lifshitz_E_per_A  # noqa: E402

# ceilings of record (docs/t1-envelope-corollary-review.md F3, 2026-08-03)
CEIL_AU = 2.0729e-4          # |E_flat,Au(5 nm)| J/m^2
CEIL_ENV_AU_SIO2 = 2.1245e-4
CEIL_ENV_FULL = 2.7022e-4    # {Au,Si,SiO2} == {Au,Si} envelope, Franta eps_Si
MIN_FEATURE_NM = 5.0


def lifshitz_pair_E_per_A(d: float, eps_a, eps_b) -> float:
    """E/A (J/m^2, negative) for DISSIMILAR half-spaces a | vacuum d | b.

    Identical grid/quadrature to lifshitz_ref.lifshitz_E_per_A so the
    eps_a == eps_b case reproduces it bit-identically (--check pins this).
    """
    def integrand(logxi, logk):
        xi, k = np.exp(logxi), np.exp(logk)
        k0 = xi / C
        kap = np.sqrt(k**2 + k0**2)
        prod_tm, prod_te = 1.0, 1.0
        for eps_fn in (eps_a, eps_b):
            e = eps_fn(xi)
            kap1 = np.sqrt(k**2 + e * k0**2)
            prod_tm = prod_tm * (e * kap - kap1) / (e * kap + kap1)
            prod_te = prod_te * (kap - kap1) / (kap + kap1)
        x = np.exp(-2 * kap * d)
        return (np.log1p(-prod_tm * x) + np.log1p(-prod_te * x)) * k * k * xi

    lx = np.linspace(np.log(1e11), np.log(1e19), 400)
    lk = np.linspace(np.log(1e4), np.log(1e12), 400)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    inner = integrate.trapezoid(integrand(XX, KK), lk, axis=1)
    return HBAR / (4 * np.pi**2) * integrate.trapezoid(inner, lx)


def mix_arith(eps_a, eps_b, f):
    return lambda xi: f * eps_a(xi) + (1.0 - f) * eps_b(xi)


def mix_harm(eps_a, eps_b, f):
    return lambda xi: 1.0 / (f / eps_a(xi) + (1.0 - f) / eps_b(xi))


def crossover_gap_nm(mat_a="Si", mat_b="Au", lo=5.0, hi=50.0) -> float:
    """Bisect the gap where bulk mat_a and bulk mat_b pair energies cross."""
    def diff(g):
        d = g * 1e-9
        return abs(lifshitz_E_per_A(d, EPS[mat_a])) - abs(
            lifshitz_E_per_A(d, EPS[mat_b]))
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if diff(mid) > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < 1e-3:
            break
    return 0.5 * (lo + hi)


def main() -> int:
    check = "--check" in sys.argv
    fails = []
    gaps_nm = (5, 7, 10, 15, 20, 25, 35, 50)
    mats = ("Au", "Si", "SiO2")

    print("A. flat-pair energies |E/A| (J/m^2) and ratio to Au/Au")
    pair = {}
    for g in gaps_nm:
        d = g * 1e-9
        for i, a in enumerate(mats):
            for b in mats[i:]:
                pair[(g, a, b)] = lifshitz_pair_E_per_A(d, EPS[a], EPS[b])
        au = pair[(g, "Au", "Au")]
        row = "  ".join(f"{a}/{b}={pair[(g, a, b)] / au:.4f}"
                        for i, a in enumerate(mats) for b in mats[i:])
        print(f"  d={g:>2}nm  |Au/Au|={abs(au):.4e}   {row}")
        # symmetric pins vs lifshitz_ref (1-ulp tolerance: the pair code
        # multiplies r*r where the reference squares, so the last bit can
        # differ by float non-associativity)
        for m in mats:
            ref = lifshitz_E_per_A(d, EPS[m])
            if abs(pair[(g, m, m)] - ref) > 1e-12 * abs(ref):
                fails.append(f"symmetric pin {m}@{g}nm: "
                             f"{pair[(g, m, m)]!r} != {ref!r}")
        # cross pairs must not EXCEED the better parent (upper side only:
        # near the Si/Au crossover the frequency-domain winner switches,
        # so the cross pair legitimately dips below BOTH parents — the
        # additive-limit supremum claim only needs the upper inequality)
        for i, a in enumerate(mats):
            for b in mats[i + 1:]:
                hi_p = max(abs(pair[(g, a, a)]), abs(pair[(g, b, b)]))
                if abs(pair[(g, a, b)]) > hi_p * 1.001:
                    fails.append(f"cross pair {a}/{b}@{g}nm beats best bulk")

    print("\nB. bulk Si-vs-Au crossover gap")
    dstar = crossover_gap_nm()
    print(f"  d* = {dstar:.2f} nm  (Si wins below, Au wins above)")

    print("\nC. EMT-laminate hypothetical (arithmetic = upper bracket, "
          "harmonic = lower), symmetric plates, max over fill f")
    fgrid = np.linspace(0.0, 1.0, 41)
    for a, b, ceil in (("Au", "Si", CEIL_ENV_FULL),
                       ("Au", "SiO2", CEIL_ENV_AU_SIO2)):
        print(f"  mixture {a}(f)/{b}(1-f), envelope ceiling "
              f"{ceil:.4e} J/m^2 at 5 nm:")
        for g in (5, 10, 15, 25, 50):
            d = g * 1e-9
            best_bulk = max(abs(pair[(g, a, a)]), abs(pair[(g, b, b)]))
            e_ar = [abs(lifshitz_pair_E_per_A(
                d, mix_arith(EPS[a], EPS[b], f),
                mix_arith(EPS[a], EPS[b], f))) for f in fgrid]
            e_ha = [abs(lifshitz_pair_E_per_A(
                d, mix_harm(EPS[a], EPS[b], f),
                mix_harm(EPS[a], EPS[b], f))) for f in fgrid[1:-1]]
            i_ar = int(np.argmax(e_ar))
            print(f"    d={g:>2}nm  max_arith={e_ar[i_ar]:.4e} at "
                  f"f_{a}={fgrid[i_ar]:.3f}  "
                  f"x{e_ar[i_ar] / best_bulk:.4f} vs best bulk  "
                  f"max_harm=x{max(e_ha) / best_bulk:.4f}")
            if g == 5 and e_ar[i_ar] > ceil * 1.001:
                fails.append(f"mixture {a}/{b}@5nm exceeds envelope ceiling")

    print("\nD. buildability overlay (min feature 5 nm => period >= 10 nm)")
    for g in (5, 10, 15, 25, 50):
        lam_min = 2 * MIN_FEATURE_NM
        print(f"  d={g:>2}nm: min period {lam_min:.0f} nm  (Lambda/d = "
              f"{lam_min / g:.2f});  EMT needs Lambda <= d/100 = "
              f"{g / 100:.2f} nm -> "
              f"{'UNREACHABLE' if lam_min > g / 100 else 'ok'}")

    print("\nE. per-gap envelope ceiling |E_flat,env(d)| — the rigorous cap "
          "on ANY palette pattern (lateral included) at that gap")
    def eps_env_full(xi):
        return np.maximum(np.maximum(EPS["Au"](xi), EPS["Si"](xi)),
                          EPS["SiO2"](xi))
    def eps_env_au_sio2(xi):
        return np.maximum(EPS["Au"](xi), EPS["SiO2"](xi))
    for g in (5, 10, 15, 25, 50):
        d = g * 1e-9
        au = abs(pair[(g, "Au", "Au")])
        best_bulk = max(abs(pair[(g, m, m)]) for m in mats)
        e_full = abs(lifshitz_E_per_A(d, eps_env_full))
        e_as = abs(lifshitz_E_per_A(d, eps_env_au_sio2))
        print(f"  d={g:>2}nm  env(full)={e_full:.4e}  x{e_full / au:.4f} "
              f"vs Au, x{e_full / best_bulk:.4f} vs best bulk;  "
              f"env(Au,SiO2)=x{e_as / au:.4f} vs Au")
        if e_full < best_bulk * 0.999:
            fails.append(f"envelope@{g}nm below best bulk — impossible")

    print("\nF. chi-scaling monotonicity spot check (Step-2 sanity)")
    d5 = 5e-9
    for m in mats:
        prev = 0.0
        for s in (0.25, 0.5, 1.0, 2.0, 4.0):
            e = abs(lifshitz_E_per_A(
                d5, lambda xi, s=s, m=m: 1.0 + s * (EPS[m](xi) - 1.0)))
            if e < prev:
                fails.append(f"chi-monotonicity broken for {m} at scale {s}")
            prev = e
        print(f"  {m}: |E| monotone in chi-scale 0.25->4  ok")

    if check:
        if fails:
            print("\nCHECK FAIL:")
            for f in fails:
                print(f"  - {f}")
            return 1
        print("\nCHECK PASS: pins, cross-pair interval, envelope ceilings, "
              "monotonicity all hold")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
