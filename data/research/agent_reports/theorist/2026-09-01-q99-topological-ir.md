---
tags: [t1, theorist, casimir, ir, surface-state, rashba, dirac, topological, lifshitz, f-sum, q-99]
type: agent-report
date: 2026-09-01
task: Q-99 — topological-surface d-band engineering in Ir
script: scripts/t1_q99_topological_ir.py (--check = 38 gates PASS, 1.9 s;
        --all --json ≈ 25 s)
artifact: data/artifacts/q99/t1_q99_topological_ir.json
anchors: Ir |E_flat(5 nm)| = 4.129e-4 J/m² (foundry/tests/test_ir_dielectric.py;
         reproduced 4.129250e-4, dev 6e-5);
         Ir floor flat pair 2.778e-2 local / 2.649e-2 worst-tunneling (N8 §6;
         reproduced 2.7775018e-2 local, dev 1.8e-4);
         band weight 1–35 eV = 83.00 %, median ξ = 7.58 eV (M03 forensics via
         the Q-80 ruling);
         Q-51 zero-standoff graphene sheet +0.159 (model) / +0.285 (ceiling)
         on the N8 record path (data/artifacts/q51/graphene_ir.json)
status: delivered — VERDICT NEGATIVE, falsifier CLOSED by a model-free bound
---

# Q-99 — Topological / Dirac surface states on Ir: NEGATIVE, closed by an f-sum bound

## §0 Verdict

**The falsifier does NOT fire. CLOSED.** No engineered surface state on Ir —
Dirac cone, Rashba band, quantum-well resonance, or any other — can beat bulk
Ir's ε(iξ) by ≥ 0.05 orders at 0.7 nm, and the closure is by a **bound, not by
enumeration**.

The bound is one sentence of bookkeeping: **a surface state cannot add
electrons.** It can only redistribute the oscillator strength that already
belongs to the top atomic layer of Ir. Grant the engineering *everything* —
strip the entire valence f-sum of one Ir(111) layer (9 e⁻/atom × 1.5670e19
atoms/m² = 1.4103e20 e⁻/m²) out of the bulk and re-emit it as a
zero-thickness, undamped sheet sitting at the outermost lattice plane, i.e.
all the weight at ω → 0, which is the *pointwise maximum* of χ_A(iξ) over
every causal, passive spectral placement (gate G8) — and the result is

> **H-A: −0.0211 orders at 5 nm, −0.0106 orders at 0.7 nm.**

Negative. The best possible surface state is worse than no surface state,
because burying the Ir surface by one interlayer spacing (d₁₁₁ = 2.2164 Å)
costs −0.4399 orders at 0.7 nm (row H-0) and the sheet claws back only
0.4293 of those 0.4399 orders. There is no spectral placement, no cone
degeneracy and no Rashba parameter that changes this, because the bound is
over all of them.

The **measured** candidates do not come close to saturating even that bound —
they carry ×452 less spectral weight than it grants. The one Ir surface state with hard published numbers — Varykhalov's
Ir(111) Rashba state — is a **2DEG carrying 3.12e17 e⁻/m², which is
2.21e-3 of one atomic layer**, and its Drude sheet prices at
**+0.0003 orders at 5 nm, +0.0017 at 0.7 nm** — the gate is missed by ×29
even before the redistribution debit is charged, and by construction if it is.
Under 1 ML graphene (E_B 340 → 190 meV) it is smaller still (+0.0009); the
graphene-island-gated resonance smaller again (+0.0008).

**A single non-degenerate topological Dirac cone is exactly ¼ of graphene**
(σ_inter = g·e²/16ħ, g = 1 vs g = 4; gate G3 pins the ratio at 0.25 to
machine precision), and graphene on Ir is already a closed negative (Q-51,
Q-69). So the strongest form of the Q-99 hypothesis — "engineer a perfect
massless Dirac cone into the Ir surface" — buys **+0.0177 orders at 0.7 nm on
the zero-volume, zero-standoff, double-counting arm**, i.e. ×2.8 under the
gate on an arm that is impossible by construction, and **+0.0018 once the
surface band's own finite width (3 eV) is respected**.

Three arms in the table do clear +0.05. **None is headroom**, and all three
are the same known non-mechanism:
- C-A/C-B (+0.1123/+0.0884 @0.7 nm) **double-count** — a full extra atomic
  layer of electrons pasted on top of unmodified bulk Ir;
- D4/D4b (+0.0689/+0.0817) are the **graphene** sheet, which brings its own
  carbon atoms and is separately closed by Q-51 on every physical placement;
- L/B (up to +0.2746/+0.7965) simply **multiply Ir's valence electron
  density** by k, which is roadmap **P8's currency with no identified
  mechanism**.

The Q-99 axis is therefore a corollary of P8, not a new door: *the T1 supply
lever at the gap-facing surface is an electron-count problem, and topology
does not change electron count.*

