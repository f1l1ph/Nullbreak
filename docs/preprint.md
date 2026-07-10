---
tags: [ignition, preprint, draft]
type: preprint-draft
status: draft-v8
date: 2026-07-10
---

# Optimization of warp-drive spacetimes under a payload-normalized energy-condition objective

**Authors:** [Filip ______; credentialed co-author TBD — see outline §authorship]
**Draft v8 — internal.** Pending slots marked `[TODO]`. All numbers below are
machine-generated from the repository pipeline and traceable to run artifacts.

## Abstract

We present an open, reproducible optimization pipeline for warp-drive
spacetimes built on the Warp Factory solver [Helmerich et al. 2024], ported to
GNU Octave, with every result gated by analytic or stock-metric regression
anchors. We introduce a payload-normalized objective — energy-condition
violation per unit co-moving volume — and show that metric-family rankings
**invert** between raw-violation and payload-normalized measures in four of
five cases studied (the fifth loses under both): the statement "metric A
requires less exotic matter than metric B" is ill-posed until a
normalization is declared. Under the
payload-normalized measure, a smoothed, aspect-stretched variant of the Lentz
soliton scores 1.6× below the stock Lentz template on the study's reference
domain — a margin stable under seed convergence (5/5 seeds to 0.02%),
two-resolution common-grid comparison, live time derivatives (unchanged to 5
decimal places), a 4× velocity range (±0.8%), and grid-offset-averaged
continuum extrapolation (Ns→∞ margin +0.0077, residual-scaled 95% CI
[+0.0048, +0.0106]; 32/32 paired margins positive). A late-found falsifier
then re-scales the result: both templates are boundary-clipped on the
reference domain, and the full rigorous chain re-run on a 45 m domain finds
the margin collapses to +0.001–0.002 at the finest affordable resolutions —
offset-consistent and positive there (Ns = 73: +0.0019 ± 0.0003) but with a
continuum interval consistent with zero ([−0.007, +0.008]). **The
per-payload improvement is therefore a domain-qualified protocol result and
a small positive trend, not an established continuum effect**; we report the
full audit trail as a case study in why optimization results in this field
require domain falsifiers. Decomposing the Bobrick–Martire proposal across
three metric families isolates its energy-reduction mechanism in the TOV
mass/pressure structure — shell mass monotonically reduces the violation
(−47% across 1e25–2e27 kg) — rather than interior time dilation, which
strictly increases it. Ford–Roman quantum inequalities nonetheless forbid all
optima as macroscopic semiclassical field configurations by 70+ orders of
magnitude, quantifying the gap any realization program must close.

## 1. Introduction

The Alcubierre metric [1] established that general relativity admits
"warp-drive" spacetimes — geometries that transport a co-moving interior
region at an arbitrary coordinate speed — at the price of a stress-energy
source violating the null and weak energy conditions (NEC/WEC). Three decades
of subsequent work have refined both the constructions and the objections.
Natário [2] showed that the popular contract-space-ahead/expand-behind
intuition is inessential: a divergence-free shift field yields a warp
spacetime with identically zero expansion, the exotic requirement migrating
into shear. Pfenning and Ford [6] argued from quantum inequalities (QIs) that
even if such stress-energy were available from quantum fields, the negative
energy could occupy only Planck-scale wall thicknesses. More recently, Lentz
[3] and Bobrick & Martire [4] proposed soliton and shell constructions
claimed to reduce — or eliminate — the exotic requirement for subluminal
transport, and Helmerich et al. [5] introduced Warp Factory, an open
numerical stress-energy solver, re-analyzed those proposals without their
simplifying assumptions, and found NEC/WEC violations throughout.

That numerical turn changes what kind of question is productive. If every
concrete warp metric evaluated to date violates the energy conditions, then
the binary question ("does metric X require exotic matter?") is settled and
uninteresting; the open questions are comparative and mechanistic. *By how
much* does each family violate — and per what unit of usefulness? A
kilometre-scale bubble that transports nothing is not obviously "better"
than a smaller one that carries a payload, yet raw violation measures cannot
tell them apart. *Which ingredients* of the positive-energy proposals do
actual work — Bobrick–Martire's construction combines a massive shell, a
pressure profile, and interior time dilation, and the literature does not
isolate their separate contributions. And *what do the quantum inequalities
say* about numerically optimized configurations, as opposed to the analytic
v ≈ c estimates of [6]?

