---
task: Q-75
title: Biaxial strain-engineered Ir/Si heterofilm — does strain-tailored ε(iξ) beat unstrained Ir on the T1 floor?
date: 2026-08-29
agent: theorist (Fable / nullbreak-physicist)
type: falsifier
status: CLOSED — gate does not fire, hypothesis falsified, strain axis closed
compute: CPU-only, no Docker, no SCUFF-EM
script: scripts/t1_strained_ir_floor.py
artifact: data/artifacts/q75/strained_ir_floor.json
tests: foundry/tests/test_strained_ir.py (12 fast)
---

# Q-75 — Biaxial strain-engineered Ir: a bounded negative

## 0. Verdict

**The gate does not fire. The hypothesis is falsified, and the strain axis is
closed by a bound rather than by a parameter ladder.**

| quantity | value |
|---|---|
| record of reference (frozen, read-only) | u\* = 1.4559003e7 J/m³ = **12.6356 orders**, band ±0.1411 |
| pre-registered gate | ≥ **+0.10 orders** ⇒ fires |
| Δ at the hypothesis's own heterofilm, Ir/Si(001) | **+0.000008 orders** (ε∥ = +0.033 %) |
| Δ at the best real strained option, Ir/SrTiO₃(001) | **+0.000397 orders** (ε∥ = +1.719 %) |
| Δ over the realistic strain bracket, \|ε∥\| ≤ 2 %, nominal coefficients | **−0.00053 … +0.00046 orders** |
| **sup over the whole physical (f-sum-consistent) strain-reachable set, \|ε∥\| ≤ 2 %** | **+0.0137 orders** |
| **sup over the same set at the extreme bracket \|ε∥\| ≤ 5 %** | **+0.0362 orders** |
| ceiling if the f-sum rule is *dropped* (unphysical, see §6) | +0.1057 orders |
| independent second closure: the strain template inside the cell | **−0.105 … −0.471 orders** |

The physical supremum, **+0.0362 orders**, is a factor 2.8 below the gate and
sits *inside* the record's own ±0.1411 reflection-plane systematic band — i.e.
the entire strain axis is smaller than the floor's existing error bar. No
SCUFF-EM design run is warranted.

The bound is not a sweep. It is a corner supremum over a box that contains
every strain-reachable ε(iξ), justified by two verified monotonicity facts
(pins P6, P7) plus one exact constraint (the optical f-sum rule).

---

## 1. What the hypothesis asked

> Epitaxial Ir on Si sustains biaxial strain, which shifts the band structure
> and therefore the Drude parameters (ω_p, γ) and the interband oscillator
> positions. Strain-tailored ε(iξ) might beat unstrained Ir on the T1 floor.

Three separable claims: (a) the strain exists; (b) it changes ε(iξ)
appreciably at the frequencies the floor samples; (c) the change is in the
helpful direction and survives the geometry cost. All three fail, (a) and (c)
outright and (b) quantitatively.

---

## 2. Literature

### 2.1 What exists and is measured

