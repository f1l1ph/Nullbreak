---
tags: [t1, theorist, casimir, iridium, feibelman, d-parameters, nonlocal, systematic, p2]
type: agent-report
date: 2026-08-25
task: P2 (roadmap) — Feibelman reflection-plane analysis for Ir
script: scripts/t1_feibelman_ir.py (--check = 11 pins P0-P8, PASS, ~4 s; --all ~60 s)
artifact: data/artifacts/t1_feibelman_ir.json
inputs: N8 (2026-08-06-floor-volumetric.md), N3 (2026-08-06-nonlocal-floor.md),
        docs/t1-material-levers-plan.md §5/§5.1,
        scripts/t1_reflection_plane_systematic.py, scripts/lifshitz_ref.py
status: delivered — CPU-only, no Docker, no SCUFF-EM; no frozen doc edited
---

# P2 — Feibelman d-parameters for iridium: the reflection-plane systematic, re-derived

## §0 Verdict

**Three findings, in order of how much they matter.**

1. **No Feibelman d-parameters exist for iridium.** Not measured, not computed,
   not bracketed. The entire published d-parameter inventory is: jellium
   (Al, Na, alkalis), Ag/Au/Cu from one atomistic calculation, and one
   broadband *measurement* of Au–air. The 2025 community Roadmap on
   Nonlocality says so in its own words and never mentions Ir. **P2's
   headline number cannot be sourced; it can only be bracketed.** Flagged for
   a future rig (§8).
2. **The rigid ±0.1 nm proxy the number of record uses is an OVERSTATEMENT,
   and now quantifiably so.** Two independent suppressions, both derived here
   and both machine-checked: (i) a charge-neutral surface has `d∥ = 0`, and
   then TE stops responding altogether while TM responds through an
   ε-and-retardation weight `< 1`; (ii) `d⊥(iξ)` must decay above the plasma
   scale by Kramers–Kronig, while a rigid shift does not. For `|d⊥| = 1 Å`
   the *equivalent* rigid shift at the 0.7 nm floor is **0.083 nm** without
   dispersion and **0.029 nm** with it — i.e. the honest band is **3.5×
   narrower** than the one N8 carries.
3. **The literature disfavours the enhancement half of the band for Ir.**
   Spill-*in* (`Re d⊥ < 0`, plane recedes, |E| *smaller*) is the published
   behaviour of every metal with strong bound-electron screening — and Ir
   screens harder than Au or Ag (`ε_b(0) = 76`). So the two-sided ±0.4-order
   band should be read as **one-sided downward** for Ir. This is a systematic
   re-centring in the *pessimistic* direction. **It is not a lever.**

### The number of record, restated

| quantity | value |
|---|---|
| N8 central (unchanged by this work) | **u = 1.456e7 J/m³ = 1.62e-10 kg/m³ = 12.64 orders below 700 kg/m³** |
| N8 plane band (rigid ±0.1 nm/surface), as published | [6.7e6, 3.5e7] J/m³, quoted 12.31–13.00 |
| the same band, recomputed here in N8's own convention | [6.13e6, 3.50e7] J/m³ = **12.25–13.01** |
| **P2 band: d-parameter, dispersive, \|z0\| = 1 Å** | **[1.14e7, 1.85e7] J/m³ = 12.53–12.74** |
| P2 band: d-parameter, dispersive, \|z0\| = 3 Å (pessimistic) | [7.8e6, 2.74e7] J/m³ = 12.36–12.91 |
| P2 band: d-parameter, NO dispersion, \|d⊥\| = 1 Å (upper bound on the effect) | [7.2e6, 2.97e7] J/m³ = 12.33–12.94 |
| **P2, literature-favoured half only (spill-in), \|z0\| = 1 Å** | **[1.14e7, 1.456e7] J/m³ = 12.64–12.74** |

**Plane-systematic width on the headline: ±0.38 orders (N8, rigid) → ±0.11
orders (P2, dispersive, 1 Å) → one-sided +0.10 orders if the sign argument is
accepted.** Within the roadmap's pre-registered ≤±0.4-order envelope
throughout; expected value of the task delivered as expected (≈ 0 on the
headline, real on the error bar).

**F3 / firewall.** Everything here is static, `T = 0` equilibrium Casimir
energy. No sampling function, no duration, no Ford–Roman quantity is computed
or claimed. The one branch that makes |E| *larger* (spill-out, `d⊥ > 0`) is a
re-centred systematic and is the branch the literature *disfavours* for Ir;
it is not reported as a supply lever, per the roadmap's own framing of P2.

---

## §1 Method, and the two things that were actually derived

### 1.1 The boundary condition

The mesoscopic (Feibelman-d-parameter) Fresnel coefficients, leading order in
`d`, are, at real frequency [Gonçalves et al. 2020, Eq. (1)]:

```
r_tm = [ε_m κ_d − ε_d κ_m + (ε_m−ε_d)(q² d⊥ + κ_d κ_m d∥)]
     / [ε_m κ_d + ε_d κ_m − (ε_m−ε_d)(q² d⊥ − κ_d κ_m d∥)]
r_te = [κ_d − κ_m + (ε_m−ε_d) k₀² d∥] / [κ_d + κ_m − (ε_m−ε_d) k₀² d∥]
```