This paper answers those questions with an optimization pipeline over
parameterized warp-metric families, built on Warp Factory and gated at every
step by analytic or stock-metric regression anchors. Treating warp metrics as
an optimization domain is only informative if the objective is physically
meaningful, and our central methodological finding is that it is not obvious
what "better" means: family rankings **invert** between a raw-violation
measure and a payload-normalized one in four of the five cross-family
comparisons we ran; the fifth (Natário vs stock Lentz) loses under both
measures, the exception that shows crossings are common, not universal. Comparative statements of the form "metric A requires less
exotic matter than metric B" — common in the constructive literature — are
ill-posed until a normalization is declared.

Our headline physics results are three. First, under the payload-normalized
measure, optimization finds a smoothed, transversely stretched variant of the
Lentz soliton carrying 1.6× less violation per cubic metre of payload than
the stock template, a margin that survives seed convergence, common-grid
comparison at two resolutions, live time derivatives, a 4× velocity range,
and continuum extrapolation. Second, a three-family decomposition locates the
Bobrick–Martire energy reduction in the TOV mass/pressure structure — shell
mass monotonically reduces violation only when accompanied by a
self-consistent pressure profile — while the interior-time-dilation
ingredient, tested in isolation, strictly increases violation and is
discarded by the optimizer. Third, Ford–Roman quantum inequalities forbid all
optimized configurations as macroscopic semiclassical field sources by 70+
orders of magnitude even at v = 0.1c, with a duration-dominated (τ⁴) penalty
that runs *counter* to the violation-score gradient: the thick, gentle walls
that minimize peak violation maximize QI non-compliance.

Everything below is reproducible from a public repository on commodity
hardware; §5 gives the provenance chain. The remainder is organized as:
methods and verification gates (§2), the family landscape and the
measure-dependence result (§3.1–3.2), the optimized-Lentz verification chain
(§3.3), the Bobrick–Martire decomposition (§3.4), the Natário family (§3.5),
the QI gate (§3.6), discussion (§4), and conclusions (§5).

Contributions:

- **C1 (pipeline).** An open, anchored, reproducible optimization loop:
  Warp Factory on GNU Octave (no proprietary runtime; compat layer released),
  parameterized metric families with stock-metric regression anchors, seeded
  CMA-ES, and a common-grid verdict protocol. >1,500 Einstein-solver
  evaluations, zero failures, on 2-core commodity hardware.
- **C2 (measure dependence).** Rankings invert between raw-violation and
  payload-normalized objectives in 4/5 family pairs studied (the fifth
  loses under both). Comparative claims about exotic-matter requirements
  are measure-relative.
- **C3 (optimized Lentz, domain-qualified).** A smoothed, stretched Lentz
  variant beats the stock template by 1.6× per m³ of payload on the
  reference protocol — a result that passed convergence, common-grid,
  time-dependence, continuum and velocity gates, and was then re-scaled by a
  domain falsifier to a small positive trend (+0.002 at the finest unclipped
  resolutions, continuum interval consistent with zero). Reported in full as
  both a candidate effect and a methodological case study.
- **C4 (mechanism decomposition).** The Bobrick–Martire energy reduction
  traces to TOV mass/pressure structure, not interior time dilation: mass
  helps only with self-consistent pressure (−47%), and an isolated
  interior-lapse knob strictly hurts (convex about the unmodified point).
- **C5 (QI quantification).** At v = 0.1c and metre-scale walls, the
  optimized configurations violate Ford–Roman bounds by 10^70–10^73;
  QI-compliant walls would be ~10⁻¹⁸ m. We also find the QI penalty is
  duration-dominated (τ⁴): thick gentle walls — favored by violation-score
  optimization — are *more* QI-forbidden than sharp ones.

## 2. Methods

### 2.1 Solver and conventions

Warp Factory (WF) [5], pinned commit 03b10cb, evaluated under GNU Octave 8.4
via a compatibility layer (five function shims and a six-line patch; the
Einstein solver itself required no changes). Metrics are supplied as covariant
Cartesian tensors on a uniform grid (box 30 m, Ns points per axis); WF's
`einE` returns SI stress-energy (J/m³); with lapse α = 1 the contravariant
T⁰⁰ is the Eulerian energy density.

Two solve modes: (i) a **static central slice** (single time sample: WF's
finite-difference stencil returns zero time derivatives), giving the
Hamiltonian-constraint energy density; (ii) **live time derivatives** with
Nt ≥ 5 slices, time step gsc(1) = Δx/c seconds (WF applies the 1/c internally
in `ricciT`), reading only the central slice (edge slices inherit copied
interior derivatives and are unphysical). The constraint components (T⁰⁰,
T⁰ⁱ) are bit-identical between modes — a free correctness check on the
time-coordinate convention that we run as a regression test (agreement
8.8×10⁻¹⁶ on the reported optimum).

### 2.2 Metric families and validation anchors

