---
title: "An anchored optimization pipeline for warp-drive spacetimes: measure dependence, mechanism decomposition, quantum-inequality limits, and a case study in domain falsification"
date: 2026-07-11
status: preprint
tags: [ignition, preprint, warp-drive, energy-conditions, quantum-inequalities]
---

# An anchored optimization pipeline for warp-drive spacetimes: measure dependence, mechanism decomposition, quantum-inequality limits, and a case study in domain falsification

**Filip \_\_\_\_\_\_**$^{1}$ **and \[credentialed co-author — TBD\]**$^{2}$

$^{1}$ NULLBREAK project (independent). $^{2}$ Affiliation TBD.

*Correspondence: filipmasarik04@gmail.com*

> **AI-assistance disclosure.** The computational pipeline, numerical
> experiments, and drafts of this manuscript were produced with substantial
> assistance from AI coding and analysis agents operating under human
> direction and a fixed verification protocol. All reported numbers trace to
> logged solver runs and committed repository artifacts; every claimed
> optimum was re-evaluated on a common grid before being reported. The human
> author is responsible for the scientific claims. A credentialed co-author
> slot is held open pending review.

---

## Abstract

We present an open, reproducible optimization pipeline for warp-drive
spacetimes, built on the Warp Factory solver [5] ported to GNU Octave, in
which every result is gated by an analytic or stock-metric regression anchor.
Six parameterized covariant-metric families are searched with seeded CMA-ES;
verdicts are issued only on a common grid at two resolutions and cross-checked
by continuum extrapolation, offset-averaged grid-alignment control, live
time-derivative solves, and a Ford–Roman quantum-inequality gate. The study
comprises more than 1,500 Einstein-solver evaluations with zero failures on a
2-core commodity machine.

Our first result is methodological but load-bearing: metric-family rankings
**invert** between a raw energy-condition-violation measure and a
payload-normalized ("violation per unit co-moving volume") measure in four of
the five cross-family comparisons we ran — the fifth (Natário) loses under
both. The comparative statement "metric A requires less exotic matter than
metric B," common in the constructive literature, is therefore ill-posed until
a normalization is declared. Second, a three-family decomposition of the
Bobrick–Martire proposal isolates its energy-reduction mechanism in the
self-consistent TOV mass/pressure structure — added shell mass monotonically
reduces the violation (−47% over 10²⁵–2×10²⁷ kg) *only* when accompanied by
its pressure profile — while bare shell mass makes it worse and an isolated
interior-time-dilation knob strictly increases the violation (convex, minimum
exactly at the unmodified point). Third, Ford–Roman quantum inequalities
forbid every optimized configuration as a macroscopic semiclassical field
source by 70–73 orders of magnitude even at v = 0.1c; the penalty is
duration-dominated (τ⁴), so it runs *counter* to the violation-score gradient
— the thick, gentle walls that minimize peak violation are the *most*
QI-forbidden.

Finally, we report — in full, as a case study — an optimized Lentz-soliton
candidate that scored 1.6× below the stock template per cubic metre of payload
on the study's reference domain and passed five orthogonal verification gates
(5-seed convergence, common-grid comparison, time-dependence invariance,
velocity robustness, and an offset-averaged continuum interval [+0.0048,
+0.0106] excluding zero) before a late domain-clipping falsifier re-scaled it.
Re-running the full rigorous chain on an unclipped 45 m domain collapses the
continuum margin to +0.0004 with a 95% interval [−0.0073, +0.0080] consistent
with zero; what survives is a small, offset-consistent positive trend at the
finest affordable resolutions (Ns = 73: +0.0019 ± 0.0003), an order of
magnitude below the reference-domain value. The lesson — that five orthogonal
gates can pass while the magnitude is still wrong, and that domain falsifiers
are mandatory equipment for optimization results in this field — is the
citable content of that section. All optimized configurations still violate
the null and weak energy conditions everywhere; nothing here makes a warp
drive buildable, but it makes the comparative question better posed.

---

## 1. Introduction

The Alcubierre metric [1] established that general relativity admits
"warp-drive" spacetimes — geometries that transport a co-moving interior
region at an arbitrary coordinate speed — at the price of a stress-energy
source violating the null and weak energy conditions (NEC/WEC). Three decades
of subsequent work have refined both the constructions and the objections.
Natário [2] showed that the popular contract-space-ahead / expand-behind
intuition is inessential: a divergence-free shift field yields a warp
spacetime with identically zero expansion, the exotic requirement migrating
into shear. Pfenning and Ford [6] argued from quantum inequalities (QIs) that
even if such stress-energy were available from quantum fields, the negative
energy could occupy only Planck-scale wall thicknesses. More recently, Lentz
[3] and Bobrick & Martire [4] proposed soliton and shell constructions claimed
to reduce — or eliminate — the exotic requirement for subluminal transport,
and Helmerich et al. [5] introduced Warp Factory, an open numerical
stress-energy solver, re-analyzed those proposals without their simplifying
assumptions, and found NEC/WEC violations throughout.

That numerical turn changes what kind of question is productive. If every
concrete warp metric evaluated to date violates the energy conditions, then
the binary question ("does metric X require exotic matter?") is settled and
uninteresting; the open questions are comparative and mechanistic. *By how
much* does each family violate — and per what unit of usefulness? A
kilometre-scale bubble that transports nothing is not obviously "better" than
a smaller one that carries a payload, yet raw violation measures cannot tell
them apart. *Which ingredients* of the positive-energy proposals do actual
work — Bobrick–Martire's construction combines a massive shell, a pressure
profile, and interior time dilation, and the literature does not isolate their
separate contributions. And *what do the quantum inequalities say* about
numerically optimized configurations, as opposed to the analytic v ≈ c
estimates of [6]?

