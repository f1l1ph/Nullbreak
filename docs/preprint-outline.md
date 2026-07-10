---
tags: [ignition, preprint, s3]
type: draft-outline
status: draft
date: 2026-07-10
---

# Preprint outline — T2 metric-search results

**Working title candidates** (pick at submission):
1. *"Optimization of warp-drive spacetimes under a payload-normalized
   energy-condition objective"*
2. *"Searching warp-metric families with Warp Factory: measure dependence,
   mechanism decomposition, and quantum-inequality limits"*
3. *"How to compare warp drives: violation-per-payload as an objective for
   metric optimization"*

**Target venue:** arXiv gr-qc first; journal target Classical & Quantum
Gravity (home of Lentz 2021, Bobrick–Martire 2021, Helmerich et al. 2024 —
the three papers this work directly builds on).

**Authorship / disclosure (unresolved — Filip decides):** needs a
credentialed co-author for journal submission (candidates per strategic
ladder: Bobrick/LSI, Lentz, Helmerich). AI-assistance disclosure statement
required (all computations machine-generated, human-directed; full
provenance in the repo). Code + data release: the repo minus internal docs;
WF compat layer is a standalone contribution (MIT, matches upstream).

---

## Abstract (draft, ~180 words)

> We present an open, reproducible optimization pipeline for warp-drive
> spacetimes built on the Warp Factory solver (ported to GNU Octave), with
> every result gated by analytic and stock-metric regression anchors. We
> introduce a payload-normalized objective — energy-condition violation per
> unit co-moving volume — and show that metric-family rankings **invert**
> between raw-violation and payload-normalized measures in four of four
> cases studied, implying that "metric A requires less exotic matter than
> metric B" is ill-posed without a declared normalization. Under the
> payload-normalized measure, a smoothed, aspect-stretched variant of the
> Lentz soliton scores 1.6× below the stock Lentz template, a margin stable
> under seed convergence, two-resolution common-grid comparison, live time
> derivatives, and Richardson-style continuum extrapolation (95% CI
> excludes zero). Decomposing the Bobrick–Martire proposal across three
> families isolates its energy-reduction mechanism in the TOV mass/pressure
> structure (mass monotonically reduces violation) rather than interior
> time dilation (which strictly increases it). Ford–Roman quantum
> inequalities nonetheless forbid all optima as macroscopic semiclassical
> configurations by 70+ orders of magnitude, quantifying the gap any
> realization program must close.

---

## Section skeleton

### 1. Introduction
- Lineage: Alcubierre 1994 → Natário 2002 → Lentz 2021 / Bobrick–Martire
  2021 (positive-energy program) → Helmerich et al. 2024 (numerical
  re-analysis finds violations). Open question: not *whether* these metrics
  violate ECs (they do) but *how to compare and minimize* violation across
  families — and by what measure.
- Contributions (explicit list):
  C1. Open pipeline: WF-on-Octave + parameterized families + CMA-ES +
      verification gates. (No MATLAB license needed; compat layer released.)
  C2. The payload-normalized (utility) objective + the measure-dependence
      result (4 verdict crossings).
  C3. The optimized-Lentz S3 result with its four-gate verification chain.
  C4. BM mechanism decomposition (TOV vs lapse vs bare mass).
  C5. QI quantification of all optima at subluminal v, incl. the
      duration-vs-peak-density trade (τ⁴ punishes thick walls — sharper
      walls are *less* QI-forbidden, opposing the violation-score gradient).

### 2. Methods
- 2.1 Solver: Warp Factory (pinned commit), Octave compat layer (5 shims +
  6-line patch + smooth.m; native code paths otherwise). Single-slice
  Hamiltonian-constraint convention + time-dependent recipe (gsc(1) in
  seconds; central-slice reads; T00/T0i constraint-invariance as a free
  correctness check). *(Figure: pipeline diagram.)*
- 2.2 Validation anchors: Alcubierre closed-form Eulerian density (1.35% L2,
  converging 9.2%→1.35%); stock-metric bit-identical reduction points per
  family; Natário zero-expansion signature (θ → 0 with resolution vs
  Alcubierre's stable lobes). *(Table: family → anchor → measured
  agreement.)*