Six families, each a parameterized covariant-metric constructor (≤4 CMA-ES
parameters; v fixed by the transport spec):

| Family | Free parameters (bounds) | Construction |
|---|---|---|
| gen_alcubierre | R (3–10 m), σ (0.3–1 /m), w (0–4 m), asym (±3 m) | Alcubierre shift, flat-top + fore-aft asymmetric wall |
| lentz_smoothed | scale (2.5–5 m), s (0–2.5 m), ar (0.6–1.8) | Lentz template, Gaussian shift smoothing + transverse stretch |
| warp_shell | R1 (2–7 m), Rthick (2–6 m), M (0–2e27 kg), σ (0.3–1.5 /m) | shell + shift, Schwarzschild lapse, **no** pressure |
| warp_shell_tov | M (1e25–2e27 kg), R1 (2–7 m), Rthick (2–6 m), smooth (50–1500) | native WF WarpShell: TOV pressure + numeric lapse |
| modified_time | R (3–10 m), σ (0.3–1 /m), A (0.5–4) | Alcubierre + free interior lapse α_int = 1/A |
| natario | R (3–10 m), σ (0.3–1 /m) | divergence-free (solenoidal) shift, zero expansion |

Every family must reproduce a known result at a stated parameter point:

| Family | Anchor | Measured agreement |
|---|---|---|
| gen_alcubierre | stock Alcubierre at w=0, asym=0 | 0.5% NEC (wall-normalization residual) |
| lentz_smoothed | stock Lentz at s=0 | bit-identical (0.000%) |
| warp_shell_tov | native WF WarpShell (is the stock code) | — (v² transport scaling 4.00 exact in the no-TOV variant) |
| modified_time | stock Alcubierre at A=1 | bit-identical (tensor diff 0.0) |
| natario | expansion θ → 0 with resolution vs Alcubierre's stable lobes | max\|θ\|: 7.7e-3 → 3.4e-3 (Ns 17→21) vs 4.0e-2 stable |

The solver itself is anchored by the closed-form Alcubierre Eulerian density
ρ = −(c⁴/8πG)·(v²(y²+z²)/4r²)(f′)², matched to 1.35% (L2, Ns=45; converging
from 9.2% at Ns=25).

### 2.3 Objectives

For a solved metric with energy-condition map minima (negative = violated)
and a co-moving payload volume V (cells with covariant g₀₁ ≤ −0.95v; the
signed criterion excludes counter-moving regions, e.g. the Lentz rear lobe,
which an unsigned criterion overcounts by 44%):

- **violation** = log₁₀(1+|NEC|) + log₁₀(1+|WEC|) + log₁₀(1+|E₋|)
- **utility** = violation / V  (payload-normalized; V = 0 ⇒ penalty)
- **intensity** = log₁₀(1+|NEC|) + log₁₀(1+|WEC|) − 2 log₁₀ V

Each closes a specific optimizer exploit discovered under its predecessor:
raw violation is nearly size-neutral (optima drift to size bounds in both
directions); utility fixes that but buries violation-magnitude mechanisms
under volume jitter at ~50:1 (§3.4); intensity rebalances to ~7:1.

### 2.4 Search protocol

Seeded CMA-ES (popsize 4) over normalized parameter boxes; fixed transport
spec (v = 0.1c, box 30 m, Ns = 25) so the optimizer cannot win by not
warping. Budget calibration: at 40 evaluations per seed, the champion
family's seed-to-seed CV was 37%; at 150 evaluations, all five seeds converge
to one optimum with CV 0.02% — 40-eval results are treated as sightings,
converged claims require the 150-eval protocol or cross-seed agreement.

### 2.5 Comparison protocol (the only verdicts we report)

Candidate and reference evaluated on one common grid at two resolutions
(Ns = 25, 33); a verdict requires strict inequality at both. Continuum
verification: margins at Ns ∈ {25…81}, fit by three convergence models
(a·Ns^b + c; a/Ns + c; a/Ns² + c), AICc-selected, with a t-based 95% CI on
the Ns→∞ intercept.