| # | quantity | value used | source | grade |
|---|---|---|---|---|
| L1 | Ir single-crystal elastic constants | C₁₁ = 596, C₁₂ = 252, C₄₄ = 270 GPa | MacFarlane, Rayne & Jones, *Phys. Lett.* **20**, 234 (1966) | MEASURED |
| L2 | Ir bulk modulus (DAC) | B₀ = 339(3) GPa, B′ = 5.3(1), to 140 GPa | Monteseguro et al., *Sci. Rep.* **9** (2019) | MEASURED |
| L3 | Ir bulk modulus (DAC, second spine) | B₀ = 360 GPa, B′ = 6.0, to 35 GPa | Anzellini et al. (as tabulated in arXiv:2401.12894) | MEASURED |
| L4 | Ir phonon / thermodynamic Grüneisen | γ_th ≈ 2.2–2.4 at 300 K | arXiv:2401.12894 (QHA, LDA/PBEsol/PBE), cf. White et al. | MEASURED/DFT — **not** the optical coefficient, see §3.3 |
| L5 | Ir lattice parameter | a = 3.8390 Å (fcc) | standard; consistent with the repo's D_ML_IR = a/√3 = 0.2217 nm | MEASURED |
| L6 | Si, SrTiO₃, MgO lattice parameters | 5.43095, 3.905, 4.2117 Å | standard crystallographic | MEASURED |
| L7 | Ir/Si interface chemistry | Ir on Si reacts; bilayer of IrSi-like silicide + Ir overlayer; IrSi₃ epitaxy on Si(111)/(001) at 1000–1100 °C | *Phys. Rev. B* **35**, 9073 (1987) (chemical reaction + Schottky barrier at Ir/Si); *Inorg. Mater.* **39**, 447 (2003) (IrSi₃ phase/orientation on Si) | MEASURED |
| L8 | Ir epitaxy on oxides | Ir(001) on SrTiO₃/Si(001) as a scalable diamond-heteroepitaxy template; Ir(111) on α-Al₂O₃ via domain-matching epitaxy | *Diamond Relat. Mater.* (2016), Elsevier PII S0925963516300905; *Appl. Surf. Sci.* (2026), Elsevier PII S0169433226010767 (DOIs not resolved on this box — cited by PII, title verified) | MEASURED |
| L9 | strain-tuned Casimir precedent | strained graphene: strain direction strongly tunes the Casimir interaction — **but the effect is "relatively weak when the substrate is metallic"** | Phan & Viet, *Phys. Status Solidi RRL* (2015), arXiv:1410.8172, doi:10.1002/pssr.201409421 | MEASURED (theory paper, published) |
| L10 | Ir unstrained ε(iξ) | model of record, spine A | `scripts/t1_ir_eps_ixi.py` (Schmitt 2022 + Hass 1967 + Windt 1988 + Henke 1993, KK); imported **byte-untouched** | MEASURED (repo audit-grade) |

### 2.2 What does not exist (explicit negative)

Searched Semantic Scholar (bulk + relevance), arXiv API, and general web for:
pressure/strain dependence of the plasma frequency in transition metals;
piezo-optical or strain-optical coefficients of Ir; deformation potentials of
5d interband transitions; strained-Ir optical constants.

**No measured strain-optical, piezo-optical or pressure-optical coefficient
for iridium exists.** Nor could one be found for any 5d transition metal in a
form usable as ∂lnω_j/∂lnV. This is the same class of documented data gap as
the missing Ir Hamaker constant (Ir promotion audit V9) and the missing Ir
hydrodynamic β. The coupling is therefore **constructed** (§3.3) and
**bracketed**, and the verdict is deliberately arranged not to depend on it
(§5, §6).

Tooling note: OpenAlex was not used (known hour-scale IP blocks on this box);
Semantic Scholar's *bulk* endpoint returns 0 for natural-language queries —
it needs boolean/phrase syntax — and its relevance endpoint 429s aggressively.
arXiv's API is thin on elemental-metal strain-optics, which is itself the
signal.

---

## 3. Coefficient provenance — measured vs constructed

### 3.1 MEASURED: the strain → volume map

Biaxial in-plane strain ε∥ with a free surface normal gives, from L1 alone:

* (001): ε_zz = −2C₁₂/C₁₁ · ε∥ ⇒ **ΔV/V = 1.1544 ε∥**
* (111): ε_zz = −2(C₁₁+2C₁₂−2C₄₄)/(C₁₁+2C₁₂+4C₄₄) · ε∥ ⇒ **ΔV/V = 1.4862 ε∥**

The (111) value is used throughout because it is the larger — i.e. the
choice generous to the hypothesis. Compression ratio r ≡ V₀/V = 1/(1 + ΔV/V).

Biaxial moduli from the same constants: Y(001) = 635 GPa, Y(111) = 817 GPa
(pin P4). Cross-check: Voigt B = (C₁₁+2C₁₂)/3 = 366.7 GPa vs the DAC bracket
339–360 GPa (L2, L3), agreement 4.9 % (pin P4c).

### 3.2 MEASURED: the unstrained ε(iξ)

`t1_floor_volumetric.eps_ir` (Drude + 4 oscillators, ω_p = 1.36301e16 rad/s,
γ = 3.39944e14 rad/s, oscillators at 0.68 / 2.7 / 14 / 73 eV) is imported and
never edited. Zero strain returns it **bit-for-bit** in every arm — asserted
in pin P1 and in `test_zero_strain_is_the_exact_identity`.