This paper answers those questions with an optimization pipeline over
parameterized warp-metric families, built on Warp Factory and gated at every
step by analytic or stock-metric regression anchors. Treating warp metrics as
an optimization domain is only informative if the objective is physically
meaningful, and our central methodological finding is that it is not obvious
what "better" means: family rankings **invert** between a raw-violation measure
and a payload-normalized one in four of the five cross-family comparisons we
ran; the fifth (Natário vs stock Lentz) loses under both measures — the
exception that shows crossings are common, not universal. Comparative
statements of the form "metric A requires less exotic matter than metric B"
are ill-posed until a normalization is declared.

Our contributions, in the order we report them:

- **C1 (pipeline).** An open, anchored, reproducible optimization loop: Warp
  Factory on GNU Octave (no proprietary runtime; compatibility layer
  released), parameterized metric families with stock-metric regression
  anchors, seeded CMA-ES, and a common-grid verdict protocol. More than 1,500
  Einstein-solver evaluations, zero failures, on 2-core commodity hardware.
- **C2 (measure dependence).** Rankings invert between raw-violation and
  payload-normalized objectives in four of the five family pairs studied (the
  fifth loses under both). Comparative claims about exotic-matter requirements
  are measure-relative.
- **C4 (mechanism decomposition).** The Bobrick–Martire energy reduction
  traces to TOV mass/pressure structure, not interior time dilation: mass
  helps only with a self-consistent pressure profile (−47%), bare mass hurts,
  and an isolated interior-lapse knob strictly hurts (convex about the
  unmodified point).
- **C5 (QI quantification).** At v = 0.1c and metre-scale walls, the optimized
  configurations violate Ford–Roman bounds by 10⁷⁰–10⁷³; QI-compliant walls
  would be ~10⁻¹⁸ m. The QI penalty is duration-dominated (τ⁴): thick, gentle
  walls — favored by violation-score optimization — are *more* QI-forbidden
  than sharp ones.
- **C3 (case study: optimized Lentz, domain-qualified).** A smoothed, stretched
  Lentz variant beat the stock template by 1.6× per m³ of payload on the
  reference protocol — a result that passed five orthogonal verification gates
  and was then re-scaled by a domain falsifier to a small positive trend
  (+0.002 at the finest unclipped resolutions; continuum interval consistent
  with zero). We report it in full as a methodological case study: *five gates
  can pass while the magnitude is still wrong.*

Everything below is reproducible from a repository on commodity hardware; §7
gives the provenance chain. The remainder is organized as: methods and
verification gates (§2); the pipeline (§3.1), the measure-dependence result
(§3.2), the Bobrick–Martire decomposition (§3.3), the Natário family (§3.4),
and the QI gate (§3.5); the optimized-Lentz case study (§4); discussion (§5);
conclusions (§6); reproducibility (§7).

---

## 2. Methods

### 2.1 Solver and conventions

Warp Factory (WF) [5, 8], pinned commit `03b10cb`, is evaluated under GNU
Octave 8.4 via a compatibility layer (five function shims and a six-line patch;
the Einstein solver itself required no changes). Metrics are supplied as
covariant Cartesian tensors on a uniform grid (box size L m, Ns points per
axis); WF's `einE` returns SI stress-energy (J/m³), and with lapse α = 1 the
contravariant T⁰⁰ is the Eulerian energy density measured by a static observer.

