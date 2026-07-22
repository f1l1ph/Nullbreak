---
tags: [ignition, t2, s1, decision-brief]
type: brief
date: 2026-07-22
---

# S1-B Decision Brief — VdB pocket design (docs/s1-vdb-design.md)

Two `[DECISION]` markers exist in the design doc — no more. This brief covers
both. Nothing here is new design content; it is the doc's own options, spelled
out.

**Status note (honesty):** the S1-B code was already implemented on 2026-07-19
(commit `49cacfa`) using the doc's recommended option for BOTH decisions, so
tests could be written. No solver (container) time has been spent — the first
Octave anchor runs are still queued. Your sign-off here is ratify-or-revert:
answering with the recommendations costs nothing; overriding means a small code
change before the first container window.

---

## Decision 1 — What to do when the optimizer proposes an impossible shape

**Question:** When the search algorithm (CMA-ES) proposes parameters where the
pocket + neck physically can't fit inside the warp bubble, or the bubble wall
spills off the edge of the simulation box, how should the code respond?

**Option 1A — Fail loudly, score it as terrible (doc's v1).**
The metric-building code checks the geometry, and if it doesn't fit, throws an
error; the driver catches it and hands the optimizer a fixed bad score
(PENALTY). This is the exact pattern already proven in the T2 search for
crash-prone parameter regions. Downside: a PENALTY carries no directional
information — the optimizer only learns "bad here", not "which way is better" —
so if a large fraction of the search box is infeasible, evaluations get wasted.
The doc pre-registers the mitigation: the `Rp_frac` parameterization (pocket
size as a *fraction* of bubble size) is chosen specifically so most random
proposals are feasible, and if the observed failure rate still exceeds ~30%,
upgrade to Option 1B. "Do not pre-optimize."

**Option 1B — Remap parameters so impossible shapes can't be proposed
(conditional-bounds squashing, the `t1_cmaes.py` pattern).**
Instead of rejecting bad proposals, mathematically squash each parameter's
allowed range based on the others, so every proposal is feasible by
construction. Zero wasted evaluations. Downsides: more code up front, and the
remapping distorts the search landscape (distances between candidate shapes get
warped), which can itself slow convergence. The doc positions this only as the
upgrade path, not the starting point.

No third option is given in the doc.

**Recommendation: 1A.** Proven pattern, minimal code, and the parameterization
was already designed to keep the infeasible fraction low. The >30% upgrade
trigger is pre-registered, so we can't quietly limp along with a broken search.

**Reversibility: cheap, at any time.** The change is localized (family +
search code); already-logged evaluations stay valid (penalized rows are just
discarded data); no solver re-runs needed. Switching 1A→1B later costs roughly
a day of coding + fast tests.

---

## Decision 2 — Evaluation grid: 33 points per axis instead of the default 25

**Question:** Should this family's standard evaluation grid be 33 points per
axis (Ns=33) instead of the project default of 25, at ~2.3× the compute cost
per evaluation?

**Option 2A — Ns=33 (doc's recommendation).**
The VdB geometry has TWO curved shells that must each span at least ~4 grid
cells to be resolved — the inner pocket neck and the outer warp wall — plus
flat buffers between them and a payload of at least 3 cells. That stack of
minimums means the smallest usable bubble is ~11 cells of radius. At Ns=33
(cell size 0.94 m on the 30 m box) the doc's stated parameter bounds are
self-consistent, and the biggest demonstrable pocket ratio is ~4.8×. Cost:
~14–20 s per evaluation vs ~6 s at Ns=25; the full pre-registered program
(searches + baselines + ladders) is estimated at ~8–11 h of container time at
this setting.

**Option 2B — Ns=25 (the project DEFAULT_REFERENCE).**
~2.3× cheaper per evaluation. But the doc's bounds were derived FOR Ns=33 and
would have to be re-derived (the doc says so explicitly: `sig_max = 0.8·(Ns−1)/L`,
etc.). By the doc's own resolvable-ratio formula, `(1+amp)_max ≈ 0.15·(Ns−1)`,
the maximum demonstrable pocket ratio drops from ~4.8 to ~3.6, and the
two-shell + buffers + payload stack gets very tight at 1.25 m cells — the
pocket mechanism, the thing this whole family exists to measure, gets squeezed
toward unmeasurable. The doc does not work out a full Ns=25 variant; option 2B
is underspecified there beyond the formulas above, and choosing it would
require a re-derivation pass before implementation.

No third option (e.g. Ns=49 reference) is proposed in the doc; higher Ns
appears only in the falsifier ladder for verifying winners, which happens
regardless of this choice.

**Recommendation: 2A.** The 2.3× surcharge is exactly what makes the pocket
measurable at all; at Ns=25 we'd be paying for a search that can barely
represent the effect it is searching for. ~8–11 h total container time is
affordable behind the T1 chain.

**Reversibility: cheap now, expensive later.** Before any solver runs (current
state): changing is a one-line reference change plus re-deriving bounds and
re-running fast tests. After demand-curve points are logged: expensive — every
curve point and its paired amp=0 baseline are grid-matched at the reference, so
changing Ns invalidates the paired comparisons and forces re-running the ~5.5 h
search block. Decide before the first Octave window.

---

## Reply format

Answer with option letters, e.g. `1A 2A go`:

1. Infeasible-shape handling — **A** error→PENALTY, upgrade only if >30% fail
   (recommended) / **B** conditional-bounds squashing now.
2. Reference grid — **A** Ns=33, ~2.3× cost, pocket resolvable (recommended) /
   **B** Ns=25 default, cheaper, pocket ratio capped ~3.6 + bounds re-derivation.

`go` = proceed to the queued container anchors (F1) and P1 pilot with the
chosen options.