with `κ_j = √(q² − ε_j k₀²)`. Its nonretarded limit (`κ_d, κ_m → q`) is
Rodríguez Echarri et al. 2021 Eq. (1a) and the `r_p^wd` of Zhang & Ding 2025 —
three independent sources, all read, all consistent. Continued to `ω = iξ`:
`k₀² → −(ξ/c)²` and `κ_j → √(k² + ε_j (ξ/c)²)`, which are exactly
`lifshitz_ref.py`'s `kap` and `kap1`. Dropped straight into the Lifshitz
integrand at `ε_d = 1`.

### 1.2 The exact reduction to a local plane shift (derived here)

Expanding to first order in `d`, the (ξ, k)-resolved relative change of each
reflection coefficient is a **pure plane displacement**,
`r/r₀ = exp(2 κ_d δ(ξ,k))`, with the closed, pole-free, bounded form

```
δ_TM(ξ,k) = [ ε k² d⊥ + κ_m² d∥ ] / [ k²(ε+1) + ε (ξ/c)² ]
δ_TE(ξ,k) = d∥                          (exactly, at every ξ and k)
```

(positive `δ` = plane displaced **outward**, into the gap). Two consequences,
both turned into CI pins:

* **`d⊥ = d∥ = δ` gives `δ_TM = δ_TE = δ` identically.** So the repo's rigid
  proxy *is* the d-parameter formalism with `d⊥ = d∥`, and the convention map
  is exact:

  ```
  repo `shift` (into the bulk)  ==  −d⊥        [when d∥ = d⊥]
  d⊥ > 0  = spill-OUT = centroid outside the jellium edge = plane into the
            gap = gap effectively SMALLER = STRONGER binding = shift < 0
  d⊥ < 0  = spill-IN  = plane into the metal = WEAKER binding = shift > 0
  ```

  Pin P1 reproduces `E_rigid(s, −δ)` from the d-parameter path to **3.8e-16**
  relative; pin P1b checks the pointwise identity to 3.3e-16 over
  ξ ∈ [1e12, 1e18], k ∈ [1e5, 1e11], for Ir/Au/SiO₂.

* **A charge-neutral metal surface has `d∥ = 0`** [Feibelman; Rodríguez
  Echarri et al. 2021 §2 for the (100) and SRM cases; the 2025 Roadmap §12
  repeats it and flags the bound-screening caveat]. Then `δ_TE = 0` — the TE
  channel does not move at all — and

  ```
  δ_TM = d⊥ · ε k² / [k²(ε+1) + ε(ξ/c)²]  <  d⊥,
  ```

  which in the nonretarded limit is exactly `d⊥ · ε/(ε+1) = d⊥ (1+r_p⁰)/2`
  (pin P2), i.e. `→ d⊥` only for a perfect conductor (pin P4). **This is
  suppression #1.**

### 1.3 Dispersion: `d⊥(iξ)` must die at high ξ

`d⊥` is a causal response function satisfying
`Re d⊥(ω) = (2/π)∫ ω′ Im d⊥(ω′)/(ω′²−ω²) dω′` [Persson & Apell; measured form
Eq. (5a) of Zhu et al. 2025], so at imaginary frequency
`d⊥(iξ) = (2/π)∫ ω Im d⊥(ω)/(ω²+ξ²) dω → 0` as `ξ → ∞`. A rigid shift does
not. **This is suppression #2, and it is the bigger one at the floor**, where
`ξ_c = c/2s = 141 eV` sits **15.7× above** Ir's `ħω_p = 8.97 eV`.

Shape used [est]: the LRA closed form of Mortensen et al. 2021 Eq. (13) for a
smooth `tanh²` density profile, continued to `ω = iξ`:

```
d⊥(iΞ) = z0 − a·Ξ·arctan(1/Ξ),      Ξ = ξ/ω_p
```

Imposing `d⊥(i∞) = 0` forces `a = z0`, which *simultaneously* makes the same
model's `d∥ = z0 − a = 0` (charge neutrality) — the two requirements are
consistent, which is why this one-parameter family was chosen:

```
d⊥(iξ) = z0 · f(Ξ),   f(Ξ) = 1 − Ξ arctan(1/Ξ)
f(0) = 1,  f(1) = 1 − π/4 = 0.2146,  f(Ξ≫1) → 1/(3Ξ²)
```

`z0 = d⊥(0)` — the static induced-charge centroid, the classical image-plane
position — is the **single unmeasured amplitude**, and it is the number that
does not exist for Ir. §5 sweeps the dispersion scale as a sensitivity.

### 1.4 Pin battery (`--check`, 11/11 PASS, 4 s)