We use two solve modes. (i) A **static central slice** (single time sample:
WF's finite-difference stencil returns zero time derivatives) gives the
Hamiltonian-constraint energy density. (ii) **Live time derivatives** with
Nt ≥ 5 slices, time step gsc(1) = Δx/c seconds (WF applies the 1/c factor
internally in `ricciT`), reading only the central slice — edge slices inherit
copied interior derivatives and are unphysical. The constraint components (T⁰⁰,
T⁰ⁱ) are bit-identical between the two modes; this is a free correctness check
on the time-coordinate convention, which we run as a permanent regression test
(agreement to 8.8×10⁻¹⁶ on the reported optimum).

### 2.2 Metric families and validation anchors

Six families, each a parameterized covariant-metric constructor (≤ 4 CMA-ES
parameters; the transport speed v is fixed by the transport specification):

| Family | Free parameters (bounds) | Construction |
|---|---|---|
| `gen_alcubierre` | R (3–10 m), σ (0.3–1 /m), w (0–4 m), asym (±3 m) | Alcubierre shift, flat-top + fore-aft asymmetric wall |
| `lentz_smoothed` | scale (2.5–5 m), s (0–2.5 m), ar (0.6–1.8) | Lentz template, Gaussian shift-smoothing + transverse stretch |
| `warp_shell` | R1 (2–7 m), Rthick (2–6 m), M (0–2×10²⁷ kg), σ (0.3–1.5 /m) | shell + shift, Schwarzschild lapse, **no** pressure |
| `warp_shell_tov` | M (10²⁵–2×10²⁷ kg), R1 (2–7 m), Rthick (2–6 m), smooth (50–1500) | native WF WarpShell: TOV pressure + numeric lapse |
| `modified_time` | R (3–10 m), σ (0.3–1 /m), A (0.5–4) | Alcubierre + free interior lapse α_int = 1/A |
| `natario` | R (3–10 m), σ (0.3–1 /m) | divergence-free (solenoidal) shift, zero expansion |

Every family must reproduce a known result at a stated parameter point before
its optimization output is admitted:

| Family | Anchor | Measured agreement |
|---|---|---|
| `gen_alcubierre` | stock Alcubierre at w=0, asym=0 | 0.5% NEC (wall-normalization residual) |
| `lentz_smoothed` | stock Lentz at s=0 | bit-identical (0.000%) |
| `warp_shell_tov` | native WF WarpShell (is the stock code) | v² transport scaling 4.00 exact in the no-TOV variant |
| `modified_time` | stock Alcubierre at A=1 | bit-identical (tensor diff 0.0) |
| `natario` | expansion θ → 0 with resolution vs Alcubierre's stable lobes | max\|θ\|: 7.7×10⁻³ → 3.4×10⁻³ (Ns 17→21) vs 4.0×10⁻² stable |

The solver itself is anchored by the closed-form Alcubierre Eulerian density
ρ = −(c⁴/8πG)·(v²(y²+z²)/4r²)(f′)², matched to 1.35% (L2, Ns = 45; converging
from 9.2% at Ns = 25).

### 2.3 Objectives

For a solved metric with energy-condition map minima (negative = violated) and
a co-moving payload volume V (cells with covariant g₀₁ ≤ −0.95v; the *signed*
criterion excludes counter-moving regions, e.g. the Lentz rear lobe, which an
unsigned criterion overcounts by 44%):

- **violation** = log₁₀(1 + |NEC|) + log₁₀(1 + |WEC|) + log₁₀(1 + |E₋|)
- **utility** = violation / V (payload-normalized; V = 0 ⇒ penalty)
- **intensity** = log₁₀(1 + |NEC|) + log₁₀(1 + |WEC|) − 2 log₁₀ V

Each objective closes a specific optimizer exploit discovered under its
predecessor: raw violation is nearly size-neutral (optima drift to the size
bounds in both directions); utility fixes that but buries violation-magnitude
mechanisms under volume jitter at ~50:1 (§3.3); intensity rebalances that to
~7:1.

### 2.4 Search protocol

Seeded CMA-ES (population size 4) over normalized parameter boxes, with a fixed
transport specification (v = 0.1c, box 30 m, Ns = 25) so the optimizer cannot
win by not warping. Budget calibration: at 40 evaluations per seed the champion
family's seed-to-seed coefficient of variation was 37%; at 150 evaluations all
five seeds converge to one optimum with CV 0.02%. We therefore treat 40-eval
results as *sightings* and require the 150-eval protocol or explicit cross-seed
agreement for *converged* claims.

### 2.5 Comparison protocol (the only verdicts we report)

Candidate and reference are evaluated on one common grid at two resolutions
(Ns = 25, 33); a verdict requires strict inequality at both. Continuum
verification uses margins at Ns ∈ {25, …, 81}, fit by three convergence models
(a·Ns^b + c; a/Ns + c; a/Ns² + c), AICc-selected, with a t-based 95% confidence
interval on the Ns → ∞ intercept.

**Grid-offset averaging.** The single-alignment margin sequence oscillates
because the discretized templates beat against cell boundaries; a fit that
treats this as i.i.d. noise yields an indicative interval, not a defensible one.
We therefore measure the alignment sensitivity directly — shifting the bubble by
a sub-cell offset perturbs the NEC minimum by ~3.6% at Ns = 17 — and run a
**paired** offset study: at each resolution, candidate and reference are both
evaluated at the same K seeded random sub-cell world-center offsets
(δ ∈ [0, Δx)³ drawn once, up front, for reproducible resumption), so the margin
differences out common-mode alignment error; the per-resolution offset-mean
margins (with spread) then feed the same model fits. A control requires the
zero-offset configuration to be bit-identical to the unshifted pipeline.

### 2.6 Quantum-inequality gate

Optimized configurations are checked against the Ford–Roman quantum inequality
[7] in the Pfenning–Ford manner [6]: the classical negative energy density in
the bubble wall is treated as if it had to be supplied by a free quantum field,
whose time-sampled energy density along a static observer's worldline obeys
⟨ρ⟩_τ ≥ −3ħ/(32π²c³τ⁴) (Lorentzian sampling, massless scalar; SI form
ρ_QI = −3.7178×10⁻⁶²/τ⁴ J/m³, τ in seconds). The sampling time is the
wall-crossing time τ₀ = Δ/(vc), reported with a ±3× sensitivity band so the
verdict cannot be an artifact of that choice; at v = 0.1c the relativistic
correction Pfenning–Ford require at v ≈ c is negligible (γ = 1.005). Two
technical points matter: the bound constrains the *observer* energy density
(T⁰⁰ ∝ v²), not the momentum-dominated NEC map minimum (∝ v, an order of
magnitude larger here), so the gate is evaluated on T⁰⁰; and the identification
of classical Einstein-tensor sources with quantum ⟨T̂⟩ is the standard-but-
heuristic step of this literature, stated as such.

---

## 3. Results

### 3.1 The pipeline and its verification gates (C1)

The pipeline is a closed optimization loop — family constructor → WF Einstein
solve → energy-condition maps and payload volume → objective → CMA-ES — whose
*output* (a candidate optimum) must clear a series of verification gates before
any comparative claim is issued (Fig. 5). The gates are not post-hoc checks;
they are the mechanism by which a "sighting" becomes a reportable verdict.
Anchors (§2.2) guard the constructors, the common-grid and continuum protocol
(§2.5) guards magnitude claims against discretization artifacts, live
time-derivative solves guard the static-slice approximation, a domain
falsifier guards against boundary clipping (§4), and the Ford–Roman gate
(§2.6, §3.5) guards realizability.

![Figure 5](figures/fig5.png)

**Figure 5.** The T2 optimization pipeline with its verification gates. A
candidate optimum is reported only if it clears every gate. The domain
falsifier (§4) fired at full magnitude on the case-study result.

The entire study — six families, multiple objectives, seed ensembles, two
comparison domains, and the offset/continuum ladders — comprises more than
1,500 Einstein-solver evaluations with **zero solver failures**, executed on a
2-core / 3.7 GB commodity machine. The full study reproduces in roughly two
days on that hardware. Provenance is complete: a pinned solver commit, seeded
searches, JSONL run logs with config hashes and git SHAs, and a regression
suite (57 fast + 13 container-backed tests) in which each family's anchor and
the static/live time-convention invariance are permanent gates.

### 3.2 Measure dependence: four verdict crossings (C2)

The family landscape under both measures at the common specification (lower =
better; converged where noted). The utility column ranks families per m³ of
payload; the raw-violation column is each best candidate's common-grid
violation score at Ns = 25. The two columns do **not** induce the same order:

| Family | best utility | raw violation (Ns=25) | evals×seeds | CV | note |
|---|---|---|---|---|---|
| `lentz_smoothed` | **0.02607** | 126.10 | 150×5 | 0.02% | scale 5, smoothing 0.42 m, aspect 1.77 |
| stock Lentz (baseline) | 0.04118 | 126.69 | — | — | scale 5 |
| `warp_shell_tov` | 0.04730 | 125.28 | 30×5 | 4.0% | mass-flat under utility (§3.3) |
| `modified_time` | 0.05141 | 124.21 | 40×1 | — | collapses to A ≈ 1 (§3.3) |
| `gen_alcubierre` | 0.05338 | **124.27** | 40×3 | 2.9% | raw-violation leader |
| `natario` | 0.07265 | 127.29 | 40×1 | — | worst under BOTH measures (§3.4) |

Read down the raw-violation column and the ranking nearly reverses: the utility
winner (`lentz_smoothed`) is the raw-violation *loser* among optimized
families, and the raw-violation leader (`gen_alcubierre`) is near the bottom on
utility. Making this pairwise-precise, we ran the same candidates against the
same references on the same grids under both measures:

| Comparison (Ns = 25/33) | raw-violation verdict | utility verdict |
|---|---|---|
| optimized Lentz vs stock Lentz | **loses** at Ns=33 (−0.23) | wins both (+0.0151/+0.0135) |
| `gen_alcubierre` vs stock Lentz | wins both (+2.41/+2.06) | loses both (−0.012/−0.015) |
| `modified_time` vs stock Lentz | wins both (+2.47/+2.11) | loses both (−0.010/−0.013) |
| `warp_shell_tov` vs optimized Lentz | wins both (+1.35/+1.14) | loses both (−0.021/−0.015) |
| `natario` vs stock Lentz | loses both (−0.60/−1.05) | loses both (−0.031/−0.034) — no crossing |

Four of the five cross-family comparisons **invert** between measures; the
Natário family is the exception, losing under both (Fig. 2). Raw violation
rewards diffuse, low-peak configurations regardless of what they transport;
per-payload normalization rewards violation-efficient transport. Neither is
"correct" — they answer different questions — but published comparisons that do
not declare a normalization inherit this ambiguity. This is the paper's most
transferable result: it is a statement about how the field should report
comparative claims, not about any single metric.

![Figure 2](figures/fig2.png)

![Figure 6](figures/fig6.png)

**Figure 6.** The dual-measure landscape as a heatmap (lighter = better,
per-column normalization; rows sorted by the utility measure). The raw-
violation column is visibly non-monotone under that sort — the rank
inversion of contribution C2 in a single image. The optimized-Lentz utility
value is the domain-qualified box-30 protocol number (see §4).


**Figure 2.** The five candidate/reference comparisons on a (raw-violation
margin) × (utility margin) plane. Positive = the candidate beats the reference
under that measure. Points in an off-diagonal quadrant are *crossings*: the two
measures disagree. Four pairs cross; the Natário pair (gray square) loses under
both.

### 3.3 Bobrick–Martire mechanism decomposition (C4)

Three families isolate the ingredients of the Bobrick–Martire (BM)
positive-energy program:

| Ingredient | Family | Measured effect on NEC violation |
|---|---|---|
| bare shell mass (no pressure) | `warp_shell` | monotonically **worse** (−8.0×10⁴⁰ → −8.8×10⁴¹, M: 0 → 10²⁷ kg) |
| TOV mass + pressure + lapse | `warp_shell_tov` | monotonically **better** (−1.56×10⁴¹ → −8.3×10⁴⁰, −47%, M: 10²⁵ → 2×10²⁷ kg) |
| interior time dilation alone | `modified_time` | strictly **worse**; convex with minimum exactly at the unmodified point (A = 1); optimizer collapses to A = 1.02 |

The BM reduction is a property of the self-consistent matter structure, not of
interior time dilation per se (Fig. 3). Adding shell mass helps only when its
pressure profile is solved self-consistently through the Tolman–Oppenheimer–
Volkoff equation; our earlier pressure-free approximation showed the *opposite*
mass trend, an error the native TOV port corrected — and the two trends
bracket how load-bearing the pressure profile is. The interior-lapse knob,
tested in isolation, increases the violation whether interior clocks are slowed
(A > 1) or sped (A < 1); its NEC minimum is convex with its global minimum
exactly at the unmodified metric.

![Figure 3](figures/fig3.png)

**Figure 3.** (a) NEC minimum vs shell mass for the TOV family (blue, mass
helps: −47%) and the bare-mass approximation (gray, mass hurts) — opposite
monotonicity, at fixed geometry. (b) NEC minimum vs interior lapse parameter A
for `modified_time`: convex, global minimum exactly at A = 1.

Two search-design corollaries follow. (i) Under the *utility* objective the TOV
mass direction is invisible: winning masses scatter over two decades at ~equal
scores, because the −47% NEC gain is only ~0.28 log units inside a ~125-point
numerator. The *intensity* objective (§2.3) rebalances this, and the
pre-registered test confirms it — re-searching the TOV family under intensity
drives the shell mass to the search bound (1.96×10²⁷ of 2×10²⁷ kg; previously
scattered over two decades) and reaches the family's lowest violation (NEC
−6.1×10⁴⁰ J/m³ vs −7.5…−9.6×10⁴⁰ under utility). The mass mechanism becomes
searchable once the objective can *see* it, and the active bound makes the
compactness limit (2GM/rc² → 1) the natural continuation. (ii) WF's native
`metricGet_ModifiedTime` carries three implementation bugs (documented in the
repository; an upstream report is planned); our `modified_time` family
reproduces the intended physics independently.