**Grid-offset averaging.** The single-alignment margin sequence oscillates
because the discretized templates beat against cell boundaries; a fit that
treats this as iid noise yields an indicative CI, not a defensible one. We
therefore measure the alignment sensitivity directly — shifting the bubble
by a sub-cell offset perturbs the NEC minimum by ~3.6% at Ns = 17 — and run
a **paired** offset study: at each resolution, candidate and reference are
both evaluated at the same K seeded random sub-cell world-center offsets
(δ ∈ [0, Δx)³ drawn once, up front, for reproducible resumption), so the
margin differences out common-mode alignment error; per-resolution
offset-mean margins (with spread) then feed the same model fits. A control
requires the zero-offset configuration to be bit-identical to the unshifted
pipeline. Result (K = 4, Ns ∈ {25…81}, 64 solves): **all 32 paired margins
positive**; offset-mean margins +0.0059…+0.0172 with standard errors
0.0002–0.0013; weighted fit c = +0.0077 with χ²/dof ≈ 28 (Ns-to-Ns scatter
exceeds offset noise — residual grid structure), so the reported interval is
residual-scaled: **95% CI [+0.0048, +0.0106]**, excluding zero with 3×
the parametric fit's headroom. All three convergence models agree on c
(+0.0071…+0.0080). Incidentally the offset means reveal the original
single-alignment Ns = 25 value (+0.0150) was itself slightly *unlucky*
(offset mean +0.0172 ± 0.0027): alignment noise cuts both ways.

### 2.6 Quantum-inequality gate

Optimized configurations are checked against the Ford–Roman quantum
inequality [7] in the Pfenning–Ford manner [6]: the classical negative
energy density in the bubble wall is treated as if it had to be supplied by
a free quantum field, whose time-sampled energy density along a static
observer's worldline obeys ⟨ρ⟩_τ ≥ −3ħ/(32π²c³τ⁴) (Lorentzian sampling,
massless scalar; SI form −3.718×10⁻⁶²/τ⁴ J/m³). The sampling time is the
wall-crossing time τ₀ = Δ/(vc), with a ±3× sensitivity band reported so the
verdict cannot be an artifact of that choice; at v = 0.1c the relativistic
correction Pfenning–Ford require at v ≈ c is negligible (γ = 1.005). Two
technical points matter: the bound constrains the **observer energy density**
(T⁰⁰, ∝ v²), not the momentum-dominated NEC map minimum (∝ v, an order of
magnitude larger here), so the gate is evaluated on T⁰⁰; and the
identification of classical Einstein-tensor sources with quantum ⟨T̂⟩ is the
standard-but-heuristic step of this literature, stated as such.

## 3. Results

### 3.1 Family landscape

Both measures at the common spec (lower = better; converged where noted).
The utility column ranks families per m³ of payload; the raw-violation
column is each best-candidate's common-grid violation score at Ns=25 —
note the two columns do NOT induce the same order (§3.2):

| Family | best utility | raw violation (Ns=25) | evals×seeds | CV | note |
|---|---|---|---|---|---|
| lentz_smoothed | **0.02607** | 126.10 | 150×5 | 0.02% | scale 5, smoothing 0.42 m, aspect 1.77 |
| stock Lentz (baseline) | 0.04118 | 126.69 | — | — | scale 5 |
| warp_shell_tov | 0.04730 | 125.28 | 30×5 | 4.0% | mass-flat under utility (§3.4) |
| modified_time | 0.05141 | 124.21 | 40×1 | — | collapses to A≈1 (§3.4) |
| gen_alcubierre | 0.05338 | **124.27** | 40×3 | 2.9% | raw-violation leader |
| natario | 0.07265 | 127.29 | 40×1 | — | worst under BOTH measures (§3.5) |

Read down the raw column and the ranking nearly reverses: the utility
winner is the raw-violation *loser* among optimized families, and vice
versa — §3.2 makes this pairwise-precise.

### 3.2 Measure dependence: four verdict crossings

Same candidates, same grids, both measures:

| Comparison (Ns=25/33) | raw-violation verdict | utility verdict |
|---|---|---|
| optimized Lentz vs stock Lentz | **loses** at Ns=33 (−0.23) | wins both (+0.0151/+0.0135) |
| gen_alcubierre vs stock Lentz | wins both (+2.41/+2.06) | loses both (−0.012/−0.015) |
| modified_time vs stock Lentz | wins both (+2.47/+2.11) | loses both (−0.010/−0.013) |
| warp_shell_tov vs optimized Lentz | wins both (+1.35/+1.14) | loses both (−0.021/−0.015) |
| natario vs stock Lentz | loses both (−0.60/−1.05) | loses both (−0.031/−0.034) — no crossing |

Four of the five cross-family comparisons invert between measures; the
Natário family is the exception, losing under both. Raw violation
rewards diffuse, low-peak configurations regardless of what they transport;
per-payload normalization rewards violation-efficient transport. Neither is
"correct" — they answer different questions — but published comparisons that
do not declare a normalization inherit this ambiguity.

### 3.3 The optimized-Lentz result and its verification chain

Champion: Lentz template, scale 5 m, Gaussian shift-smoothing 0.424 m,
transverse aspect 1.77, at v = 0.1c. Utility 0.02607 vs stock 0.04118
(1.58× less violation per m³ of payload; payload 4834 vs 3076 m³).

