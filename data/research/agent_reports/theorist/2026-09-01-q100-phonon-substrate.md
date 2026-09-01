---
tags: [t1, theorist, casimir, ir, substrate, phonon, debye, cryogenic, helium, neon, argon, lifshitz, q-100]
type: agent-report
date: 2026-09-01
task: Q-100 — phonon-engineered cryogenic substrate / embedding matrix
script: scripts/t1_q100_phonon_substrate.py (--check = 46 gates PASS, 7.2 s;
        --run --json = 26 s)
solver: scripts/lifshitz_multilayer.py — extended today with `eps_gap` (a
        non-vacuum gap medium) and `DebyeSubstrate` (ε(iξ; T) for a
        monatomic cryogenic solid); 5 new tests in foundry/tests/test_multilayer.py
artifact: data/artifacts/q100/{phonon_substrate.json, run.log, check.log}
anchors: Ir |E_flat(5 nm)| = 4.129250e-4 J/m² (reproduced 4.129282e-4, 7.7e-6 rel);
         Ir |E_flat(0.7 nm)| LOCAL = 2.77750e-2 J/m² (reproduced 2.777518e-2, 6.5e-6 rel);
         band median ξ = 7.58 eV (M-03 forensics via the Q-80 ruling);
         Q-82 §5 / Q-95 substrate reach (0.082 orders at < 5 nm; exp(−2κt) screening)
status: delivered — VERDICT NEGATIVE, falsifier does NOT fire, CLOSED
---

# Q-100 — Cryogenic phonon substrate / embedding matrix: NEGATIVE, CLOSED

## §0 Verdict

**The falsifier does NOT fire. CLOSED.** Gate: |Δ| > 0.05 orders at 0.7 nm.

| Channel | Best case at 0.7 nm | vs gate |
|---|---|---|
| **Acoustic-phonon channel** (the hypothesis) — physical Z* = 0 | **exactly 0** (bit-identical to vacuum, gate G8) | — |
| Phonon channel with an *unphysical* effective charge Z* = 1, any Θ_D 26–120 K, any T | +5.9e-6 orders | ×8500 short |
| Phonon channel at Z* = 3 (absurd) | +5.3e-5 orders | ×950 short |
| **Whole substrate** (electronic + phonon) below the t\* = 0.520 nm Ir film, resonance-anchored ε | Ar +0.0153, Ne +0.0086, He +0.0025–0.0033 | ×3.3 short |
| Whole substrate, f-sum-anchored ε (strict upper bracket) | Ar +0.0337, Ne +0.0168, He +0.0033–0.0044 | ×1.5 short |
| **Literal "embedded" reading** — the matrix fills the gap | **adverse**: liquid He −0.014, solid He −0.019, Ne −0.050, Ar −0.094 | wrong sign |

Three facts close it, and none depends on the Debye temperature:

1. **Symmetry: acoustic phonons in He, Ne, Ar carry no dipole.** These are
   monatomic, centrosymmetric lattices (hcp He, fcc Ne/Ar). The acoustic sum
   rule Σ_κ Z\*_κ = 0 with a single inequivalent atom forces the Born
   effective charge Z\* = 0 exactly (Pick, Cohen & Martin, PRB 1, 910 (1970)).
   One-phonon infrared activity is forbidden; the linear dielectric response
   of the lattice is identically zero. Whatever "acoustic phonon dispersion"
   the matrix has, it does not enter ε(iξ) at first order, at any T.
2. **Spectral placement: even a granted charge sits four decades below the
   Casimir band.** The Debye cutoff is ħω_D = 2.2 meV (He), 6.5 meV (Ne),
   7.9 meV (Ar); the Casimir integrand at 0.7 nm has its band-weighted median
   at 7.58 eV. On the imaginary axis χ_ph(iξ) ≈ Ω_p,ion²/ξ² there, and the
   ionic plasma frequency is suppressed by √(m_e/M) relative to an electronic
   one: Ω_p,ion(Z\* = 1) = 74 / 42 / 23 meV (He/Ne/Ar) ⇒ χ_ph(i·7.58 eV) =
   9e-5 / 3e-5 / 9e-6. Table §4.2 shows χ_ph at the median is *independent of
   Θ_D* to 3 s.f. over 26–120 K (the Θ_D dependence lives in χ_ph(0) =
   3Ω_p²/ω_D², three decades of ξ below where the energy is).
