---
task: Q-120
title: Strain-induced biaxial ε tensor in ultrathin Ir films on sapphire — does an anisotropic ε(iξ) beat Q-75's scalar bound?
date: 2026-09-03
agent: theorist (Fable / nullbreak-physicist)
type: falsifier
status: CLOSED — gate does not fire, falsifier does not fire at any reachable strain
compute: CPU-only, no Docker, no SCUFF-EM (25 s total)
script: scripts/t1_q120_strain_tensor.py
artifact: data/artifacts/q120/strain_tensor.json, data/artifacts/q120/q120_full_run.log
tests: foundry/tests/test_q120_strain_tensor.py (20 fast, 1.1 s)
---

# Q-120 — the strained-Ir ε tensor on sapphire: a tensor corollary of Q-75

## 0. Verdict

**Neither the gate nor the falsifier fires.** Q-120 is a **tensor corollary of
Q-75**, not a new axis: Q-75 (2026-08-29) already closed the scalar
biaxial-strain lever by a bound. What is genuinely new here — the Ir/sapphire
epitaxy, a real uniaxial ε tensor, anisotropic Lifshitz reflection
coefficients, and a tighter +0.05 gate — changes the *sign and the magnitude*
of the nominal answer but not the verdict.

| quantity | value |
|---|---|
| record of reference (frozen, read-only) | u\* = 1.4559003e7 J/m³ = **12.6356 orders**, band ±0.1411 |
| flat-plate reference (frozen) | E_flat(Ir\|vac 0.7 nm\|Ir) = **2.7775e-2 J/m²**, reproduced **bitwise** (pin P0) |
| **pre-registered gate (P5 ledger)** | **≥ +0.05 orders ⇒ fires** |
| **pre-registered falsifier** | **ε_aniso = \|ε_t − ε_z\|/ε_bulk > 0.10 at ξ_c = 7.58 eV ⇒ investigate** |
| epitaxial misfit, observed OR (coherent idealisation) | **+1.2145 %** — coherent Ir would be in **TENSION** |
| **ε_aniso at 7.58 eV, coherent sapphire misfit** | **0.0308** |
| ε_aniso at 7.58 eV, ±2 % | 0.0503 / 0.0525 |
| ε_aniso at 7.58 eV, ±5 % (unreachable bracket) | 0.1220 / 0.1357 |
| strain required for ε_aniso = 0.10 | **+4.06 % tension / −3.74 % compression** |
| Δ at the coherent misfit, nominal exponents, record floor path | **−0.00148 orders** (adverse) |
| Δ at the *measured* (relaxed-film) thermal residual, +0.05…+0.26 % | −0.00006 … −0.00032 orders |
| **sup over the f-sum-consistent tensor box, coherent-misfit bracket** | **+0.00893 orders** |
| **sup, realistic \|ε∥\| ≤ 2 %** | **+0.01489 orders** |
| **sup, extreme \|ε∥\| ≤ 5 %** | **+0.03911 orders** |
| ceiling if the TRK f-sum rule is *dropped* (unphysical, §7) | +0.0853 orders `FREE*` |
| independent second closure: the sapphire template under the 0.5203 nm film | **−0.0567 orders** (flat-plate); **−0.105** (Q-70 periodic-cell family bound) |
| **GATE FIRES** | **NO** (sup +0.0391 vs +0.05, at a strain no metal film sustains) |
| **FALSIFIER FIRES** | **NO** (0.0308 vs 0.10 at the only strain sapphire can supply) |

Three reasons, each sufficient on its own:

1. **The tensor is trace-locked to Q-75.** The dipole-weighted directional
   bond model trace-averages to K_bi/3 *exactly* (pin P4), so the geometric
   means of the directional spectral dilations λ_i and of the directional
   ω_p,ii² are *exactly* the isotropic Q-75 values. Anisotropy redistributes
   the strain response between directions; it does not create a new channel.
2. **At 0.7 nm the energy sees only the geometric mean.** The gap is 99.71 %
   TM (pin P8) and deeply non-retarded (c/ξ_c = 26 nm ≫ 0.7 nm), and in that
   limit the uniaxial TM coefficient reduces *exactly* to
   (√(ε_t ε_z) − 1)/(√(ε_t ε_z) + 1). Measured weights are 1.09 : 1, i.e.
   ≈ (1/2, 1/2), **not** (2/3, 1/3) (pin P7c). Combined with (1), the
   supremum can only inflate by the second-order residue — measured
   **×1.078 at 5 %, ×1.081 at 2 %**.