### 3.3 CONSTRUCTED (bracketed): the strain-optical coupling

Strain enters as Grüneisen exponents on the model's own channels:

    ω_p → ω_p r^Ω_p ,   γ_D → γ_D r^(−Ω_γ) ,   ω_j → ω_j r^γ_ib

Nominal values, and where they come from:

| exponent | nominal | construction |
|---|---|---|
| γ_ib (interband) | **5/3** | Harrison d-band scaling V_ddσ ∝ d⁻⁵ ⇒ bandwidth W ∝ V^(−5/3) (Harrison, *Electronic Structure and the Properties of Solids*, 1980). Free-electron sp scaling would give 2/3. |
| Ω_p (plasma) | **4/3** | ω_p² ∝ n/m\*, n ∝ V⁻¹, m\* ∝ 1/W ∝ V^(5/3) ⇒ Ω_p = 4/3. A rigid free-electron mass gives exactly 1/2. |
| Ω_γ (damping) | **0** | not load-bearing: the floor's measured elasticity in γ_D is **−0.0090** (§4), i.e. a 2 % change in the damping moves the floor by 1e−4 orders. |

**Bracket carried: γ_ib, Ω_p ∈ [2/3, 3].** The ceiling 3 is ~1.8× the d-band
scaling and larger than any interband Grüneisen parameter reported for a
metal. L4 (the *phonon* Grüneisen, 2.2–2.4) is deliberately **not** used as
the optical coefficient — it is a lattice-anharmonicity quantity, not a
band-energy deformation potential — but it is noted here because it sits
inside the bracket and so the bracket is not obviously stingy.

### 3.4 EXACT (not a modelling choice): the f-sum rule

For a Drude+Lorentz representation, S ≡ ω_p² + Σ_j C_j ω_j² is exactly the
total oscillator strength, S = n_e e²/(ε₀ m_e) with n_e = Z/V. Strain moves
atoms; it does not create or destroy electrons. Therefore

    S(r) = r · S₀    EXACTLY.

Two arms are carried and always labelled:

* **SR** — the rule enforced (ε−1 renormalised so S(r) = r S₀). Physical.
  Exactness verified to 1e−12 at four strains (pin P2).
* **FREE** — the rule dropped (oscillators dilate at fixed C_j). At ε∥ = −5 %
  this **creates 19.5 % more optical electrons than iridium has** (pin P2b).
  Unphysical; carried only as a generosity ceiling and marked `FREE*`
  everywhere.

The model's own S₀^(1/2) = 42.4 eV, consistent with the fit stopping short of
the deep core (Ir audit V2 documents the ~87 % f-sum closure).

---

## 4. What the floor actually responds to

Measured elasticities d log₁₀(u)/d log₁₀(parameter), on the frozen record path
(s = 0.7 nm, t\* = 0.5203 nm, N3 SRM + N3b maximin tunnelling, m = 24, n = 64):

| channel | elasticity |
|---|---|
| ω_p | **+0.3115** |
| γ_D (damping) | −0.0090 |
| ω_j (oscillator positions) | +0.7562 |
| C_j (oscillator amplitudes) | +0.5876 |
| uniform amplitude a on (ε−1) | E_amp = **+0.7396** |
| uniform spectral dilation λ | E_dil = **+1.0517** |

Sum-rule-consistent strain moves λ = r^γ and a = r^(1−2γ) *together*, so the
whole strain response collapses to a single line:

    d(orders)/d log₁₀ r  =  E_amp + γ (E_dil − 2 E_amp)  =  +0.7396 − 0.4274 γ

**This is the physics result of Q-75.** The coefficient crosses zero at
γ = 1.730 — and the nominal d-band value is 5/3 = 1.667. *The f-sum rule very
nearly cancels the strain response of ε(iξ) identically at the coefficient
Ir is expected to have.* Amplitude loss and spectral dilation are two nearly
equal and opposite effects: compressing the lattice pushes the bands up in
frequency (helps, +E_dil·γ) while the same compression spreads a
nearly-fixed amount of oscillator strength over a wider spectral range at
fixed ξ (hurts, E_amp·(1−2γ)).