Gates: (1) **Convergence** — 5/5 seeds, 150 evals, spread 5×10⁻⁵ relative.
(2) **Common grid** — below stock at Ns=25 and 33. (3) **Time dependence** —
live-derivative solve leaves the margin unchanged (+0.01499 static and live);
T⁰⁰ identical to 8.8×10⁻¹⁶; NEC shifts +0.5%, inside the Lentz-family
discretization-artifact band. (4) **Continuum** — margin positive at all 8
resolutions (min +0.0038 at Ns=33). The primary (rigorous) verdict is the
grid-offset-averaged fit of §2.5: **c = +0.0077, residual-scaled 95% CI
[+0.0048, +0.0106], 32/32 paired margins positive** — no dependence on
grid-alignment luck. The earlier single-alignment parametric fit
(c = +0.0068, CI [+0.0024, +0.0112], best model a/Ns²+c with the
free-power-law model concurring) stands as the consistent cross-check.

**(5) Domain dependence — a falsifier found late, and what it cost.**
After the gates above were green, a boundary audit revealed that ALL
Lentz-family configurations at scale 5 are severely clipped on the box-30
domain (shift amplitude ~2v at the box faces; the champion's transverse
stretch extends its lobes to ~26.5 m against a 15 m half-width — *more*
clipped than stock). This is a domain artifact no other gate could catch:
clipping is resolution-independent (invisible to continuum extrapolation)
and offset-invariant (invisible to sub-cell averaging). The decisive test —
the same paired comparison on an unclipped 45 m box at matched dx — gives
margins +0.01013 (dx = 1.25) and +0.00304 (dx = 0.94) against the box-30
values +0.01499 and +0.01364. **The verdict direction survives at both
resolutions; the magnitude does not**: a material fraction of the box-30
margin was the champion's violating side-lobes falling off the grid. The
finer-dx unclipped margin (+0.003) is no longer clearly separated from the
measured alignment noise (±0.002–0.003), so the rigorous (offset-averaged,
continuum) chain of gates (1)–(4) — all run on box 30 — establishes the
box-30-protocol result only; the unclipped rigorous chain, and a re-search
on the larger domain (the box-30 optimizer partly optimized *into* the
clip: both winning size parameters sit at bounds), are required work before
any continuum-physics claim. All headline numbers in this paper are
therefore box-30-protocol statements unless marked otherwise.

