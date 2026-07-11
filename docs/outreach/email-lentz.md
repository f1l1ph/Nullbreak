---
tags: [outreach, adr-002]
type: draft
status: draft (DO NOT SEND)
date: 2026-07-11
---

**Subject:** Your soliton template as the benchmark in a numerical warp-metric audit — questions I would rather investigate with you

Dear Dr. Lentz,

Your 2021 soliton construction is the per-payload benchmark in the landscape my
optimization pipeline explores — it is the reference every other family is
measured against, and it holds up as that. I am writing because the study
treats your template as its central object, and the honest thing is to bring
you the audit directly rather than have you find it later.

Concretely: I built a smoothed, transversely stretched variant inside your
family and optimized it under a payload-normalized measure. On the study's
reference domain it scored 1.6× below the stock template per m³ of payload and
passed five orthogonal verification gates. It is the case study of the paper,
not a headline, because a late domain-clipping falsifier re-scaled it: on an
unclipped 45 m domain the continuum margin collapses by an order of magnitude
to an interval consistent with zero, and only a small positive trend at the
finest resolutions survives. I report the whole trail in full. Those five gates
and two falsifiers were built specifically to test claims about your
construction — the rigor is a measure of how seriously I took it, not an attack.

I also note, once and neutrally, that the grid-level violation of the template
is dominated by the finite-difference response to its discontinuous shift, and
that this is consistent with the 2024 Warp Factory re-analysis — a statement
about discretization, not about your continuum construction.

The open questions the audit surfaced are questions about your template that I
would rather investigate with you than around you: the discretization-dominated
violation, the boundary-extent behavior at scale 5, and what the smoothed
variant means within your framework. You understand the template's structure
better than anyone.

For context: this is an independent, heavily AI-assisted pipeline with full
provenance in a public repo; every number traces to a logged solver run. I am
pre-arXiv by choice, to fold in collaborator input first. I would value your
feedback on the draft, would welcome your interest in co-authorship on the
revision, and — stated plainly as a need — would appreciate guidance on an
arXiv gr-qc endorsement path. The abstract is below.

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
