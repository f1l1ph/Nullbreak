#!/usr/bin/env python3
"""Q-75 -- biaxial strain-engineered Ir (the "Ir/Si heterofilm" hypothesis).

HYPOTHESIS UNDER TEST
---------------------
Epitaxial Ir sustains biaxial strain; strain shifts the band structure, hence
the Drude parameters (omega_p, gamma) and the interband oscillator positions,
hence eps(i xi).  If the strained eps(i xi) is stronger than bulk Ir's over
the band that carries the T1 floor, the N8 record supply deepens.
Drops the standing assumption "material properties are intrinsic, strain-free
bulk values".

GATE (pre-registered, TASK_QUEUE Q-75): FIRES at >= +0.10 orders vs the frozen
record u* = 1.4559003e7 J/m^3 = 12.6356 orders.  Below that the hypothesis is
falsified.  Signed number reported either way.

WHAT IS MEASURED VS CONSTRUCTED
-------------------------------
MEASURED (literature, cited in the report):
  * Ir single-crystal elastic constants C11/C12/C44 -- MacFarlane, Rayne &
    Jones, Phys. Lett. 20, 234 (1966).  These fix the biaxial-strain ->
    volume-strain map and the biaxial moduli exactly.
  * Ir bulk modulus B0 = 339(3) GPa, B' = 5.3(1) -- Monteseguro et al.,
    Sci. Rep. 9, 8940 (2019) (DAC to 140 GPa); 360/6.0 -- Anzellini et al.
  * Ir and substrate lattice parameters (a_Ir = 3.8390 A, a_Si = 5.43095 A,
    a_SrTiO3 = 3.905 A, a_MgO = 4.2117 A) -- standard crystallographic values.
  * Ir/Si INTERFACE CHEMISTRY: Ir on Si reacts to IrSi / IrSi3 rather than
    growing as strained elemental Ir (Chemical reaction and Schottky-barrier
    formation at the Ir/Si interface, Phys. Rev. B 35, 9073 (1987);
    IrSi3 epitaxy on Si(111)/(001), Inorg. Mater. 39, 447 (2003)).
  * The unstrained Ir eps(i xi) itself -- scripts/t1_ir_eps_ixi.py (Schmitt
    2022 + Hass 1967 + Windt 1988 + Henke 1993, KK).  BYTE-UNTOUCHED here:
    this module imports IR_WP/IR_G/IR_C/IR_W from t1_floor_volumetric and
    only ever applies multiplicative strain factors on top of them.

CONSTRUCTED / GAP-FILLED (bracketed, never quoted as data):
  * The strain-optical coupling of Ir.  NO measured piezo-optical,
    strain-optical or pressure-optical coefficient for iridium exists (lit
    audit, this task).  The coupling is therefore constructed as Grueneisen
    exponents on the fitted model's own channels:
        omega_p  -> omega_p  * r^Omega_p
        gamma_D  -> gamma_D  * r^(-Omega_g)
        omega_j  -> omega_j  * r^gamma_ib        (j = 1..4 oscillators)
      with r = V0/V the volume compression ratio.
    NOMINAL values are the standard tight-binding / free-electron scalings:
        gamma_ib = 5/3   (Harrison d-band scaling V_ddsigma ~ d^-5 =>
                          bandwidth W ~ V^-5/3; Harrison, "Electronic
                          Structure and the Properties of Solids", 1980)
        Omega_p  = 4/3   (omega_p^2 ~ n/m*, n ~ V^-1, m* ~ 1/W ~ V^5/3)
        Omega_g  = 0     (damping; the floor's elasticity in gamma_D is
                          -0.009, i.e. this channel is not load-bearing --
                          measured by --elasticity)
    BRACKET carried to gamma_ib, Omega_p in [2/3, 3] -- 3 is ~2x the d-band
    scaling and larger than any interband Grueneisen parameter reported for
    a metal.
  * The isotropic (trace) reduction of a biaxial strain.  Biaxial strain
    makes eps uniaxially anisotropic; only the volumetric part is modelled.
    Documented approximation, see report Sec. 5.

THE F-SUM RULE IS THE BOUND
---------------------------
For a Drude+Lorentz representation, S = omega_p^2 + sum_j C_j omega_j^2 is
exactly the total oscillator strength = n_e e^2 / (eps0 m_e), n_e = Z/V.
Strain conserves electrons, so S(r) = S_0 * r EXACTLY -- a rigorous
constraint, not a modelling choice.  Two arms are carried:
  SR   -- sum rule enforced (eps-1 renormalised so S(r) = r S_0).  Physical.
  FREE -- constraint dropped (oscillators dilate at fixed C_j, which CREATES
          electrons).  Unphysical; carried only as a generosity ceiling and
          labelled as f-sum-violating everywhere it appears.

SECOND, INDEPENDENT CHANNEL: THE TEMPLATE COSTS PERIOD
------------------------------------------------------
Strain has to be imposed by a substrate, and in a periodic supply stack the
substrate is inside the cell.  Any template with eps <= eps_Ir pointwise is
priced by the Q-70 ceiling argument (a coat of Ir ITSELF already loses,
because t* prices the last nm of period).  A concrete Si-template row is
computed here.

F1-F4: static T = 0 equilibrium Casimir only.  No sampling time, no QI
quantity, no energy extraction, no thrust.  The 12.6356 record and its
+-0.1411 band are read-only inputs.

Usage:
    python scripts/t1_strained_ir_floor.py --check        # pin battery
    python scripts/t1_strained_ir_floor.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from t1_floor_volumetric import (                                # noqa: E402
    IR_C, IR_G, IR_W, IR_WP, NM, VAC, e_add, eps_ir,
    lifshitz_twosided_gap, t_star, u_of)
from lifshitz_ref import eps_si                                  # noqa: E402

HBAR_EVS = 6.582119569e-16
EV = 1.0 / HBAR_EVS                       # rad/s per eV

# --- frozen record (read-only) --------------------------------------------
S_REC_NM, T_REC_NM = 0.7, 0.5203
U_REC = 1.4559003e7                       # J/m^3
ORDERS_REC = 12.6356                      # STATE.md, frozen
GATE_ORDERS = 0.10                        # pre-registered

OUT_JSON = ROOT / "data" / "artifacts" / "q75" / "strained_ir_floor.json"

# =========================================================================
# MEASURED elastic data (MacFarlane, Rayne & Jones 1966), GPa
# =========================================================================
C11, C12, C44 = 596.0, 252.0, 270.0
B_VOIGT = (C11 + 2 * C12) / 3.0           # 366.7 GPa (cf. DAC 339-360)
B_DAC = (339.0, 360.0)                    # Monteseguro 2019 / Anzellini

# biaxial strain -> volume strain, dV/V = K_bi * eps_par
#   (001): eps_zz = -2 C12/C11 eps_par
#   (111): eps_zz = -2 (C11 + 2C12 - 2C44)/(C11 + 2C12 + 4C44) eps_par
K_BI_001 = 2.0 - 2.0 * C12 / C11
_num111 = C11 + 2 * C12 - 2 * C44
_den111 = C11 + 2 * C12 + 4 * C44
K_BI_111 = 2.0 - 2.0 * _num111 / _den111
# biaxial (in-plane) moduli, sigma_par = Y_bi * eps_par
Y_BI_001 = C11 + C12 - 2 * C12 ** 2 / C11
Y_BI_111 = 6 * C44 * (C11 + 2 * C12) / _den111
K_BI = K_BI_111                           # (111) -- the larger, generous one

# =========================================================================
# MEASURED lattice parameters (A) and the substrate palette
# =========================================================================
A_IR = 3.8390
SUBSTRATES = [
    # label, a_sub (A), epitaxial relation, effective in-plane sub spacing
    ("Si(001), Ir 45deg-rotated", 5.43095, "Ir[110]||Si[100]",
     5.43095 / np.sqrt(2.0)),
    ("SrTiO3(001) cube-on-cube", 3.905, "Ir[100]||STO[100]", 3.905),
    ("MgO(001) cube-on-cube", 4.2117, "Ir[100]||MgO[100]", 4.2117),
    ("MgO(001), Ir 45deg-rotated", 4.2117, "Ir[110]||MgO[100]",
     4.2117 / np.sqrt(2.0)),
]

# strain brackets (fraction, in-plane biaxial; + = tensile)
EPS_REALISTIC = 0.02        # any demonstrated coherent metal-on-oxide epitaxy
EPS_EXTREME = 0.05          # ~2.5x beyond; ~2/3 of Ir's ideal-strength scale

# Grueneisen brackets (CONSTRUCTED)
GR_IB_NOM, OM_P_NOM, OM_G_NOM = 5.0 / 3.0, 4.0 / 3.0, 0.0
GR_BRACKET = (2.0 / 3.0, 3.0)

# =========================================================================
# strained eps(i xi) -- a WRAPPER on the untouched unstrained constants
# =========================================================================
S0_TOTAL = IR_WP ** 2 + sum(c * w ** 2 for c, w in zip(IR_C, IR_W))


def vol_ratio(eps_par, k_bi=K_BI):
    """r = V0/V from in-plane biaxial strain (r > 1 = compressed)."""
    return 1.0 / (1.0 + k_bi * eps_par)


def strength_total(r, om_p=OM_P_NOM, gr_ib=GR_IB_NOM):
    """S(r) of the FREE (unconstrained) strained model."""
    return (IR_WP ** 2 * r ** (2 * om_p)
            + sum(c * (w * r ** gr_ib) ** 2 for c, w in zip(IR_C, IR_W)))


def eps_strained(r, om_p=OM_P_NOM, gr_ib=GR_IB_NOM, om_g=OM_G_NOM,
                 sum_rule=True):
    """Strained Ir eps(i xi).  r = V0/V.  r = 1 returns eps_ir bit-for-bit.

    sum_rule=True renormalises (eps - 1) so the total oscillator strength
    scales EXACTLY as r (electron conservation).  sum_rule=False is the
    f-sum-VIOLATING generosity arm.
    """
    wp2 = IR_WP ** 2 * r ** (2 * om_p)
    g = IR_G * r ** (-om_g)
    W = tuple(w * r ** gr_ib for w in IR_W)
    f = (r * S0_TOTAL / strength_total(r, om_p, gr_ib)) if sum_rule else 1.0

    def eps(xi):
        xi = np.asarray(xi, dtype=float)
        out = 1 + wp2 / (xi * (xi + g))
        for c, w in zip(IR_C, W):
            out = out + c / (1 + (xi / w) ** 2)
        # r = 1 must be the exact identity -- keep the expression tree of
        # t1_floor_volumetric.eps_ir when there is nothing to renormalise.
        return out if f == 1.0 else 1.0 + f * (out - 1.0)
    return eps


def eps_dilated(lam, amp=1.0):
    """Model-free operators used by the bound: eps -> 1 + amp*(eps_0(i xi/lam) - 1).

    A uniform spectral dilation by lam multiplies the total strength by
    lam^2; combined with amp it is lam^2*amp.  Setting lam = r^gamma and
    amp = r^(1-2 gamma) reproduces the sum-rule-consistent strained set for
    any single Grueneisen exponent gamma, with NO reference to the internal
    Drude/oscillator split."""
    def eps(xi):
        xi = np.asarray(xi, dtype=float)
        return 1.0 + amp * (eps_ir(xi / lam) - 1.0)
    return eps


# =========================================================================
# floor evaluation on the frozen record path
# =========================================================================
def u_arm(eps_plate, t_nm=T_REC_NM, m=24, n=64):
    """u(s*, t) on the record path (N3 SRM + N3b maximin tunneling).

    The SRM shift and the junction model are held at the RECORD (unstrained)
    parameterisation, so the reported delta is purely the plate-eps channel.
    That freeze is GENEROUS to the strained arm: both corrections are
    |E|-reducing and both get stronger with a larger omega_p (pin P8)."""
    return u_of(S_REC_NM, t_nm, eps_plate=eps_plate, tun="worst", srm=True,
                m=m, n=n)[0]


def d_orders(u):
    return float(np.log10(u / U_REC))


def best_t(eps_plate, m=24, n=64):
    """t* re-optimised for the strained material (generous to the arm)."""
    t, u = t_star(S_REC_NM, 0.25, 1.2, eps_plate=eps_plate, tun="worst",
                  srm=True, m=m, n=n)
    return float(t), float(u)


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol, note=""):
        nonlocal ok
        dev = abs(a / b - 1.0) if b != 0 else abs(a - b)
        good = bool(dev <= rtol)
        ok = ok and good
        if verbose:
            print(f"  [{'PASS' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e} (dev {dev:.2e}, tol {rtol:.0e}) {note}")
        return good

    def flag(name, good, note=""):
        nonlocal ok
        ok = ok and bool(good)
        if verbose:
            print(f"  [{'PASS' if good else 'FAIL'}] {name} {note}")

    print("=== Q-75 pin battery ===")

    # P0 -- record reproduction on the frozen path
    gate("P0 u_record (N8/Q-37 path)", u_arm(None), U_REC, 1e-6)

    # P1 -- zero strain is the identity, bit-for-bit, in BOTH arms
    xg = np.geomspace(1e13, 1e19, 400)
    base = np.asarray(eps_ir(xg), float)
    for sr in (True, False):
        v = np.asarray(eps_strained(1.0, sum_rule=sr)(xg), float)
        flag(f"P1 eps_strained(r=1, sum_rule={sr}) == eps_ir bitwise",
             np.array_equal(v, base))
    flag("P1b eps_dilated(1,1) == eps_ir bitwise",
         np.array_equal(np.asarray(eps_dilated(1.0, 1.0)(xg), float), base))

    # P2 -- f-sum bookkeeping
    for e_par in (-0.05, -0.02, 0.02, 0.05):
        r = vol_ratio(e_par)
        f = r * S0_TOTAL / strength_total(r)
        s_sr = f * strength_total(r)
        gate(f"P2 SR total strength / S0 at eps_par={e_par:+.0%}",
             s_sr / S0_TOTAL, r, 1e-12, "(= r exactly)")
    r = vol_ratio(-0.05)
    ratio_free = strength_total(r) / (r * S0_TOTAL)
    flag("P2b FREE arm over-creates strength (documented f-sum violation)",
         ratio_free > 1.0, f"(x{ratio_free:.4f} at eps_par=-5%)")

    # P2c -- the model's own total strength, as an eV plasma frequency
    if verbose:
        print(f"       S0^(1/2) = {np.sqrt(S0_TOTAL) * HBAR_EVS:.2f} eV "
              f"(fit's total oscillator strength; the fit deliberately stops "
              f"at the deep core, cf. Ir audit V2)")

    # P3 -- eps(i xi) is a physical response on every arm
    for lab, e in (("nominal -5%", eps_strained(vol_ratio(-0.05))),
                   ("nominal +5%", eps_strained(vol_ratio(0.05))),
                   ("corner gr=3 -5% FREE",
                    eps_strained(vol_ratio(-0.05), 3.0, 3.0,
                                 sum_rule=False))):
        v = np.asarray(e(xg), float)
        flag(f"P3 {lab}: real, >=1, monotone down, ->1",
             bool(np.all(np.isfinite(v)) and np.all(v >= 1.0 - 1e-12)
                  and np.all(np.diff(v) <= 1e-12)
                  and np.asarray(e(np.array([1e20])), float)[0] < 1.05))

    # P4 -- elastic algebra from the MEASURED Cij
    gate("P4 K_bi(001) = 2(1 - C12/C11)", K_BI_001,
         2.0 * (1.0 - C12 / C11), 1e-12)
    gate("P4 K_bi(111)", K_BI_111, 2.0 - 2.0 * _num111 / _den111, 1e-12)
    flag("P4b (111) volume response exceeds (001)",
         K_BI_111 > K_BI_001,
         f"({K_BI_111:.4f} vs {K_BI_001:.4f}; the generous one is used)")
    gate("P4c Voigt bulk modulus vs DAC bracket midpoint", B_VOIGT,
         0.5 * sum(B_DAC), 0.06, "(Monteseguro/Anzellini)")

    # P5 -- the hypothesis's own substrate is lattice-MATCHED
    mm = [(lab, (a_eff - A_IR) / A_IR) for lab, _, _, a_eff in SUBSTRATES]
    si = dict(mm)["Si(001), Ir 45deg-rotated"]
    flag("P5 Ir/Si(001) 45deg mismatch is sub-0.1%", abs(si) < 1e-3,
         f"({si * 100:+.3f} %  <- the Q-75 hypothesis's own heterofilm)")

    # P6 -- the ordering tool the bound relies on: |E| monotone in eps
    u0 = u_arm(None)
    for a in (1.02, 1.10, 0.98, 0.90):
        u = u_arm(eps_dilated(1.0, a))
        flag(f"P6 u monotone in eps: amp={a:.2f}",
             (u > u0) == (a > 1.0), f"(u/u0 = {u / u0:.6f})")

    # P7 -- Delta orders is log-linear in r over the bracket (validates the
    #       elasticity-based bound and the corner-sup argument)
    lam = 1.0
    pts = [(np.log10(rr), d_orders(u_arm(eps_dilated(rr ** GR_IB_NOM,
                                                     rr ** (1 - 2 * GR_IB_NOM)))))
           for rr in (0.95, 0.98, 1.02, 1.05)]
    x = np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts])
    slope = float(np.polyfit(x, y, 1)[0])
    resid = float(np.max(np.abs(y - np.polyval(np.polyfit(x, y, 1), x))))
    flag("P7 Delta orders log-linear in r (max resid < 2e-3)", resid < 2e-3,
         f"(slope {slope:+.4f} orders per decade of r, resid {resid:.1e})")
    del lam

    # P8 -- freezing the SRM/tunneling corrections at the record
    #       parameterisation is GENEROUS (they would take |E| DOWN)
    import t1_floor_volumetric as fv
    r5 = vol_ratio(-0.05)
    wp_s = IR_WP * r5 ** OM_P_NOM
    keep = fv.IR_WP
    u_frozen = u_arm(eps_strained(r5))
    try:
        fv.IR_WP = wp_s
        fv.GAMMA_T_BRACKET = {k: v for k, v in fv.GAMMA_T_BRACKET.items()}
        u_live = u_arm(eps_strained(r5))
    finally:
        fv.IR_WP = keep
    flag("P8 letting the junction feel the strained omega_p LOWERS u",
         u_live <= u_frozen,
         f"(u_live/u_frozen = {u_live / u_frozen:.6f}; frozen arm is the "
         f"generous one)")

    print(f"=== pin battery: {'ALL PASS' if ok else 'FAILURES'} ===")
    return ok


# =========================================================================
# elasticities -- what the floor actually responds to
# =========================================================================
def elasticity(json_out=None):
    print("\n=== floor elasticities  d log10(u) / d log10(parameter) ===")
    u0 = u_arm(None)
    d = 0.02
    rows = []

    def one(lab, eps):
        u = u_arm(eps)
        e = float(np.log10(u / u0) / np.log10(1 + d))
        rows.append(dict(channel=lab, elasticity=e))
        print(f"  {lab:<34} {e:+8.4f}")
        return e

    def mk(fwp=1.0, fg=1.0, fw=1.0, fc=1.0):
        wp, g = IR_WP * fwp, IR_G * fg
        W = tuple(w * fw for w in IR_W)
        C = tuple(c * fc for c in IR_C)

        def eps(xi):
            xi = np.asarray(xi, float)
            out = 1 + wp ** 2 / (xi * (xi + g))
            for c, w in zip(C, W):
                out = out + c / (1 + (xi / w) ** 2)
            return out
        return eps

    e_wp = one("omega_p", mk(fwp=1 + d))
    e_g = one("gamma_D (damping)", mk(fg=1 + d))
    e_wj = one("omega_j (oscillator positions)", mk(fw=1 + d))
    e_cj = one("C_j (oscillator amplitudes)", mk(fc=1 + d))
    e_amp = one("uniform amplitude a on eps-1", eps_dilated(1.0, 1 + d))
    e_dil = one("uniform spectral dilation lam", eps_dilated(1 + d, 1.0))

    print("\n  Sum-rule-consistent strain moves lam = r^gamma and")
    print("  a = r^(1-2 gamma) together, so")
    print("     d(orders)/d log10(r) = E_amp + gamma (E_dil - 2 E_amp)")
    for gr in (2 / 3, GR_IB_NOM, 2.0, 3.0):
        c = e_amp + gr * (e_dil - 2 * e_amp)
        print(f"     gamma = {gr:4.2f}  ->  coefficient {c:+7.4f} "
              f"orders per decade of r")
    print("  NOTE the sign: at any gamma > E_amp/(2 E_amp - E_dil) = "
          f"{e_amp / (2 * e_amp - e_dil):.2f} the coefficient is NEGATIVE, i.e.")
    print("  sum-rule-consistent COMPRESSION makes the floor WORSE and")
    print("  TENSION makes it (very slightly) better -- moving fixed spectral")
    print("  weight DOWN in frequency raises eps(i xi) for xi above the")
    print("  oscillator.  Both directions are swept below regardless.")

    if json_out is not None:
        json_out["elasticities"] = dict(
            rows=rows, omega_p=e_wp, gamma_D=e_g, omega_j=e_wj, C_j=e_cj,
            amp=e_amp, dilation=e_dil, u_ref=u0)
    return dict(amp=e_amp, dil=e_dil)


# =========================================================================
# substrate palette / achievable strain
# =========================================================================
def strain_range(json_out=None):
    print("\n=== achievable biaxial strain for epitaxial Ir ===")
    print(f"  a_Ir = {A_IR:.4f} A (fcc).  eps_par = (a_sub,eff - a_Ir)/a_Ir")
    rows = []
    for lab, a_sub, rel, a_eff in SUBSTRATES:
        e = (a_eff - A_IR) / A_IR
        rows.append(dict(substrate=lab, a_sub_A=a_sub, relation=rel,
                         a_eff_A=a_eff, eps_par=e))
        print(f"  {lab:<32} a_eff {a_eff:7.4f} A   eps_par {e * 100:+7.3f} %"
              f"   [{rel}]")
    print("\n  * Si(001) with the 45deg-rotated relation is lattice-MATCHED to")
    print("    Ir to 3e-4.  The heterofilm named in the hypothesis therefore")
    print("    supplies essentially ZERO strain even in the ideal case.")
    print("  * And it is chemically unavailable: Ir on Si reacts to IrSi /")
    print("    IrSi3 (PRB 35, 9073 (1987); Inorg. Mater. 39, 447 (2003)), so a")
    print("    0.52 nm (2.3 ML) elemental Ir film on Si is not a stable object.")
    print(f"  * Best strained option in the palette: SrTiO3 at "
          f"{(3.905 - A_IR) / A_IR * 100:+.2f} % (the Ir/SrTiO3/Si(001)")
    print("    template used for diamond heteroepitaxy).")
    print(f"\n  Elastic cost of strain (measured Cij, MacFarlane 1966):")
    print(f"    biaxial modulus Y(001) = {Y_BI_001:.0f} GPa, "
          f"Y(111) = {Y_BI_111:.0f} GPa")
    for e in (EPS_REALISTIC, EPS_EXTREME):
        print(f"    |eps_par| = {e * 100:.0f} %  ->  sigma = "
              f"{Y_BI_111 * e:.1f} GPa biaxial "
              f"({Y_BI_111 * e / B_VOIGT:.2f} x the bulk modulus)")
    print(f"  dV/V = {K_BI:.4f} * eps_par   [(111) biaxial, measured Cij]")
    print(f"  Film thickness is NOT the limit: at t* = {T_REC_NM} nm "
          f"(2.3 ML) the")
    print("  Matthews-Blakeslee critical thickness exceeds the film for any")
    print("  mismatch in this range -- the limits are the substrate palette")
    print("  and the material's strength, not dislocation nucleation.")
    if json_out is not None:
        json_out["strain_range"] = dict(
            substrates=rows, K_bi_111=K_BI_111, K_bi_001=K_BI_001,
            Y_bi_111_GPa=Y_BI_111, Y_bi_001_GPa=Y_BI_001,
            eps_realistic=EPS_REALISTIC, eps_extreme=EPS_EXTREME)
    return rows


# =========================================================================
# floor ladder + bound
# =========================================================================
LADDER = (-0.05, -0.03, -0.02, -0.01, -0.005, 0.0,
          0.005, 0.01, 0.02, 0.03, 0.05)


def floor(json_out=None, m=24, n=64, reopt=True):
    print("\n=== floor vs strain, record path (s = 0.7 nm, t* = 0.5203 nm) ===")
    u0 = u_arm(None, m=m, n=n)
    print(f"  baseline u0 = {u0:.7e} J/m^3  ({ORDERS_REC:.4f} orders)")

    rows = []
    print(f"\n{'eps_par':>8} {'dV/V':>8} {'r=V0/V':>8} "
          f"{'u/u0 (SR)':>11} {'d orders SR':>12} "
          f"{'u/u0 (FREE*)':>13} {'d orders FREE*':>15}")
    for e_par in LADDER:
        r = vol_ratio(e_par)
        u_sr = u_arm(eps_strained(r), m=m, n=n)
        u_fr = u_arm(eps_strained(r, sum_rule=False), m=m, n=n)
        row = dict(eps_par=e_par, dV_over_V=K_BI * e_par, r=r,
                   u_sr=u_sr, d_orders_sr=d_orders(u_sr),
                   u_free=u_fr, d_orders_free=d_orders(u_fr))
        rows.append(row)
        print(f"{e_par * 100:+7.2f}% {K_BI * e_par * 100:+7.2f}% {r:8.5f} "
              f"{u_sr / u0:11.6f} {row['d_orders_sr']:+12.5f} "
              f"{u_fr / u0:13.6f} {row['d_orders_free']:+15.5f}")
    print("  * FREE = f-sum-rule-VIOLATING generosity arm (creates electrons);")
    print("    it is NOT a physical prediction, only a ceiling.")
    print("  nominal exponents: gamma_ib = 5/3, Omega_p = 4/3, Omega_g = 0")

    # ---- the two substrates that actually exist --------------------------
    print("\n  named substrates (nominal exponents, SR arm):")
    named = []
    for lab, _a, _rel, a_eff in SUBSTRATES[:2]:
        e_par = (a_eff - A_IR) / A_IR
        r = vol_ratio(e_par)
        u = u_arm(eps_strained(r), m=m, n=n)
        named.append(dict(substrate=lab, eps_par=e_par, r=r, u=u,
                          d_orders=d_orders(u)))
        print(f"    {lab:<32} eps_par {e_par * 100:+6.3f} %  -> "
              f"{d_orders(u):+.6f} orders")

    # ---- corner sup over the whole reachable set -------------------------
    print("\n=== corner supremum over the strain-reachable set ===")
    print("  |E| is monotone in eps pointwise (pin P6) and Delta orders is")
    print("  log-linear in r (pin P7), so the sup over each box is attained")
    print("  at a corner; every corner is evaluated explicitly.")
    corners = []
    for eps_lab, e_max in (("realistic |eps|<=2%", EPS_REALISTIC),
                           ("extreme   |eps|<=5%", EPS_EXTREME)):
        for sr in (True, False):
            best = None
            for e_par in (-e_max, e_max):
                r = vol_ratio(e_par)
                for gr in GR_BRACKET:
                    for op in GR_BRACKET:
                        u = u_arm(eps_strained(r, op, gr, sum_rule=sr),
                                  m=m, n=n)
                        cand = dict(strain_set=eps_lab, sum_rule=sr,
                                    eps_par=e_par, gamma_ib=gr, Omega_p=op,
                                    u=u, d_orders=d_orders(u))
                        if best is None or cand["d_orders"] > best["d_orders"]:
                            best = cand
            corners.append(best)
            tag = "SR (physical)" if sr else "FREE* (f-sum-violating)"
            print(f"  {eps_lab:<20} {tag:<24} sup = "
                  f"{best['d_orders']:+.5f} orders  "
                  f"@ eps_par {best['eps_par'] * 100:+.0f}%, "
                  f"gamma_ib {best['gamma_ib']:.2f}, "
                  f"Omega_p {best['Omega_p']:.2f}")

    # ---- t* re-optimisation on the best corner (generous) ---------------
    reopt_row = None
    if reopt:
        top = max(corners, key=lambda c: c["d_orders"])
        eps_top = eps_strained(vol_ratio(top["eps_par"]), top["Omega_p"],
                               top["gamma_ib"], sum_rule=top["sum_rule"])
        t_opt, u_opt = best_t(eps_top, m=m, n=n)
        reopt_row = dict(base_corner=top, t_star_nm=t_opt, u=u_opt,
                         d_orders=d_orders(u_opt))
        print(f"\n  t* re-optimised on the best corner: t* = {t_opt:.4f} nm "
              f"(record {T_REC_NM}) -> {d_orders(u_opt):+.5f} orders")
        t_b, u_b = best_t(None, m=m, n=n)
        print(f"  (control: t* re-optimised on UNSTRAINED Ir = {t_b:.4f} nm, "
              f"{d_orders(u_b):+.5f} orders -- the t*-search residual)")
        reopt_row["baseline_t_star_nm"] = float(t_b)
        reopt_row["baseline_d_orders"] = d_orders(u_b)
        reopt_row["d_orders_net"] = d_orders(u_opt) - d_orders(u_b)
        print(f"  net of that residual: "
              f"{reopt_row['d_orders_net']:+.5f} orders")

    if json_out is not None:
        json_out["floor"] = dict(u0=u0, ladder=rows, named=named,
                                 corners=corners, reopt=reopt_row)
    return rows, corners, reopt_row


# =========================================================================
# inversion: how big would the coupling have to be?
# =========================================================================
def inversion(el, json_out=None):
    print("\n=== inversion: what would it take to fire the gate? ===")
    e_amp, e_dil = el["amp"], el["dil"]
    slope = e_dil - 2 * e_amp          # d(coefficient)/d(gamma_ib)
    gr_cross = -e_amp / slope
    print(f"  Sum-rule-consistent coefficient c(gamma) = {e_amp:+.4f} "
          f"{slope:+.4f} * gamma   [orders per decade of r]")
    print(f"  c changes sign at gamma = {gr_cross:.3f}: below it compression")
    print("  helps, above it tension helps.  The nominal d-band value 5/3 =")
    print(f"  1.667 sits almost exactly on that zero -- the f-sum rule very")
    print("  nearly cancels the strain response of eps(i xi) identically.")
    out = []
    for e_par, lab in ((EPS_REALISTIC, "realistic 2%"),
                       (EPS_EXTREME, "extreme 5%")):
        lr = abs(np.log10(vol_ratio(e_par)))
        need = GATE_ORDERS / lr
        gr_hi = (need - e_amp) / slope          # c(gamma) = -need (tension)
        gr_lo = (-need - e_amp) / slope         # c(gamma) = +need (compress.)
        out.append(dict(eps_par=e_par, label=lab, log10_r=lr,
                        coeff_needed=need, gamma_ib_tensile=float(gr_hi),
                        gamma_ib_compressive=float(gr_lo)))
        print(f"\n  at |eps_par| = {e_par * 100:.0f} %  "
              f"(|log10 r| = {lr:.5f}):")
        print(f"     need |c| >= {need:.2f} orders per decade of r")
        print(f"     => gamma_ib >= {gr_hi:.2f} (tensile branch)  or  "
              f"gamma_ib <= {gr_lo:.2f} (compressive branch)")
    print("\n  Reference values: Harrison d-band scaling 5/3 = 1.67;")
    print("  free-electron sp scaling 2/3; the generous bracket ceiling")
    print("  used in the corner sup is 3.  No interband Grueneisen parameter")
    print("  of order 6-10 has ever been reported for a metal -- it would")
    print("  mean the 5d bandwidth changing by a factor comparable to itself")
    print("  under a few per cent of strain.")
    if json_out is not None:
        json_out["inversion"] = out
    return out


# =========================================================================
# second channel: the template costs period
# =========================================================================
def template(json_out=None, m=24, n=64):
    print("\n=== second channel: the strain TEMPLATE costs period ===")
    print("  A strained film needs a substrate, and in a periodic supply")
    print("  stack the substrate lives inside the cell.  Geometry priced:")
    print("  [ Ir(t*) | Si(t_sub) | Ir(t*) ] | vac(s) , period = "
          "2 t* + t_sub + s.")
    u0 = u_arm(None, m=m, n=n)
    rows = []

    def e_add_tpl(t_sub_nm, t_nm=T_REC_NM, eps_sub=eps_si):
        film = [(eps_ir, t_nm * NM), (eps_sub, t_sub_nm * NM),
                (eps_ir, t_nm * NM)]
        lower = []
        for _ in range(m):
            lower += film + [(VAC, S_REC_NM * NM)]
        return lifshitz_twosided_gap(S_REC_NM * NM, VAC, film, VAC,
                                     lower, eps_ir, n_xi=n, n_k=n)

    print(f"\n{'template':<34} {'period nm':>10} {'u/u0':>9} {'d orders':>10}")
    for lab, eps_sub, ts in (("Si template", eps_si, (0.5, 1.0, 2.0, 3.0)),
                             ("CEILING: Ir template", eps_ir, (0.5, 2.0))):
        for t_sub in ts:
            e = e_add_tpl(t_sub, eps_sub=eps_sub)
            per = 2 * T_REC_NM + t_sub + S_REC_NM
            u = abs(e) / (per * NM)
            rows.append(dict(template=lab, t_sub_nm=t_sub, period_nm=per,
                             u=u, u_ratio=u / u0, d_orders=float(
                                 np.log10(u / u0))))
            print(f"{lab + f' {t_sub:g} nm':<34} {per:10.3f} {u / u0:9.5f} "
                  f"{np.log10(u / u0):+10.5f}")
    print("\n  Every template row is strongly negative, and the Ir-template")
    print("  row is a model-free CEILING on the whole family (any template")
    print("  with eps <= eps_Ir pointwise loses at least as much -- Q-70 P7).")
    print("  This channel is INDEPENDENT of the eps channel: even if strain")
    print("  helped the material, the thing that imposes it does not fit in")
    print("  the cell.")
    worst = max(r["d_orders"] for r in rows)
    if json_out is not None:
        json_out["template"] = dict(rows=rows, best_d_orders=worst)
    return rows


# =========================================================================
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--elasticity", action="store_true")
    ap.add_argument("--strain", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--template", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--fast", action="store_true",
                    help="skip the t* re-optimisation (slowest step)")
    ap.add_argument("--m", type=int, default=24)
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not any((a.check, a.elasticity, a.strain, a.floor, a.template, a.all)):
        a.all = True

    out = {"spec": "Q-75 biaxial strain-engineered Ir/Si heterofilm",
           "work_date": "2026-08-29",
           "record": {"s_nm": S_REC_NM, "t_nm": T_REC_NM, "u_J_m3": U_REC,
                      "orders": ORDERS_REC},
           "gate_orders": GATE_ORDERS,
           "provenance": {
               "eps_ir_unstrained": "MEASURED -- t1_ir_eps_ixi.py spine A "
                                    "(Schmitt 2022/Hass 1967/Windt 1988/"
                                    "Henke 1993), imported byte-untouched",
               "elastic_constants": "MEASURED -- MacFarlane, Rayne & Jones, "
                                    "Phys. Lett. 20, 234 (1966)",
               "bulk_modulus_DAC": "MEASURED -- Monteseguro 2019 339(3) GPa, "
                                   "Anzellini 360 GPa",
               "lattice_parameters": "MEASURED -- standard crystallographic",
               "ir_si_interface": "MEASURED -- PRB 35, 9073 (1987) silicide "
                                  "formation; Inorg. Mater. 39, 447 (2003)",
               "strain_optical_coupling": "CONSTRUCTED -- no measured piezo-"
                                          "optical/pressure-optical datum for "
                                          "Ir exists; Grueneisen exponents "
                                          "from Harrison d-band scaling "
                                          "(5/3) and free-electron scaling, "
                                          "bracketed to [2/3, 3]",
               "f_sum_rule": "RIGOROUS -- S(r) = r S_0 (electron count "
                             "conserved); enforced in the SR arm"}}

    rc = 0
    if a.check or a.all:
        out["check_pass"] = check()
        if not out["check_pass"]:
            print("refusing to report numbers")
            return 1
    el = None
    if a.elasticity or a.all or a.floor:
        el = elasticity(out)
    if a.strain or a.all:
        strain_range(out)
    if a.floor or a.all:
        rows, corners, reopt = floor(out, a.m, a.n, reopt=not a.fast)
        inversion(el, out)
        sup_phys = max(c["d_orders"] for c in corners if c["sum_rule"])
        sup_any = max(c["d_orders"] for c in corners)
        if reopt:
            sup_any = max(sup_any, reopt["d_orders"])
        out["sup_physical_d_orders"] = sup_phys
        out["sup_including_fsum_violating_d_orders"] = sup_any
        out["gate_fires"] = bool(sup_phys >= GATE_ORDERS)
        out["gate_fires_even_unphysical"] = bool(sup_any >= GATE_ORDERS)
    if a.template or a.all:
        template(out, a.m, a.n)

    if a.floor or a.all:
        print("\n" + "=" * 70)
        print(f"GATE (pre-registered: FIRES at >= +{GATE_ORDERS:.2f} orders "
              f"vs the {ORDERS_REC} record)")
        print(f"  sup over the PHYSICAL (f-sum-consistent) strain-reachable "
              f"set : {out['sup_physical_d_orders']:+.5f} orders")
        print(f"  sup including the f-sum-VIOLATING generosity arm         "
              f"     : {out['sup_including_fsum_violating_d_orders']:+.5f} "
              f"orders")
        verdict = ("FIRES" if out["gate_fires"]
                   else "DOES NOT FIRE -- hypothesis FALSIFIED")
        print(f"  VERDICT: gate {verdict}")
        print("  Independent second closure: the strain template costs more")
        print("  period than the eps channel could ever return (see above).")
        print("=" * 70)

    if a.json:
        OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
        OUT_JSON.write_text(json.dumps(out, indent=1, default=float) + "\n")
        print(f"\nartifact -> {OUT_JSON.relative_to(ROOT)}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