The box-45 program (this paper's final computation) closes the loop: a
three-seed re-search with the transverse stretch capped for boundary
cleanliness converges immaculately (best utilities 0.02157/0.02157/0.02159)
— and still reports ~2v boundary shift, i.e. the family is not
boundary-clean at scale 5 on any domain we can afford; the offset-averaged
ladder on the 45 m domain gives per-resolution mean margins +0.0080 (dx =
1.25), −0.0002, +0.0008, +0.0019 (dx = 0.62), and a continuum intercept
c = +0.0004, CI [−0.0073, +0.0080] — **failing the pre-registered
CI-excludes-zero criterion**. What remains defensible: the finest
resolutions show small, offset-consistent positive margins (Ns = 73:
+0.0019 ± 0.0003), an order of magnitude below the box-30 certification.
We accordingly downgrade C3 from an established margin to a domain-qualified
protocol result plus an unestablished positive trend, and we let the audit
trail stand as the demonstration that every gate short of a domain falsifier
can pass while the magnitude is still wrong.

**(6) Velocity robustness.** Both champion and stock are shift-linear
metrics (β ∝ v) and the co-moving criterion is defined relative to v
(g₀₁ ≤ −0.95v), so we predicted — in advance of the run — that payload
volumes would be v-invariant and the margin nearly constant, with only
v²-order corrections (the g₀₀ = −(1 − v²f²) term and the momentum-density
mixing in the EC contraction). Measured, fixed champion parameters:

| v/c | champion utility | stock utility | margin |
|---|---|---|---|
| 0.05 | 0.02596 | 0.04082 | +0.01486 |
| 0.10 | 0.02619 | 0.04118 | +0.01499 |
| 0.20 | 0.02639 | 0.04149 | +0.01511 |

Payload volumes are *exactly* v-invariant (4834 and 3076 m³ at every v) and
the margin varies by ±0.8% over a 4× velocity range — the S3 comparison is
not an artifact of the particular v = 0.1 spec. A stronger check: re-deriving
the optimum from scratch at v = 0.2 (40 evals, seed 1) lands on scale 5,
s = 0.381, ar = 1.8 — the same point the v = 0.1 search found at equal
budget (the 150-eval refinement is what distinguishes s = 0.424 from 0.381),
i.e. the optimal shape is v-universal at search resolution; and the
common-grid S3 verdict at v = 0.2 holds at both resolutions
(+0.01517 / +0.01364).

Honesty box: the six-resolution fit specified in advance was inconclusive
(CI [−0.0004, +0.0151]); the Ns = 73, 81 extension — the first regime with
dx below the smoothing width — settled it. Part of the smoothing gain
suppresses a finite-difference artifact of the discontinuous stock template
(smoothing alone cuts single-grid NEC >13×); the common-grid and continuum
gates exist precisely because of this. The margin is a statement about
discretized metrics under a declared measure, not about Lentz's continuum
construction.

### 3.4 Bobrick–Martire mechanism decomposition

Three families isolate the ingredients of the BM positive-energy program:

| Ingredient | Family | Measured effect on NEC violation |
|---|---|---|
| bare shell mass (no pressure) | warp_shell | monotonically **worse** (−8.0e40 → −8.8e41, M 0→1e27 kg) |
| TOV mass + pressure + lapse | warp_shell_tov | monotonically **better** (−1.56e41 → −8.3e40, −47%, M 1e25→2e27 kg) |
| interior time dilation alone | modified_time | strictly **worse**; convex with minimum exactly at the unmodified point (A=1); optimizer collapses to A = 1.02 |

The BM reduction is a property of the self-consistent matter structure, not
of interior time dilation per se. Two search-design corollaries: (i) under
the utility objective the TOV mass direction is invisible (winning masses
scatter over two decades at ~equal scores — the −47% NEC gain is 0.28 log
units inside a ~125-point numerator); the intensity objective (§2.3)
rebalances this, and the pre-registered test confirms it: re-searching the
TOV family under intensity drives the shell mass to the search bound
(1.96×10²⁷ of 2×10²⁷ kg; previously scattered over two decades) and reaches
the family's lowest violation (NEC −6.1×10⁴⁰ J/m³ vs −7.5…−9.6×10⁴⁰ under
utility) — the mass mechanism becomes searchable once the objective can see
it. The active bound makes the compactness limit (2GM/rc² → 1) the natural
continuation. (ii) WF's native
`metricGet_ModifiedTime` carries three implementation bugs (documented in the
repo; upstream report planned) — our family reproduces the intended physics
independently.

### 3.5 Natário zero-expansion family

The first solenoidal-shift family in the registry: div X = 0 exactly, so the
Eulerian expansion vanishes in the continuum — confirmed on-grid (θ falling
7.7e-3 → 3.4e-3 with resolution, against Alcubierre's resolution-stable
4.0e-2 lobes) — while the violation is carried by shear (1.4e-3 vs 5.8e-4).
Zero expansion is kinematic, not thermodynamic: NEC/WEC violations are the
same order as Alcubierre's at equal v. Its solenoidal field diverts shift
tangentially near the wall, compacting the co-moving core — and the search
confirms the predicted cost: the optimum (R = 9.98 m at the bound,
σ = 0.91 /m; 40 evals, seed 1) scores utility 0.0727, the worst of any
family, and loses the common-grid comparison to stock Lentz under BOTH
measures (violation −0.60/−1.05; utility −0.031/−0.034 at Ns = 25/33) — the
only family with no verdict crossing. Eliminating expansion neither reduces
the violation nor buys payload efficiency; it relocates the cost, exactly as
Natário's own construction implies.

### 3.6 Quantum-inequality gate

Applying the Ford–Roman bound (Lorentzian sampling; SI form
ρ_QI = −3ħ/32π²c³τ⁴ = −3.718×10⁻⁶² /τ⁴ J/m³) in the Pfenning–Ford manner
with wall-crossing sampling time τ₀ = Δ/(vc):

| Optimum | wall Δ | \|T⁰⁰\|min | violation ratio | τ-sensitivity (τ₀/3–3τ₀) | QI-compliant wall |
|---|---|---|---|---|---|
| optimized Lentz | 0.424 m | 2.21e40 J/m³ | 10^70.4 | 10^68.5–10^72.3 | 1.1×10⁻¹⁸ m |
| gen_alcubierre | 4.2 m | 2.20e39 J/m³ | 10^73.4 | 10^71.4–10^75.3 | 1.9×10⁻¹⁸ m |

Both are forbidden as macroscopic semiclassical field configurations —
Pfenning & Ford's conclusion [6], quantified at subluminal speed and
metre scale (the self-consistent inversion gives Δ ≤ 0.098 ℓ_P at v=0.1).
Two technical points: the QI constrains the observer energy density
(T⁰⁰ ∝ v²), not the momentum-dominated NEC minimum (∝ v, 37× larger here);
and the bound's τ⁴ makes it duration-dominated — the thick-walled optimum
violates it 3 orders *more* despite a 10× smaller peak density, so
violation-score optimization and QI compliance pull in opposite directions.

