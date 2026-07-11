---
tags: [outreach, adr-002]
type: draft
status: draft (DO NOT SEND)
date: 2026-07-11
---

**Subject:** Warp Factory under Octave — a compat layer, three ModifiedTime bugs, and a draft that builds on your 2024 analysis

Dear Dr. Helmerich and the Warp Factory team,

I have been using Warp Factory as the solver at the center of an independent
study of the negative-energy requirements of warp metrics, and I am writing
first with concrete contributions and second with a request.

On the tooling side: I run WF end-to-end under GNU Octave 8.4 (`tryGPU=0`) via
a small compatibility layer — five function shims and a six-line source patch
across three files; the Einstein solver itself needed no changes. It carries
the full `metricGet_Alcubierre → getEnergyTensor → getEnergyConditions`
pipeline and unlocks the native TOV-backed `WarpShellComoving` constructor. I
would be glad to submit it as a PR if an Octave path is of interest to you.

Separately, while anchoring a ModifiedTime-equivalent family (requiring `A=1`
to reproduce stock Alcubierre bit-for-bit), I found three distinct bugs in
`metricGet_ModifiedTime.m` at pinned commit `03b10cb`: a fatal undefined
`gridScale` in the time loop (the function never returns as shipped), an
axis-index shift `(1,2,3)` vs `(2,3,4)`, and a `tensor{2,1}` index typo that
breaks symmetry. Each has a container-verified repro and a minimal patch; all
three are masked on the cubic demo grid, which is likely why they went
unnoticed. Happy to file these as issues, three small PRs, or one combined
patch — whatever workflow you prefer.

These fed into a draft paper that inherits your solver and your baseline
finding — every proposal violates NEC/WEC — and independently reproduces your
2024 re-analysis, then adds an optimization and measure-comparison layer on
top. For context: this is an independent, heavily AI-assisted pipeline with
full provenance in a public repo; every reported number traces to a logged
solver run.

I am pre-arXiv by choice, to fold in collaborator input before posting. I would
value your feedback on the draft, would welcome your interest in co-authorship
on the revision, and — stated plainly as a need — would appreciate guidance on
an arXiv gr-qc endorsement path. The abstract is below.

With respect,

Filip \_\_\_\_\_\_, independent researcher, Bratislava / [email]

---

**Draft abstract**

*Bracketed reference numbers resolve against the draft's reference list, attached.*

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