| pin | statement | result |
|---|---|---|
| P0 | `d = 0` reproduces `lifshitz_ref.lifshitz_E_per_A` (Ir, Au, 5 gaps) | 1.5e-16 |
| P1 | `d⊥ = d∥ = δ` ≡ rigid shift `−δ` (energies, 4 gaps × 4 δ) | 3.8e-16 |
| P1b | pointwise `local_shift(d,d) == d` over (ξ,k) × 3 materials | 3.3e-16 |
| P1c | exponentiated vs as-published rational form at `d⊥ = −0.01 nm` | 1.5e-4 |
| P2 | nonretarded weight `== ε/(ε+1) == (1+r_p⁰)/2` | 5.0e-9 |
| P3 | Ir audit pin `\|E_flat,Ir(5 nm)\| = 4.12925e-4 J/m²` vs 4.129e-4 | 4 s.f. ✔ |
| P4 | weight monotone → 1 as ε → ∞ | 0.909 < 0.999 < 0.999999 < 1 |
| P5 | with `d∥ = 0`, response is same sign but strictly weaker than rigid | ✔ all 4 gaps |
| P6 | LRA model limits `d(0) = z0`, `d(i∞) = 0` | ✔ |
| P7 | exponentiated model never produces `\|r\|²e^{−2κs} ≥ 1` | 0 weight |
| P8 | `\|E\|` monotone increasing in `d⊥` | ✔ |

Plus a **regression against N8 itself** (§4): the flat-pair rigid band
reproduces N8 §7.2's `−40.4% / +98.7%` at 0.7 nm to the digit, and the stack
band to 0.8–4 pp.

---

## §2 Literature — every source consulted, with a one-line verdict

Full text read unless marked. Open-access status checked before any
"paywalled" claim; every item below was **opened** (arXiv/publisher-hosted
PDF → pypdf extraction).

| # | source | what it gives | Ir? | verdict |
|---|---|---|---|---|
| L1 | **Zhang & Ding, *PRL* **134**, 146901 (2025)**, arXiv:2403.11849 (main + 40-page SI, read) | the Casimir-specific d-parameter paper. Softening length `L_η = L + Σ_σ C_σ d_σ(iξ=0)`, `C_σ > 0`; sign of `d_σ(0)` decides enhancement vs suppression. SI: `C⊥ = 5.2727 / C∥ = 0.7273` (Na), `3.1610 / 0.3793` (Ag(100)), `3.2207 / 0.3876` (Ag(111)). | **NO** — Na, Ag(100), Ag(111) only. Not even Au. | The framework paper. Confirms our sign convention and the "plane shift" reading. Its own d⊥ inputs come from L2 (Ag) and SCHDM (Na). |
| L2 | **Rodríguez Echarri, Gonçalves, Tserkezis, García de Abajo, Mortensen & Cox, *Optica* **8**, 710 (2021)**, arXiv:2009.10821 (read, publisher-hosted OA PDF) | ALP-RPA `d⊥(ω)` for **Ag, Au, Cu × (111)/(100)**, plus the SRM `d⊥` for comparison. States: `Re d⊥ < 0` (spill-**in**) for `ω ≲ ω_sp` in noble metals, "attributed to the dielectric screening from core electrons"; `d∥ = 0` for (100) and SRM (charge neutrality). | **NO** | The *only* beyond-jellium d-parameter calculation for real metals. Ir is a 5d transition metal — out of scope of the method as published. |
| L3 | **Gonçalves, Christensen, Rivera, Jauho, Mortensen & Soljačić, *Nat. Commun.* **11**, 366 (2020)**, arXiv:1904.09279 (read) | the **retarded** d-parameter Fresnel coefficients Eq. (1) — the equation this work implements. Materials: jellium `r_s = 4` (Na), `r_s = 2` (Al), Ag. | **NO** | Formalism source. Verified against L1/L2 in the nonretarded limit. |
| L4 | **Mortensen, Gonçalves, Shuklin, Cox, Tserkezis, Ichikawa & Wolff, *Nanophotonics* **10**, 3647 (2021)**, arXiv:2103.00162 (read) | LRA `d⊥` from an equilibrium density profile; closed forms Eqs. (12)–(13); `Re d⊥(Ω≪1) ≃ z0`; **"For bulk electron-densities of typical plasmonic metals, both `a` and `z0` amount to a few ångströms."** | **NO** (model metals) | Source of the dispersion **shape** and of the only defensible *scale* statement: a few Å. |
| L5 | **Zhu et al., "Broadband measurement of Feibelman's quantum surface response functions", *PNAS* **122** (2025) e2501121122**, arXiv:2409.16616 (read) | the **only broadband measurement** of `d⊥(ω)`, for **Au–air**. Gold **spills in below ~2 eV and out above ~2.5 eV**; Bennett surface-dipole mode at 2.4–2.5 eV; KK relations Eq. (5a/b); sum rule `∫Re d⊥ dω = 0`; passivity is `Im(ω d⊥⟦1/ε⟧) ≥ 0`, **not** `Im d⊥ ≥ 0`. Single-sample σ(d⊥) ≈ **5 Å** at 0.1° ellipsometric noise. | **NO** | [measured] anchor for Au. Two lessons carried into §7: the sign is frequency-dependent, and today's *measurement* uncertainty (5 Å) is **larger than the whole ±1 Å band** we are arguing about. |
| L6 | **Monticone, Mortensen, Fernández-Domínguez, … , *Roadmap on Nonlocality in Photonic Materials and Metamaterials*, arXiv:2503.00519 (2025)** (169 pp, read) | §9 (Aizpurua et al.): *"One of the main challenges … is the limited availability of quantum-informed parameters… So far, the jellium model of metals has been implemented to generate quantum-informed Feibelman parameters, which allows for addressing nonlocality of free-electron plasmonic nanoparticles [aluminium (Al) and alkali metals such as sodium (Na)] in vacuum. Such a description is not adequate for silver (Ag) and gold…"* §12 (Christensen et al.): *"the values and frequency-dependence of `d⊥,∥(ω)` are not prescribed by the framework itself. For real materials, they must be obtained by experimental measurements or other sophisticated theoretical modeling."* and *"simple metals … correctly predict spill-out (`Re d⊥ > 0`) … Noble metals, however, are strongly screened by bound electrons, and exhibit … spill-in (`Re d⊥ < 0`), contrary to jellium predictions."* | **the word "iridium" appears 0 times in 612 k characters** | **The decisive negative.** The 2025 field-wide roadmap has a dedicated Feibelman section and no transition-metal d-parameters at all. |
| L7 | searches (WebSearch, 2026-08-25): "Feibelman d-parameters iridium"; "d-parameters transition metals beyond jellium"; "image plane position transition metal Ir(111)"; "iridium surface electron density spill-out induced charge centroid"; "d-parameters OR surface response function iridium Casimir 2020–2025" | — | — | **All negative for Ir.** Ir(111) appears only as a graphene substrate. Nothing on Ir surface response. |
| L8 | figshare dataset "Feibelman d-parameters for crystalline noble metals" (Optica, 13772371) | numeric `d⊥` for Ag/Au/Cu facets | NO | **Not opened** — figshare returned HTTP 403 to both the landing page and the API from this host. Noted as a retrievable-elsewhere numeric source for a future pass; **no number from it is used or quoted here.** |