- 2.3 Objectives: violation score (log-compressed NEC/WEC + integrated
  negative energy) and utility score (violation / co-moving payload volume,
  signed g01 ≤ −0.95v criterion; the two optimizer exploits it closes).
- 2.4 Search protocol: seeded CMA-ES, fixed transport spec (v=0.1c, box
  30 m); budgets and convergence (CV 37%→0.02% at 40→150 evals — quote as
  the budget-artifact cautionary result).
- 2.5 Comparison protocol: common-grid S3 (two resolutions, strict
  inequality at all), continuum extrapolation (three convergence models,
  AICc, CI on the Ns→∞ margin), grid-alignment-noise caveat.

### 3. Results
- 3.1 Family landscape *(Table: leaderboard, both objectives, all
  families)*: gen_alcubierre, lentz_smoothed, warp_shell (no-TOV),
  warp_shell_tov, modified_time, natario [pending final numbers].
- 3.2 **Measure dependence** *(the centerpiece table: 4 verdict crossings)*
  — raw-violation and per-payload rankings invert; consequence for how
  warp-metric claims should be stated.
- 3.3 The optimized-Lentz result: params (scale 5, smoothing 0.42 m, aspect
  1.77), the four gates — 5/5-seed convergence (0.02% CV), S3 at Ns=25/33,
  time-dependent margin invariance (+0.01499 static = live), continuum
  margin +0.0068 [CI +0.0024, +0.0112]. *(Figure: margin vs Ns with model
  fits; Figure: T00 maps champion vs stock.)*
  Honest caveats inline: part of the gain suppresses an FD artifact;
  6-point fit was inconclusive, 8-point settled it; parametric CI treats
  oscillatory alignment noise as iid.
- 3.4 BM mechanism decomposition *(Figure: NEC_min vs mass, TOV vs no-TOV;
  Table: lapse sweep)* — TOV mass −47%; bare mass hurts; isolated lapse
  strictly hurts (convex, min at A=1; optimizer collapses to stock).
  Upstream bug report note (metricGet_ModifiedTime).
- 3.5 Natário zero-expansion family: kinematic contrast (θ maps), compact
  co-moving core, [search + S3 results pending].
- 3.6 QI gate *(Table: per-optimum τ-sensitivity, violation ratios,
  compliance wall thickness)* — 1e70.4 / 1e73.4; ≤0.098 ℓ_P walls at
  v=0.1; the duration insight.

### 4. Discussion
- What the S3 result is and is not (grid-family statement at fixed v; not a
  continuum-physics claim about Lentz's construction; not realizability —
  QI-forbidden as semiclassical config).
- Objective design as physics: every optimizer exploit traced to a missing
  physical constraint (size-neutrality → payload normalization; smoothing
  artifact → common-grid gates; QI-blindness of the current objective →
  next iteration should weight wall-crossing duration).
- The TOV finding sharpens the positive-energy program: it is the
  pressure/mass structure that buys reduction — parameterize THAT space.
- Limitations: static-slice-dominant analysis (time-dependent = invariance
  checks, not dynamics); v=0.1 only; grids ≤ Ns=81; classical stress-energy
  ↔ quantum-field heuristic in the QI section; Lentz-template FD-spike
  non-convergence bounds all Lentz-family precision.

### 5. Reproducibility appendix
- Repo layout, pinned versions, per-figure regeneration commands, seeds,
  eval counts (~1,200 WF solves, 0 failures), hardware (2-core/3.7 GB —
  deliberately: everything reproducible on commodity hardware).

---

## Gaps to close before submission (blocking)
1. **Filip's S3 ruling** — whether the utility measure is the claim; the
   paper's framing (C2/C3 ordering) depends on it.
2. **Natário final numbers** (search + S3 pending behind T1 sweep).
3. **Grid-offset-averaged continuum sweep** — replaces the "indicative"
   parametric CI with a defensible one. (~1 day compute.)
4. **v-dependence scan** for the champion margin (0.05, 0.1, 0.2) — one
   reviewer question we can pre-empt cheaply.
5. Co-author + disclosure decisions; repo cleanup for release.

## Non-blocking nice-to-haves
- T1/Casimir bounding note as a companion paper (separate outline).
- WF upstream PRs (Octave compat, ModifiedTime bugfix) before/with release
  — goodwill with the Helmerich/Bobrick group we may want as co-authors.