3. **Temperature is not a lever here.** The harmonic phonon susceptibility is
   occupation-independent; T enters only through the anharmonic linewidth
   Γ(T) = Γ₀(1 + 2n_B(ω_D/2)), which on the imaginary axis appears as Γξ in a
   denominator and can only *lower* ε (Herglotz). 4 K vs 300 K with Z\* = 1
   and Γ₀ = 0.05 ω_D moves the energy by 2e-8 orders (gate G10). Thermal
   conductivity κ_th(T) has no channel into the Lifshitz integrand at all
   (§2.4).

What *does* move (+0.003…+0.034 orders, Arm A) is the **electronic**
Clausius–Mossotti polarisability of the rare-gas solid (ε_static 1.06 / 1.25 /
1.70) leaking through the 2-atomic-layer Ir film (exp(−2κt\*) ≈ 0.48 at the
band centre — the substrate is *not* screened at t\*; it simply has nothing
to offer at 1–35 eV). That is a dielectric-substrate effect of the Q-82/Q-95
class, already bounded, and it is one-signed *down* against the record: every
Arm-A row is −0.064 to −0.096 orders below the Ir|Ir comparator the frozen
number already assumes, because the Ir substrate (Δ_baseline = +0.098 orders
over vacuum at t\*) is the best substrate and a rare-gas solid captures only
2–32 % of it (the Δ/Δ_baseline ratio the brief asked for).

For the N8 periodic Ir/vacuum cell the only way a matrix can enter at all is
by filling the gaps (Arm C), and that is adverse: E ∝ ε_m^{−1/2} in the PEC
limit, −0.5·log₁₀ε_m(i·7.58 eV) = −0.011 / −0.040 / −0.082 orders for
He/Ne/Ar, measured −0.014 / −0.050 / −0.094. Solid Ne exactly reaches the
0.05-order gate — *in the wrong direction*.

**Falsifier status: CLOSED (negative).** 12.6356 / ±0.1411 / 15.24 / u\* untouched. F1–F4 clean; every row attractive and under the PEC ceiling, no F3.

## §1 Brief corrections (recorded, not silently fixed)

1. **"vacuum baseline (4.129e-4 J/m²)" at 0.7 nm** — this is the fifth
   repetition of the same artefact (Q-80, Q-81, Q-90, Q-97 all pre-corrected
   it): 4.129250e-4 is the **5 nm** record; the 0.7 nm LOCAL comparator is
   **2.77750e-2 J/m²**. Both are reproduced here to < 1e-5 and both gaps are
   priced (§4).
2. **Θ_D ≈ 90–120 K "for solid He/Ne"** — measured values: **Ne 75 K, Ar
   92 K** (Kittel, ISSP 8th ed., Table 5.1); **hcp ⁴He ≈ 26 K** at the melting
   molar volume (≈ 20.9 cm³/mol; Gardner, Hoffer & Phillips, PRA 7, 1029
   (1973); Ahlers, PRA 2, 1505 (1970)), rising slowly with pressure. The brief's
   range is scanned anyway (26 / 75 / 92 / 120 K, §4.2) and the result is
   Θ_D-independent to 3 s.f., so nothing hinges on it.
3. **Solid He does not exist at 4 K without ≥ 25 bar** (hcp ⁴He needs ≳ 25 atm
   at any T). The zero-pressure 4 K matrix is *liquid* He (ε = 1.057). Both are
   priced; the difference is 0.001 orders.
4. **"Landau & Lifshitz, Fluid Mechanics §72"** — could not be verified as a
   Debye-model reference; Vol. 6 treats sound classically (Ch. VIII). The
   Debye model is Vol. 5 (Statistical Physics Part 1) §64–66. The Lifshitz
   formula with an intervening medium is Dzyaloshinskii, Lifshitz &
   Pitaevskii, Adv. Phys. 10, 165 (1961). Neither citation is needed for the
   verdict; primary material data are in §2.
5. **"temperature-dependent κ(T)"** is ambiguous: κ_th (thermal conductivity)
   or κ_opt (extinction coefficient). Both are implemented on
   `DebyeSubstrate` (§2.4); only κ_opt has any route into Lifshitz (via KK →
   ε(iξ)), and that route is the Γ(T) linewidth priced at 2e-8 orders.

## §2 Sources and model

### 2.1 Material parameters (`lifshitz_multilayer.RARE_GAS_SOLIDS`)