3. **Iridium on sapphire is measured to grow fully relaxed.** Vo-Van *et al.*
   (APL 98, 181903 (2011)): "Iridium is fully relaxed to its bulk lattice
   parameter as evidenced by the formation of a network of misfit
   dislocations at the Ir/sapphire interface." The coherent +1.21 % is
   therefore an upper-bound idealisation; the real residual is the
   thermal-expansion mismatch on cooling from the 1100 K anneal, **−0.16 %
   to +0.26 %**, worth ≤ 3e-4 orders.

**Non-obvious finding, reported because it inverts Q-75's own corollary.** At
the nominal Grüneisen exponents the *anisotropic* response is **5–8× larger in
magnitude than Q-75's scalar and of the opposite sign** — compression now
helps, tension hurts. Q-75's near-perfect f-sum cancellation (zero crossing at
γ = 1.730, against Harrison's 5/3 = 1.667) is an accident of the *isotropic*
geometry; the geometric-mean weighting moves the crossing to γ ≈ 2.33, so at
Ir's expected γ the cancellation no longer happens. It does not matter: the
un-cancelled response is +0.15 orders per decade of r on a channel where
5 % strain is only 0.031 decades. Q-75's headline mechanism is therefore
*narrower* than Q-75 stated, and its verdict survives anyway.

---

## 1. What is new vs Q-75 (and what is imported, not re-derived)

| | Q-75 (2026-08-29) | Q-120 (this report) |
|---|---|---|
| substrate | Si(001), SrTiO₃, MgO | **α-Al₂O₃(0001) (sapphire)** |
| ε model | **scalar** ε(iξ), volumetric strain only | **uniaxial tensor** (ε_t, ε_z), directional bond model |
| Lifshitz | isotropic Fresnel | **anisotropic** κ_s / κ_p, TE/TM decoupled |
| f-sum rule | enforced on the scalar | enforced **per diagonal component** |
| gate | +0.10 orders | **+0.05 orders** (P5 ledger) |
| second metric | — | **ε_aniso at ξ_c = 7.58 eV**, threshold 0.10 |
| critical thickness | argued qualitatively | **Matthews–Blakeslee + People–Bean, computed** |

**Imported byte- or number-untouched from Q-75, never re-derived:** the Ir
ε(iξ) of record (`t1_floor_volumetric.eps_ir`, itself Schmitt 2022 + Hass 1967
+ Windt 1988 + Henke 1993 + KK); C₁₁/C₁₂/C₄₄ = 596/252/270 GPa; K_bi(111) =
1.4862; a_Ir = 3.8390 Å; the floor elasticities E_amp = +0.7396, E_dil =
+1.0517; the Grüneisen bracket [2/3, 3] with nominals γ_ib = 5/3, Ω_p = 4/3;
the scalar floor suprema +0.01371 (2 %) and +0.03618 (5 %); the Q-70 P7
Ir-template family bound −0.105 orders. Q-120 adds **zero new free
parameters** — the directional split is derived from the same C_ij.

---

## 2. Epitaxy — Ir(111) on α-Al₂O₃(0001)

### 2.1 Orientation relation and misfit  [MEASURED geometry]

Ir fcc a = 3.8390 Å ⇒ Ir(111) in-plane nearest neighbour a/√2 = **2.71458 Å**.
Sapphire hexagonal a = 4.7589 Å; the basal-plane oxygen sublattice is a
hexagonal mesh of spacing a/√3 = **2.74755 Å**, itself rotated 30° from the
crystallographic a axis. Metal atoms sit on that O mesh, which is the standard
fcc(111)/c-sapphire relation and the one reported for Ir:

> **OR1 (observed): Ir(111)[1̄10] ∥ α-Al₂O₃(0001)[1̄100]**, equivalently
> Ir⟨1̄21⟩ ∥ Al₂O₃⟨112̄0⟩.

| relation | a_sub,eff (Å) | misfit f = (a_sub − a_Ir,111)/a_Ir,111 |
|---|---:|---:|
| **OR1 (observed), Ir on the basal O mesh** | 2.74755 | **+1.2145 %** |
| OR2 (30° from OR1), Ir mesh on the cell edge a/2 | 2.37945 | −12.35 % (not a 1:1 coherent relation) |

**Sign matters and is reported explicitly: coherent Ir on sapphire would be in
TENSION (+1.21 %), not compression.** Q-120's own results (§6) make tension
the *adverse* direction, so the substrate the hypothesis names pushes the
wrong way.