A non-obvious corollary, reported because it is the opposite of the naive
expectation: for γ > 1.73 the favourable direction is **tension**, not
compression — moving fixed spectral weight *down* in frequency raises ε(iξ)
for ξ above the oscillator. Both signs are swept regardless.

---

## 5. Achievable strain — the range, and why Ir/Si is the worst possible choice

Computed from the tabulated lattice parameters (L5, L6), ε∥ = (a_sub,eff −
a_Ir)/a_Ir:

| substrate / relation | a_sub,eff (Å) | ε∥ |
|---|---|---|
| **Si(001), Ir 45°-rotated (Ir[110]‖Si[100])** | 3.8403 | **+0.033 %** |
| SrTiO₃(001) cube-on-cube | 3.9050 | +1.719 % |
| MgO(001) cube-on-cube | 4.2117 | +9.708 % (relaxes; domain-matching in practice) |
| MgO(001), Ir 45°-rotated | 2.9781 | −22.4 % (not a coherent relation) |

Two independent killers for the specific system named in the hypothesis:

1. **Ir is lattice-matched to Si.** a_Ir·√2 = 5.4293 Å vs a_Si = 5.43095 Å.
   The 45°-rotated cube-on-cube relation — the one an Ir film on Si(001)
   actually wants — is matched to **3.3 parts in 10⁴**. The Ir/Si heterofilm
   supplies essentially *zero* strain even in the ideal, chemically-inert
   case. The hypothesis picked the one substrate in the palette that cannot
   strain iridium.
2. **Ir/Si is not chemically available anyway.** Ir on Si reacts to IrSi and
   IrSi₃ (L7); a 0.52 nm (≈2.3 ML) film of *elemental* Ir on Si is not a
   stable object. Anything grown there is a silicide, which is a different
   material with a different (weaker, more dielectric-like) ε(iξ) — a
   materials substitution, not a strain lever, and one already covered in
   sign by the Q-70 ceiling argument.

Range actually adopted:

* **realistic |ε∥| ≤ 2 %** — brackets the best coherent option in the palette
  (Ir/SrTiO₃ at +1.72 %) and matches what coherent metal-on-oxide epitaxy
  demonstrates. Biaxial stress at 2 % is 16.3 GPa = 0.04 B.
* **extreme |ε∥| ≤ 5 %** — carried as a deliberately unreachable bracket.
  Biaxial stress 40.9 GPa = 0.11 B, of order the ideal-strength scale; no
  metal film holds this coherently.

Film thickness is **not** the binding constraint: at t\* = 0.5203 nm (≈2.3 ML)
the Matthews–Blakeslee critical thickness exceeds the film for any mismatch in
this range, because a misfit dislocation costs more than the elastic energy it
relieves at h ≲ b. The limits are the substrate palette and the material's
strength.

---

## 6. Floor results across the full strain bracket

Record path, s = 0.7 nm, t = t\* = 0.5203 nm, m = 24, n = 64. Baseline
reproduces u\* = 1.4559003e7 J/m³ to 1.8e−8 (pin P0).

### 6.1 Ladder at the nominal coefficients (γ_ib = 5/3, Ω_p = 4/3)

| ε∥ | ΔV/V | r = V₀/V | Δorders (SR, physical) | Δorders (FREE\*, f-sum-violating) |
|---:|---:|---:|---:|---:|
| −5.00 % | −7.43 % | 1.08028 | **−0.00149** | +0.05561 |
| −3.00 % | −4.46 % | 1.04667 | −0.00083 | +0.03291 |
| −2.00 % | −2.97 % | 1.03064 | −0.00053 | +0.02180 |
| −1.00 % | −1.49 % | 1.01509 | −0.00026 | +0.01083 |
| 0 | 0 | 1.00000 | 0.00000 | 0.00000 |
| +1.00 % | +1.49 % | 0.98536 | +0.00024 | −0.01069 |
| +2.00 % | +2.97 % | 0.97113 | +0.00046 | −0.02124 |
| +3.00 % | +4.46 % | 0.95732 | +0.00066 | −0.03166 |
| +5.00 % | +7.43 % | 0.93083 | **+0.00101** | −0.05212 |

At the coefficients Ir is expected to have, the entire ±5 % strain axis moves
the floor by **one part in a thousand of an order**. Evaluated at the two
substrates that actually exist:

| substrate | ε∥ | Δorders (SR, nominal) |
|---|---:|---:|
| Si(001), Ir 45°-rotated — the hypothesis's own heterofilm | +0.033 % | **+0.000008** |
| SrTiO₃(001) — the best strained option in the palette | +1.719 % | **+0.000397** |

i.e. four to five decimal places below the ±0.1411 band on the record.

(The ladder's sign at nominal exponents differs slightly from the single-γ
line of §4 because the ladder gives the Drude channel its own exponent
Ω_p = 4/3 < γ_ib = 5/3. The two constructions disagree at the third decimal
place of an order — which is the point.)

### 6.2 Corner supremum over the strain-reachable set

|E| is monotone in ε pointwise (pin P6, four amplitudes) and Δorders is
log-linear in r (pin P7, residual 1.2e−5 over r ∈ [0.95, 1.05]). The
supremum over each box is therefore attained at a corner, and every corner is
evaluated explicitly (2 strain signs × 2 γ_ib × 2 Ω_p).

| strain set | arm | sup Δorders | at |
|---|---|---:|---|
| \|ε∥\| ≤ 2 % (realistic) | **SR (physical)** | **+0.01371** | ε∥ = −2 %, γ_ib = 0.67, Ω_p = 3.00 |
| \|ε∥\| ≤ 2 % | FREE\* | +0.04155 | ε∥ = −2 %, γ_ib = 3, Ω_p = 3 |
| \|ε∥\| ≤ 5 % (extreme) | **SR (physical)** | **+0.03618** | ε∥ = −5 %, γ_ib = 0.67, Ω_p = 3.00 |
| \|ε∥\| ≤ 5 % | FREE\* | +0.10563 | ε∥ = −5 %, γ_ib = 3, Ω_p = 3 |

t\* re-optimisation was run on the best corner (generous to the hypothesis):
t\* moves 0.5203 → 0.5113 nm and adds **+0.00004 orders**. The unstrained
control re-optimises to 0.5203 nm at +0.00000, so the t\*-search residual is
zero and the record's t\* is confirmed optimal.

### 6.3 The one arm that touches the gate, and why it is a bug not a result

The only configuration reaching +0.10 orders is the FREE\* corner at
ε∥ = −5 %, γ_ib = Ω_p = 3, giving **+0.1057**. It requires, simultaneously:

1. dropping the optical f-sum rule — at −5 % it asserts that compressing
   iridium by 7.4 % in volume adds **19.5 %** more electrons to its optical
   sum rule (pin P2b). The Thomas–Reiche–Kuhn sum rule is exact; this is
   F3-class (a number obtained by violating an exact identity is a bug);
2. an interband Grüneisen parameter of 3 *and* a plasma-frequency Grüneisen of
   3 — ~2× and ~2.3× the standard d-band and band-mass scalings;
3. 5 % coherent biaxial strain in a metal at 41 GPa biaxial stress.

Drop only requirement (1) and the same corner gives +0.0362. Drop only (3)
and it gives +0.0416. The gate verdict is taken on the **physical** supremum,
+0.0362, as the pre-registration intends.

### 6.4 Inversion — how big would the coupling have to be?

Solving c(γ) = ±0.10/|log₁₀ r| on the sum-rule line of §4:

| strain | needed \|c\| (orders per decade of r) | needed γ_ib |
|---|---:|---|
| \|ε∥\| = 2 % | 7.86 | ≥ −16.7 (tensile branch) or ≤ 20.1 (compressive) |
| \|ε∥\| = 5 % | 3.21 | ≥ −5.8 (tensile branch) or ≤ 9.3 (compressive) |

To fire the gate at the extreme 5 % bracket, iridium's interband Grüneisen
parameter would have to be ≈ 6–9 in magnitude — i.e. the 5d bandwidth would
have to change by a factor comparable to itself under a few per cent of
strain. Nothing of that size has been reported for any metal. This is the
queue's own risk statement made quantitative: band shifts are ~10 meV per %
strain against a ~1–35 eV sampling band, so the material-level effect is a
fraction of a per cent, and the f-sum rule then cancels most of *that*.

---

## 7. Second, independent closure — the template costs period

