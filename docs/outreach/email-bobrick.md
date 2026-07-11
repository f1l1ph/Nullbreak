---
tags: [outreach, adr-002]
type: draft
status: draft (DO NOT SEND)
date: 2026-07-11
---

**Subject:** Isolating the warp-shell energy-reduction mechanism in a numerical search — a draft that sharpens your thesis

Dear Dr. Bobrick,

Your Introducing Physical Warp Drives argues that the exotic-matter reduction
lives in the self-consistent matter and pressure structure of the shell, not
in a kinematic trick. I have been running an optimization pipeline on Warp
Factory to test exactly that reading, and I think the result supports your
central thesis while sharpening it — which is why I am writing to you.

I decomposed the warp-shell construction into three families that isolate its
ingredients: bare shell mass with no pressure, the native TOV mass-plus-
pressure-plus-lapse shell, and an interior-time-dilation knob alone. The
outcome is clean. Adding mass helps *only* when its pressure profile is solved
self-consistently through the TOV equation — a monotonic −47% NEC reduction
over 10²⁵–2×10²⁷ kg — while bare shell mass makes the violation worse, and the
isolated interior-lapse knob strictly increases it (convex, global minimum
exactly at the unmodified point). To my knowledge this is the first isolation
of that mechanism inside a numerical search loop: it supports the central
intuition that ordinary matter structure reduces the exotic requirement, and it
falsifies the popular reading that interior time dilation alone does the work.

Your program told me where to look; the optimizer then found that the TOV
pressure structure is the active ingredient. The natural next step —
parameterizing equations of state and compactness rather than kinematic knobs
— is squarely your territory, and the search bound went active on shell mass,
so the compactness limit (2GM/rc² → 1) is the obvious continuation.

For context: this is an independent, heavily AI-assisted pipeline with full
provenance in a public repo; every number traces to a logged solver run. All
configurations still violate NEC/WEC everywhere — nothing here is a warp drive.

I am pre-arXiv by choice, to incorporate collaborator input first. I would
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