### 2.2 Critical thickness  [derived from measured C_ij]

ν_eff(111) = 0.20438 from C₁₁/C₁₂/C₄₄; Burgers vector b = a/√2 = 0.27146 nm.

| criterion | h_c |
|---|---:|
| Matthews–Blakeslee, 60° glide dislocation (cos α = cos λ = ½) | **5.66 nm** |
| Matthews–Blakeslee, pure-edge limit (cos α = cos λ = 1) — the *smallest* h_c | **1.65 nm** |
| People–Bean energy balance | 66.5 nm |

The N8 floor film, t\* = **0.5203 nm** (≈ 2.35 ML), is below **every** h_c, so
coherency is geometrically allowed and the coherent-strain case is the
relevant one. The queue's "< 2 nm coherency critical thickness" is correct for
the pure-edge MB criterion (1.65 nm) and optimistic by ×3.4 for the standard
60° criterion; both are quoted rather than one.

### 2.3 What actually grows  [MEASURED, and it kills the coherent premise]

Vo-Van *et al.*, APL **98**, 181903 (2011) / arXiv:1103.3288 — PLD Ir on
α-Al₂O₃(0001), growth 700 K, 30 min anneal at 1100 K, 9–10 nm films:
*"Iridium is fully relaxed to its bulk lattice parameter as evidenced by the
formation of a network of misfit dislocations at the Ir/sapphire interface."*
Growth is Volmer–Weber; the films do not dewet "probably thanks to the small
lattice mismatch."

A relaxed film retains only the thermal-expansion mismatch on cooling.
α_Ir ∈ [6.4, 8.3]e-6 /K (300 → 1100 K), α_sapphire(a) ∈ [5.0, 8.4]e-6 /K over
the same interval, ΔT = 800 K:

    ε∥,thermal ∈ [−0.160 %, +0.264 %],  mid +0.052 %.

Both the coherent (+1.21 %) and the realistic thermal (≤ 0.26 %) arms are
carried through everything below.

---

## 3. The ε tensor — a directional model with zero new parameters

### 3.1 Geometry  [derived from the measured C_ij]

In-plane biaxial strain ε∥ on (111) gives ε_zz = −2(C₁₁+2C₁₂−2C₄₄)/
(C₁₁+2C₁₂+4C₄₄)·ε∥ = **−0.51376 ε∥**. The 12 fcc nearest neighbours split:

* **6 in-plane bonds** — stretched by exactly ε∥;
* **6 out-of-plane bonds** — stretched by (1/3)ε∥ + (2/3)ε_zz = **−0.00917 ε∥**,
  i.e. *essentially frozen* at iridium's elastic constants.

Weighting each bond by the dipole factor (b̂·ê_i)² (in-plane bonds carry 3/4 of
the x-weight and 0 of the z-weight; out-of-plane bonds 1/4 and 1; both sums
equal 4 = 12/3 as cubic symmetry requires):

    w_t = 3/4 + ¼(1/3 + ⅔ν′) = +0.747706      (in-plane)
    w_z =        (1/3 + ⅔ν′) = −0.009174      (normal)
    w_iso = (2 w_t + w_z)/3  = +0.495413  ==  K_bi(111)/3   EXACTLY   (pin P4)

The in-plane optical channel responds at **1.509×** the isotropic rate; the
normal channel is frozen (ρ_z = −0.0185). Their trace is *exactly* the
volumetric response Q-75 measured — that identity is the reason the bound
closes.

### 3.2 The model

    ρ_i ≡ w_i / w_iso,     2 ρ_t + ρ_z = 3   exactly
    λ_i = r^(γ_ib ρ_i)                                     (spectral dilation)
    ω_p,ii² = ω_p0² r^(2 Ω_p) · (λ_i / λ_iso)              (Drude, band mass)
    ω_j,i = ω_j λ_i                                        (interband)
    r = V₀/V = 1/(1 + K_bi ε∥)

Setting ρ_t = ρ_z = 1 returns Q-75's `eps_strained` **bit-for-bit** at every
strain (pin P2 ×4, test `test_isotropic_limit_reproduces_q75_scalar_bitwise`);
ε∥ = 0 returns `eps_ir` **bit-for-bit** in both components (pin P1). γ_ib is
Harrison's d-band exponent (V_ddσ ∝ d⁻⁵ ⇒ ω ∝ d⁻⁵ at γ_ib = 5/3), Ω_p = 4/3
the band-mass scaling; both **CONSTRUCTED** and bracketed to **[2/3, 3]**,
exactly as in Q-75. No Voigt or Reuss average of ε_t and ε_z appears anywhere:
both components are carried into the reflection coefficients.