For the positive-energy program this sharpens where to look: the TOV pressure
structure is the active ingredient, so parameterizing equations of state and
shell profiles — rather than kinematic knobs — is the direction the pipeline
can now search directly. All configurations still violate NEC/WEC everywhere;
the decomposition supports the *central* BM intuition (ordinary matter
structure reduces the exotic requirement) while falsifying one popular reading
of it (that interior time dilation alone helps — it does not).

### 3.4 The Natário zero-expansion family

The first solenoidal-shift family in the registry: div X = 0 exactly, so the
Eulerian expansion vanishes in the continuum — confirmed on-grid (θ falling
7.7×10⁻³ → 3.4×10⁻³ with resolution, against Alcubierre's resolution-stable
4.0×10⁻² lobes) — while the violation is carried by shear (1.4×10⁻³ vs
5.8×10⁻⁴). Zero expansion is kinematic, not thermodynamic: NEC/WEC violations
remain the same order as Alcubierre's at equal v. The solenoidal field diverts
shift tangentially near the wall, compacting the co-moving core, and the search
confirms the predicted cost: the optimum (R = 9.98 m at the bound, σ = 0.91 /m;
40 evals, seed 1) scores utility 0.0727, the worst of any family, and loses the
common-grid comparison to stock Lentz under **both** measures (violation
−0.60/−1.05; utility −0.031/−0.034 at Ns = 25/33) — the only family with no
verdict crossing. Eliminating expansion neither reduces the violation nor buys
payload efficiency; it relocates the cost into shear and a compact core,
exactly as Natário's own construction implies.