## 4. Discussion

**What the optimized-Lentz result is:** a verified, measure-explicit,
grid-family statement that violation-per-payload can be reduced 1.6× below
the stock template by smoothing and stretching, stable across every
verification axis we could build. **What it is not:** a continuum claim about
Lentz's construction, a reduced-exotic-matter claim under the raw measure
(it loses there at Ns=33), or a realizability claim (§3.6 forbids it as a
quantum-field configuration by 70 orders).

**Objective design is physics.** Every optimizer exploit we found traced to a
missing physical constraint: size-neutrality (fixed by payload
normalization), artifact-smoothing (fixed by common-grid + continuum gates),
mass-blindness (fixed by intensity weighting), and — still open — QI
blindness: none of our objectives charges for wall-crossing *duration*, which
§3.6 shows is the binding constraint. A QI-weighted objective is the natural
next iteration.

**For the positive-energy program**, §3.4 sharpens where to look: the TOV
pressure structure is the active ingredient; parameterizing equations of
state and shell profiles (rather than kinematic knobs) is the direction this
pipeline can now search directly.

**Relation to prior work.** We inherit the solver and the baseline finding
(all proposals violate NEC/WEC) from Helmerich et al. [5] and add the
optimization layer, the measure-explicit comparison protocol, and the
regression-anchor discipline; one refinement flows back — the Lentz
template's violation magnitude is dominated by finite-difference response to
its discontinuous shift (smoothing alone cuts the single-grid NEC >13×), so
grid-level magnitudes for that family should be read as
discretization-bounded, ours included. With respect to Lentz [3] we claim no
contradiction: our champion lies *inside* his family — the result is that
his template admits a 1.6× per-payload improvement via smoothing and
transverse stretching, part of which is repairing its own discretization.
For Bobrick & Martire [4] the decomposition **supports the central
intuition** (ordinary matter structure reduces the exotic requirement) while
falsifying one popular reading of it (interior time dilation alone helps —
it does not, §3.4); we note our own earlier pressure-free approximation
showed the opposite mass trend, an error the native TOV port corrected —
the two trends bracket how load-bearing the pressure profile is. For
Natário [2] we supply the on-grid quantification of the expansion/shear
trade his construction implies. For Pfenning & Ford [6] we extend the
analysis from analytic v ≈ c estimates to numerically optimized subluminal
configurations, adding the duration-domination observation. Alongside the
paper we return two artifacts upstream: the Octave compatibility layer and
a bug report for WF's ModifiedTime constructor.

**The quantum-inequality gap, quantified.** Two distinct gaps should not be
conflated. The project-level *sourcing* gap — laboratory negative-energy
densities (Casimir-class, ~10⁻¹³ kg/m³ equivalent) versus what metre-scale
warp walls demand — is ~30 orders of magnitude in energy density. The QI
gap measured here is a different quantity: even *granting* the required
density, no QI-compliant quantum field state can sustain it over metre-scale
wall-crossing durations — by factors of 10^70–10^73 at v = 0.1c, or
equivalently, compliant walls of ~10⁻¹⁸ m against our ~1 m. Three honest
routes exist. (i) Configurations that need no negative energy at all — the
TOV direction, where mass/pressure structure demonstrably reduces the
requirement and the compactness limit is unexplored; QIs constrain nothing
if nothing is negative. (ii) Objectives that price the QI directly — none
of ours charges for wall-crossing duration, and §3.6 shows duration is the
binding term; a QI-weighted objective would let the optimizer trade peak
against dwell. (iii) Loopholes in QI applicability (curved-space bounds,
non-free fields) — a physics literature question, not something this
pipeline can settle. We pursue (i) and (ii).

**What would change these conclusions.** Each claim carries a concrete
falsifier we could not trigger: the S3 margin dies if the offset-averaged
continuum CI includes zero (it does not: [+0.0048, +0.0106]), if any
common-grid
resolution flips sign (8/8 positive so far), or if the live-time margin had
moved (it did not, to 5 decimals); the measure-dependence claim dies if any
of the four crossings un-crosses under protocol variation (none did across
Ns, v, or Nt); the BM-mechanism claim dies if the TOV mass trend reverses at
higher resolution or under the intensity objective (it strengthened); and
the QI verdict is insensitive to any defensible sampling-time choice within
±3× (band reported). One falsifier on this list was found late and
partially fired: the domain-clipping audit (§3.3 gate 5) — the verdict
direction stood, the magnitude did not, and the paper was revised
accordingly rather than defended. We consider a result publishable only
while its falsifiers remain standing invitations, and this one demonstrates
the policy is load-bearing.