### 3.3 The f-sum rule, per diagonal component  [EXACT, not a modelling choice]

The Thomas–Reiche–Kuhn sum rule ∫ω Im ε_ii(ω) dω = (π/2)·n_e e²/(ε₀ m_e)
involves the *bare* mass and the *total* electron density — both
direction-independent. So for **each** i, S_ii(r) = r·S₀ exactly. (ε_ii − 1) is
renormalised componentwise to enforce it; verified to 1e-12 at four strains ×
two components (pin P5, 8 gates).

Two arms, always labelled:
* **SR** — rule enforced. Physical. All quoted results.
* **FREE\*** — rule dropped. At ε∥ = −5 % it asserts **35.8 % more optical
  electrons than iridium has** (pin P5b). F3 bug-class; carried only as a
  generosity ceiling, never quoted as a result.

### 3.4 ε_aniso(ξ) — the falsifier metric

ε_aniso = |ε_t − ε_z| / ε_bulk, nominal exponents:

| ε∥ | 1 eV | 3 eV | **7.58 eV** | 15 eV | 35 eV |
|---|---:|---:|---:|---:|---:|
| misfit OR1 +1.2145 % | 0.0460 | 0.0387 | **0.0308** | 0.0225 | 0.0111 |
| thermal mid +0.052 % | 0.0020 | 0.0017 | **0.0013** | 0.0010 | 0.0005 |
| +2 % | 0.0750 | 0.0629 | **0.0503** | 0.0365 | 0.0181 |
| −2 % | 0.0792 | 0.0670 | **0.0525** | 0.0390 | 0.0190 |
| +5 % | 0.1808 | 0.1504 | **0.1220** | 0.0871 | 0.0438 |
| −5 % | 0.2068 | 0.1760 | **0.1357** | 0.1023 | 0.0494 |

ε_aniso is monotone falling across the sampling band, so 7.58 eV is
representative and the 1 eV edge is the most generous reading. The falsifier
threshold 0.10 is crossed only at **|ε∥| ≥ 4.06 % (tension) / 3.74 %
(compression)** — 3.1–3.3× the coherent sapphire misfit, above the ideal
strength scale of a metal film (5 % biaxial ≈ 41 GPa ≈ 0.11 B), and in a
system that is *measured* to relax at ~2 ML.

---

## 4. Anisotropic Lifshitz

Uniaxial media, optic axis along the surface normal, imaginary frequency
(Rosa, Dalvit & Milonni, PRA **78**, 032117 (2008); Parsegian 2006):

    κ_s = √(k² + ε_t ξ²/c²)                     TE decay constant
    κ_p = √((ε_t/ε_z) k² + ε_t ξ²/c²)           TM decay constant
    r_TE,ij = (κ_s,i − κ_s,j)/(κ_s,i + κ_s,j)
    r_TM,ij = (ε_t,j κ_p,i − ε_t,i κ_p,j)/(ε_t,j κ_p,i + ε_t,i κ_p,j)

with layer round trips exp(−2κ_s t) for TE and exp(−2κ_p t) for TM, composed
by the same bottom-up Riccati recursion the repo already uses. TE and TM
decouple because the optic axis is normal to the interfaces.

**Pins.** Isotropic branch reproduces `t1_floor_volumetric.e_flat_bulk(0.7)`
**bitwise** (P0, dev exactly 0); passing ε_z ≡ ε_t *explicitly*, i.e. through
the κ_p branch, reproduces the isotropic result to 1e-12 for both a half-space
and a layered stack (P3, P3b). Both are also pytest cases.

**Substrate optics.** Sapphire is itself uniaxial with the c-axis along the
(0001) normal, so it goes in as (ε_o, ε_e) with **no averaging**: two-oscillator
Ninham–Parsegian at the canonical Bergstrom Al₂O₃ frequencies (imported from
Q-70, ω_IR = 1e14, ω_UV = 2e16 rad/s) with measured anisotropic strengths from
n_o = 1.768 / n_e = 1.760 (589 nm) and ε(0) = 9.34 (E⊥c) / 11.54 (E∥c). The
orientation average reproduces Bergstrom's canonical C_UV/C_IR to 2.1 %/1.0 %
(P9b/c). Sapphire's birefringence **changes sign** between the phonon regime
(ε∥c > ε⊥c) and the UV (n_o > n_e); carrying both oscillators reproduces both
limits (P9d). ε_o(iξ_c) = 2.597 at 7.58 eV — a weak dielectric against
ε_Ir(iξ_c) = 6.58.