### 3.5 The quantum-inequality gate (C5)

Applying the Ford–Roman bound (Lorentzian sampling; SI form
ρ_QI = −3.7178×10⁻⁶²/τ⁴ J/m³) in the Pfenning–Ford manner with wall-crossing
sampling time τ₀ = Δ/(vc):

| Optimum | wall Δ | \|T⁰⁰\|min | violation ratio | τ-sensitivity (τ₀/3 – 3τ₀) | QI-compliant wall |
|---|---|---|---|---|---|
| optimized Lentz | 0.424 m | 2.21×10⁴⁰ J/m³ | 10^70.4 | 10^68.5 – 10^72.3 | 1.1×10⁻¹⁸ m |
| `gen_alcubierre` | 4.2 m | 2.20×10³⁹ J/m³ | 10^73.4 | 10^71.4 – 10^75.3 | 1.9×10⁻¹⁸ m |

Both are forbidden as macroscopic semiclassical field configurations —
Pfenning & Ford's conclusion [6], here quantified at subluminal speed and metre
scale (the self-consistent inversion gives Δ ≤ 0.098 ℓ_P at v = 0.1c). Two
technical points carry the physics. First, the QI constrains the observer
energy density (T⁰⁰ ∝ v²), not the momentum-dominated NEC minimum (∝ v, ~37×
larger here); evaluating the gate on the correct quantity required a dedicated
static solve. Second, the τ⁴ dependence makes the bound **duration-dominated**:
`gen_alcubierre`'s wall is ~10× thicker than the champion's, so despite a ~10×
*smaller* peak density it violates the bound by ~3 orders *more* (Fig. 4). Thus
violation-score optimization and QI compliance pull in opposite directions —
the thick, gentle walls that minimize peak density are the least realizable.
None of our objectives charges for wall-crossing duration; a QI-weighted
objective is the natural next iteration.

![Figure 4](figures/fig4.png)