**Falsifier status: CLOSED (negative).** Gate +0.05 orders at 0.7 nm; best
physically-parameterised arm +0.0017; model-free ceiling over the entire
class −0.0106. Frozen invariants (u\* 1.4559003e7, 12.6356, ±0.1411, 15.24)
untouched. F1–F4 clean — every number is a static T = 0 equilibrium Casimir
energy, no sampling time, no QI claim.

---

## §1 Sources

Literature phase: `data/research/agent_reports/researcher/2026-09-01-q99-topological-ir-lit.md`.

**Used, with numbers:**

1. **Varykhalov, Sánchez-Barriga, Marchenko, Minár, Krivenkov, Rader et al.,
   PRL 108, 066804 (2012)**, arXiv:[1104.3308](https://arxiv.org/abs/1104.3308)
   — Ir(111) Rashba-split surface state. Band bottom E_B = 0.340 eV below
   E_F; Rashba coefficient α_R = 1.3–1.5 eV·Å; total momentum splitting
   2δk = 0.075 Å⁻¹. Under 1 ML graphene the band bottom shifts to 0.190 eV
   with the splitting unchanged. **Important caveat carried forward from the
   researcher phase: this is a Rashba-split free-electron-like parabola, NOT
   a linear Dirac cone. "Topological protection" is asserted from spin
   texture, not from a measured Z₂ invariant.**
2. **"Local Gating of an Ir(111) Surface Resonance by Graphene Islands",**
   arXiv:[1205.1999](https://arxiv.org/abs/1205.1999) — under-island
   resonance E₀ = −160 meV, m\* = −0.18 mₑ (hole-like). This is the queue's
   "quantum-well confinement" leg.
3. **Pletikosić et al., PRL 102, 056808 (2009)** — graphene/Ir(111) Dirac
   point +0.10 ± 0.02 eV above E_F, v_F ≈ 5.2–5.5 eV·Å. Used only to confirm
   the graphene overlayer is essentially undoped, which is the Q-69 finding.
4. **Ir(111) structure**: fcc a = 3.839 Å (CRC) ⇒ areal density
   4/(√3 a²) = 1.5670e19 m⁻² (brief's 1.57e19 reproduced to 0.19 %,
   gate G6), interlayer spacing d₁₁₁ = a/√3 = 2.2164 Å, bulk number density
   4/a³ = 7.070e28 m⁻³ (identity n_areal/d₁₁₁ = n_bulk pinned exactly, G6).

**Repo priors reused, not re-derived:**

- `scripts/lifshitz_ref.py` — frozen `eps_ir` (Drude + 4 oscillators,
  IR_WP/IR_G/IR_C/IR_W) and the T = 0 half-space Lifshitz quadrature. Gate G0
  shows this work reproduces `lifshitz_E_per_A` **bit-for-bit** (rel. dev.
  exactly 0 at both gaps).
- `scripts/t1_graphene_ir.py` + `data/artifacts/q51/graphene_ir.json` (Q-51,
  2026-08-28) — sheet-on-half-space treatment, Model A/Model B graphene
  χ_A(iξ), the +0.159/+0.285 zero-standoff ceiling arms. Gate G3 shows the
  g = 4 Dirac sheet built here is *identical* to Q-51's `chi_A_A` to machine
  precision.
- Q-69 (SHARED_MEMORY 2026-08-29) — doped-graphene-on-Ir arms; general result
  **"doping is a low-frequency lever and the 0.7 nm floor is a
  high-frequency market"**, worth +0.0002…+0.0063 orders. This report
  independently re-derives the same conclusion for a *different* carrier
  system (a metal surface state rather than a 2D overlayer) and it holds
  with the same numbers to a factor of ~2.
- Q-70 (2026-08-29) — IrO₂ coat on the Ir floor plates: **−0.22 orders at
  0.3 nm, −0.49 at 1 nm**, and the family-wide "even a coat of Ir itself
  loses −0.28 @1 nm" ceiling. This is why SrIrO₃/IrO₂ are excluded below
  rather than priced.
- Q-81 (2026-08-30) — palette screen conventions (gaps 5 nm and 0.7 nm; the
  worst-tunneling floor convention 2.649e-2 vs 2.778e-2 local; band median
  ξ = 7.58 eV). Copied exactly so Q-99 rows are comparable with Q-81 rows.
- `docs/t1-weyl-casimir-literature.md` (2026-07-18) — the θ-term /
  gyrotropic exclusion. Noted in §4, not redone.

**Excluded, with reason (per the researcher phase):**

- **SrIrO₃, IrO₂, Ir₁₋ₓPtₓTe₂** — real topological band structure, but (a) no
  optical numbers recoverable at abstract level, and (b) all are bulk
  compounds that fail the repo's "Ir + ≤ 3 nm foreign layer" buildability
  floor. IrO₂ is the borderline case (it could in principle be a native
  oxide skin) and is already priced by Q-70 at **−0.22 orders at 0.3 nm** —
  the closest thing to a native-monolayer arm — so pricing it again here
  would add nothing.

**NOT FOUND — recorded as a result, third consecutive literature null on this
axis:**

- **No ε(iξ), ε(ω) or σ(ω) has ever been published for ANY Ir surface state**
  (bare Rashba, graphene-covered, or gated). Every number in §3's candidate
  rows had to be *constructed* from ARPES band parameters. This extends the
  Q-51/Q-69 null ("no ε(iξ) for any graphene-on-metal stack, 2015–2026").
- No Bi/Ir(111), Pb/Ir(111) or Au/Ir heterostructure ARPES engineered for
  giant Rashba splitting exists (only the Ag(111) analogues).
- No "Ir Weyl semimetal" — searches redirect to IrO₂/IrTe₂ **nodal-line**
  compounds, which are bulk, not Ir-surface engineering.
- No Casimir calculation anywhere uses a *measured* Dirac-cone surface state
  with material-specific numbers; the Casimir+TI literature (PRB 88, 085421
  (2013); Universe 7, 237 (2021); arXiv:2503.13955) is generic
  axion-electrodynamics slab models or stanene.
- No Ir quantum-well-state ARPES; no numeric IrTe₂ Dirac parameters.

---

## §2 Method

### 2.1 The model: a surface state is a sheet conductivity on frozen bulk Ir

Every arm is a 2D sheet conductivity σ_s(iξ) at the Ir/vacuum interface, on
top of the **unmodified frozen** `lifshitz_ref.eps_ir`. Both plates are
engineered and identical, so the "two identical half-spaces" convention of
the frozen anchors is preserved exactly. Define the **areal susceptibility**

    χ_A(iξ) = σ_s(iξ) / (ε₀ ξ)      [metres]

which is the sheet limit of (ε_slab − 1)·t and is the quantity Q-51 uses.

### 2.2 Sheet-modified Fresnel coefficients (derived, then pinned)

Solving the interface problem with the surface-current boundary condition
n̂ × (H₂ − H₁) = σ_s E_∥, at ω = iξ, with κ_j = √(k² + ε_j ξ²/c²) and
k₀ = ξ/c:

**Sheet at the substrate surface (zero standoff, zero volume):**

    r_TM = (ε_s κ₀ − κ_s + χ_A κ₀ κ_s) / (ε_s κ₀ + κ_s + χ_A κ₀ κ_s)
    r_TE = (κ₀ − κ_s − χ_A k₀²)        / (κ₀ + κ_s + χ_A k₀²)

**Sheet at z = 0, vacuum standoff h, substrate below** (needed for the honest
redistribution arm, where the top Ir layer has been removed):

    ρ_p  = r_p^Fresnel · e^{−2 κ₀ h}
    P    = (1 + ρ_TM)/(1 − ρ_TM) + χ_A κ₀        →  r_TM = (P − 1)/(P + 1)
    Q    = (1 − ρ_TE)/(1 + ρ_TE) + χ_A k₀²/κ₀    →  r_TE = (1 − Q)/(1 + Q)

Both reduce algebraically to bare Fresnel at χ_A = 0 (gate G1, rel. dev.
exactly 0), the standoff form reduces to a bare Ir pair at gap d + 2h when
χ_A = 0 (gate G4, rel. dev. exactly 0), the non-retarded limit reproduces
Q-51's pin P9 identity ε_s → ε_s + k χ_A (gate G2, 4.8e-4), and the sheet
agrees with a thin-slab TMM of the same χ_A spread over t → 0 (gate G5,
0.6 % at t = 0.005 nm). Both r's are **monotone increasing in χ_A ≥ 0** —
this is what makes the ceiling argument in §2.4 a genuine supremum.

Energies use the *identical* log-ξ (1e11–1e19, 400 pts) × log-k (1e4–1e12,
400 pts) trapezoid grid as `lifshitz_ref.lifshitz_E_per_A`, so passing bare
Fresnel reproduces the frozen Ir anchor bit-for-bit (gate G0).

### 2.3 Sheet models

| model | σ_s(iξ) | provenance |
|---|---|---|
| massless Dirac interband, degeneracy g | g e²/(16ħ) (constant) | T = 0, μ = 0. graphene g = 4 → e²/4ħ = Q-51's SIGMA0. **A single non-degenerate topological cone has g = 1 = ¼ graphene.** |
| …with band cutoff W_c | (2σ_uni/π)·arctan(W_c/ξ) | KK transform of Re σ = σ_uni·θ(W_c − ω). A surface band carries no weight above its own width. |
| doped Dirac / 2DEG intraband | g e² E_F/(4πħ²(ξ+γ)) ≡ n_s e²/(m\*(ξ+γ)) | Standard 2D Drude. For a Dirac cone n_s/m\* → g E_F/(4πħ²)·… ; for a parabolic Rashba band it is literally n_s e²/(m\*(ξ+γ)). |
| band-limited 2DEG | closed form in the script docstring | Re σ truncated at the band width; removes the unphysical Drude tail. |
| δ-oscillator at ω₀ carrying weight W | 2Wξ/(π(ω₀²+ξ²)) | ⇒ χ_A = 2W/(πε₀(ω₀²+ξ²)) |
| **all weight at ω → 0** | 2W/(πξ) | ⇒ χ_A = 2W/(πε₀ξ²). **Pointwise maximum** over all placements of weight W. |

with the 2D f-sum rule W ≡ ∫₀^∞ Re σ(ω) dω = **π n_s e²/(2 m)** — the same
`W_PER_ELECTRON` convention Q-51 uses.

### 2.4 The model-free ceiling: a surface state cannot add electrons

The Q-99 hypothesis is that re-engineering the *d-band* at the Ir surface
changes the evanescent coupling. Re-engineering a band moves spectral weight;
it does not create carriers. The maximum weight available to a surface sheet
is therefore the valence f-sum of **one Ir(111) atomic layer**:

    n_layer = 9 e⁻/atom × 1.5670e19 atoms/m² = 1.4103e20 e⁻/m²
    W_layer = π n_layer e² / (2 mₑ) = 6.242e12 S·rad/s

(the bare mass mₑ is correct here: a band-restricted sum rule with m\* < mₑ
borrows its extra weight from higher bands, and is itself capped by the
bare-mass total — see §4.2).

Two accountings are priced:

- **Double-counting ceilings (C-A, C-B)** — the sheet is added *on top of the
  full bulk Ir ε(iξ)*, i.e. the same electrons are counted twice. Strict
  upper bounds, physically unreachable.
- **Honest redistribution (H-0, H-A, H-B)** — the top Ir layer is *removed*
  (Ir half-space recessed by d₁₁₁, gap held at the same physical value) and
  its weight re-emitted as the sheet at the **original outermost plane**,
  which is itself generous, since the removed layer's charge centroid sat
  d₁₁₁/2 further in.

Because |E| is monotone in each r², r is monotone in χ_A, and χ_A(iξ) is
maximised pointwise at every ξ by putting all the weight at ω → 0, row
**H-A is the exact supremum of the honest class** — over all cone
degeneracies, Fermi levels, effective masses, dampings and band widths at
once. Gate G8 verifies the monotonicity numerically (δ-oscillators at 0.5,
1, 3, 7.58, 20 eV all give 0.997 → 0.548 of the all-at-zero value).

### 2.5 Candidate parameter derivation (Phase 2)

The Rashba parabola E±(k) = ħ²k²/(2m\*) ± α_R k has its two band minima at
k₀ = m\*α_R/ħ², so the total momentum splitting between branches is 2k₀:

    m\*/mₑ = (ħ²/mₑ)·(2δk/2)/α_R,        ħ²/mₑ = 7.61996 eV·Å²

giving **m\* = 0.2198 mₑ (α_R = 1.3 eV·Å) or 0.1905 mₑ (α_R = 1.5)** — an
independent consistency check against arXiv:1205.1999's directly measured
|m\*| = 0.18 mₑ for the same surface, which agrees to 6–22 %. The Rashba pair
has two branches carrying one spin each, so the total DOS is m\*/(πħ²), the
same as an unsplit spin-degenerate parabola, and a band filled to depth E_B
holds

    n_s = m\* E_B / (π ħ²)

**Robustness note that matters more than the numbers:** the sheet response
depends only on n_s/m\* = E_B/(πħ²). It is *independent of m\* and hence of
α_R entirely.* The α_R = 1.3 vs 1.5 eV·Å bracket in the literature is
irrelevant to the pricing (visible as identical rows in §3), and only the
band-bottom depth E_B matters. This is a bracket that cannot be widened by
better measurement.

---

## §3 Results

All Δ are log₁₀|E_flat| relative to bulk Ir on the same pipeline. Baseline
(reproduced, not asserted): **|E_flat,Ir(5 nm)| = 4.129250e-4 J/m²**,
**|E_flat,Ir(0.7 nm)| = 2.7775018e-2 J/m²** (local). The third column is the
Q-81 generous convention (candidate local vs Ir's *worst-tunneling*
2.649e-2), a constant +0.0206 offset; the load-bearing column is Δ@0.7 nm.
**Gate = +0.05 orders.**

### 3.1 Model-free spectral-weight ceilings (Phase 1)

| arm | class | Δ@5 nm | Δ@0.7 nm | Δ@0.7/corr |
|---|---|---|---|---|
| C-A 1 layer f-sum, ALL at ω→0, **on** bulk Ir | ceiling (double-counts) | +0.0315 | **+0.1123** | +0.1329 |
| C-B 1 layer f-sum, δ @ 7.58 eV, **on** bulk Ir | ceiling (double-counts) | +0.0194 | **+0.0884** | +0.1090 |
| H-0 layer REMOVED, no sheet (cost of removal) | model | −0.0839 | **−0.4399** | −0.4193 |
| **H-A layer removed, weight re-emitted ALL at ω→0** | **redistribution ceiling** | **−0.0211** | **−0.0106** | +0.0100 |
| H-B layer removed, weight re-emitted @ 7.58 eV | redistribution | −0.0546 | −0.1154 | −0.0948 |

**H-A is the headline.** It is the supremum over the entire honest class and
it is negative at both gaps. C-A/C-B clear the gate only by counting one
atomic layer of Ir's electrons twice.

Note H-B ≈ −0.115: re-emitting the layer's weight at the band median — i.e.
roughly where Ir already keeps it — is *worse* than leaving it in the lattice,
because concentrating it in a plane is worth less than the geometric depth it
costs. The entire gain of H-A over H-B (+0.105) comes from moving weight
*down* in frequency, which is the Q-69 "doping is a low-frequency lever"
result seen from the supply side.

### 3.2 Idealised Dirac / topological cones (Phase 1b)

All rows are zero-standoff, zero-volume sheets on top of full bulk Ir — the
Q-34/Q-51 "impossible by construction" class.

| arm | Δ@5 nm | Δ@0.7 nm | Δ@0.7/corr |
|---|---|---|---|
| D1 single Dirac cone g = 1, no cutoff | +0.0027 | +0.0177 | +0.0383 |
| D1c single cone g = 1, band cutoff 3 eV | +0.0004 | +0.0018 | +0.0224 |
| D1d single cone g = 1, band cutoff 10 eV | +0.0009 | +0.0048 | +0.0254 |
| D4 g = 4 (graphene Model A) on Ir | +0.0106 | +0.0689 | +0.0895 |
| D4b graphene Model B (Q-51 f-sum-anchored) on Ir | +0.0170 | +0.0817 | +0.1022 |

**The ¼ ratio, explicitly:** σ_1cone/σ_graphene = e²/16ħ ÷ e²/4ħ = **0.25
exactly** (gate G3). The energy consequence is not exactly ¼ because r(χ_A)
is nonlinear, but it is close: D1/D4 = 0.0177/0.0689 = **0.257**.

**Cross-check against Q-51.** Q-51's zero-standoff arms are +0.159 (Model B)
/ +0.285 (f-sum-ceiling ε) as Δlog₁₀ **u** on the *N8 periodic record path*
(s = 0.7 nm, t\* = 0.5203 nm films, per-period energy density). This report's
D4b is the *same sheet* on the *flat half-space* path required by the Q-99
falsifier and the Q-81 palette convention, and gives **+0.0817** — same sign,
same class, about half the magnitude, because the record path's 0.52 nm films
are far more sensitive to a surface sheet than a semi-infinite half-space.
Both paths are consistent and both are conditional ceilings, not headroom.

**f-sum honesty of the constant-σ arms (gate G6b, Q-51 pin P4 precedent).**
χ_dirac ∝ 1/ξ while the one-Ir-layer ceiling falls as 1/ξ², so a constant-σ
sheet must eventually exceed it. The crossings are at **172.0 eV (g = 1)** and
**43.0 eV (g = 4)** — both above the 1–35 eV band that carries 83 % of the
0.7 nm floor energy. The D-rows are therefore f-sum-honest where the energy
actually lives. (For graphene the crossing is not a violation at all —
graphene brings its own carbon atoms; for a genuine *Ir* surface state it
would be, which is exactly why D1's honest counterpart is D1c/D1d.)

### 3.3 Measured Ir surface states (Phase 2)

Derived parameters:

| row | E_B (eV) | α_R (eV·Å) | m\*/mₑ | n_s (m⁻²) | n_s / n_layer |
|---|---|---|---|---|---|
| R1 bare Ir(111) Rashba SS | 0.340 | 1.3 | 0.2198 | 3.122e17 | 2.21e-3 |
| R1 bare Ir(111) Rashba SS | 0.340 | 1.5 | 0.1905 | 2.706e17 | 1.92e-3 |
| R2 Ir SS under 1 ML graphene | 0.190 | 1.3 | 0.2198 | 1.745e17 | 1.24e-3 |
| R2 Ir SS under 1 ML graphene | 0.190 | 1.5 | 0.1905 | 1.512e17 | 1.07e-3 |
| R3 graphene-island-gated resonance | 0.160 | — | 0.1800 | 1.203e17 | 8.53e-4 |

Pricing (γ = the repo's frozen Ir Drude damping, IR_G = 3.39944e14 rad/s =
0.2238 eV):

| row | variant | class | Δ@5 nm | Δ@0.7 nm | Δ@0.7/corr |
|---|---|---|---|---|---|
| R1 (α = 1.3 **and** 1.5 — identical) | Drude, γ = Ir γ | model | +0.0003 | **+0.0017** | +0.0223 |
| R1 | Drude γ→0 (= its own f-sum ceiling) | ceiling | +0.0004 | +0.0017 | +0.0223 |
| R1 | band-limited (cutoff 0.340 eV) | model | +0.0002 | +0.0011 | +0.0217 |
| R1 | ×2 generous n_s, γ→0 | ceiling | +0.0007 | +0.0035 | +0.0240 |
| R2 (α = 1.3 **and** 1.5 — identical) | Drude, γ = Ir γ | model | +0.0002 | +0.0009 | +0.0215 |
| R2 | Drude γ→0 | ceiling | +0.0002 | +0.0010 | +0.0215 |
| R2 | band-limited (cutoff 0.190 eV) | model | +0.0001 | +0.0004 | +0.0210 |
| R2 | ×2 generous n_s, γ→0 | ceiling | +0.0004 | +0.0019 | +0.0225 |
| R3 | Drude, γ = Ir γ | model | +0.0002 | +0.0008 | +0.0214 |
| R3 | Drude γ→0 | ceiling | +0.0002 | +0.0008 | +0.0214 |
| R3 | band-limited (cutoff 0.160 eV) | model | +0.0001 | +0.0003 | +0.0209 |
| R3 | ×2 generous n_s, γ→0 | ceiling | +0.0003 | +0.0016 | +0.0222 |

**Best measured-candidate arm: R1 at +0.0017 orders at 0.7 nm — ×29 under the
gate**, and that number is already generous (it double-counts: the sheet sits
on top of full bulk Ir; charging the redistribution debit makes it strongly
negative). The α_R degeneracy is real, not a copy-paste: as shown in §2.5 the
sheet response depends only on E_B.

**Graphene overlayer itself — transcribed from Q-51/Q-69, not re-derived:**
slab coating **−0.169** orders, sheet at the measured 0.338 nm
graphene/Ir(111) physisorption height **−0.280**, re-optimised Ir core under
the coat **−0.134**, buildable 5 nm cell −0.03…−0.12; doping worth
**+0.0002…+0.0063** (Q-69). Every physically placeable graphene arm is
negative. So candidate #2 loses on *both* components: its Ir-derived Rashba
part is +0.0009, and the graphene that shifted it there costs −0.280.

### 3.4 Modified-ε surface layer — "d-band engineering" (Phase 1c bonus)

ε_layer(iξ) = 1 + k[ε_Ir(iξ) − 1]. **χ-scaling, not literal k·ε_Ir**: the
literal form saturates at ε → k as ξ → ∞ and violates the f-sum rule, so it
is not a causal passive material. χ-scaling is the physical reading of "k×
more polarizable" and is exactly "k× the valence electron density".

| arm | Δ@5 nm | Δ@0.7 nm |
|---|---|---|
| k = 1.5, t = 1 nm | +0.0384 | +0.1001 |
| k = 2, t = 1 nm | +0.0691 | +0.1722 |
| k = 3, t = 1 nm | +0.1185 | +0.2746 |
| k = 1.5, t = 0.3 nm | +0.0146 | +0.0637 |
| k = 2, t = 0.3 nm | +0.0269 | +0.1125 |
| k = 3, t = 0.3 nm | +0.0483 | +0.1868 |

**k needed for +0.05 orders at 0.7 nm: k\* = 1.226 at t = 1 nm, k\* = 1.379
at t = 0.3 nm.**

**Does the f-sum permit k\*?** No, and the repo has already closed this three
separate ways. k = 1.226 means a 1 nm skin holding **22.6 % more valence
electrons per unit volume than iridium**, which at 7.070e28 e-sites/m³ and
9 valence e⁻/atom is the densest entry in the entire T1 palette. Q-81 screened
every lanthanide/actinide with primary data and the best reached 0.583× Ir
(kill-bound envelope 0.970×, i.e. **k < 1 even when granted its whole f-sum
residual**). Q-70 closed the whole coating family with a model-free bound
(ε ≤ ε_Ir pointwise ⇒ even a coat of Ir itself loses −0.28 @1 nm). Q-82 closed
all flat 1-D structuring by an admittance argument. **There is no known
material with k > 1 on Ir**, so k\* = 1.226 is not a small ask, it is the
same P8 no-mechanism ask restated in thinner packaging.

### 3.5 Robustness sweeps (Phase 1d)

**(a) How deep can the engineering reach?**

| arm | class | Δ@5 nm | Δ@0.7 nm |
|---|---|---|---|
| H-A(N=1) top 1 layer redistributed | **redistribution ceiling** | −0.0211 | **−0.0106** |
| H-A(N=2) top 2 layers redistributed | not-a-surface-state | −0.0174 | +0.0571 |
| H-A(N=3) top 3 layers redistributed | not-a-surface-state | −0.0054 | +0.1162 |
| H-A(N=4) top 4 layers redistributed | not-a-surface-state | +0.0098 | +0.1653 |

N ≥ 2 turns positive — and is **explicitly graded as not a surface state**.
It collapses 0.44–0.89 nm of *bulk* Ir valence charge into a zero-thickness,
zero-damping sheet: a perfect 2D screen, the Q-34 zero-volume class, with no
mechanism whatsoever. A surface state is by definition a band of order 10¹⁷
carriers/m² within eV of E_F living in the top layer. **Only N = 1 bounds an
actual surface state, and N = 1 is negative.** This row is included because it
is the honest place the argument could break, and it breaks only by leaving
the hypothesis.

**(b) Bulk χ-scaling — cross-check against roadmap P8.**

| arm | Δ@5 nm | Δ@0.7 nm |
|---|---|---|
| bulk ε = 1 + 1.226(ε_Ir − 1) | +0.0453 | +0.0588 |
| bulk ε = 1 + 1.5(ε_Ir − 1) | +0.0887 | +0.1164 |
| bulk ε = 1 + 2(ε_Ir − 1) | +0.1481 | +0.1971 |
| bulk ε = 1 + 3(ε_Ir − 1) | +0.2271 | +0.3077 |
| bulk ε = 1 + **24**(ε_Ir − 1) | +0.5528 | **+0.7965** |

**Observation flagged for P8's owner, not a restatement of P8:** on *this*
path (flat half-space |E_flat|, χ linear in electron density) a ×24 electron
density buys **+0.797 orders, not +1.85**. P8's +1.85 is the PEC cap on the
*volumetric floor* u — a different accounting — so this is not a
contradiction, but it does mean the density-to-orders exchange rate is, if
anything, *worse* than P8's headline on the flat path. No frozen number is
changed by this; it is a note for the next P8 review.

---

## §4 Robustness

**4.1 Why this is a bound and not a survey.** The falsifier asked whether
*some* engineered surface state beats bulk Ir. Rows R1–R3 answer by
enumeration of what has been measured, which is weak. Row H-A answers by
supremum: |E| is monotone in r², r is monotone in χ_A ≥ 0 (both closed forms
in §2.2 are manifestly so), and among all causal passive spectral placements
of a fixed weight W the function χ_A(iξ) = (2/πε₀)∫Re σ(ω)dω/(ω²+ξ²) is
maximised pointwise by ω → 0. Gate G8 checks this numerically. So −0.0106 at
0.7 nm caps **every** one-layer surface state — Dirac, Rashba, quantum-well,
heavy-fermion, or not-yet-invented — with no material parameters entering.

**4.2 The m\* < mₑ objection.** A Rashba band with m\* = 0.20 mₑ has a
band-restricted Drude weight 5× the free-electron value per carrier, which
*looks* like a way to beat the f-sum. It is not: band-restricted weight is
borrowed from higher interband transitions of the same electrons, and the
*total* over all bands is fixed by the bare mass. The R-rows use the
m\*-enhanced weight anyway (generous), and gate G6a verifies every one of
them still sits under the one-layer bare-mass ceiling — the largest is R1 at
**1.007 % of it**. The margin is ×99.

**4.3 The redistribution argument in one line.** Bulk Ir already places one
atomic layer's worth of oscillator strength within 2.2 Å of the surface, at
frequencies within the 1–35 eV band where the 0.7 nm floor collects 83 % of
its energy. A surface state can move that weight, not add to it. Moving it to
ω → 0 is the best possible move (0.4293 of the 0.4399-order removal cost
recovered, and no more);
moving it to the band median is worse (H-B, −0.115); leaving it alone is best
of all. There is no third option.

**4.4 The θ-term / gyrotropic exclusion — noted, not redone.** A genuinely
topological surface state's *distinctive* Casimir physics is the quantized
σ_xy / axion θ-term, which produces an **off-diagonal (gyrotropic)** piece of
the reflection matrix. That is structurally outside scalar reciprocal
Lifshitz — this whole report, and SCUFF-EM, and the entire T1 pipeline. It
was reviewed on 2026-07-18 (`docs/t1-weyl-casimir-literature.md` §1–§2:
Wilson/Allocca/Galitski PRB 91, 235115 (2015); Grushin & Cortijo; Chern-layer
treatments) with the conclusion that the effect is **bounded to order α ≈
1/137 per Chern layer** and that its signature is *repulsion / sign
switching*, i.e. the wrong direction for a floor. **It is not priced here and
remains the one un-priced sliver of this axis** — see §5. Everything in §3 is
the scalar-reciprocal projection, which is the only part the falsifier asked
about and the only part the pipeline can represent.

**4.5 Convention comparability.** Gaps, floor conventions and the band median
are copied from Q-81 verbatim; the sheet treatment is Q-51's; the Ir model is
frozen and untouched; the quadrature reproduces `lifshitz_ref` bit-for-bit.
The only new machinery is the standoff-sheet reflection pair, and it is pinned
by two exact identities (G1, G4) and two independent agreements (G2 vs Q-51's
P9 identity, G5 vs a thin-slab TMM).

**4.6 Gate status: 38/38 PASS, 1.9 s.**

| gate | content | result |
|---|---|---|
| G0 | Ir anchor: `E_flat_r(r_bare)` == `lifshitz_ref.lifshitz_E_per_A` | rel. dev. **exactly 0** at 5 nm and 0.7 nm; vs frozen anchors 1.00006× (5 nm), 0.99982× (0.7 nm); under PEC at 0.119× |
| G1 | χ_A = 0 ⇒ both sheet formulas == bare Ir | dev. exactly 0 |
| G2 | non-retarded sheet identity ε_s → ε_s + kχ_A (Q-51 P9) | 4.8e-4 |
| G3 | Q-51 cross-check: g = 4 sheet == `t1_graphene_ir.chi_A_A` | max dev. **0**; σ₀ ratio 1; 1/σ₀ = 16.437 kΩ; **σ_1cone/σ_graphene = 0.25 exactly** |
| G4 | χ_A = 0, h = d₁₁₁ == bare Ir at gap d + 2h | dev. exactly 0 |
| G5 | sheet == thin-slab TMM limit | 1.1 % @ 0.01 nm, 0.63 % @ 0.005 nm |
| G6a | Ir(111) areal density; n_areal/d₁₁₁ == 4/a³; γ→0 Drude == δ-at-0; every Ir-surface-state arm under the one-layer ceiling | 1.5670e19 (0.998× brief); identity exact; 1.0e-13; max 1.007 % |
| G6b | constant-σ Dirac arms cross the one-layer ceiling **above** the 1–35 eV band | 172.0 eV (g = 1), 43.0 eV (g = 4) |
| G7 | F3 direction gate: honest ≤ double-counting | 0.754, 0.625 |
| G8 | redistribution monotonicity: all-at-0 ≥ any δ placement | 0.997 → 0.548 across 0.5–20 eV |

No F3 trigger fired. No arm produced |E| above the PEC ceiling. All energies
are static T = 0 equilibrium values.

---

## §5 What would reopen this

1. **A published ε(iξ), ε(ω) or σ(ω) for any Ir surface state**, showing
   spectral weight in the 1–35 eV band that is *not* borrowed from the top
   layer. This does not exist today (§1 NOT FOUND) and would be a genuine
   surprise; it would have to be reconciled with the f-sum rule before it
   could be believed (F3 discipline: a measured surface σ that exceeds the
   one-layer ceiling in-band is an experimental artifact until proven
   otherwise).
2. **A mechanism that makes a surface state deeper than one atomic layer
   without burying the Ir.** The N ≥ 2 rows in §3.5 are positive; they are
   graded not-a-surface-state because collapsing 0.44+ nm of bulk valence
   charge into a plane has no mechanism. Anything that supplies such a
   mechanism (and survives passivity + locality + the demand ledger) is the
   P8 "fifth door", not a Q-99 result, and should be routed there.
3. **The gyrotropic/θ-term channel (§4.4)** — the one un-priced sliver. This
   would need the T1 pipeline to carry off-diagonal reflection matrices,
   which neither `lifshitz_ref` nor SCUFF-EM does. The 2026-07-18 review
   bounds the effect to order α per Chern layer and finds its sign is
   repulsive, so the prior is strongly against; but it is *not* closed by
   this report and should not be described as such. Cost to close properly:
   a 2×2 reflection-matrix Lifshitz kernel plus a real θ(iξ) for an
   Ir-compatible Chern layer — neither exists, and it is a research project,
   not a sweep.
4. **k > 1 on Ir.** Any material, skin or reconstruction with ≥ 1.226×
   iridium's valence χ per unit volume in the 1–35 eV band would clear the
   gate at t = 1 nm. Q-81 (best 0.583×, kill-bound 0.970×), Q-70 (ε ≤ ε_Ir
   family bound) and Q-82 (flat-structuring supremum +0.00014) all say no.
   This is P8, and it is unfinanced.
5. **A measured Z₂ invariant on an Ir surface.** Not because it would change
   the scalar answer — §4.1's bound is independent of topology — but because
   it would make item 3 concrete enough to price. Varykhalov 2012 asserts
   protection from spin texture only.

---

## MIKE relay (plain language)

We asked whether turning iridium's surface into a "topological" or
graphene-like Dirac state would make the plates grip the vacuum harder, and
the answer is no — for a reason that no amount of clever engineering can get
around: a surface state does not create new electrons, it only rearranges the
ones already sitting in the top atomic layer of the metal, and iridium is
already using them about as well as they can be used. We proved it as a
ceiling rather than by testing candidates one at a time: even if you rip the
entire top layer of iridium out and rearrange every one of its electrons in
the single most favourable way physics allows, the surface gets very slightly
*worse* (−0.011 orders), and the one real Ir surface state anyone has ever
measured carries only 0.2 % of a layer's worth of electrons and is worth
+0.002 orders against a +0.05 bar. Nobody has ever published the optical
response of any iridium surface state — that null is now on the record for the
third time on this axis — and the leftover exotic possibility (the "axion"
term that makes topological materials genuinely different) pushes the wrong
way and is a hundred times too small anyway.