---

## 5. Results

### 5.1 Flat plate — the pure ε-tensor effect

Ir(strained tensor) | vac 0.7 nm | Ir(same). Baseline |E| = 2.777518e-2 J/m²
(frozen 2.7775e-2). Floor orders via the measured transfer factor **T = 1.1066**
(§5.4).

| case | ε∥ | Δlog₁₀\|E\| | **Δ orders (tensor)** | Δ orders (isotropic, Q-75 model) |
|---|---:|---:|---:|---:|
| misfit OR1 | +1.2145 % | −0.001172 | **−0.001297** | +0.000205 |
| thermal mid | +0.052 % | −0.000050 | −0.000056 | +0.000009 |
| thermal hi | +0.264 % | −0.000256 | −0.000283 | +0.000047 |
| +2 % | +2 % | −0.001924 | −0.002129 | +0.000322 |
| −2 % | −2 % | +0.001963 | +0.002172 | −0.000402 |
| +5 % | +5 % | −0.004749 | −0.005255 | +0.000667 |
| −5 % | −5 % | +0.004993 | +0.005526 | −0.001169 |

### 5.2 The record floor path, through a validated surrogate

At 0.7 nm the gap is **99.71 % TM** and non-retarded, where r_TM depends on
the tensor **only** through √(ε_t ε_z). That is a derived equivalence, not an
average: it is the exact k → ∞ limit of the uniaxial TM coefficient. It is
validated against the exact anisotropic calculation before use — pointwise
agreement < 1.43e-3 dex over the corner set, and sup_gm ≥ sup_exact on the
physical arm at both brackets (pins P8b, P8c) — i.e. the surrogate is
*conservative*, generous to the hypothesis. Fed as a scalar into
`t1_strained_ir_floor.u_arm` (the N8 record path: s = 0.7 nm, t\* = 0.5203 nm,
N3 SRM + N3b maximin tunnelling, m = 24, n = 64):

| case | ε∥ | u (J/m³) | Δ orders |
|---|---:|---:|---:|
| unstrained control | 0 | 1.4559003e7 | **0.000000** |
| misfit OR1 | +1.2145 % | 1.4509333e7 | **−0.001484** |
| thermal mid | +0.052 % | 1.4556858e7 | −0.000064 |
| thermal hi | +0.264 % | 1.4548132e7 | −0.000324 |
| +2 % | +2 % | 1.4477665e7 | −0.002433 |
| −2 % | −2 % | 1.4642803e7 | +0.002493 |

The two routes agree: transfer gives −0.00130 at the misfit, the floor path
−0.00148.

### 5.3 The realistic stack — ε effect *plus* template cost

Ir mirror | vac 0.7 nm | Ir film(t, strained tensor) | sapphire half-space
(uniaxial), at the coherent misfit:

| t (nm) | \|E\| unstrained film | \|E\| strained film | Δorders, strain | Δorders, template | total |
|---:|---:|---:|---:|---:|---:|
| **0.5203** (N8 floor film) | 2.468575e-2 | 2.468934e-2 | **+0.000070** | **−0.056669** | **−0.056599** |
| 1.6465 (MB edge h_c) | 2.701346e-2 | 2.699068e-2 | −0.000405 | −0.013364 | −0.013769 |
| 5.6570 (MB 60° h_c) | 2.770207e-2 | 2.766657e-2 | −0.000616 | −0.001267 | −0.001883 |

The ε channel is worth **+7e-5 orders**; the substrate it requires costs
**−0.057 orders** at the film thickness the floor actually uses — a factor
**810** against. And this two-half-space geometry prices the substrate *only
as a reflector*: in the periodic supply cell it also costs **period**, where
the model-free Q-70 P7 family bound is **−0.105 orders** at 0.5 nm.

### 5.4 Transfer factor  [measured, not assumed]

Flat-plate elasticities measured with exactly the operators Q-75 used on the
floor: E_amp,flat = **+0.6681**, E_dil,flat = **+0.9507**. Against the frozen
floor values +0.7396 / +1.0517 the two channels give transfer factors
**1.10696** and **1.10621** — agreeing to **6.8e-4** (pin P12). T = **1.1066**
is therefore a measured single number, not a fit.