**Figure 4.** The Ford–Roman compliance plane: wall thickness Δ vs peak
Eulerian density |T⁰⁰|. The frontier |T⁰⁰| = A(vc)⁴/Δ⁴ (slope −4) separates
compliant (below) from forbidden (above). Both optima sit ~10¹⁸
wall-thicknesses to the right of the frontier; QI-compliant walls at these
densities would be ~10⁻¹⁸ m.

This gate keeps the whole program honest: it confirms Pfenning–Ford at our
optima (an expected result, not a discovery), and it reinforces the
positive-energy / TOV direction, where — if nothing is negative — the QI
constrains nothing.

---

## 4. Case study: the optimized-Lentz candidate

We now tell one candidate's story chronologically and completely, because the
*way it failed* is the citable content of this section. The thesis: **five
orthogonal verification gates can all pass while the magnitude of the result is
still wrong; a domain falsifier is mandatory equipment.**

### 4.1 The candidate and the first four gates

Under the payload-normalized (utility) measure, optimization of the
`lentz_smoothed` family returned a champion at Lentz template scale 5 m,
Gaussian shift-smoothing 0.424 m, transverse aspect 1.77, at v = 0.1c. Its
utility was 0.02607 against the stock template's 0.04118 — 1.58× less violation
per m³ of payload (payload 4834 vs 3076 m³). The candidate then passed four
gates:

1. **Convergence.** 5/5 seeds, 150 evaluations, relative spread 5×10⁻⁵.
2. **Common grid.** Below stock at Ns = 25 and Ns = 33.
3. **Time dependence.** A live-derivative solve left the margin unchanged
   (+0.01499 static and live); T⁰⁰ identical to 8.8×10⁻¹⁶; NEC shifted +0.5%,
   inside the Lentz-family discretization-artifact band.
4. **Continuum.** The margin was positive at all eight resolutions
   (min +0.0038 at Ns = 33). The rigorous verdict is the grid-offset-averaged
   fit (§2.5): **c = +0.0077, residual-scaled 95% CI [+0.0048, +0.0106], with
   all 32 paired margins positive** — no dependence on grid-alignment luck.
   (The earlier single-alignment parametric fit, c = +0.0068, CI [+0.0024,
   +0.0112], best model a/Ns²+c, stood as a consistent cross-check;
   incidentally the offset means revealed that the original single-alignment
   Ns = 25 value, +0.0150, was itself slightly *unlucky* — offset mean +0.0172
   ± 0.0027 — alignment noise cutting both ways.)

A fifth gate, **velocity robustness**, was passed in advance of the falsifier.
Both champion and stock are shift-linear metrics (β ∝ v) and the co-moving
criterion is defined relative to v (g₀₁ ≤ −0.95v), so we predicted — before the
run — that payload volumes would be v-invariant and the margin nearly constant:

| v/c | champion utility | stock utility | margin |
|---|---|---|---|
| 0.05 | 0.02596 | 0.04082 | +0.01486 |
| 0.10 | 0.02619 | 0.04118 | +0.01499 |
| 0.20 | 0.02639 | 0.04149 | +0.01511 |

Payload volumes are *exactly* v-invariant (4834 and 3076 m³ at every v) and the
margin varies by ±0.8% over a 4× velocity range. A stronger check: re-deriving
the optimum from scratch at v = 0.2 (40 evals, seed 1) lands on scale 5,
s = 0.381, ar = 1.8 — the same point the v = 0.1 search found at equal budget —
so the optimal shape is v-universal at search resolution, and the common-grid
verdict at v = 0.2 holds at both resolutions (+0.01517/+0.01364).

At this point the candidate had passed convergence, common-grid, time-
dependence, continuum, and velocity gates. By any conventional standard for an
optimization result it looked established.

### 4.2 The domain falsifier, and what it cost

After those gates were green, a boundary audit revealed that **all**
Lentz-family configurations at scale 5 are severely clipped on the box-30
reference domain: shift amplitude ~2v at the box faces, and the champion's
transverse stretch extends its lobes to ~26.5 m against a 15 m half-width —
*more* clipped than stock. This is a domain artifact that no other gate could
catch: clipping is resolution-independent (invisible to continuum
extrapolation) and offset-invariant (invisible to sub-cell averaging).

The decisive test — the same paired comparison on an unclipped 45 m box at
matched dx — gives margins +0.01013 (dx = 1.25) and +0.00304 (dx = 0.94)
against the box-30 values +0.01499 and +0.01364. The **verdict direction
survives at both resolutions; the magnitude does not.** A material fraction of
the box-30 margin was the champion's violating side-lobes falling off the grid.
The finer-dx unclipped margin (+0.003) is no longer clearly separated from the
measured alignment noise (±0.002–0.003).

### 4.3 The box-45 program and the collapse