| | n [m⁻³] | α [Å³] | M [amu] | Θ_D [K] | ħω_D [meV] | ħω_res [eV] | ε_static (CM) |
|---|---|---|---|---|---|---|---|
| He liquid, 4 K, SVP (0.145 g/cm³) | 2.18e28 | 0.205 | 4.003 | 26 | 2.24 | 21.22 | 1.0572 |
| He hcp solid, ≥ 25 bar (20.9 cm³/mol) | 2.87e28 | 0.205 | 4.003 | 26 | 2.24 | 21.22 | 1.0758 |
| Ne fcc solid (a = 4.43 Å) | 4.60e28 | 0.396 | 20.18 | 75 | 6.46 | 16.85 | 1.2478 |
| Ar fcc solid (a = 5.26 Å) | 2.75e28 | 1.641 | 39.95 | 92 | 7.93 | 11.62 | 1.6993 |

Polarisabilities: CRC Handbook, "Atomic and Molecular Polarizabilities"
(Miller & Bederson). Lattice constants and Θ_D: Kittel ISSP 8th ed., Ch. 3
Table 4 (inert-gas crystals) and Table 5.1. Liquid-He density and ε: Donnelly
& Barenghi, J. Phys. Chem. Ref. Data 27, 1217 (1998) — the CM value 1.0572 is
+0.2 % of the measured ≈ 1.055 (gate G5). Resonance energies: first
resonance lines (He 1s2p ¹P 21.22 eV, Ne 3s 16.85 eV, Ar 4s 11.62 eV).

### 2.2 ε_substrate(iξ; T)

```
ε(iξ) = ε_el(iξ) + χ_ph(iξ; T)
ε_el:   Clausius–Mossotti with α(iξ) = α₀ ω₀²/(ω₀² + ξ²)      [Herglotz, ≥ 1]
        ω₀ = ω_res                          "resonance"  (realistic)
        ω₀ = sqrt(Z_el e²/(4πε₀ m_e α₀))    "fsum"       (all electrons in one
                                             pole: strict upper bracket at high ξ)
χ_ph:   Ω_p,ion² ∫₀^ω_D g(ω) dω / (ω² + ξ² + Γ(T) ξ),   g = 3ω²/ω_D³   (Debye DOS)
        Ω_p,ion² = n (Z* e)² / (ε₀ M),      Z* = Born effective charge (DIAL; physical 0)
        Γ(T) = Γ₀ (1 + 2 n_B(ħω_D/2, T))    (Klemens two-phonon decay)
        closed form at Γ = 0:  (3Ω_p²/ω_D³)[ω_D − ξ·atan(ω_D/ξ)]   (gate G4, 8e-10)
```

Both pieces are Herglotz (real, ≥ 1, monotone non-increasing on the imaginary
axis) for every (material, ω₀ model, Z\*, Γ) combination — 32 gates G3 at 4001
log nodes 1e10–1e20 rad/s.

### 2.3 Why Z\* = 0 is the physics, not a modelling choice

The lattice dielectric response is Σ_κ Z\*_κ² / M_κ weighted over IR-active
modes. For a Bravais lattice with one atom (fcc Ne, Ar) the acoustic sum rule
Σ_κ Z\*_κ = 0 gives Z\* = 0 outright; hcp He has two *identical* atoms per
cell related by symmetry, so 2Z\* = 0. There is no one-phonon absorption and
no reststrahlen band — rare-gas solids are transparent from the far IR to the
first exciton. What exists is collision-induced (two-phonon) far-IR
absorption from overlap-induced dipoles, at absorption coefficients of order
1 cm⁻¹ — orders of magnitude below what even the Z\* = 1 dial grants, and the
dial is already ×8500 under the gate. The dial (Z\* ∈ {0.1, 1, 3}) is a
*bound*, not a material property.

### 2.4 The two readings of κ(T), both implemented