---

## 6. The bound — corner supremum over the componentwise f-sum-consistent box

Ingredients, all verified numerically rather than assumed:

* |E| is **monotone in ε_t and in ε_z separately** (pin P7, four amplitudes
  each), so the supremum over a box in (ε_t, ε_z) is attained at a corner.
* The two sensitivities **sum to the isotropic one** (P7b, 2.8e-3) and are in
  ratio **1.091 : 1** (P7c) — the geometric-mean weighting, not (2/3, 1/3).
* Δlog₁₀|E| is **log-linear in r** (P11, residual 2.6e-5 over ±5 %), so the
  supremum in strain is at the bracket edge.
* The f-sum rule is enforced per component (P5), which is what makes the box
  finite at all.

Every corner (2 strain signs × γ_ib ∈ {2/3, 3} × Ω_p ∈ {2/3, 3}) is evaluated
explicitly; a 13 × 13 interior grid was also swept and never beat a corner.

| strain set | arm | sup Δlog₁₀\|E\| | **sup Δorders** | at | aniso/iso inflation |
|---|---|---:|---:|---|---:|
| coherent misfit 1.21 % | **SR (physical)** | +0.00707 | **+0.00893** | ε∥ = −1.21 %, γ_ib = 0.67, Ω_p = 3 | ×1.051 |
| realistic \|ε∥\| ≤ 2 % | **SR (physical)** | +0.01180 | **+0.01489** | ε∥ = −2 %, γ_ib = 0.67, Ω_p = 3 | ×1.081 |
| extreme \|ε∥\| ≤ 5 % | **SR (physical)** | +0.03113 | **+0.03911** | ε∥ = −5 %, γ_ib = 0.67, Ω_p = 3 | ×1.078 |
| coherent misfit 1.21 % | FREE\* (F3) | +0.01844 | +0.01981 | γ_ib = Ω_p = 3 | ×0.815 |
| realistic \|ε∥\| ≤ 2 % | FREE\* (F3) | +0.03073 | +0.03292 | γ_ib = Ω_p = 3 | ×0.821 |
| extreme \|ε∥\| ≤ 5 % | FREE\* (F3) | +0.08042 | +0.08532 | γ_ib = Ω_p = 3 | ×0.843 |

**The closing argument.** On the *same* flat-plate path, the anisotropic
supremum exceeds the isotropic (Q-75-model) supremum by only **×1.078 (5 %)
and ×1.081 (2 %)** on the physical arm — and *falls below* it on the
f-sum-violating arm. Applying that measured inflation to Q-75's directly
computed floor suprema gives **+0.0391 (5 %) and +0.0148 (2 %)**, which is
what the independent geometric-mean floor route returns to three decimal
places (+0.03911, +0.01489). Two routes, one number.

The reason anisotropy cannot inflate the supremum more than ~8 % is structural
and is the physics content of Q-120: **the directional model conserves the
geometric mean of the ε-tensor exactly (2ρ_t + ρ_z = 3, so (λ_t²λ_z)^{1/3} =
λ_iso and (Πω_p,ii²)^{1/3} = ω_p,iso²), and at 0.7 nm the energy depends on the
tensor almost only through that same geometric mean.** Anisotropy moves ε_t
and ε_z apart at fixed geometric mean; the residual effect is second order.

**Nothing supersedes Q-75.** Its scalar suprema (+0.01371 / +0.03618) stand;
Q-120 supplies the tensor correction factor to them and a new substrate.

---

## 7. The arm that does not qualify as a result

The largest number anywhere in the study is **+0.0853 orders**, at the FREE\*
corner: ε∥ = −5 %, γ_ib = Ω_p = 3, f-sum rule dropped. It requires
simultaneously (i) asserting that compressing iridium by 7.4 % in volume adds
**35.8 % more optical electrons than iridium has** — the TRK sum rule is
exact, so this is F3 bug-class; (ii) Grüneisen exponents of 3, ~2× the d-band
and band-mass scalings; (iii) 5 % coherent biaxial strain (≈41 GPa) in a film
that is *measured* to relax at ~2 ML. It is still below the +0.10 threshold
Q-75 used and below no gate that matters. Reported, never quoted as a result.

---

## 8. Grade