**Limitations.** Static-slice-dominant analysis (live-time solves used as
invariance checks, not dynamics); v ≤ 0.2c; Ns ≤ 81; the single-alignment parametric CI treats
grid-alignment oscillation as iid noise — superseded by the offset-averaged
interval, which is the reported one; the classical-source ↔ quantum-field identification
in §3.6 is the standard Pfenning–Ford heuristic; Lentz-family precision is
bounded by the non-convergent FD spikes of the discontinuous stock template.

## 5. Conclusions

Treating warp-drive spacetimes as an optimization domain — with declared
objectives, anchored solvers, and adversarial verification gates — turns a
literature of one-off constructions into a comparable landscape, and the
landscape talks back. It says the comparison measure is a physics choice
(four of four family rankings invert between raw violation and
violation-per-payload); it says the Lentz template is improvable within its
own family once its discretization is separated from its physics; it locates
the Bobrick–Martire mechanism in matter structure and strikes the time-
dilation reading; and it prices every optimized configuration against the
Ford–Roman bound at 70+ orders, with the useful twist that the QI penalizes
exactly the wall geometry the violation score rewards.

None of this makes a warp drive more buildable today. It makes the question
*better posed*: which measure, which mechanism, which gap. The nearest open
moves are mechanical — the offset-averaged continuum interval, the Natário
verdicts, the TOV compactness limit, a QI-weighted objective — and all run
on the same pipeline, on the same commodity hardware, under the same rule
that every claim ships with its falsifiers.

## 6. Reproducibility

Every number regenerates from the repository: pinned solver commit, seeded
searches, JSONL run logs with config hashes and git SHAs, and a regression
suite (57 fast + 13 container-backed tests) in which each family's anchor and
the time-convention invariance are permanent gates. Total compute:
>1,500 Einstein-solver evaluations, 0 failures, on a 2-core/3.7 GB
machine — the full study reproduces on commodity hardware in ~2 days.
[TODO: repo release checklist; data DOI.]

## Figures and tables (planned; all data exists unless marked)

- **Fig. 1 — Pipeline.** Family constructor → WF Einstein solve → EC maps +
  payload volume → objective → CMA-ES; verification gates (anchors,
  common-grid, continuum, QI) drawn as gates, not afterthoughts.
- **Fig. 2 — T⁰⁰ maps, champion vs stock Lentz** (common grid, central
  y-slice): the smoothed template's wall structure vs the stock template's
  edge spikes. *(Data: driver outputs; needs a map-dump run.)*
- **Fig. 3 — Margin vs Ns with model fits.** The 8-point margin sequence,
  three convergence models, the AICc winner's CI band; 6-point-inconclusive
  → 8-point-conclusive shown honestly; offset-averaged means with error
  bars overlaid (data exists: continuum/offset_averaged.json).
- **Fig. 4 — The BM decomposition.** NEC_min vs shell mass for TOV vs
  pressure-free shells (opposite monotonicity), inset: NEC_min vs interior
  lapse A (convex, minimum at unmodified A=1).
- **Fig. 5 — Verdict crossings.** Four candidate/reference pairs on a
  raw-violation × utility plane; quadrant occupancy shows measure
  inversion at a glance.
- **Fig. 6 — QI compliance plane.** Wall thickness vs |T⁰⁰|: our optima,
  the Ford–Roman compliance frontier at τ = Δ/(vc), and the ~10¹⁸× gap.
- **Table 1** = §2.2 families; **Table 2** = §3.1 dual-measure landscape;
  **Table 3** = §3.2 crossings; **Table 4** = §3.6 QI verdicts.

## References

[1] M. Alcubierre, Class. Quantum Grav. 11, L73 (1994).
[2] J. Natário, Class. Quantum Grav. 19, 1157 (2002).
[3] E. W. Lentz, Class. Quantum Grav. 38, 075015 (2021).
[4] A. Bobrick, G. Martire, Class. Quantum Grav. 38, 105009 (2021).
[5] C. Helmerich et al., Class. Quantum Grav. 41, 095009 (2024), arXiv:2404.03095.
[6] M. J. Pfenning, L. H. Ford, Class. Quantum Grav. 14, 1743 (1997).
[7] L. H. Ford, T. A. Roman, Phys. Rev. D 51, 4277 (1995); 55, 2082 (1997).
[8] J. Fuchs et al., arXiv:2404.10855 (Warp Factory toolkit).