- `DebyeSubstrate.kappa_th(T, v_s, ell)` — boundary-limited Debye T³ thermal
  conductivity κ = C_v v_s ℓ/3, C_v = (12π⁴/5) n k_B (T/Θ_D)³. Recorded
  (2.5e3–3.2e4 W/(m·K) at 4 K for ℓ = 1 mm, i.e. the ballistic ceiling —
  Mezhov-Deglin's perfect hcp-He crystals reach 10³–10⁴ W/(m·K)). **It has
  no channel into the Lifshitz integrand**: Casimir energy is a functional of
  ε(iξ) only; heat transport does not appear.
- `DebyeSubstrate.kappa_opt(ω)` = Im√ε(ω) on the real axis from the same
  oscillators. Its T-dependence is Γ(T); its KK transform *is* ε(iξ). Priced
  at 2e-8 orders (G10).

### 2.5 Geometry and comparators

Flat-pair comparator, same convention as Q-82/Q-90/Q-95:

```
Ir half-space | gap s (vacuum, or matrix in Arm C) | Ir film t | substrate X
t ∈ {t* = 0.5202843 nm (N8 record), 2, 5 nm};  X ∈ {vacuum, He_liq, He_sol, Ne_sol, Ar_sol, Ir}
```

Per row: Δ_X = E_X − E_vac-sub; Δ_baseline = E_Ir-sub − E_vac-sub (the maximal
known substrate reach: an Ir substrate makes the film bulk-equivalent);
ratio Δ_X/Δ_baseline; orders = log₁₀|E_X/E_vac-sub| (the falsifier
quantity); orders vs the frozen Ir|Ir number. T = 0 Matsubara integral (the
finite-T Matsubara channel is ≤ 1.2e-6 orders at 0.7 nm per the 2026-08-31
finite-T report; T enters here only through the substrate ε, as the brief
intended). LOCAL Ir ε (`lifshitz_ref.eps_ir`, audit-grade), no d-parameters,
no tunneling charge — the same footing as the 2.77750e-2 comparator.

## §3 Solver extension and gates

`lifshitz_nlayer_E_per_A(d, eps_up, layers, eps_sub, n_xi, n_k, eps_gap=None)`:
with a gap medium the gap wavenumber is κ_gap = √(κ² + (ε_gap − 1)ξ²/c²),
both gap-facing Fresnel coefficients are taken across gap|metal, and the
round-trip factor is exp(−2κ_gap d); the vacuum κ stays the quadrature
variable because κdκ = kdk is the transverse-momentum measure whatever fills
the gap. `eps_gap=None` keeps the old arithmetic bit-for-bit (G1). Every
existing importer of the module is untouched (15 pre-existing tests pass;
5 added, 3 of them the parametrised PEC-medium pin).

Gates (`--check`, 46 PASS, 7.2 s):

| Gate | Result |
|---|---|
| G0a/b empty stack = frozen 4.129250e-4 @5 nm / 2.77750e-2 @0.7 nm | 7.7e-6 / 6.5e-6 rel |
| G1 `eps_gap=1` callable ≡ vacuum path | bit-identical (0.0e+00) |
| G2 PEC \| ε_m \| PEC closed form −π²ħ(c/√ε_m)/720d³, ε_m = 1, 2, 4 | 2.6e-5 rel each |
| G3 Herglotz, 4 materials × 2 ω₀ models × Z\* ∈ {0,1} × Γ₀ ∈ {0, 0.1ω_D} | 32/32 |
| G4 Debye closed form vs 1000-node quadrature; G4b χ_ph(0) = 3Ω_p²/ω_D² | 8.0e-10; exact |
| G5 liquid-He CM ε_static vs measured 1.055 | +0.2 % |
| G6 20 nm Ir film on vacuum ≡ bulk (Q-82 §5 residual) | −8.5e-5 rel |
| G7 quadrature 64 → 128 on the headline row | 0.008568 vs 0.008568 |
| G8 Z\* = 0 phonon-only substrate ≡ vacuum | bit-identical |
| G9 \|E_vac\| ≤ \|E_X\| ≤ \|E_Ir-sub\| for every X at t\* | PASS |
| G10 T = 4 K → 300 K (Z\* = 1, Γ₀ = 0.05ω_D) | 2.06e-8 orders |

## §4 Results (T = 4 K, Z\* = 0 unless stated; full table in `run.log`)

### 4.1 Arm A — matrix as substrate below the Ir film (orders vs film-on-vacuum)

| s | t | He_liq | He_sol | Ne_sol | Ar_sol | Δ_baseline (Ir sub) |
|---|---|---|---|---|---|---|
| 0.7 nm | t\* | +0.0025 / +0.0033 | +0.0033 / +0.0044 | +0.0086 / +0.0168 | **+0.0153 / +0.0337** | +0.0983 |
| 0.7 nm | 2 nm | +0.0003 / +0.0004 | +0.0004 / +0.0006 | +0.0011 / +0.0021 | +0.0021 / +0.0044 | +0.0154 |
| 0.7 nm | 5 nm | +0.00004 / +0.00005 | +0.00006 / +0.00007 | +0.0002 / +0.0003 | +0.0003 / +0.0006 | +0.0025 |
| 5 nm | t\* | +0.0128 / +0.0151 | +0.0168 / +0.0197 | +0.0446 / +0.0644 | +0.0838 / +0.1317 | +0.3433 |
| 5 nm | 2 nm | +0.0029 / +0.0034 | +0.0038 / +0.0045 | +0.0104 / +0.0155 | +0.0201 / +0.0341 | +0.1169 |
| 5 nm | 5 nm | +0.0007 / +0.0008 | +0.0009 / +0.0010 | +0.0024 / +0.0034 | +0.0048 / +0.0078 | +0.0334 |

(pairs = resonance-anchored / f-sum-anchored ε_el.) Δ_X/Δ_baseline at 0.7 nm,
t\*: He 0.023–0.040, Ne 0.079–0.155, Ar 0.141–0.318. **Every row is below the
Ir substrate that the frozen comparator already assumes** — vs 2.77750e-2 the
t\* rows read −0.096 (He_liq) … −0.064 (Ar, f-sum). The 5 nm / t\* rows exceed
0.05 for Ar (and Ne f-sum) but that is a 0.52 nm film with a 5 nm gap, not a
record configuration, and still −0.21 … −0.30 orders vs Ir|Ir at 5 nm; it is
listed for completeness, not as headroom.

### 4.2 Arm B — the phonon dial (0.7 nm, t\*, orders vs vacuum substrate, "phonon-only" = ε = 1 + χ_ph)

| matrix | Z\* | Θ_D | χ_ph(0) | χ_ph(i·7.58 eV) | phonon-only | full |
|---|---|---|---|---|---|---|
| He_sol | 0.1 | 26 / 120 K | 32.4 / 1.52 | 9.44e-7 | +5.9e-8 | +0.00332 |
| He_sol | 1 | 26 / 120 K | 3242 / 152 | 9.44e-5 | +5.9e-6 | +0.00332 |
| He_sol | 3 | 26 / 120 K | 2.9e4 / 1370 | 8.50e-4 | +5.3e-5 | +0.00337 |
| Ne_sol | 1 | 26 / 120 K | 1030 / 48.4 | 3.00e-5 | +1.9e-6 | +0.00857 |
| Ne_sol | 3 | 26 / 120 K | 9274 / 435 | 2.70e-4 | +1.7e-5 | +0.00858 |
| Ar_sol | 1 | 26 / 120 K | 311 / 14.6 | 9.06e-6 | +5.7e-7 | +0.01530 |
| Ar_sol | 3 | 26 / 120 K | 2801 / 132 | 8.16e-5 | +5.1e-6 | +0.01530 |

χ_ph(0) swings by ×21 across the Θ_D range; χ_ph at the band median does not
move in the third significant figure, and neither does the energy. T = 4 K
and T = 300 K rows are identical to the digits shown (Γ₀ = 0.05ω_D). The
"full" column equals Arm A's Z\* = 0 value to ≤ 1e-5 — the phonon term is
invisible on top of the electronic one.

### 4.3 Arm C — the matrix fills the gap (literal "embedded"; orders, adverse)

| matrix | ε_static | ε(i·7.58 eV) | 0.7 nm, Ir\|X\|Ir vs frozen | 0.7 nm, film t\* fully embedded vs film-in-vacuum | 5 nm, Ir\|X\|Ir | PEC-limit −½log₁₀ε(i·7.58 eV) |
|---|---|---|---|---|---|---|
| He_liq | 1.057 | 1.051 | **−0.0143** | −0.0148 | −0.0140 | −0.011 |
| He_sol | 1.076 | 1.067 | −0.0189 | −0.0195 | −0.0185 | −0.014 |
| Ne_sol | 1.248 | 1.203 | **−0.0502** | −0.0524 | −0.0510 | −0.040 |
| Ar_sol | 1.699 | 1.459 | **−0.0942** | −0.1006 | −0.1017 | −0.082 |

The measured loss tracks the PEC-limit estimate at the band median (the
excess is the low-ξ part of the band where ε_m is closer to its static value).
Filling the N8 gaps with any of these costs 0.014–0.10 orders and gains
nothing; for the periodic cell this is the *only* way a matrix couples.

## §5 Mechanism and bound

The substrate enters the Airy recursion through r_film|sub weighted by
exp(−2κ_Ir t): at 0.7 nm and t\* that weight is 0.48 at the band centre, so
Arm A is *not* a screening result — the film is translucent and an Ir
substrate is worth +0.098 orders over vacuum (Δ_baseline). A rare-gas solid
captures 2–32 % of that because its ε − 1 at 1–35 eV is 0.05–0.7 against
Ir's 101 / 5.6 / 0.65 at 1 / 7.58 / 35 eV. Empirically (Arm A) the response
is linear: ≈ 0.03–0.05 orders per unit of (ε_sub − 1) at the band median.

For the phonon channel to reach the 0.05 gate on its own it would therefore
need χ_ph(i·7.58 eV) ≈ 1, i.e. Ω_p,ion ≈ 7.6 eV — ×180 above the Z\* = 1 value
for Ne, or Z\* ≈ 180 on a 10-electron atom. The two suppressions are
intrinsic to the words "acoustic phonon": (i) Ω_p,ion²/ω_p,e² = Z\*²m_e/M per
electron = 1/7300 (He) … 1/73 000 (Ar) even at Z\* = 1, and (ii) the spectral
weight sits at ω ≤ ω_D ≈ 2–8 meV, three decades below the band, so it enters
as Ω_p²/ξ². No Debye temperature, no pressure, no isotope and no temperature
changes either factor. That is the model-free content of the closure; the
Debye DOS is only the shape of a term that is zero by symmetry anyway.

## §6 Robustness

- Quadrature 64 → 128: headline orders stable to 1e-6 (G7); the 5 nm and
  0.7 nm anchors reproduced to < 1e-5 through the same machinery, so every
  "orders" number is same-machinery referenced (no log-grid vs GL offset).
- ε_el model bracket: resonance-anchored (realistic) vs f-sum-anchored (all
  Z_el electrons in one pole, strict upper bracket at high ξ) spans
  +0.0153 → +0.0337 for the worst material (Ar); both under the gate.
- Θ_D 26–120 K, T 4–300 K, Γ₀ 0–0.1ω_D, Z\* 0–3: phonon-channel maximum
  5.3e-5 orders, at the absurd corner.
- Film thickness t\* / 2 / 5 nm: Arm A falls ~one decade per 1.5 nm of Ir
  (the Q-95 exp(−2κt) law), so the t\* rows are the ceiling.
- Every row attractive (E < 0) and under the PEC ceiling (the Ir|Ir
  comparator sits at ρ_PEC ≈ 0.06–0.11 per Q-97's pin rows); no F3.

## §7 What would reopen this

Not a change of Θ_D, pressure, temperature, or matrix. Only a matrix with
**polar optical phonons** (a two-species ionic crystal: Z\* ≠ 0, e.g. LiF,
MgO) would have a one-phonon term — and it would still sit at ħω_TO ≈ 40–80
meV with Ω_p,ion ≲ 0.1–0.3 eV, i.e. χ_ph(i·7.58 eV) ≲ 1e-3, ×50 under the gate,
and such a substrate's *electronic* ε (LiF 1.9, MgO 3.0) would be the whole
story — the Q-82/Q-90 dielectric-substrate axis, closed one-signed down
against Ir. The reopening falsifier for this axis is therefore the P8 one:
a gap-facing or substrate material with more oscillator strength than Ir in
1–35 eV — an electron-count question, not a phonon question.

## MIKE relay (plain language)

Q-100 asked whether packing the 0.7 nm iridium stack in frozen helium, neon
or argon at 4 K could let the sound waves (phonons) of the frozen gas feed the
Casimir energy. Answer: no, and it is closed by symmetry before any number
is computed — atoms of He/Ne/Ar carry no electric charge imbalance when they
vibrate, so their phonons are invisible to light and to the Casimir
integral. Even pretending each atom carried a full unit of charge, the
phonons live at millielectronvolts while the Casimir energy at 0.7 nm lives
at ~8 eV, so they contribute 0.000006 orders (gate 0.05). What the frozen gas
does contribute is its ordinary electronic polarisability (like glass, but
weaker) — worth at most +0.03 orders under a two-atom-thick Ir plate, and
worse than the Ir the record already assumes beneath that plate. Putting the
frozen gas *in* the gap (the literal "embedded" version) makes things worse
by 0.014 (liquid He) to 0.09 (argon) orders. Temperature does nothing.
Two brief slips recorded: the 4.129e-4 number is the 5 nm record (0.7 nm is
2.78e-2), and He/Ne Debye temperatures are 26/75 K, not 90–120 K (scanned
anyway, irrelevant). The frozen floor 12.6356 ± 0.1411 / 15.24 is untouched.
Solver gained two reusable pieces: a gap-medium option and a
temperature-parametrised dispersive-substrate class, both pinned by tests.