| | |
|---|---|
| gate | ≥ +0.05 orders |
| best physical number anywhere (5 % bracket, unreachable) | +0.0391 |
| best physical number at a strain sapphire can actually supply | +0.0089 (sup) / **−0.0015 (nominal, adverse)** |
| **gate fires** | **NO** — missed by ×1.28 at 5 %, ×5.6 at the reachable misfit |
| falsifier | ε_aniso > 0.10 at 7.58 eV |
| ε_aniso at the coherent sapphire misfit | 0.0308 |
| **falsifier fires** | **NO** — missed by ×3.2; needs +4.06 %/−3.74 % strain |

Per the queue's own rubric: *"else close (strain coupling marginal < 0.05
orders on supply)"* — **the axis closes.** The whole tensor supremum,
+0.0391 orders at an unreachable strain, sits **inside the record's own
±0.1411 reflection-plane band**: as in Q-75, the entire lever is smaller than
the floor's existing error bar. No SCUFF-EM time is warranted.

---

## 9. Literature

| # | quantity | value used | source | grade |
|---|---|---|---|---|
| L1 | Ir C₁₁/C₁₂/C₄₄ | 596/252/270 GPa | MacFarlane, Rayne & Jones, *Phys. Lett.* **20**, 234 (1966) | MEASURED (via Q-75) |
| L2 | Ir(111)/sapphire epitaxy, relaxation state, growth schedule | fully relaxed, misfit-dislocation network; PLD 700 K, anneal 1100 K, 9–10 nm | Vo-Van *et al.*, *Appl. Phys. Lett.* **98**, 181903 (2011); arXiv:1103.3288 | **MEASURED** |
| L3 | fcc(111)/c-sapphire orientation relations (OR1/OR2 nomenclature; ⟨112̄0⟩_sap ∥ ⟨1̄21⟩_Ir) | OR1 adopted | metal(111)/α-Al₂O₃(0001) epitaxy literature (Au–Ni/sapphire, *Acta Mater.* 2025; Ir on a-plane sapphire, *Appl. Surf. Sci.* 2026, PII S0169433226010767) | MEASURED |
| L4 | a_Ir, a/c sapphire | 3.8390 Å; 4.7589/12.991 Å | standard crystallographic | MEASURED |
| L5 | sapphire optics | n_o 1.768 / n_e 1.760; ε(0) 9.34 ⊥c / 11.54 ∥c | standard; oscillator frequencies from Bergstrom 1997 (canonical N-P Al₂O₃, via Q-70) | MEASURED |
| L6 | thermal expansion | α_Ir 6.4–8.3e-6/K; α_sap(a) 5.0–8.4e-6/K | standard handbook brackets over 300–1100 K | MEASURED (bracketed) |
| L7 | anisotropic Casimir–Lifshitz formalism | κ_s/κ_p, uniaxial r_TE/r_TM | Rosa, Dalvit & Milonni, *PRA* **78**, 032117 (2008); Parsegian, *Van der Waals Forces* (2006) | MEASURED (theory of record) |
| L8 | Ir unstrained ε(iξ) | model of record, byte-untouched | `scripts/t1_ir_eps_ixi.py` / `t1_floor_volumetric.eps_ir` | MEASURED (repo audit-grade) |
| L9 | Harrison d-d scaling | V_ddσ ∝ d⁻⁵ | Harrison, *Electronic Structure and the Properties of Solids* (1980) | CONSTRUCTED anchor |

**Explicit negative, re-confirmed (second time on this axis).** No measured
strain-optical, piezo-optical or pressure-optical coefficient for iridium — or
for any elemental 5d metal in usable ∂lnω/∂lnV form — could be found. Web
search on strained-metal dielectric functions returns only semiconductors,
TMDs, nickelates and iridates (SrIrO₃/IrO₂ — different materials, already
excluded by Q-101/Q-107). Q-75's finding stands unchanged. **Tooling note: the
arXiv API was unreachable from this box today** (every query, including bare
`all:Casimir`, returned empty; not a null result, a network failure), so the
literature step here is web-search + the Q-75 audit rather than a fresh arXiv
sweep. The Grüneisen exponents are therefore CONSTRUCTED and BRACKETED, and
the verdict is arranged not to depend on them (the bound is a corner sup over
[2/3, 3] and the inversion needs 4 %+ strain regardless).

---

## 10. Reproduction

```
source /home/filip/nullbreak/.venv/bin/activate
python scripts/t1_q120_strain_tensor.py --check          # 56 pins, ~1.4 s
python scripts/t1_q120_strain_tensor.py --check --all    # full run, 25 s
pytest foundry/tests/test_q120_strain_tensor.py -q       # 20 tests, 1.1 s
```

