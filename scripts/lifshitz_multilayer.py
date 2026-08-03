#!/usr/bin/env python3
"""T=0 Lifshitz energy for a COATED lower stack vs a homogeneous upper plate.

The independent analytic anchor for the T1 multilayer track (T1-ML):
lower plate = substrate half-space + coating of thickness t, upper plate
= homogeneous half-space, vacuum gap d. Standard imaginary-frequency
Fresnel algebra; the coated reflection coefficient is

    r_low,p = (r_vc,p + r_cs,p e^{-2 kappa_c t}) /
              (1 + r_vc,p r_cs,p e^{-2 kappa_c t})

with kappa_i = sqrt(kappa^2 + (eps_i - 1) xi^2/c^2). Limits t -> 0
(bare substrate) and t -> inf (bulk coating) reduce to the half-space
formula in scripts/lifshitz_ref.py — pinned by tests.

Same GL log-substitution quadrature family as run_t1_sphereplate's
lifshitz_pp_energy_si (validated against closed forms to <5e-3 there).
"""
import sys

import numpy as np

HBAR, C = 1.0546e-34, 2.998e8


def _fresnel(eps_i, eps_j, kap_i, kap_j):
    """(r_TM, r_TE) for i -> j at imaginary frequency."""
    r_tm = (eps_j * kap_i - eps_i * kap_j) / (eps_j * kap_i + eps_i * kap_j)
    r_te = (kap_i - kap_j) / (kap_i + kap_j)
    return r_tm, r_te


def lifshitz_coated_E_per_A(d_m, eps_up, eps_coat, eps_sub, t_m,
                            n_xi=64, n_k=64):
    """Energy per area (J/m^2, negative) for upper half-space | vacuum
    gap d | coating (t) | substrate. eps_* are callables eps(xi[rad/s])."""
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
        kap = x / C + kap_extra          # vacuum kappa
        e_u, e_c, e_s = eps_up(x), eps_coat(x), eps_sub(x)
        k_u = np.sqrt(kap ** 2 + (e_u - 1.0) * (x / C) ** 2)
        k_c = np.sqrt(kap ** 2 + (e_c - 1.0) * (x / C) ** 2)
        k_s = np.sqrt(kap ** 2 + (e_s - 1.0) * (x / C) ** 2)
        ru_tm, ru_te = _fresnel(1.0, e_u, kap, k_u)
        rvc_tm, rvc_te = _fresnel(1.0, e_c, kap, k_c)
        rcs_tm, rcs_te = _fresnel(e_c, e_s, k_c, k_s)
        ex_c = np.exp(-2.0 * k_c * t_m)
        rl_tm = (rvc_tm + rcs_tm * ex_c) / (1.0 + rvc_tm * rcs_tm * ex_c)
        rl_te = (rvc_te + rcs_te * ex_c) / (1.0 + rvc_te * rcs_te * ex_c)
        ex = np.exp(-2.0 * kap * d_m)
        integ = (np.log1p(-ru_tm * rl_tm * ex)
                 + np.log1p(-ru_te * rl_te * ex))
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def lifshitz_nlayer_E_per_A(d_m, eps_up, layers, eps_sub, n_xi=64, n_k=64):
    """N-layer generalization of lifshitz_coated_E_per_A: upper half-space |
    vacuum gap d | layers[0] | layers[1] | ... | layers[-1] | substrate.

    layers is a sequence of (eps_fn, thickness_m) pairs ordered from the
    gap-facing layer down to the one just above the substrate; an empty
    sequence reduces to the bare eps_sub half-space. Built via the standard
    bottom-up recursive reflection formula (Airy-sum equivalent): each
    interface's local Fresnel coefficient is combined with the already-
    reduced reflection of everything beneath it, one layer at a time — the
    n_layers=1 case reduces algebraically to lifshitz_coated_E_per_A's
    formula (pinned by test_nlayer_one_layer_matches_coated).
    """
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
        e_up = eps_up(x)
        k_up = np.sqrt(kap ** 2 + (e_up - 1.0) * (x / C) ** 2)
        ru_tm, ru_te = _fresnel(1.0, e_up, kap, k_up)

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
        integ = np.log1p(-ru_tm * r_tm * ex) + np.log1p(-ru_te * r_te * ex)
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def main() -> int:
    sys.path.insert(0, "scripts")
    from lifshitz_ref import EPS, lifshitz_E_per_A
    d = 50e-9
    for coat, sub, t_nm in (("Au", "Si", 10), ("Au", "Si", 35),
                            ("Au", "SiO2", 35), ("Si", "Au", 35)):
        e = lifshitz_coated_E_per_A(d, EPS["Au"], EPS[coat], EPS[sub],
                                    t_nm * 1e-9)
        print(f"Au | 50nm | {coat}({t_nm}nm) on {sub}: {e:.4e} J/m^2")
    print(f"reference Au|Au half-spaces: {lifshitz_E_per_A(d, EPS['Au']):.4e}")

    for gap_nm in (5, 50):
        dg = gap_nm * 1e-9
        bulk = lifshitz_E_per_A(dg, EPS["Au"])
        print(f"\nAu/SiO2 periodic stack on Au substrate, gap={gap_nm}nm "
              f"(vs bulk Au {bulk:.4e} J/m^2):")
        for n_periods in (1, 2, 5, 10):
            layers = [(EPS["Au"], 10e-9), (EPS["SiO2"], 10e-9)] * n_periods
            e = lifshitz_nlayer_E_per_A(dg, EPS["Au"], layers, EPS["Au"])
            print(f"  N={n_periods:2d} periods (10/10nm): {e:.4e} J/m^2  "
                  f"ratio_to_bulk_Au={e / bulk:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