**Conclusion of §2, stated plainly: no direct measurement or ab-initio
calculation of Feibelman d-parameters exists for iridium, and none exists for
any 5d transition metal. A CPU estimate (TD-DFT with explicit bound electrons
and ionic potentials) would be needed. Flagged for a future rig — §8.**

---

## §3 What CAN be defended for Ir — the bracket

### 3.1 Sign: spill-IN is strongly favoured [published calc + measured, class-level]

The published mechanism for spill-in is **bound/core-electron screening**
(L2, L6 both say this explicitly; L6 contrasts it with jellium's spill-out).
Two independent Ir facts point the same way:

* **Bound-electron screening.** Ir's own audit-grade ε has
  `ε_b(ξ→0) = 76.0` from the immediate 5d interband onset (N8 §5) — far more
  bound screening than Ag or Au. Ir screens harder than the metals in which
  spill-in was *measured*.
* **Work function.** `W_Ir = 5.27 eV` polycrystalline, up to 5.76 eV on (111)
  (Michaelson 1977, verified in N8 §7.4) vs `W_Au = 5.10 eV`. A higher
  barrier confines the tail. (L4's abstract associates spill-out with a
  *finite* work function and the transition is governed by `z0`; the
  high-`W` end of the family is the spill-in end.)

Third, weaker, but same direction: **every hydrodynamic/nonlocal model gives
`d_σ < 0` always** (L1, verbatim: *"`d_σ` within the hydrodynamic and
non-local models is always negative"*) — which is exactly why N3's SRM result
for Au (+0.064 nm recession) and N8's for Ir (+0.0031 nm) were one-sided. The
d-parameter formulation removes that one-sidedness *in principle*, and then
the material physics puts Ir back on the same side anyway.

**So: `d⊥,Ir(0) < 0` ⟹ repo `shift > 0` ⟹ `|E|` DOWN ⟹ the floor number gets
WORSE, not better.** That is the pessimistic half, and it is the half the
literature supports. Caveat retained: L5 measured Au to *change sign* at
2.5 eV, and `d⊥(iξ)` is a weighted integral over all ω, so a sign flip at
imaginary frequency cannot be excluded from first principles [see §7.2].

### 3.2 Magnitude: 1 Å working, 3 Å pessimistic [published calc, class-level]

The only defensible scale statement in the literature is L4's: **"both `a` and
`z0` amount to a few ångströms"** for typical plasmonic metals. That is
exactly the ±0.1 nm working / ±0.3 nm pessimistic bracket the repo already
carries (levers plan §5.1), so **P2 does not change the amplitude bracket** —
it changes what that amplitude *does*.

Two soft anchors, both explicitly labelled, neither load-bearing:

* [inferred, not read] L1 quotes `|Ξ_QSR| ≤ 11%` for Ag over its nanoscale
  range, and `Ξ_QSR = Σ C_σ d_σ(0)/L` with `C⊥(Ag) = 3.22`. If its smallest
  plate separation is ~1 nm this implies `|d⊥(0)|_Ag ~ 0.03 nm` — sub-Å, i.e.
  **3× smaller** than our working bracket. The separation is not stated in
  the text I read, so this is an order-of-magnitude cross-check only. It
  points toward a *narrower* band, never a wider one.
* [measured] L5's Au `d⊥` measurement has a single-sample σ ≈ 5 Å — the
  state of the art cannot yet resolve a 1 Å d-parameter in a single shot.

### 3.3 The δ actually used, and its provenance class

| symbol | value | class |
|---|---|---|
| `d⊥,Ir(0) ≡ z0` | **−0.1 nm working, −0.3 nm pessimistic; sign negative** | **[est]** — amplitude scale from L4 [published calc, class-level]; sign from L2/L6 mechanism + Ir's `ε_b` and `W` [published calc + measured, class-level]; **no Ir-specific source exists** |
| `d∥,Ir` | 0 | [published calc] charge neutrality, L2 §2 / L6 §12 |
| dispersion `f(Ξ)` | `1 − Ξ arctan(1/Ξ)`, `ω_d = ω_p(Ir) = 1.36301e16 rad/s` | [published calc] shape (L4 Eq. 13) + [derived] KK normalisation `a = z0` |
| **equivalent rigid `shift` at s = 0.7 nm** | **+0.029 nm/surface** (from `z0 = −0.1 nm`); +0.073 nm from `z0 = −0.3 nm`; +0.083 nm if dispersion is switched off | **[computed]**, run `t1_feibelman_ir --all` |

Comparison to the two prior repo numbers, on the same axis:

| model | equivalent rigid shift, per surface | class |
|---|---|---|
| N3 SRM/hydrodynamic Drude, **Au** | +0.064 nm, gap-independent | [computed, model] |
| N8 SRM/hydrodynamic Drude, **Ir** | +0.0031…0.0037 nm (≤2.6% anywhere) | [computed, model] |
| **P2 d-parameter, Ir, `z0 = −1 Å`, dispersive** | **+0.029 nm @ 0.7 nm → +0.035 nm @ 5 nm** | **[computed, est input]** |
| P2 d-parameter, Ir, `z0 = −1 Å`, no dispersion | +0.083 nm @ 0.7 nm → +0.081 nm @ 5 nm | [computed, est input] |
| levers-plan rigid proxy (what N8 charges) | ±0.1 nm | [assumed bracket] |

**Reading:** the SRM number for Ir (+0.003 nm) is **an order of magnitude too
small** to be the whole story — it is the *bulk*-nonlocality piece only, with
no surface density profile at all, and L2 shows exactly that gap for noble
metals. The d-parameter estimate lands **between** the SRM value and the rigid
bracket, roughly a factor 10 above SRM and a factor 3.5 below rigid.

---

## §4 Results — `|E_flat,Ir(s)|` recalculated

`|E|` in J/m² for two identical Ir half-spaces, audit-grade `EPS["Ir"]`,
`lifshitz_ref` grids. Percentages are the band edges (weaker / stronger):

| s (nm) | \|E\| at `d = 0` | rigid ∓0.1 nm | d-par const `\|d⊥\| = 0.1 nm` | **d-par LRA `\|z0\| = 0.1 nm`** |
|---|---|---|---|---|
| **0.70** | **2.77750e-02** | −40.4% / +98.7% | −35.3% / +75.4% | **−14.9% / +25.2%** |
| 1.00 | 1.33228e-02 | −31.6% / +58.5% | −27.2% / +46.1% | **−11.3% / +16.3%** |
| 2.50 | 1.91839e-03 | −15.4% / +19.7% | −12.9% / +16.0% | **−5.4% / +6.3%** |
| 5.00 | 4.12925e-04 | −8.5% / +9.7% | −7.0% / +7.8% | **−3.1% / +3.4%** |

(The `d = 0` column is the committed reference: 4.12925e-4 at 5 nm reproduces
the Ir promotion audit's 4.129e-4 to 4 s.f., pin P3. The rigid column
reproduces N8 §7.2's flat-pair row `−40.4% / +98.7%` **exactly**.)

Absolute energies for the literature-favoured (spill-in) branch:

| s (nm) | `z0 = 0` | `z0 = −0.05 nm` | `z0 = −0.1 nm` | `z0 = −0.3 nm` |
|---|---|---|---|---|
| 0.70 | 2.7775e-02 | 2.5470e-02 | 2.3625e-02 | 1.8781e-02 |
| 1.00 | 1.3323e-02 | 1.2507e-02 | 1.1813e-02 | 9.8158e-03 |
| 2.50 | 1.9184e-03 | 1.8645e-03 | 1.8143e-03 | 1.6425e-03 |
| 5.00 | 4.1293e-04 | 4.0636e-04 | 4.0000e-04 | 3.7671e-04 |

### 4.1 Equivalent rigid shift and the suppression factor

| s (nm) | δ_eq, const `d⊥` | δ_eq, LRA `z0` | const / 0.1 | **LRA / 0.1** | ⟨weight⟩_TM |
|---|---|---|---|---|---|
| 0.70 | 0.0825 | **0.0287** | 0.825 | **0.287** | 0.825 |
| 1.00 | 0.0825 | 0.0299 | 0.825 | 0.299 | 0.824 |
| 2.50 | 0.0821 | 0.0326 | 0.821 | 0.326 | 0.821 |
| 5.00 | 0.0808 | 0.0353 | 0.808 | 0.353 | 0.815 |

* **Suppression #1 (the `d∥ = 0` weight) is worth a flat ×0.81–0.83** at every
  gap — a clean, gap-independent 17–19% haircut on the rigid band. It is
  ⟨ε k²/[k²(ε+1)+ε(ξ/c)²]⟩ ≈ ⟨ε/(ε+1)⟩ over the integrand: Ir is a good but
  not perfect conductor at the frequencies that carry the integral.
* **Suppression #2 (dispersion) is worth a further ×0.35 at 0.7 nm** and
  ×0.44 at 5 nm. Note the **direction**: unlike everything else in this
  problem, this suppression gets *stronger* as the gap closes, because
  `ξ_c = c/2s` climbs away from `ω_p` (15.7× at 0.7 nm, 2.2× at 5 nm). The
  d-parameter systematic is therefore **less gap-divergent** than the rigid
  proxy — `δ_eq` actually *falls* slightly toward small gaps (0.0353 → 0.0287)
  where the rigid proxy holds `0.1` fixed by construction.

### 4.2 Regression against N8 (before replacing anything)

`u(s,t*)` of the periodic Ir/vacuum stack under a rigid per-surface shift,
period-preserving (`s_eff = s+2δ`, `t_eff = t−2δ`) — N8 §7.2's own convention:

| s (nm) | t (nm) | u₀ (J/m³) | this run, ±0.1 nm | N8 §7.2 published |
|---|---|---|---|---|
| 0.70 | 0.520 | 1.5945e7 | −57.8% / +141.1% | −53.8% / +141.9% |
| 2.50 | 1.635 | 3.3410e5 | −21.8% / +27.8% | −21.1% / +29.0% |
| 5.00 | 5.000 | — | −9.9% / +11.2% | −9.5% / +11.6% |

Agreement 0.4–4 pp. The residual is the SRM-centring detail (N8 centres the
band on `δ_SRM = +0.0031…0.0037 nm`, worth ~0.9 pp at 2.5 nm) and, at 0.7 nm,
the tunneling convention — see §7.3, which is a **finding about N8**, not
about P2.

---

## §5 The floor bracket

All rows: N8's stack at `s = 0.7 nm`, `t* = 0.52 nm`, band centred on
`δ_SRM`, ratios applied to N8's worst-variant-charged central
`u = 1.456e7 J/m³`. "tun frozen" = N8's published convention (tunneling not
re-evaluated at the shifted gap); "tun recharged" = tunneling re-evaluated at
`s_eff` (§7.3).

| scenario | ±δ_eq (nm) | band | u range (J/m³) | **orders below 700 kg/m³** |
|---|---|---|---|---|
| rigid ±0.1 nm (N8, current), tun frozen | 0.1000 | −57.9% / +140.2% | [6.13e6, 3.50e7] | **12.25 – 13.01** |
| rigid ±0.1 nm, tun recharged | 0.1000 | −55.5% / +82.5% | [6.48e6, 2.66e7] | 12.37 – 12.99 |
| d-par const `\|d⊥\|=0.1 nm`, tun frozen | 0.0825 | −50.6% / +104.0% | [7.20e6, 2.97e7] | 12.33 – 12.94 |
| **d-par LRA `\|z0\|=0.1 nm`, tun frozen** | **0.0287** | **−21.4% / +27.4%** | **[1.14e7, 1.85e7]** | **12.53 – 12.74** |
| d-par LRA `\|z0\|=0.1 nm`, tun recharged | 0.0287 | −19.2% / +21.7% | [1.18e7, 1.77e7] | 12.55 – 12.73 |
| d-par LRA `\|z0\|=0.3 nm`, tun frozen | 0.0734 | −46.4% / +88.0% | [7.80e6, 2.74e7] | 12.36 – 12.91 |

**Headline change to the record.** The plane systematic on the 12.64 headline
goes from **±0.38 orders** (rigid ±0.1 nm) to **±0.11 orders** (d-parameter,
`|z0| = 1 Å`, dispersive) — a **3.5× tightening** — with the pessimistic
`|z0| = 3 Å` variant still inside **±0.28 orders**. Folding N8's Ir source
band `×[0.940, 1.250]` in worst-on-worst, the **12.15–13.00** band of N8 §0
becomes:

```
P2, working (|z0| = 1 Å):        [1.07e7, 2.31e7] J/m^3  =  12.44 - 12.77 orders
P2, pessimistic (|z0| = 3 Å):    [7.3e6,  3.42e7] J/m^3  =  12.26 - 12.93 orders
N8, as it stands (rigid 0.1 nm): [6.3e6,  4.4e7 ] J/m^3  =  12.15 - 13.00 orders
```

**And if the sign argument of §3.1 is accepted, the band is one-sided:** only
the spill-in half survives, so the honest reading of the floor becomes
`u ∈ [1.14e7, 1.456e7] J/m³` = **12.64 – 12.74 orders**, i.e. the central
value should if anything be **re-centred ~0.10 orders WORSE** (to 12.74 if
`z0 = −1 Å` were adopted as central; u = 1.14e7 J/m³). **The plane is no longer the dominant
systematic at the floor** on the working bracket: the Ir ε source band
(×[0.940, 1.250] = ±0.13 orders) and the tunneling/image-force channel
(−46% at `W_eff = 2 eV` = +0.27 orders, one-sided, N8 §7.4) now match or
exceed it.

### 5.1 Dispersion-scale sensitivity (the honest width of the tightening)

`s = 0.7 nm`, `z0 = −0.1 nm`, sweeping the assumed decay scale `ω_d`:

| ω_d / ω_p | \|E\| ratio | δ_eq (nm) |
|---|---|---|
| 0.25 | 0.9409 | 0.0106 |
| 0.50 | 0.9017 | 0.0181 |
| **1.00 (used)** | **0.8505** | **0.0287** |
| 2.00 | 0.7943 | 0.0416 |
| 4.00 | 0.7433 | 0.0544 |
| ∞ (no dispersion) | 0.6474 | 0.0825 |

`ω_d → ∞` is a **strict upper bound** on the d-parameter effect (it is the
frequency-independent `d⊥` case), so **δ_eq ≤ 0.083 nm is rigorous given
`|d⊥(0)| ≤ 1 Å`** — the band cannot be as wide as the rigid ±0.1 nm proxy
under *any* dispersion assumption. The choice `ω_d = ω_p` is conservative in
the other direction too: the physical decay scale is the surface-dipole
(Bennett) / surface-plasmon region, **measured at 2.4–2.5 eV for Au** (L5),
i.e. well *below* `ω_p`, which would push δ_eq toward 0.01–0.02 nm.

---

## §6 What this does NOT change

* **The central number of record is unchanged: 1.456e7 J/m³, 12.64 orders.**
  P2 was a systematic, not a lever, and it behaved like one.
* The buildable number (15.24 orders at 5 nm/5 nm) barely moves: the 5 nm
  flat-pair plane band shrinks from −8.5%/+9.7% (rigid) to −3.1%/+3.4%
  (d-par, `|z0| = 1 Å`), i.e. from ±0.04 to **≤0.02 orders** on the stack.
* N3's and N8's SRM corrections stay valid **as SRM** — this work does not
  supersede them, it shows they are the bulk-only sub-piece.
* Nothing here touches G-CA, η, or any SCUFF-measured quantity. The levers
  plan §5.1 η_max band (a *rigid*-shift band, `d⊥ = d∥`) is not revised here;
  if it were re-derived with `d∥ = 0` it would shrink by the same ×0.82
  weight, which would make the "≤1.99× remains from shape" statement
  *stronger*, not weaker. Left to the owner of that doc.

---

## §7 Honest systematics and open holes

### 7.1 The amplitude for Ir is invented, and it is the whole ballgame

Everything in §4–§5 is linear-ish in `z0`. `z0` has no Ir source. The bracket
in §3.2 is a *class-level* transfer from "typical plasmonic metals" to a 5d
transition metal that no one has ever computed. If Ir's `z0` were, say, −5 Å
(no one claims this), the band would be back to the rigid width and worse.
**Stated plainly: this report tightens the band conditional on
`|d⊥,Ir(0)| ≤ 1 Å`, and that condition is an estimate.**

### 7.2 The sign at imaginary frequency is not guaranteed by the sign at ω→0

`d⊥(iξ) = (2/π)∫ ω Im d⊥(ω)/(ω²+ξ²) dω` is a *weighted* integral of
`Im d⊥`, and passivity for d-parameters is `Im(ω d⊥⟦1/ε⟧) ≥ 0` (L5 Eq. 4a),
**not** `Im d⊥ ≥ 0` — so `Im d⊥` may change sign near and above the plasma
edge (L5 measures exactly that for Au: spill-in below 2 eV, spill-out above
2.5 eV). Our one-parameter model has `d⊥(iξ) = z0 f(Ξ)` with `f > 0`, i.e. it
*imposes* a fixed sign at all imaginary frequencies. A real Ir `d⊥(ω)` with a
Bennett-like resonance could produce partial cancellation and a *smaller*
`|d⊥(iξ)|` than `|z0|`, which again narrows the band. The model choice is
therefore one-sided in the conservative direction on this axis.

### 7.3 A finding about N8's own band, not about P2

N8's published `+141.9%` upper edge at 0.7 nm holds the tunneling suppression
**fixed** while shrinking the effective gap to 0.5 nm. Re-evaluating tunneling
at `s_eff` (which is what the shifted geometry physically means) cuts that
edge to **+82.5%**. The lower edge barely moves (−57.9% → −55.5%). So N8's
plane band at the floor is **asymmetrically too generous on the enhancement
side**, by ~60 pp, independent of anything in this report. Recommend the
owner of the floor table either recharge tunneling inside the band or add a
one-line note. (2.5 and 5 nm are unaffected — tunneling is nil there.)

Bookkeeping nit, same section: N8 §4(c) quotes "[6.7e6, 3.5e7] J/m³ =
12.31–13.00 orders"; those two `u` values evaluate to **12.25–12.97**. N8 §0's
worst-on-worst "12.15–13.00" from [6.3e6, 4.4e7] is arithmetically correct.
Minor, flagged, not corrected here (frozen doc).

### 7.4 The gradient expansion is at its own edge at 0.7 nm

The d-parameter boundary condition is the leading term of an expansion in
`q|d|`. At `s = 0.7 nm` the integrand's dominant `k ≈ 3/(2s) ≈ 2e9 m⁻¹`, so
`q|d⊥| ≈ 0.2` for `|d⊥| = 1 Å` and ≈ 0.6 for 3 Å. The as-published rational
form (Eq. 1) has a **spurious pole** at `q|d⊥| ≈ 1`; this implementation
therefore uses the exponentiated equivalent-shift form for production numbers
(exact in the rigid limit, `|r| ≤ 1` by construction, pin P7) and carries the
rational form as a cross-check with a `q|d| ≤ 0.5` validity mask. The two
agree to **0.4% at 0.7 nm and 0.02% at 5 nm** for `|d⊥| = 1 Å` (masked weight
7e-3 and 6e-21). **But the honest statement is that no formulation of the
d-parameter formalism is comfortably inside its own validity at a 0.7 nm gap
with 3 Å d-parameters** — that regime needs a full microscopic calculation,
not a boundary condition.

### 7.5 Stack transfer is via the equivalent rigid shift, not a stack BC

The d-parameter calculation is done on the **flat pair**; it is transferred to
the N8 periodic stack by converting to an equivalent rigid `δ_eq` and running
N8's exact period-preserving TMM. That is exact *within the rigid-shift
framework* (which N8 validated) but it does not apply a d-parameter BC at the
film's *inner* surfaces. Since the same weight/dispersion suppressions would
apply there too, and they are one-sided (weaker), §5's tightening is if
anything understated.

### 7.6 `d∥ = 0` is an assumption

L2 gives `d∥ = 0` for (100) facets and the SRM by charge neutrality, and
introduces a *heuristic* nonzero `d∥` for (111) facets to capture Shockley
surface states. L6 §12 lists the bound-screening correction to `d∥` as an
open question. Ir(111) is the low-energy facet. If `d∥ ≠ 0` the TE channel
re-activates (`δ_TE = d∥` exactly) and the band widens back toward rigid —
in the limit `d∥ = d⊥` it *is* the rigid case. **`d∥` is the one knob that
can undo suppression #1**, and it is unmeasured for every real metal.

### 7.7 Carried from N8 without re-derivation

Ideal planar surfaces, `T = 0`, no roughness; bulk `ε` for a 0.52 nm film
(N8 §7.5 — still the largest un-modelled systematic at the floor); Ir source
band ×[0.940, 1.250]; tunneling worst-of-9 and the image-force-lowering risk
(−46%, one-sided down).

---

## §8 Flagged for a future rig

**RIG-P2: compute `d⊥(ω)`, `d∥(ω)` for Ir(111) and Ir(100).** What it needs:
TD-DFT with explicit bound (5d) electrons and ionic potentials — precisely
the "beyond-jellium calculation of the Feibelman parameters" that L6 §12 names
as the field's open task, applied to a material nobody has asked about.
Deliverable: `z0 = d⊥(0)` and the `Im d⊥(ω)` spectrum, from which
`d⊥(iξ)` follows by KK and this script's tables become sourced instead of
bracketed. Not affordable on this box (2 cores, 3.7 GB). **Expected value: it
would collapse a ±0.11-order band to a point and settle the sign — i.e. it is
an error-bar job, not a lever, and should be priced accordingly.** Cheaper
partial: retrieve the Optica figshare dataset (L8) from a host that is not
403'd, to replace the class-level 1 Å with actual Ag/Au/Cu numbers and put a
measured-noble-metal floor under §3.2.

---

## §9 Reproduce

```
source .venv/bin/activate
python scripts/t1_feibelman_ir.py --check    # 11 pins, ~4 s
python scripts/t1_feibelman_ir.py --all --json   # tables + artifact, ~60 s
```

Artifact: `data/artifacts/t1_feibelman_ir.json` (flat-pair tables for
rigid / const-`d⊥` / dispersive-`d⊥` at 4 gaps × 9 amplitudes, equivalent
rigid shifts, the N8 regression, the dispersion sweep, and the floor bracket
with orders-below-700 for every scenario).

## §10 One-paragraph summary (relay-ready)

Nobody has ever measured or computed the surface-response (Feibelman)
parameters of iridium — the 2025 field-wide roadmap on nonlocality has a
dedicated chapter on these parameters and does not mention iridium once; the
entire published inventory is jellium, silver, gold and copper. So P2 could
not source the number it was sent to find, and says so. What it could do is
show that the ±1 Å reflection-plane guess our floor number carries is the
*wrong shape* of guess, and too wide. Doing the calculation properly — with
the actual quantum boundary condition instead of a rigid displacement — two
effects appear that a rigid shift cannot have: one polarisation stops
responding entirely on a charge-neutral surface (worth a flat 18% haircut),
and the surface response itself has to die off at high frequency, which is
exactly the regime a 0.7 nm gap lives in (worth a further factor 3). Net: the
same 1 Å of surface uncertainty moves the floor number by **±0.11 orders
instead of ±0.38**, and the published physics of strongly-screened, high-work-
function metals says the motion should be **one-sided downward** for iridium —
the floor gets slightly *worse*, not better, which is the direction a firewall
should expect. **The number of record is unchanged at 1.5e7 J/m³ = 12.6 orders
below the ship target; its error bar is now three and a half times tighter and
the reflection plane is no longer the thing that dominates it.**