Strain must be imposed by a substrate, and in a *periodic supply stack* the
substrate is inside the unit cell. Geometry priced:
`[ Ir(t\*) | template(t_sub) | Ir(t\*) ] | vac(0.7 nm)`.

| template | period (nm) | u/u₀ | Δorders |
|---|---:|---:|---:|
| Si 0.5 nm | 2.241 | 0.71491 | **−0.14575** |
| Si 1 nm | 2.741 | 0.58236 | −0.23481 |
| Si 2 nm | 3.741 | 0.42741 | −0.36915 |
| Si 3 nm | 4.741 | 0.33801 | −0.47106 |
| **CEILING: Ir template 0.5 nm** | 2.241 | 0.78491 | **−0.10518** |
| CEILING: Ir template 2 nm | 3.741 | 0.49823 | −0.30257 |

The Ir-template row is a **model-free ceiling on the whole family**: by the
Q-70 P7 argument, any template with ε ≤ ε_Ir pointwise loses at least as much,
and even a template made of more iridium loses −0.105 orders because t\*
already prices the last nanometre of period.

So the thinnest conceivable template costs **−0.105 orders**, against a
best-case ε-channel gain of **+0.036 orders** at strain levels no metal film
sustains. The two channels are independent and both point the same way: the
lever is worth about a third of what it costs, at its most generous.

---

## 8. Reproduction

```
source /home/filip/nullbreak/.venv/bin/activate
python scripts/t1_strained_ir_floor.py --check          # pin battery, ~35 s
python scripts/t1_strained_ir_floor.py --all --json     # full run, ~4 min
pytest foundry/tests/test_strained_ir.py -q             # 12 fast tests, 4.7 s
```

Logged run of record: `data/artifacts/q75/q75_full_run.log` (2026-08-29,
exit 0, **23/23 pins PASS, 0 FAIL**); machine-readable
`data/artifacts/q75/strained_ir_floor.json`. Every number in this report is
in one of those two files.

Pins: P0 record reproduction (1.8e−8); P1/P1b zero-strain identity bit-for-bit
in all three arms; P2 f-sum exactness to 1e−12 ×4, P2b documented FREE\*
violation; P3 ε(iξ) real/≥1/monotone/→1 on the extreme arms; P4/P4b/P4c
elastic algebra + DAC cross-check; P5 Ir/Si lattice match; P6 |E| monotone in
ε ×4; P7 log-linearity residual 1.2e−5; P8 freezing the SRM/tunnelling
corrections at the record parameterisation is *generous* (letting the junction
feel a strained ω_p lowers u by 1.6 %).

---

## 9. Firewall check

**F1** no vacuum-energy extraction — this is an equilibrium T = 0 Casimir
energy density of a static stack; nothing is cycled and nothing is withdrawn.
**F2** no reactionless thrust — no propulsion claim appears.
**F3** no QI-violating number — no sampling time and no QI quantity is
computed; and the one arm that reaches the gate does so by violating an exact
optical sum rule, which is reported *as a bug-class configuration*, not as a
result (§6.3).
**F4** no dates, no "portal by" language.
The 12.6356 record and its ±0.1411 band are read-only inputs; nothing in this
task edits them, and the unstrained Ir ε(iξ) of record is byte-untouched.

---

## 10. Consequences for the queue

* The **strain axis is closed**, for iridium and by the structure of the
  argument for any 5d metal on this floor: the effect is bounded by the f-sum
  rule to a near-cancellation, and whatever survives is smaller than the
  template's period cost.
* The generalisable lesson (third instance now, after Q-57 and Q-70): *a
  falsifier dies properly when you find the exact constraint the lever must
  respect.* Q-57 used the Wiener bound, Q-70 used the ε ≤ ε_Ir coat ceiling,
  Q-75 uses the optical f-sum rule. In all three cases the bound was cheaper
  than the sweep and does not depend on the modelling choices.
* **Corollary worth keeping**: the floor's response to *any* uniform
  reshaping of ε(iξ) is now measured — E_amp = +0.740, E_dil = +1.052. Any
  future material-perturbation hypothesis can be pre-screened in one line
  before a floor run is scheduled: if the perturbation is sum-rule-preserving
  and its spectral dilation is γ ≈ 1.7, it does nothing.
