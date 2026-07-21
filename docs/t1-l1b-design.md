---
tags: [foundry, t1, freeform, design, l1b, prereg]
type: analysis
date: 2026-07-21
---

# T1-15 — L1b Fourier profile design: analysis says SKIP the search

**Context:** the staged free-form plan (docs/t1-levelset-design.md) queues
L1b (Fourier profiles, K≤5) after L1a shows the shape lever is real. It
did (+76.7%, LAUNCH_L1a; the L1a CMA is mid-run). This document is the
L1b design step — and the design math returns a verdict the plan didn't
anticipate: **the Fourier family is strictly dominated by the trapezoid
family already being searched, at every coordinate.** Full derivation in
`scripts/l1b_pfa_analysis.py`; frozen numbers in
`data/t1_surrogate/l1b-prereg.json` (2026-07-21, before any L1b row).

## 1. Constraints — one discovery before any optimization

C1 (min local gap): max ζ ≤ 0.9 at d = 50 nm. C2 for Fourier, per the
design doc, is a spectral cutoff (λ/K ≥ 10 nm ⇒ K ≤ 5) plus a max-slope
bound (we fix |dz/dy| ≤ 12, the α≈85° tier the batch measured cleanly).

The discovery: a literal "5 nm minimum feature = 5 nm radius of
curvature everywhere" reading would forbid **profiles we have already
measured** — a h/d=1.0 sinusoid at λ=50 nm has a 2.5 nm crest radius,
and under a strict 5 nm curvature floor the best achievable Fourier
profile is essentially flat (η_pfa = 1.025). So the fab floor in this
program has always meant *etched corner features*, not smooth-profile
curvature; the strict-curvature variant is recorded as sensitivity
only, and the L1a fillet convention (r ≥ 5 nm on corners) remains the
honest interpretation for manufactured squareness.

## 2. The constrained PFA ceiling of the K≤5 family

Seeded multistart + chain-seeding across K (nested families), amplitude
projection onto the feasible set:

| family point | η_pfa | binding constraint |
|---|---|---|
| K=1 (= sinusoid, a=0.9) | 89.3 | C1 amplitude |
| **K=2 optimum (certificate)** | **202.0** | slope (11.7 of 12) |
| K=3–5 multistart bests | 147–158 (local minima; nested ⇒ true ≥ 202) | — |
| K=5, slope bound removed | 206.7 | bandwidth only |
| strict 5 nm curvature (sensitivity) | 1.03 | curvature |

The K=2 solution is essentially the family ceiling: it sits within 2%
of the bandwidth-only bound, so under the slope constraint **extra
harmonics buy almost nothing** — the family ceiling is [202, 207].
(The raw K=3–5 numbers are honest non-converged local minima of a 9-D
landscape; the K=2 certificate + nesting bounds them.)

## 3. The comparison that kills the search

The trapezoid family's ceiling at the depth boundary, from a
feasibility scan of the ACTUAL constructor (fillet-fit and all):
**η_pfa = 696.9 at (hod 1.8, f = 0.78, α = 89.5°, r = 5 nm)** — a
near-vertical, ridge-heavy, maximally deep trapezoid, which IS
buildable: at α → 90 the wall's lateral run vanishes and the 5 nm
fillet fits even at f = 0.78. (This corrects an earlier note of mine
that ridge-heavy deep trapezoids were fillet-infeasible — that was an
α ≈ 85° intuition; near-vertical walls rescue them. The running CMA
can reach these configurations through its conditional bounds.)

So: trapezoids 697 vs Fourier ≤ 207 — **dominated 3.4×**. And the gap
is coordinate-independent: η_pfa[ζ] is scale-free in λ (only the shape
ζ(t) enters); λ appears solely through the slope constraint, and
removing the slope bound entirely only lifts Fourier to 207. There is
no (gap, λ/d) at which K≤5 Fourier out-ceilings the trapezoid family.
The physical reason is simple: the PFA optimum wants a wide plateau at
the C1 boundary with the fastest possible transitions, and five
harmonics cannot make a square wave — Gibbs overshoot forces amplitude
back-off exactly where it hurts.

Secondary strikes: the K=2-optimal profile meshes at ~684 panels
(over the 640 budget cap at epr2 — it is fine structure everywhere,
with none of the flat-facet cheapness that makes trapezoids
affordable), and a 9-parameter CMA at ~2 days of container time would
buy a family whose *ceiling* (η_pfa 202 → predicted measured η ≈ 60)
sits far below where the trapezoid CMA is already operating (measured
η = 36.7 mid-search, family ceiling prediction ≈ 150, below).

## 4. What survives: two frozen, falsifiable predictions

The measured shape rows give a PFA-fraction law
**c = 1.210 · η_pfa^(−0.264)** (fit on the five λ/d=1 rows, 2σ scatter
×/÷1.16; consistency point: the λ/d=0.5 hod-1.8 sinusoid measured
c = 0.457 vs the law's 0.369 — the law under-predicts c by 24% in the
deep regime, i.e. it is conservative there). Frozen in the prereg:

- **P1 (the actionable one, graded for FREE by the running CMA):** at
  the trapezoid depth-boundary ceiling (η_pfa ≈ 697), the law predicts
  measured **η ≈ 150, band [129, 174]** → E/A ≈ −1.85e-4 J/m² ≈
  **2.5× the Au-10nm champion** — IF a ×130 extrapolation of a
  5-point fit holds, which is precisely what the CMA's deep evals will
  measure over the coming day. This is a hypothesis the data grades,
  not a claim. Grading rule: the law "survives" if measured η at
  η_pfa > 50 configs stays within ×/÷1.5 of it.
- **P2 (only if a Fourier row is ever run):** the K=2 optimum
  (coefficients in the prereg) lands at η = 60.2, band [51.9, 69.9].

## 5. Recommendation (Filip can override)

**Do not run the L1b CMA search.** Redirect its budget: (i) P1 grading
from run-001's own evals — zero container cost; (ii) proceed to L2
(two structured plates, the Wang-anchored track) as the next new-family
step per the original staging; (iii) keep `fourier()` as warm-start /
projection tooling (note: raw K≤5 projection of deep trapezoids
Gibbs-overshoots ζ → 1 and is meaningless without rescaling — flagged
in the prereg). If Filip wants one Fourier data point anyway, the K=2
optimum as a single row (~3.4 ks after a budget-knob bump) grades P2
without a search.

QI/F3: static configurations; no Ford–Roman bound applies; every
number above is internal SCUFF-relative until independently validated.