Logged run of record: `data/artifacts/q120/q120_full_run.log` (2026-09-03,
exit 0, **56 pins PASS, 0 FAIL**); machine-readable
`data/artifacts/q120/strain_tensor.json`. Every number in this report is in
one of those two files.

Pin map: **P0** flat-plate baseline bitwise vs `e_flat_bulk` + 6.6e-6 vs the
frozen 2.7775e-2. **P1** zero-strain identity bit-for-bit, both components,
both arms (×4). **P2** isotropic limit == Q-75 `eps_strained` bit-for-bit
(×4). **P3/P3b** anisotropic Fresnel reduces to isotropic, half-space and
layered (1e-12). **P4/P4b/P4c** directional weights trace to K_bi/3 exactly,
2ρ_t+ρ_z = 3 exactly. **P5** TRK f-sum per diagonal component (×8, 1e-12);
**P5b** documented FREE\* violation. **P6** ε(iξ) real/≥1/monotone/→1 on the
extreme arms (×6). **P7** |E| monotone in ε_t and in ε_z separately (×8);
**P7b** sensitivities sum to isotropic; **P7c** weights ≈ (½, ½). **P8** TM
fraction 0.99713; **P8b/P8c** the √(ε_tε_z) surrogate is conservative and
agrees to 1.4e-3 dex. **P9–P9e** sapphire ε(0) both axes, orientation average
vs Bergstrom, birefringence sign flip. **P10–P10c** misfit sign/magnitude,
h_c > film for all three criteria, thermal residual < 0.3 %. **P11**
log-linearity in r (2.6e-5). **P12** transfer factor consistency (6.8e-4).

---

## 11. Firewall check

**F1** no vacuum-energy extraction — static T = 0 equilibrium Casimir energy
of a fixed stack; nothing cycled, nothing withdrawn.
**F2** no reactionless thrust — no propulsion quantity appears.
**F3** no QI-violating number — no sampling time and no QI quantity is
computed; the one arm that produces the largest number does so by violating
the exact TRK sum rule and is reported as a **bug-class configuration**
(§7), never as a result. The direction gate (|E| monotone in each ε component)
is armed and never fired.
**F4** no dates, no "portal by" language.
The 12.6356 record, its ±0.1411 band, u\* and 15.24 are read-only inputs; the
unstrained Ir ε(iξ) of record is byte-untouched (pin P1 asserts it bitwise).

---

## 12. Consequences for the queue

* **Q-120 closes.** The strain axis stays closed, now including the tensor
  degree of freedom and a second substrate. Q-75 is *not* superseded; Q-120
  supplies its anisotropy correction (≤ ×1.081) and the Ir/sapphire numbers.
* **Reusable result 1:** for any future uniaxial-material hypothesis at
  0.7 nm, the flat-plate energy is 99.7 % TM and non-retarded, so it depends
  on the tensor essentially only through **√(ε_t ε_z)**. Any anisotropy that
  conserves the geometric mean is a second-order effect on the floor. This
  pre-screens **Q-118** (anisotropic hexagonal/orthorhombic materials) in one
  line: only anisotropy that *raises* √(ε_t ε_z) can move the floor, and by
  Q-70/Q-82 no passive material in the palette does.
* **Reusable result 2:** the flat-plate → floor transfer factor is measured,
  **T = 1.1066** (two independent channels, agreement 6.8e-4). Any future
  flat-plate screen can be put on the 12.6356 ledger without a floor run.
* **Correction to Q-75's narrative (not its verdict):** the near-cancellation
  of the strain response by the f-sum rule (zero crossing at γ = 1.730 against
  Harrison's 1.667) is specific to *isotropic* dilation. Under (111) biaxial
  strain the crossing moves to γ ≈ 2.33, the cancellation does not occur, and
  the nominal response is 5–8× larger and of opposite sign. The magnitudes are
  still ~1e-3 orders, so nothing downstream changes.
* Sixth consecutive bounded negative on the T1 supply axis (Q-57, Q-70, Q-75,
  Q-99, Q-101, Q-107 — now Q-120). Largest positive number in the
  post-roadmap adjacent-screen set is unchanged at **+0.0063 orders** (Q-69);
  Q-120's physical supremum at a *reachable* strain is +0.0089, which does not
  displace it as an achievable number because the accompanying substrate costs
  −0.057 to −0.105.
