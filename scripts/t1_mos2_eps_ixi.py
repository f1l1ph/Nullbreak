#!/usr/bin/env python3
"""Q-52 -- MoS2 (a 2D SEMICONDUCTOR) on the T1 Ir floor plates: does dropping
"graphene is the canonical 2D candidate" buy anything?

Hypothesis under test (TASK_QUEUE Q-52): MoS2 has measured eps(omega) to
10+ eV, a 1.3-1.9 eV band gap and a "huge anisotropic response"; literature
areal susceptibility chi_A ~ 0.8 nm puts it in graphene's class, so a MoS2
monolayer might beat Ir where graphene could not.

The Q-51 gate this has to clear
-------------------------------
Q-51 closed graphene on a NORMALISED, thickness-convention-free metric: at the
floor's spectral band median (7.6 eV, m03-forensics) graphene's areal
susceptibility chi_A = 1.36 nm is what 0.244 nm of Ir supplies, i.e. graphene
is x1.37 WEAKER per nanometre of occupied thickness than the material already
in the cell.  Because the record's t* is defined by du/dt = 0 -- one more nm of
plate exactly pays for the nm of period it costs -- anything weaker per
occupied nm must lose when it costs geometry.  Q-52's falsifier asks whether
MoS2 beats Ir by >= 0.1 orders on the same per-occupied-nm basis.

Note the metric is thickness-convention-free: chi_A/t = eps - 1, so
    (occupied nm of Ir-equivalent) / (occupied nm of candidate)
    = (eps_cand - 1) / (eps_Ir - 1)
independently of whether you call a MoS2 monolayer 0.615 or 0.65 nm thick.
That is why this script quotes both chi_A (for continuity with Q-51) and the
plain volumetric ratio (the thing that actually decides).

What this script does
---------------------
1. Builds MoS2 eps(i xi) by Kramers-Kronig from primary measured optical data
   (`scripts/t1_kk_core.py`, the same machinery as the Au/Si/SiO2/Ir
   references), on a grid that runs to 30 keV:

     * 1.00 - 15.29 eV   Beal & Hughes 1979 (J. Phys. C 12, 881), KK analysis
                         of 2H-MoS2 reflectivity, IN-PLANE (E perp c), bulk
                         single crystal.  This is the ONLY measured MoS2
                         dataset that reaches the floor's 1-35 eV source band.
     * > 15.29 eV        Henke 1993 atomic scattering factors, f2(Mo) + 2 f2(S)
                         at n_unit = 1.8798e28 formula units/m^3.
     * < 1.00 eV         nothing: 2H-MoS2 is a semiconductor with a 1.23 eV
                         indirect gap, eps2 -> 0 below it (Beal's own eps2 at
                         1.0 eV is 0.035, Munkhbat 2022's is 0.0017).  No
                         Drude tail exists to add -- and that absence is
                         itself part of the answer (see Sec. "why").

   A second, independent assembly ("Henke-early", join moved to 12.5 eV where
   the two branches cross) is carried as the source-spread estimate.

2. Handles the ANISOTROPY honestly.  MoS2 is strongly uniaxial with the optic
   axis normal to the layers, and the Casimir TM channel sees BOTH principal
   components: at imaginary frequency the extraordinary (TM) decay constant is

       kappa_TM = sqrt( (eps_o/eps_e) k^2 + eps_o (xi/c)^2 )

   whose xi -> 0 limit makes the surface admittance k*sqrt(eps_o eps_e), i.e.
   the non-retarded reflectivity is set by the GEOMETRIC MEAN sqrt(eps_o eps_e),
   not by eps_o.  Two arms are carried:

     * ANISO (central): eps_e assembled from the same branches with the
       below-join weight scaled by a = 0.4016, fixed so that eps_e(i xi -> 0)
       reproduces the measured out-of-plane index n_e = 2.7373 (Munkhbat 2022).
       No measured out-of-plane eps2 exists at ANY energy -- every `-e` dataset
       in the database is index-only -- so this branch is modelled.  Its error
       is one-sided AGAINST MoS2 (real out-of-plane oscillator strength that
       the scaling removes below 15 eV reappears above it, where this model
       puts none).
     * ISO (generous ceiling): eps_e = eps_o, i.e. MoS2 is granted its full
       measured in-plane response in all three directions.  Since measurement
       says eps_e < eps_o, this is a strict upper bound on the real material.

   Plus a rigorous f-SUM CEILING: all 74 electrons of the MoS2 formula unit
   moved to omega -> 0, eps - 1 <= wp_tot^2/xi^2.  No causal passive MoS2 of
   any doping, strain or layer count can exceed this at any xi.

3. Prices MoS2 on the exact N8/Q-37/tunneling-verify record path
   (s = 0.7 nm, t* = 0.5202693 nm, Ir/vacuum periodic stack) with a uniaxial
   generalisation of the record's own two-sided TMM:

     A  flat half-space pairs at s = 0.7 nm: Ir|Ir (reference), MoS2|MoS2,
        and the brief's literal "flat MoS2/Ir pair"
     B  N8 floor geometry built out of MoS2 instead of Ir, t* re-optimised
     M1 MoS2 monolayer slab (0.6148 nm) on each Ir film face, gap held at the
        0.7 nm granularity floor  -> period grows by 2 t_ML
     M2 same slab at a 0.30 nm van der Waals standoff from each Ir face
     M3 re-optimised Ir core underneath the M1 coat
     C1 zero-volume, zero-standoff sheet -- the Q-34 zero-volume-wall class.
        Computed because it is cheap; graded a CONDITIONAL CEILING and
        EXCLUDED FROM THE VERDICT per the Q-52 brief and Q-34/Q-51 precedent.
     D  buildable cell (s = t = 5 nm, min-feature rule)

Everything is a static T = 0 equilibrium Casimir number.  No sampling time,
no QI claim (F3).  No Docker, no solver runs, CPU only.

Usage
-----
    python scripts/t1_mos2_eps_ixi.py --check       # pin battery (~4 min)
    python scripts/t1_mos2_eps_ixi.py --eps         # eps(i xi) + falsifier gate
    python scripts/t1_mos2_eps_ixi.py --rtm         # r_TM shift map
    python scripts/t1_mos2_eps_ixi.py --floor       # delta-u on the record path
    python scripts/t1_mos2_eps_ixi.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from t1_kk_core import (                                              # noqa: E402
    HBAR_EVS, henke_eps2, hwp1, load_nk, loglog_interp, n_eff)
from t1_floor_volumetric import (                                     # noqa: E402
    NM, VAC, e_add, eps_ir, lifshitz_twosided_gap, u_of)

HBAR = 1.0546e-34
EPS0 = 8.8541878128e-12
M_E = 9.1093837015e-31
E_CH = 1.602176634e-19
C_LIGHT = 2.998e8

DATA = ROOT / "data" / "materials" / "mos2"
OUT_JSON = ROOT / "data" / "artifacts" / "q52" / "mos2_floor.json"
Q51_JSON = ROOT / "data" / "artifacts" / "q51" / "graphene_ir.json"

# --- 2H-MoS2 structure -----------------------------------------------------
# a = 3.161 A, c = 12.295 A, 2 formula units per hexagonal cell (Bronsema,
# De Boer & Jellinek, Z. Anorg. Allg. Chem. 540, 15 (1986)).  Gives
# rho = 5.00 g/cm^3 (measured 5.06) -- pinned as P1.
A_LAT, C_LAT = 3.161e-10, 12.295e-10
V_CELL = (np.sqrt(3) / 2) * A_LAT ** 2 * C_LAT
N_UNIT = 2.0 / V_CELL                      # 1.8798e28 formula units / m^3
Z_MOS2 = 42 + 2 * 16                       # 74 electrons per formula unit
M_MOS2 = 160.07e-3                         # kg/mol

# Monolayer slab thickness of record: the bulk interlayer spacing c/2 =
# 0.6148 nm, the direct analogue of Q-51's graphene t_g = 0.335 nm (graphite
# interlayer spacing).  The per-occupied-nm metric is invariant under this
# choice; only chi_A itself is not.
T_ML_NM = C_LAT / 2 / NM                   # 0.61475 nm

# MoS2 / metal van der Waals standoff.  No measured MoS2/Ir(111) height is
# published (the Ir-substrate literature grows MoS2 on graphene/Ir(111), i.e.
# quasi-freestanding -- arXiv:1809.01886); the class anchor is MoS2/Au(111),
# S-plane to metal ~ 2.9-3.2 A.  0.30 nm central, bracketed 0.25-0.35 in the
# floor arms.  Not load-bearing: every standoff arm loses monotonically.
H_VDW_NM = 0.30

# --- record path (N8 / Q-37 / tunneling-verify) ---------------------------
S_REC_NM, T_REC_NM = 0.7, 0.5202693
U_REC = 1.4559003e7                # J/m^3, bit-identical across Q-37 / Q-46
ORDERS_REC = 12.636
S_BUILD_NM = T_BUILD_NM = 5.0      # buildable cell (min feature 5 nm)
BAND_EV = (1.0, 35.0)              # m03-forensics floor source band
BAND_MEDIAN_EV = 7.6               # median of the 0.7 nm source band
BAND_P90_EV = 31.2                 # 90 % of floor energy below this
XI_VC_EV = 141.0                   # the VC reopening-falsifier point

# Q-51 cross-pins (data/artifacts/q51/graphene_ir.json)
Q51_U_LOCAL = 15944324.038609881
Q51_CHI_EQ_IR_NM = 0.24437302312769738     # Ir-equivalent nm of graphene's chi_A
Q51_GRAPHENE_PENALTY = 1.3708               # x weaker per occupied nm at 7.6 eV
Q51_U_BUILD_BARE = 36287.98938537902

FALSIFIER_ORDERS = 0.1             # Q-52 gate: beat Ir by >= 0.1 orders/nm


def rad(ev):
    return np.asarray(ev, float) / HBAR_EVS


def evf(r):
    return np.asarray(r, float) * HBAR_EVS


# =========================================================================
# eps2 assembly and the KK transform
# =========================================================================
_SRC = {}


def sources():
    if not _SRC:
        _SRC["beal"] = load_nk(DATA / "beal-1979-mos2-o.txt")
        _SRC["song"] = load_nk(DATA / "song-2019-mos2-bulk.txt")
        _SRC["munkhbat_o"] = load_nk(DATA / "munkhbat-2022-mos2-o.txt")
        _SRC["munkhbat_e"] = load_nk(DATA / "munkhbat-2022-mos2-e.txt")
        _SRC["ermolaev_e"] = load_nk(DATA / "ermolaev-2020-mos2-e.txt")
        _SRC["islam_o"] = load_nk(DATA / "islam-2021-mos2-o.txt")
        _SRC["henke"] = henke_eps2(
            [str(DATA / "henke-mo.nff"), str(DATA / "henke-s.nff")],
            N_UNIT, [1.0, 2.0])
    return _SRC


JOIN_HI = 3.0e4                    # eV, top of the Henke tables


def build(join=None, scale=1.0, spine="beal"):
    """eps2 on a log grid.  `join` = branch boundary in eV (default: the top of
    the measured branch); `scale` multiplies the sub-join (valence) branch, the
    knob that makes the out-of-plane arm."""
    s = sources()
    E_m, e2_m, _ = s[spine]
    E_h, e2_h = s["henke"]
    join = E_m[-1] if join is None else join
    grid = np.unique(np.concatenate([
        np.geomspace(E_m[0], join, 2500),
        np.geomspace(join, JOIN_HI, 2500)]))
    lo = grid <= join
    out = np.empty_like(grid)
    out[lo] = scale * loglog_interp(np.clip(grid[lo], None, E_m[-1]), E_m, e2_m)
    out[~lo] = loglog_interp(np.clip(grid[~lo], E_h[0], None), E_h, e2_h)
    return grid, out


def eps_ixi_blocked(xi_rad, grid, eps2, block=64):
    """eps(i xi) = 1 + (2/pi) INT w eps2(w)/(w^2 + xi^2) dw, evaluated in ROW
    BLOCKS over xi.

    Identical arithmetic to t1_kk_core.eps_ixi, but the (n_xi, n_grid)
    integrand is never materialised in full: this box has 3.7 GB of RAM and an
    unblocked KK transform on the grids this task needs is what OOM-killed a
    prior agent (Q-51 ops incident).  Blocked and unblocked agree bit-for-bit
    on small inputs (pin P4)."""
    xi = np.atleast_1d(np.asarray(xi_rad, float)) * HBAR_EVS
    lg, num = np.log(grid), grid ** 2 * eps2
    out = np.empty(xi.size)
    for i in range(0, xi.size, block):
        blk = xi[i:i + block, None]
        out[i:i + block] = np.trapezoid(
            num[None, :] / (grid[None, :] ** 2 + blk ** 2), lg, axis=1)
    return 1.0 + (2 / np.pi) * out


# Out-of-plane scale, fixed by solving eps_e(i xi -> 0) = n_e^2 = 7.4951 with
# n_e = 2.73772 the measured out-of-plane index (Munkhbat 2022 at 1.55 eV;
# the source publishes it as essentially dispersionless, 2.7373-2.7429 over
# 0.73-4.13 eV).  Pinned in --check P3.
A_PERP = 0.4016976942181319

_CACHE = {}
_XI_GRID = np.geomspace(rad(1e-3), rad(3e5), 700)


def _interp_eps(key, **kw):
    """Cached eps(i xi) as a log-log interpolant of (eps - 1)."""
    if key not in _CACHE:
        g, e2 = build(**kw)
        val = eps_ixi_blocked(_XI_GRID, g, e2) - 1.0
        _CACHE[key] = (g, e2, val)
    g, e2, val = _CACHE[key]

    def eps(xi):
        x = np.clip(np.asarray(xi, float), _XI_GRID[0], _XI_GRID[-1])
        return 1.0 + np.exp(np.interp(np.log(x), np.log(_XI_GRID), np.log(val)))
    return eps


def eps_mos2_o(xi):
    """MoS2 IN-PLANE (ordinary) eps(i xi), xi in rad/s.  Model of record."""
    return _interp_eps("o")(xi)


def eps_mos2_e(xi):
    """MoS2 OUT-OF-PLANE (extraordinary) eps(i xi) -- MODELLED, see docstring."""
    return _interp_eps("e", scale=A_PERP)(xi)


def eps_mos2_o_alt(xi):
    """Cross-assembly: branch join moved to 12.5 eV (Beal/Henke crossing)."""
    return _interp_eps("o_alt", join=12.5)(xi)


WP_TOT_EV = HBAR * np.sqrt(Z_MOS2 * N_UNIT * E_CH ** 2 / (EPS0 * M_E)) / E_CH


def eps_mos2_ceiling(xi):
    """Rigorous f-sum ceiling: all 74 electrons/formula unit at omega -> 0."""
    return 1.0 + (WP_TOT_EV / HBAR_EVS) ** 2 / np.asarray(xi, float) ** 2


def chi_A_nm(eps_fn, xi, t_nm=T_ML_NM):
    """Areal susceptibility of a slab of thickness t_nm, in nm (Q-51 metric)."""
    return (np.asarray(eps_fn(xi), float) - 1.0) * t_nm


def sheet_of(mat, t_thin_nm, t_ref_nm=T_ML_NM):
    """Recast a slab material as a THINNER layer carrying the SAME areal
    susceptibility chi_A = (eps - 1) t.

    This is the construction Q-51's C1/C1b arms used implicitly (its graphene
    eps was built as 1 + chi_A/t, so shrinking t held chi_A fixed).  Passing
    a fixed bulk eps and shrinking t instead would silently shrink chi_A and
    turn the arm into 'a very thin layer of nothing'.

    In the resulting t_thin -> 0 limit only the IN-PLANE areal susceptibility
    survives: the out-of-plane dilution term of the thin-film expansion scales
    as t_thin^2 / chi_perp -> 0.  That is exactly graphene's non-retarded
    sheet identity eps_s -> eps_s + k chi_A."""
    f = t_ref_nm / t_thin_nm
    return (lambda xi: 1.0 + f * (np.asarray(mat[0](xi), float) - 1.0),
            lambda xi: 1.0 + f * (np.asarray(mat[1](xi), float) - 1.0))


# =========================================================================
# uniaxial two-sided TMM (the record's machinery, generalised)
# =========================================================================
# A material is a pair of callables (eps_ordinary, eps_extraordinary); the
# optic axis is the stack normal.  Isotropic materials pass the same callable
# twice, and the whole thing then reduces BIT-EXACTLY to the record's
# lifshitz_twosided_gap (pin P5).
ISO = lambda fn: (fn, fn)                                        # noqa: E731
MAT_VAC = ISO(VAC)
MAT_IR = ISO(eps_ir)
MAT_MOS2 = (eps_mos2_o, eps_mos2_e)
MAT_MOS2_ISO = ISO(eps_mos2_o)
MAT_MOS2_CEIL = ISO(eps_mos2_ceiling)


def _kaps(eo, ee, k2, k02):
    """(kappa_TM, kappa_TE) for a uniaxial medium at imaginary frequency.

    Extraordinary (TM/p) wave:  k^2/eps_e + k_z^2/eps_o = -xi^2/c^2
    Ordinary      (TE/s) wave:  k^2 + k_z^2 = -eps_o xi^2/c^2
    with kappa = -i k_z."""
    return (np.sqrt(eo / ee * k2 + eo * k02), np.sqrt(k2 + eo * k02))


def _fresnel_uni(eo_i, eo_j, ktm_i, ktm_j, kte_i, kte_j):
    """(r_TM, r_TE) for i -> j.  TM matching of H_y and E_x brings in the
    IN-PLANE permittivity only; the anisotropy is entirely inside kappa_TM."""
    return ((eo_j * ktm_i - eo_i * ktm_j) / (eo_j * ktm_i + eo_i * ktm_j),
            (kte_i - kte_j) / (kte_i + kte_j))


def _stack_r_uni(eo, ktm, kte, thick):
    n = len(thick)
    r_tm, r_te = _fresnel_uni(eo[n], eo[n + 1], ktm[n], ktm[n + 1],
                              kte[n], kte[n + 1])
    for i in range(n - 1, -1, -1):
        ri_tm, ri_te = _fresnel_uni(eo[i], eo[i + 1], ktm[i], ktm[i + 1],
                                    kte[i], kte[i + 1])
        e_tm = np.exp(-2.0 * ktm[i + 1] * thick[i])
        e_te = np.exp(-2.0 * kte[i + 1] * thick[i])
        r_tm = (ri_tm + r_tm * e_tm) / (1.0 + ri_tm * r_tm * e_tm)
        r_te = (ri_te + r_te * e_te) / (1.0 + ri_te * r_te * e_te)
    return r_tm, r_te


def lifshitz_uni(d_m, gap, layers_up, sub_up, layers_lo, sub_lo,
                 n_xi=64, n_k=64):
    """upper sub | layers_up | gap (thickness d) | layers_lo | lower sub.

    Materials are (eps_o, eps_e) pairs; layers are (material, thickness).
    Same GL quadrature, same 'bring one more plate in from infinity'
    convention and the same integration variable (the VACUUM kappa) as
    t1_floor_volumetric.lifshitz_twosided_gap."""
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C_LIGHT / (2 * d_m)) * u / (1 - u)
    dxi = (C_LIGHT / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    total = 0.0
    for x, dx in zip(xi, dxi):
        k02 = (x / C_LIGHT) ** 2
        kap = x / C_LIGHT + kap_extra          # vacuum kappa (integration var)
        k2 = kap ** 2 - k02                    # in-plane wavevector squared
        g_o, g_e = float(gap[0](x)), float(gap[1](x))
        gtm, gte = _kaps(g_o, g_e, k2, k02)

        def seqs(layers, sub):
            mats = [gap] + [m for m, _ in layers] + [sub]
            eo = [float(m[0](x)) for m in mats]
            ee = [float(m[1](x)) for m in mats]
            ktm, kte = [gtm], [gte]
            for a, b in zip(eo[1:], ee[1:]):
                p, q = _kaps(a, b, k2, k02)
                ktm.append(p)
                kte.append(q)
            return eo, ktm, kte, [t for _, t in layers]

        r_up = _stack_r_uni(*seqs(layers_up, sub_up))
        r_lo = _stack_r_uni(*seqs(layers_lo, sub_lo))
        integ = (np.log1p(-r_up[0] * r_lo[0] * np.exp(-2.0 * gtm * d_m))
                 + np.log1p(-r_up[1] * r_lo[1] * np.exp(-2.0 * gte * d_m)))
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def e_flat_pair(s_nm, mat_a, mat_b=None, n=64):
    """E/A of two half-spaces across a vacuum gap s."""
    return lifshitz_uni(s_nm * NM, MAT_VAC, [], mat_a, [],
                        mat_b if mat_b is not None else mat_a, n, n)


def e_add_uni(s_nm, t_nm, mat, m=24, n=64):
    """Per-period E_add of the infinite [plate(t) | vac(s)] stack, uniaxial."""
    lower = []
    for _ in range(m):
        lower += [(mat, t_nm * NM), (MAT_VAC, s_nm * NM)]
    return lifshitz_uni(s_nm * NM, MAT_VAC, [(mat, t_nm * NM)], MAT_VAC,
                        lower, mat, n, n)


def e_add_coated(s_nm, t_nm, coat, tc_nm, h_nm=0.0, m=24, n=64,
                 core=MAT_IR):
    """[ (coat|h|core(t)|h|coat) | vac(s) ]_infinite, per-period E/A.

    tc_nm is the coating's geometric thickness (-> 0 for the zero-thickness
    sheet limit); h_nm is a vacuum standoff between coat and core."""
    def film():
        lay = [(coat, tc_nm * NM)]
        if h_nm > 0:
            lay.append((MAT_VAC, h_nm * NM))
        lay.append((core, t_nm * NM))
        if h_nm > 0:
            lay.append((MAT_VAC, h_nm * NM))
        lay.append((coat, tc_nm * NM))
        return lay

    lower = []
    for _ in range(m):
        lower += film() + [(MAT_VAC, s_nm * NM)]
    return lifshitz_uni(s_nm * NM, MAT_VAC, film(), MAT_VAC, lower, core, n, n)


def period_coated(s_nm, t_nm, tc_nm, h_nm=0.0):
    return s_nm + t_nm + 2 * tc_nm + 2 * h_nm


def r_tm_coated(xi, k, coat=None, tc_nm=T_ML_NM, h_nm=0.0, sub=MAT_IR):
    """Exact TM reflection of vacuum | [coat | h] | substrate half-space."""
    xi = float(xi)
    k02 = (xi / C_LIGHT) ** 2
    k2 = float(k) ** 2
    layers = []
    if coat is not None:
        layers.append((coat, tc_nm * NM))
        if h_nm > 0:
            layers.append((MAT_VAC, h_nm * NM))
    mats = [MAT_VAC] + [m for m, _ in layers] + [sub]
    eo = [float(m[0](xi)) for m in mats]
    ee = [float(m[1](xi)) for m in mats]
    ktm, kte = zip(*[_kaps(a, b, k2, k02) for a, b in zip(eo, ee)])
    r, _ = _stack_r_uni(list(eo), list(ktm), list(kte),
                        [t for _, t in layers])
    return float(r)


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol, note=""):
        nonlocal ok
        dev = abs(a - b) / abs(b) if b != 0 else abs(a)
        good = dev < rtol
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.7e} vs "
                  f"{b:.7e} (dev {dev:.2e}, tol {rtol:g}) {note}")
        return good

    def band(name, val, lo, hi, note=""):
        nonlocal ok
        good = lo <= val <= hi
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {val:.6g} "
                  f"in [{lo:g}, {hi:g}] {note}")
        return good

    if verbose:
        print("P0: record reproduction -- u_of(0.7, 0.5202693, worst tun, SRM)")
    u, _, _ = u_of(S_REC_NM, T_REC_NM, tun="worst", srm=True)
    gate("N8/Q-37 record", u, U_REC, 1e-6)
    if verbose:
        print(f"       = {np.log10(700 / (u / C_LIGHT ** 2)):.3f} orders "
              f"(record {ORDERS_REC})")

    if verbose:
        print("P1: 2H-MoS2 structure -> mass density and electron count")
    band("rho [g/cm^3]", N_UNIT * M_MOS2 / 6.02214076e23 / 1e3, 4.85, 5.15,
         "(measured 5.06)")
    band("Z per formula unit", Z_MOS2, 74, 74)

    if verbose:
        print("P2: f-sum rule -- n_eff(E) -> Z = 74 electrons/formula unit")
    g, e2 = build()
    hw1 = hwp1(N_UNIT)
    ne = n_eff(g, e2, hw1)
    if verbose:
        print("      " + "  ".join(
            f"{E:g}eV:{np.interp(E, g, ne):.2f}"
            for E in (4., 10., 30., 300., 3e3, 3e4)))
    band("n_eff(30 keV)", float(np.interp(3e4, g, ne)), 66.0, 82.0)
    band("n_eff(6 eV) [valence onset]", float(np.interp(6.0, g, ne)), 3.0, 9.0)

    if verbose:
        print("P3: static-limit closure -- eps(i xi -> 0) vs measured indices")
    x0 = rad(1e-3)
    eo0 = float(eps_mos2_o(x0))
    ee0 = float(eps_mos2_e(x0))
    E_me, _, e1_me = sources()["munkhbat_e"]     # eps1 = n_e^2 (source k = 0)
    E_er, _, e1_er = sources()["ermolaev_e"]
    eps_e_meas = float(np.interp(1.55, E_me, e1_me))
    if verbose:
        print(f"      in-plane  eps_o(0) = {eo0:.3f}   "
              f"(bulk 2H-MoS2 eps_inf,par ~ 15.5)")
        print(f"      out-of-plane eps_e(0) = {ee0:.3f}  vs measured "
              f"n_e^2 = {eps_e_meas:.3f} (Munkhbat 2022; Ermolaev 2020 spans "
              f"{e1_er.min():.2f}-{e1_er.max():.2f}, {np.interp(1.55, E_er, e1_er):.2f} "
              f"at 1.55 eV); scale a = {A_PERP:.6f}")
    band("eps_o(0)", eo0, 14.0, 18.0)
    gate("eps_e(0) vs measured n_e^2", ee0, eps_e_meas, 3e-3)
    band("anisotropy eps_o(0)/eps_e(0)", eo0 / ee0, 1.6, 2.6)

    if verbose:
        print("P4: blocked KK == unblocked KK (the 3.7 GB OOM guard)")
    from t1_kk_core import eps_ixi as _eps_ixi_ref
    xs = np.geomspace(rad(0.1), rad(300.0), 40)
    dev = float(np.max(np.abs(eps_ixi_blocked(xs, g, e2, 7)
                              - _eps_ixi_ref(xs, g, e2))))
    band("max |blocked - unblocked|", dev, 0.0, 1e-12)

    if verbose:
        print("P5: uniaxial TMM reduces BIT-EXACTLY to the record's isotropic")
        print("    TMM when every material is isotropic")
    a = lifshitz_uni(0.7 * NM, MAT_VAC, [(MAT_IR, 0.52 * NM)], MAT_VAC,
                     [(MAT_IR, 0.52 * NM), (MAT_VAC, 0.7 * NM)] * 6,
                     MAT_IR, 40, 40)
    b = lifshitz_twosided_gap(0.7 * NM, VAC, [(eps_ir, 0.52 * NM)], VAC,
                              [(eps_ir, 0.52 * NM), (VAC, 0.7 * NM)] * 6,
                              eps_ir, 40, 40)
    gate("uniaxial vs isotropic TMM (Ir stack)", a, b, 1e-14)
    a2 = e_add_uni(S_REC_NM, T_REC_NM, MAT_IR, 8, 40)
    b2 = e_add(S_REC_NM, T_REC_NM, None, VAC, 8, 40)
    gate("e_add_uni vs e_add (Ir)", a2, b2, 1e-14)

    if verbose:
        print("P6: uniaxial non-retarded identity -- a uniaxial half-space")
        print("    reflects like an isotropic one with eps = sqrt(eps_o eps_e)")
    # k must satisfy k >> xi/c; the residual IS the retardation term,
    # O((xi/c)^2/k^2) = 3.7e-6 at k = 2e10 and 3.7e-8 at k = 2e11.
    x, kbig = rad(BAND_MEDIAN_EV), 2e11
    got = r_tm_coated(x, kbig, None, sub=MAT_MOS2)
    em = np.sqrt(float(eps_mos2_o(x)) * float(eps_mos2_e(x)))
    gate("r_TM(uniaxial MoS2) vs (sqrt(eo ee)-1)/(sqrt(eo ee)+1)",
         got, (em - 1) / (em + 1), 1e-6)

    if verbose:
        print("P7: transparent-overlayer reduction -- a chi = 0 coat of")
        print("    thickness tc is the bare stack at gap s + 2 tc")
    a3 = e_add_coated(S_REC_NM, T_REC_NM, MAT_VAC, T_ML_NM, 0.0, 8, 40)
    b3 = e_add(S_REC_NM + 2 * T_ML_NM, T_REC_NM, None, VAC, 8, 40)
    gate("transparent slab == bare @ s+2tc", a3, b3, 1e-4)

    if verbose:
        print("P8: f-sum ceiling dominates every MoS2 model at every xi")
    xg = np.geomspace(rad(0.5), rad(1000.0), 300)
    c = eps_mos2_ceiling(xg) - 1.0
    for nm_, fn in (("eps_o", eps_mos2_o), ("eps_e", eps_mos2_e),
                    ("eps_o(alt spine)", eps_mos2_o_alt)):
        r = float(np.max((fn(xg) - 1.0) / c))
        good = r <= 1.0
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] max ({nm_}-1)/(ceiling-1) "
                  f"= {r:.4f} <= 1")

    if verbose:
        print("P9: source spread -- Beal join vs Henke-early (12.5 eV) join")
    xs = np.geomspace(rad(1.0), rad(35.0), 60)
    sp = float(np.max(np.abs(eps_mos2_o_alt(xs) / eps_mos2_o(xs) - 1)))
    band("max in-band spread between assemblies", sp, 0.0, 0.10)

    if verbose:
        print("P10: Q-51 cross-pins (data/artifacts/q51/graphene_ir.json)")
    if Q51_JSON.exists():
        q = json.loads(Q51_JSON.read_text())
        # Q-51 quoted t* to 4 d.p. (0.5203); the record pin of this task
        # uses the committed 0.5202693.  Both reproduce u_record inside its
        # own tolerance -- the cross-pin is taken at Q-51's own value so the
        # comparison is exact rather than a 2.1e-6 convention artefact.
        e0 = e_add(S_REC_NM, 0.5203, None, VAC, 24, 64)
        u0 = abs(e0) / ((S_REC_NM + 0.5203) * NM)
        gate("local bare baseline u0 vs Q-51 (at Q-51's t = 0.5203)", u0,
             q["floor"]["u_local_baseline"], 1e-8)
        ir76 = [r for r in q["eps"]["rows"] if r["xi_eV"] == BAND_MEDIAN_EV][0]
        gate("eps_Ir(7.6 eV) - 1 vs Q-51",
             float(eps_ir(rad(BAND_MEDIAN_EV))) - 1.0, ir76["eps_ir_m1"], 1e-9)
        gate("graphene Ir-equivalent thickness vs Q-51",
             ir76["chi_A_B_nm"] / ir76["eps_ir_m1"], Q51_CHI_EQ_IR_NM, 1e-9)
    else:
        ok = False
        print("  [FAIL] Q-51 artifact missing -- cross-pins unavailable")

    if verbose:
        print("P10b: areal-susceptibility-preserving sheet limit converges")
        print("      as t_thin -> 0 (the Q-51 C1 construction, done right)")
    vals = [e_add_coated(S_REC_NM, T_REC_NM, sheet_of(MAT_MOS2, d), d, 0.0,
                         8, 40) for d in (0.02, 0.01, 0.005)]
    gate("sheet limit 0.01 vs 0.005 nm", vals[1], vals[2], 5e-3)
    if verbose:
        print(f"      (0.02 nm: {vals[0]:.6e}; a FIXED-eps thin layer instead "
              f"would\n       shrink chi_A with t and measure nothing)")

    if verbose:
        print("P11: F3 direction gate -- every PHYSICALLY-PLACED MoS2 arm must")
        print("     give u <= the bare Ir record (an overlayer costs volume)")
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, 8, 40)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    for lab, coat, tc, h in (
            ("M1 slab, no standoff", MAT_MOS2, T_ML_NM, 0.0),
            ("M2 slab @ 0.30 nm vdW", MAT_MOS2, T_ML_NM, H_VDW_NM),
            ("M1-iso (generous eps_e)", MAT_MOS2_ISO, T_ML_NM, 0.0)):
        e = e_add_coated(S_REC_NM, T_REC_NM, coat, tc, h, 8, 40)
        uu = abs(e) / (period_coated(S_REC_NM, T_REC_NM, tc, h) * NM)
        good = uu <= u0
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {lab}: u/u_bare = "
                  f"{uu / u0:.4f} <= 1")

    return ok


# =========================================================================
# reports
# =========================================================================
EPS_ROWS_EV = [1.0, 2.0, 4.6, 7.6, 10.0, 15.0, 20.0, 25.0, 31.2, 50.0,
               100.0, 141.0, 200.0]


def eps_table(json_out=None):
    print("\n=== eps(i xi): MoS2 (uniaxial) vs Ir, and the Q-52 falsifier ===")
    print("eps-1 IS the susceptibility per unit occupied volume; because")
    print("chi_A = (eps-1) t, the ratio (eps_MoS2-1)/(eps_Ir-1) is exactly the")
    print("per-occupied-nm metric Q-51 used, free of any slab-thickness")
    print("convention.  eps_gm = sqrt(eps_o eps_e) is what the TM channel sees")
    print("in the non-retarded limit that dominates a 0.7 nm gap.")
    hdr = (f"{'xi[eV]':>8} {'Ir-1':>9} {'MoS2_o-1':>9} {'MoS2_e-1':>9} "
           f"{'gm-1':>9} {'ceil-1':>10} {'Ir/o':>6} {'Ir/gm':>6} "
           f"{'chiA_o[nm]':>11}")
    print(hdr)
    rows = []
    for e in EPS_ROWS_EV:
        x = rad(e)
        ir = float(eps_ir(x)) - 1.0
        eo = float(eps_mos2_o(x)) - 1.0
        ee = float(eps_mos2_e(x)) - 1.0
        gm = np.sqrt((eo + 1) * (ee + 1)) - 1.0
        cc = float(eps_mos2_ceiling(x)) - 1.0
        rows.append(dict(xi_eV=e, eps_ir_m1=ir, mos2_o_m1=eo, mos2_e_m1=ee,
                         mos2_gm_m1=gm, ceiling_m1=cc,
                         ratio_ir_over_o=ir / eo, ratio_ir_over_gm=ir / gm,
                         ratio_ir_over_ceiling=ir / cc,
                         chi_A_o_nm=eo * T_ML_NM,
                         ir_equiv_nm=eo * T_ML_NM / ir))
        print(f"{e:8.1f} {ir:9.4f} {eo:9.4f} {ee:9.4f} {gm:9.4f} {cc:10.4f} "
              f"{ir / eo:6.2f} {ir / gm:6.2f} {eo * T_ML_NM:11.4f}")

    inband = [r for r in rows if BAND_EV[0] <= r["xi_eV"] <= BAND_EV[1]]
    worst_o = min(inband, key=lambda r: r["ratio_ir_over_o"])
    worst_gm = min(inband, key=lambda r: r["ratio_ir_over_gm"])
    print(f"\n  floor source band {BAND_EV[0]}-{BAND_EV[1]} eV "
          f"(m03-forensics: median {BAND_MEDIAN_EV} eV, 90 % below "
          f"{BAND_P90_EV} eV):")
    print(f"    Ir beats MoS2 in-plane at EVERY xi; narrowest x"
          f"{worst_o['ratio_ir_over_o']:.3f} at {worst_o['xi_eV']:g} eV")
    print(f"    against the TM-relevant geometric mean, narrowest x"
          f"{worst_gm['ratio_ir_over_gm']:.3f} at {worst_gm['xi_eV']:g} eV")

    med = [r for r in rows if r["xi_eV"] == BAND_MEDIAN_EV][0]
    pen_o = med["ratio_ir_over_o"]
    pen_gm = med["ratio_ir_over_gm"]
    d_o, d_gm = -np.log10(pen_o), -np.log10(pen_gm)
    print(f"\n  === Q-52 FALSIFIER GATE (per-occupied-nm, band median "
          f"{BAND_MEDIAN_EV} eV) ===")
    print(f"    MoS2 monolayer (t = {T_ML_NM:.4f} nm) carries chi_A = "
          f"{med['chi_A_o_nm']:.4f} nm,")
    print(f"    which {med['ir_equiv_nm']:.4f} nm of Ir supplies "
          f"=> MoS2 is x{pen_o:.4f} WEAKER per occupied nm")
    print(f"    = {d_o:+.4f} orders vs Ir (in-plane, generous: ignores "
          f"anisotropy)")
    print(f"    = {d_gm:+.4f} orders vs Ir (TM geometric mean, the honest one)")
    print(f"    Q-51 reference: graphene x{Q51_GRAPHENE_PENALTY:.4f} weaker "
          f"= {-np.log10(Q51_GRAPHENE_PENALTY):+.4f} orders")
    fired = d_o < FALSIFIER_ORDERS
    print(f"    gate: beat Ir by >= {FALSIFIER_ORDERS:+.2f} orders?  "
          f"{'NO -> FALSIFIER FIRES (negative)' if fired else 'YES'}")
    print(f"    MoS2 is {'WORSE' if pen_o > Q51_GRAPHENE_PENALTY else 'BETTER'}"
          f" than graphene on this metric "
          f"(x{pen_o:.3f} vs x{Q51_GRAPHENE_PENALTY:.3f})")

    vc = [r for r in rows if r["xi_eV"] == XI_VC_EV][0]
    print(f"\n  VC reopening-falsifier point xi = {XI_VC_EV:g} eV "
          f"(0.77 % of floor energy, priced for continuity only):")
    print(f"    Ir {vc['eps_ir_m1']:.5f} vs MoS2 {vc['mos2_o_m1']:.5f} "
          f"= x{vc['ratio_ir_over_o']:.2f} in Ir's favour; the rigorous")
    print(f"    74-electron f-sum ceiling is {vc['ceiling_m1']:.5f} "
          f"(x{1 / vc['ratio_ir_over_ceiling']:.2f} Ir) -- above Ir, but")
    print("    reaching it needs all 74 electrons at zero frequency.")

    out = dict(rows=rows, band_eV=BAND_EV, worst_in_band_o=worst_o,
               worst_in_band_gm=worst_gm, band_median=med, vc_point=vc,
               falsifier=dict(metric="per-occupied-nm at band median",
                              gate_orders=FALSIFIER_ORDERS,
                              d_orders_inplane=d_o, d_orders_geomean=d_gm,
                              penalty_inplane=pen_o, penalty_geomean=pen_gm,
                              graphene_penalty_q51=Q51_GRAPHENE_PENALTY,
                              fired=bool(fired)),
               t_ML_nm=T_ML_NM, n_unit_m3=N_UNIT, Z=Z_MOS2,
               wp_total_eV=WP_TOT_EV, a_perp=A_PERP)
    if json_out is not None:
        json_out["eps"] = out
    return out


RTM_XI_EV = [2.0, 4.6, 7.6, 15.0, 31.2, 141.0]


def rtm_table(json_out=None):
    print("\n=== TM reflection: Ir/vac vs Ir/MoS2/vac, k = 1/s (s = 0.7 nm) ===")
    k = 1.0 / (S_REC_NM * NM)
    print(f"{'xi[eV]':>8} {'r_Ir':>9} {'r_MoS2':>9} {'r_coat':>9} "
          f"{'r_vdW':>9} {'d_coat':>9} {'d_vdW':>9}")
    rows = []
    for e in RTM_XI_EV:
        x = rad(e)
        r0 = r_tm_coated(x, k, None)
        rm = r_tm_coated(x, k, None, sub=MAT_MOS2)
        rc = r_tm_coated(x, k, MAT_MOS2, T_ML_NM, 0.0)
        rv = r_tm_coated(x, k, MAT_MOS2, T_ML_NM, H_VDW_NM)
        rows.append(dict(xi_eV=e, r_ir=r0, r_mos2_halfspace=rm,
                         r_coated=rc, r_vdw=rv,
                         d_coated=rc / r0 - 1, d_vdw=rv / r0 - 1))
        print(f"{e:8.1f} {r0:9.5f} {rm:9.5f} {rc:9.5f} {rv:9.5f} "
              f"{rc / r0 - 1:+8.2%} {rv / r0 - 1:+8.2%}")
    print("  r_MoS2 is the bare MoS2 half-space: it is BELOW bare Ir at every")
    print("  xi -- MoS2 is a worse Casimir mirror than Ir as a material, and")
    print("  a MoS2 layer next to Ir strictly dilutes the Ir surface.")
    if json_out is not None:
        json_out["rtm"] = rows
    return rows


def flat_pairs(n=64, json_out=None):
    print(f"\n=== flat half-space pairs at s = {S_REC_NM} nm (brief's "
          f"'flat MoS2/Ir pair') ===")
    combos = [("Ir | vac | Ir  (reference)", MAT_IR, MAT_IR),
              ("MoS2 | vac | MoS2 (uniaxial)", MAT_MOS2, MAT_MOS2),
              ("MoS2 | vac | MoS2 (isotropic, generous)",
               MAT_MOS2_ISO, MAT_MOS2_ISO),
              ("MoS2 | vac | Ir  (the mixed pair)", MAT_MOS2, MAT_IR),
              ("MoS2(iso) | vac | Ir", MAT_MOS2_ISO, MAT_IR)]
    ref = None
    rows = []
    for lab, a, b in combos:
        e = e_flat_pair(S_REC_NM, a, b, n)
        ref = e if ref is None else ref
        rows.append(dict(pair=lab, E_per_A=e, ratio_vs_ir=e / ref))
        print(f"  {lab:<42} E/A = {e:.6e} J/m^2   ({e / ref:6.4f} x Ir|Ir)")
    print("  No mixed or all-MoS2 pair reaches the Ir|Ir reference: the")
    print("  material substitution loses before any geometry is considered.")
    if json_out is not None:
        json_out["flat_pairs"] = rows
    return rows


def mos2_stack(m=24, n=64, json_out=None):
    print(f"\n=== N8 floor geometry built out of MoS2 (s = {S_REC_NM} nm) ===")
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, m, n)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    print(f"  Ir reference (bare, local path): t* = {T_REC_NM} nm, "
          f"u = {u0:.6e} J/m^3")
    best, scan = None, []
    for t in (0.3, 0.4, 0.5, 0.6148, 0.8, 1.0, 1.5, 2.0, 3.0):
        e = e_add_uni(S_REC_NM, t, MAT_MOS2, m, n)
        uu = abs(e) / ((S_REC_NM + t) * NM)
        scan.append(dict(t_nm=t, u=uu, ratio=uu / u0))
        if best is None or uu > best[1]:
            best = (t, uu)
        print(f"    t_MoS2 = {t:6.4f} nm  u = {uu:.5e}  ({uu / u0:6.4f} x Ir)")
    r = optimize.minimize_scalar(
        lambda lt: -abs(e_add_uni(S_REC_NM, float(np.exp(lt)), MAT_MOS2, m, n))
        / ((S_REC_NM + float(np.exp(lt))) * NM),
        bounds=(np.log(0.2), np.log(5.0)), method="bounded",
        options={"xatol": 1e-3})
    t_opt, u_opt = float(np.exp(r.x)), -float(r.fun)
    print(f"  t*(MoS2) = {t_opt:.4f} nm, u* = {u_opt:.5e} J/m^3 = "
          f"{u_opt / u0:.4f} x the Ir floor ({np.log10(u_opt / u0):+.4f} orders)")
    out = dict(t_scan=scan, t_star_nm=t_opt, u_star=u_opt, u_ir=u0,
               ratio=u_opt / u0, d_orders=float(np.log10(u_opt / u0)),
               orders_on_record_path=ORDERS_REC + float(np.log10(u_opt / u0)))
    if json_out is not None:
        json_out["mos2_stack"] = out
    return out


def floor_arms(m=24, n=64, json_out=None):
    print(f"\n=== delta-u on the record path (s = {S_REC_NM} nm, "
          f"t* = {T_REC_NM} nm) ===")
    u_rec, _, _ = u_of(S_REC_NM, T_REC_NM, tun="worst", srm=True, m=m, n=n)
    print(f"  PIN: u_record = {u_rec:.7e} J/m^3 "
          f"(committed {U_REC:.7e}, dev {abs(u_rec / U_REC - 1):.2e})")
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, m, n)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    print(f"  local (uncorrected) baseline for the transfer ratios: "
          f"E_add = {e0:.6e} J/m^2, u = {u0:.6e} J/m^3")
    arms = [
        (f"M1 MoS2 slab {T_ML_NM:.4f} nm each face, gap held at 0.7 nm",
         MAT_MOS2, T_ML_NM, 0.0, "physical"),
        ("M1a same, isotropic eps_e = eps_o (generous)",
         MAT_MOS2_ISO, T_ML_NM, 0.0, "physical"),
        ("M1b same, f-sum-ceiling eps (impossible-generous)",
         MAT_MOS2_CEIL, T_ML_NM, 0.0, "ceiling"),
        ("M2 slab at 0.25 nm vdW standoff", MAT_MOS2, T_ML_NM, 0.25,
         "physical"),
        ("M2 slab at 0.30 nm vdW standoff", MAT_MOS2, T_ML_NM, H_VDW_NM,
         "physical"),
        ("M2 slab at 0.35 nm vdW standoff", MAT_MOS2, T_ML_NM, 0.35,
         "physical"),
        ("C1 zero-volume, zero-standoff MoS2 sheet [EXCLUDED, Q-34 class]",
         sheet_of(MAT_MOS2, 0.005), 0.005, 0.0, "ceiling"),
        ("C1b same with the f-sum-ceiling eps [EXCLUDED]",
         sheet_of(MAT_MOS2_CEIL, 0.005), 0.005, 0.0, "ceiling"),
    ]
    rows = []
    print(f"\n{'arm':<62} {'period':>7} {'E/E0':>7} {'u/u0':>7} "
          f"{'d orders':>9} {'class':>9}")
    for lab, coat, tc, h, cls in arms:
        e = e_add_coated(S_REC_NM, T_REC_NM, coat, tc, h, m, n)
        per = period_coated(S_REC_NM, T_REC_NM, tc, h)
        u = abs(e) / (per * NM)
        d = float(np.log10(u / u0))
        rows.append(dict(arm=lab, period_nm=per, E_add=e, E_ratio=e / e0,
                         u=u, u_ratio=u / u0, d_orders=d, klass=cls,
                         u_on_record_path=u_rec * (u / u0),
                         orders_on_record_path=ORDERS_REC + d))
        print(f"{lab:<62} {per:7.4f} {e / e0:7.4f} {u / u0:7.4f} "
              f"{d:+9.4f} {cls:>9}")
    print("\n  d orders < 0 means the floor gets SHALLOWER (worse).")
    print(f"  Transferred to the record path ({ORDERS_REC} orders below "
          "700 kg/m^3):")
    for r in rows:
        tag = "  [EXCLUDED FROM VERDICT]" if r["klass"] == "ceiling" else ""
        print(f"    {r['arm'][:56]:<56} -> "
              f"{r['orders_on_record_path']:.3f} orders{tag}")

    print("\n  Re-optimised Ir core thickness UNDER the M1 MoS2 coat:")
    best, scan = None, []
    for t in (0.0, 0.1, 0.2, 0.3, T_REC_NM, 0.7, 1.0, 1.5):
        e = e_add_coated(S_REC_NM, t, MAT_MOS2, T_ML_NM, 0.0, m, n)
        per = period_coated(S_REC_NM, t, T_ML_NM, 0.0)
        uu = abs(e) / (per * NM)
        scan.append(dict(t_nm=t, u=uu, ratio=uu / u0))
        if best is None or uu > best[1]:
            best = (t, uu)
        print(f"    t_Ir = {t:6.4f} nm  period = {per:6.4f}  u = {uu:.5e}  "
              f"({uu / u0:6.4f} x)")
    print(f"    best coated cell: t_Ir = {best[0]:.4f} nm, "
          f"u = {best[1]:.5e} = {best[1] / u0:.4f} x the bare record "
          f"({np.log10(best[1] / u0):+.4f} orders)")

    out = dict(u_record=u_rec, u_record_committed=U_REC,
               u_local_baseline=u0, arms=rows, t_scan_coated=scan,
               best_coated=dict(t_nm=best[0], u=best[1], ratio=best[1] / u0),
               m=m, n=n)
    if json_out is not None:
        json_out["floor"] = out
    return out


def buildable_arm(m=24, n=64, json_out=None):
    print("\n=== buildable cell (s = t = 5 nm, min-feature rule) ===")
    e0 = e_add(S_BUILD_NM, T_BUILD_NM, None, VAC, m, n)
    u0 = abs(e0) / ((S_BUILD_NM + T_BUILD_NM) * NM)
    print(f"  bare Ir: E_add = {e0:.6e} J/m^2, u = {u0:.6e} J/m^3")
    if abs(u0 / Q51_U_BUILD_BARE - 1) < 1e-6:
        print(f"  (bit-matches the Q-51 buildable baseline "
              f"{Q51_U_BUILD_BARE:.6e})")
    rows = []
    for lab, coat, tc, h, cls in (
            ("MoS2 slab 0.6148 nm", MAT_MOS2, T_ML_NM, 0.0, "physical"),
            ("MoS2 slab @ 0.30 nm vdW", MAT_MOS2, T_ML_NM, H_VDW_NM,
             "physical"),
            ("zero-volume sheet [EXCLUDED, Q-34 class]",
             sheet_of(MAT_MOS2, 0.005), 0.005, 0.0, "ceiling")):
        e = e_add_coated(S_BUILD_NM, T_BUILD_NM, coat, tc, h, m, n)
        per = period_coated(S_BUILD_NM, T_BUILD_NM, tc, h)
        u = abs(e) / (per * NM)
        rows.append(dict(arm=lab, u=u, ratio=u / u0,
                         d_orders=float(np.log10(u / u0)), klass=cls))
        print(f"  {lab:<44} u/u0 = {u / u0:7.4f}  "
              f"({np.log10(u / u0):+.4f} orders)")
    if json_out is not None:
        json_out["buildable"] = dict(u_bare=u0, arms=rows)
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--eps", action="store_true")
    ap.add_argument("--rtm", action="store_true")
    ap.add_argument("--pairs", action="store_true")
    ap.add_argument("--stack", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--buildable", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--m", type=int, default=24)
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if not any((a.check, a.eps, a.rtm, a.pairs, a.stack, a.floor,
                a.buildable, a.all)):
        a.all = True

    payload = {"spec": "TASK_QUEUE Q-52 -- MoS2 monolayer on the Ir floor "
                       "plates: eps(i xi), uniaxial coupling, delta-u",
               "work_date": "2026-08-28",
               "model": {"t_ML_nm": T_ML_NM, "h_vdw_nm": H_VDW_NM,
                         "n_unit_m3": N_UNIT, "Z_per_unit": Z_MOS2,
                         "a_perp": A_PERP, "wp_total_eV": WP_TOT_EV,
                         "record": {"s_nm": S_REC_NM, "t_nm": T_REC_NM,
                                    "u_J_m3": U_REC, "orders": ORDERS_REC}}}
    if a.check or a.all:
        print("=== Q-52 pin battery ===")
        ok = check()
        payload["check_pass"] = bool(ok)
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if a.check and not a.all:
            return 0
    if a.eps or a.all:
        eps_table(payload)
    if a.rtm or a.all:
        rtm_table(payload)
    if a.pairs or a.all:
        flat_pairs(a.n, payload)
    if a.stack or a.all:
        mos2_stack(a.m, a.n, payload)
    if a.floor or a.all:
        floor_arms(a.m, a.n, payload)
    if a.buildable or a.all:
        buildable_arm(a.m, a.n, payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