The box-45 program (this paper's final computation) closes the loop. A
three-seed re-search with the transverse stretch capped for boundary
cleanliness converges immaculately (best utilities 0.02157/0.02157/0.02159) —
and still reports ~2v boundary shift, i.e. **the family is not boundary-clean
at scale 5 on any domain we can afford**. The offset-averaged ladder on the
45 m domain gives per-resolution mean margins

| Ns | dx | offset-mean margin | all offsets positive? |
|---|---|---|---|
| 37 | 1.25 | +0.00798 ± 0.00122 | yes |
| 49 | 0.94 | −0.00017 ± 0.00150 | no |
| 61 | 0.75 | +0.00083 ± 0.00048 | yes |
| 73 | 0.62 | +0.00198 ± 0.00031 | yes |

and a continuum intercept **c = +0.00038, 95% CI [−0.00758, +0.00834]** —
**failing the pre-registered CI-excludes-zero criterion**. The box-30
certification (+0.0077, [+0.0048, +0.0106]) did not survive domain unclipping;
the margin was partly boundary artifact (Fig. 1).

What remains defensible is narrow and stated plainly: the finest resolutions
show small, offset-consistent positive margins (Ns = 73: +0.0019 ± 0.0003), an
order of magnitude below the box-30 certification. We accordingly downgrade the
optimized-Lentz result from an established continuum margin to a
domain-qualified protocol result **plus** an unestablished positive trend.

![Figure 1](figures/fig1.png)

**Figure 1.** The case study in one figure. Box-30 single-alignment points
(open gray), box-30 offset-averaged means ± SE (blue) with their continuum fit
and residual-scaled 95% CI band ([+0.0048, +0.0106], excludes zero), and box-45
offset-averaged means ± SE (gray squares) with their continuum fit and CI band
([−0.0076, +0.0083], consistent with zero). The margin that looked certified on
the clipped reference domain collapses by an order of magnitude on the
unclipped domain; only a small positive trend at the finest resolutions
(Ns = 73: +0.0019 ± 0.0003) survives.

### 4.4 The lesson

Part of the smoothing gain suppresses a finite-difference artifact of the
discontinuous stock template (smoothing alone cuts single-grid NEC by more than
13×), which is exactly why the common-grid and continuum gates exist; the
margin was always a statement about discretized metrics under a declared
measure, never about Lentz's continuum construction. But the decisive point is
methodological. This candidate passed five orthogonal gates — convergence,
common-grid, time-dependence, continuum with an offset-averaged CI excluding
zero, and velocity robustness — and its headline magnitude was **still** off by
an order of magnitude, because none of those gates could see boundary clipping.
The domain falsifier is not an optional refinement; in optimization studies of
warp spacetimes, where the optimizer will happily push winning size parameters
to the bounds (both of the champion's did), it is mandatory equipment. We let
the full audit trail stand as the demonstration.

---

## 5. Discussion

**What the case-study result is, and is not.** It *is* a verified,
measure-explicit, grid-family statement that violation-per-payload can be
reduced 1.6× below the stock template on the box-30 protocol by smoothing and
stretching, together with a small (~0.002), offset-consistent positive trend at
the finest unclipped resolutions. It is *not* a continuum claim about Lentz's
construction (the box-45 continuum interval includes zero), not a
reduced-exotic-matter claim under the raw measure (it loses there at Ns = 33),
and not a realizability claim (§3.5 forbids it as a quantum-field configuration
by 70 orders).

**Objective design is physics.** Every optimizer exploit we found traced to a
missing physical constraint: size-neutrality (fixed by payload normalization),
artifact-smoothing (fixed by the common-grid and continuum gates),
mass-blindness (fixed by intensity weighting), and — still open — QI blindness:
none of our objectives charges for wall-crossing *duration*, which §3.5 shows
is the binding constraint. A QI-weighted objective is the natural next
iteration.

**Relation to prior work.** We inherit the solver and the baseline finding
(all proposals violate NEC/WEC) from Helmerich et al. [5] and add the
optimization layer, the measure-explicit comparison protocol, and the
regression-anchor discipline. One refinement flows back: the Lentz template's
violation magnitude is dominated by the finite-difference response to its
discontinuous shift (smoothing alone cuts the single-grid NEC by more than
13×), so grid-level magnitudes for that family should be read as
discretization-bounded, ours included. With respect to Lentz [3] we claim no
contradiction — our champion lies *inside* his family, and the result is that
his template admits a per-payload improvement via smoothing and transverse
stretching (part of which is repairing its own discretization), now
domain-qualified as above. For Bobrick & Martire [4] the decomposition
**supports the central intuition** (ordinary matter structure reduces the
exotic requirement) while falsifying one popular reading of it (interior time
dilation alone helps — it does not, §3.3); we note that our own earlier
pressure-free approximation showed the opposite mass trend, an error the native
TOV port corrected. For Natário [2] we supply the on-grid quantification of the
expansion/shear trade his construction implies. For Pfenning & Ford [6] we
extend the analysis from analytic v ≈ c estimates to numerically optimized
subluminal configurations, adding the duration-domination observation.
Alongside the paper we return two artifacts upstream: the Octave compatibility
layer and a bug report for WF's ModifiedTime constructor.

**The quantum-inequality gap, quantified.** Two distinct gaps should not be
conflated. The project-level *sourcing* gap — laboratory negative-energy
densities (Casimir-class, ~10⁻¹³ kg/m³ equivalent) versus what metre-scale warp
walls demand — is ~30 orders of magnitude in energy density. The QI gap
measured here is a different quantity: even *granting* the required density, no
QI-compliant quantum field state can sustain it over metre-scale wall-crossing
durations — by factors of 10⁷⁰–10⁷³ at v = 0.1c, or equivalently, compliant
walls of ~10⁻¹⁸ m against our ~1 m. Three honest routes exist. (i)
Configurations that need no negative energy at all — the TOV direction, where
mass/pressure structure demonstrably reduces the requirement and the
compactness limit is unexplored; QIs constrain nothing if nothing is negative.
(ii) Objectives that price the QI directly — none of ours charges for
wall-crossing duration, and §3.5 shows duration is the binding term; a
QI-weighted objective would let the optimizer trade peak against dwell.
(iii) Loopholes in QI applicability (curved-space bounds, non-free fields) — a
physics-literature question, not something this pipeline can settle. We pursue
(i) and (ii).

**Falsifiability inventory.** Each claim carries a concrete falsifier. The
measure-dependence claim dies if any of the four crossings un-crosses under
protocol variation (none did across Ns, v, or Nt). The BM-mechanism claim dies
if the TOV mass trend reverses at higher resolution or under the intensity
objective (it strengthened). The QI verdict is insensitive to any defensible
sampling-time choice within ±3× (band reported). And the optimized-Lentz margin
dies if its continuum CI includes zero — **which, on the unclipped box-45
domain, it does** ([−0.0073, +0.0080]). That last falsifier was found late and
**fired at full magnitude**: the verdict *direction* stood, the magnitude did
not, and the paper was revised to a domain-qualified protocol result plus an
unestablished trend rather than defended. We consider a result publishable only
while its falsifiers remain standing invitations; this one demonstrates the
policy is load-bearing.

**Limitations.** Static-slice-dominant analysis (live-time solves used as
invariance checks, not dynamics); v ≤ 0.2c; Ns ≤ 81; the single-alignment
parametric CI treats grid-alignment oscillation as i.i.d. noise and is
superseded by the offset-averaged interval, which is the reported one; the
classical-source ↔ quantum-field identification in §3.5 is the standard
Pfenning–Ford heuristic; and Lentz-family precision is bounded by the
non-convergent finite-difference spikes of the discontinuous stock template.

---

## 6. Conclusions

Treating warp-drive spacetimes as an optimization domain — with declared
objectives, anchored solvers, and adversarial verification gates — turns a
literature of one-off constructions into a comparable landscape, and the
landscape talks back. It says the comparison measure is a physics choice (four
of five family rankings invert between raw violation and violation-per-payload).
It locates the Bobrick–Martire mechanism in matter structure and strikes the
time-dilation reading. It prices every optimized configuration against the
Ford–Roman bound at 70+ orders, with the useful twist that the QI penalizes
exactly the wall geometry the violation score rewards. And, in the case study,
it shows that five orthogonal verification gates can pass while the magnitude
of a result is still wrong — that domain falsifiers are mandatory equipment,
not optional polish.

None of this makes a warp drive more buildable today. It makes the question
*better posed*: which measure, which mechanism, which gap. The nearest open
moves are mechanical — the unclipped re-search at larger scale, the TOV
compactness limit, a QI-weighted objective — and all run on the same pipeline,
on the same commodity hardware, under the same rule that every claim ships with
its falsifiers.

---

## 7. Reproducibility

Every number in this paper regenerates from the repository: a pinned solver
commit (`03b10cb`), seeded searches, JSONL run logs with config hashes and git
SHAs, and a regression suite (57 fast + 13 container-backed tests) in which each
family's anchor and the static/live time-convention invariance are permanent
gates. The figure scripts (`docs/preprint/figures/fig1.py … fig5.py`) read only
committed JSON artifacts and are runnable as-is; each names its input artifacts
in a header comment. Total compute: more than 1,500 Einstein-solver
evaluations, 0 failures, on a 2-core / 3.7 GB machine — the full study
reproduces on commodity hardware in ~2 days.

Key artifacts by section: family constructors and anchors —
`ignition/metrics/families.py`; search harness — `ignition/search.py`;
comparison protocol — `ignition/s3.py`; box-30 continuum and offset ladders —
`data/t2_search/continuum/`; box-45 program — `data/t2_search/box45/`; QI
analysis — `docs/qi-analysis.md`; variance calibration —
`docs/variance-analysis.md`.

*(Repository release checklist and a data DOI are pending and will be added on
public posting.)*

---

## References

[1] M. Alcubierre, *The warp drive: hyper-fast travel within general
relativity*, Class. Quantum Grav. **11**, L73 (1994).

[2] J. Natário, *Warp drive with zero expansion*, Class. Quantum Grav. **19**,
1157 (2002).

[3] E. W. Lentz, *Breaking the warp barrier: hyper-fast solitons in
Einstein–Maxwell-plasma theory*, Class. Quantum Grav. **38**, 075015 (2021).

[4] A. Bobrick and G. Martire, *Introducing physical warp drives*, Class.
Quantum Grav. **38**, 105009 (2021).

[5] C. Helmerich, J. Fuchs, A. Bobrick, L. Sellers, P. Melcher, and G. Martire,
*Analyzing warp drive spacetimes with Warp Factory*, Class. Quantum Grav. **41**,
095009 (2024), arXiv:2404.03095.

[6] M. J. Pfenning and L. H. Ford, *The unphysical nature of "warp drive"*,
Class. Quantum Grav. **14**, 1743 (1997).

[7] L. H. Ford and T. A. Roman, *Averaged energy conditions and quantum
inequalities*, Phys. Rev. D **51**, 4277 (1995); *Restrictions on negative
energy density in flat spacetime*, Phys. Rev. D **55**, 2082 (1997).

[8] J. Fuchs et al., *Warp Factory: a numerical toolkit for the analysis of
warp drive spacetimes*, arXiv:2404.10855 (2024).
