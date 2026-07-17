---
tags: [foundry, t1, design, freeform, blueprint40]
type: design
date: 2026-07-17
---

# T1-11 — Free-form geometry design (Blueprint 40 Phase 2)

Design only; no solver runs (sweep-007 owns the container). This
document decides the representation, the SCUFF-EM protocol, the
optimizer loop, and the first feasibility batch.

## 0. Why now, and what the data says the lever is

Every corrugated row ever measured (46 geometries, sweeps 002–007) is a
**sinusoid**. The profile *shape* dimension is completely unmeasured —
and the PFA integral says it is potentially the largest untapped lever
in the family:

For a profile z(y) against a flat plate at mean gap d, the PFA
reference is
```
eta_pfa[z] = (1/λ) ∫ dy  d³ / (d − z(y))³        (PEC scaling)
```
A square wave of the same depth beats the sinusoid dramatically because
it holds the *entire* ridge at the minimum gap instead of touching it
at one point per period:

| profile (h/d = 1.0, duty 0.5) | η_pfa | vs sinusoid |
|---|---|---|
| sinusoid | 2.31 | 1× |
| square wave | 4.15 | **1.8×** |
| square wave, h/d = 1.6 | 62.6 (vs 16.98) | **3.7×** |

Measured physics (sweeps 004–006) says the true η tracks η_pfa times a
slowly-varying fraction (0.90–1.14 over our λ/d ≤ 1 data). If even the
lower end of that fraction transfers to squared-off profiles, shape
optimization at the existing champion's coordinates is worth ~2–3× —
comparable to everything the gap axis bought since sweep-004.

Honesty limit: at λ/d = 0.5 and 25–50 nm gaps the mandatory 5 nm corner
radius is 20–40% of the period — profiles there *cannot* be meaningfully
square. The shape lever lives at λ/d ≥ 1. That sets the feasibility
batch's coordinates.

## 1. Representation decision — staged, profile-first

**Chosen: staged parameterization, NOT a raw level-set.**

- **L1a — trapezoid family (START HERE, 4 params):** depth h, duty
  cycle f (ridge fraction), sidewall angle α, corner radius r. This is
  (i) fab-native — e-beam + RIE produces exactly trapezoids, so every
  point in the search space is manufacturable by construction; (ii)
  4-dimensional — a 60-eval CMA-ES covers it on the 2-core box in
  ~16 h; (iii) it directly answers the duty/squareness question the
  PFA table poses.
- **L1b — Fourier profile (10 params):** z(y) = Σ_{k=1..5} a_k
  cos(2πky/λ + φ_k), φ₁ = 0 (translation gauge). Includes the sinusoid
  (K=1) as a free anchor and the L1a winner as a warm start (project
  its profile onto the basis). Runs only if L1a shows the shape lever
  is real.
- **L2 — two structured plates** (lateral phase as a parameter):
  opens interpenetration-adjacent physics. We hold the strongest
  experiment-vs-SCUFF anchor in the literature for exactly this
  (Wang et al. 2021, docs/s2-xu-chan-2021.md) — a literature-anchored
  regression row comes free.
- **L3 — true level-set / topology freedom:** DEFERRED with explicit
  escalation criteria: escalate only if (a) L1 optima pin the
  slope/corner bounds *globally* (the search "wants" topology, not
  shape), or (b) L2 shows interpenetration gains that profiles cannot
  express, or (c) we gain adjoint gradients or off-box compute. A
  level-set buys generality we cannot yet search (params ≫ eval
  budget), meshes poorly under BEM with a hard 5 nm feature floor, and
  optimizes into unfabricable topology unless heavily constrained —
  every constraint bringing it back toward... a parameterized profile.

Constraints, encoded in the parameterization (never post-hoc):
- C1 min local gap: max_y z(y) ≤ d − 5 nm — amplitude squashed through
  a bound, exactly as hod_max(gap) today.
- C2 min lateral feature: r ≥ 5 nm, f·λ ≥ 10 nm, (1−f)·λ ≥ 10 nm,
  and for L1b a spectral cutoff λ/K ≥ 10 nm plus a max-slope bound.

## 2. SCUFF-EM protocol

**Mesh generator** (extends the validated `run_t1_sweep2.geo`): profile
sampled at N points per period with curvature-adaptive spacing
(refinement ∝ local |z''|, concentrating nodes at corner roundings —
the corner radius sets the finest scale, so the ny-equivalent knob
becomes "elements per corner radius" ≥ 4). Spline through the samples
in gmsh, same ribbon extrusion, msh2, same BZ integration and ξ-grid
as sweeps 002–007. Everything downstream (flat baselines, η
convention, G-gates, config hashes) carries over unchanged.

**Panel budget:** cap total panels at the sweep-007 ny16 envelope
(known-good RAM/time on this box: ≲3.9 ks/row). The trapezoid family at
λ/d = 1, r = 5 nm fits in a ny8-equivalent budget (~950 s/row) because
the flat facets need no refinement — one of the quiet advantages of
squared profiles over sinusoids.

**Anchors & gates:**
- G-sin: the generator run on a pure sinusoid must reproduce the
  measured η at (Au, 50 nm, λ/d=1, h/d=1.0) = 2.218 within mesh
  tolerance (regression on the generator itself).
- G-PFA: η vs η_pfa[z] (profile integral above) recorded per row;
  suspect only above 1.3× (the standing PFA-anchored band).
- G9 (new, free correctness check): mirror consistency — η[z(y)] =
  η[z(−y)] within mesh tolerance, since the counter-plate is flat.
  Asymmetric profiles (sawtooth) get this for free as a solver check.
- G8 ladder on every optimizer winner before it is called a result
  (standing rule: no optimum exists until SCUFF re-verifies it at the
  next mesh tier).

## 3. Optimizer loop

**CMA-ES** (the T2 harness pattern: seeded, JSONL per eval, config
hash, resumable), population 8, ~60 evals for L1a:

```
θ = (h, f, α, r)  →  bounds-squashed  →  profile z(y)
  →  gmsh mesh (panel budget check — reject before Docker if over)
  →  SCUFF eval (ny8-equivalent, ~950 s)  →  η, E/A
objective: maximize |E/A| at fixed (Au, 50 nm, λ/d = 1)
           [dual report η and u per standing T1 rules]
```
~16 h wall per run; one seed first, multi-seed only if the landscape
looks rugged (T2 lesson: 40-eval CV was a budget artifact — check
convergence before believing variance).

**Surrogate tie-in (v3.1 candidate rule R-PFA):** η ≈ c(λ/d, material)
· η_pfa[z], with c calibrated on the 46 measured sinusoid rows (c
spans 0.90–1.14 on trusted data). Role: *initialization heuristic
only* — rank the initial CMA population and warm-start μ. It must NOT
gate or pre-screen evals: an unvalidated surrogate that filters the
search biases it toward its own prior, and the whole point of the
feasibility batch is to measure where c breaks for non-sinusoids.

## 4. First feasibility batch (5 rows, ~1.4 h, AFTER sweep-007)

All at (Au, 50 nm, λ/d = 1.0, ny8, w2); flat baseline reused from
sweep-002 (hash-matched). Pre-register η_pfa per profile before
running; the batch validates the generator AND measures the shape
lever in five evals:

| # | profile | why |
|---|---|---|
| F1 | sinusoid h/d=1.0 | generator regression vs measured 2.218 |
| F2 | trapezoid h/d=1.0, f=0.5, α=85°, r=5nm | the squareness lever head-on (PFA says ~1.8× over F1) |
| F3 | trapezoid f=0.3 | duty direction, groove-heavy |
| F4 | trapezoid f=0.7 | duty direction, ridge-heavy (PFA favors this; diffraction may not — that disagreement is the measurement) |
| F5 | sawtooth h/d=1.0 | G9 mirror check + first asymmetric data point |

Decision rule, pre-registered: if F2/F4 beat the sinusoid by ≥ 20%
(clearing mesh + fraction uncertainty), the shape lever is real →
launch the L1a CMA-ES. If they land within ±10% of F1, PFA-fraction
intuition fails for squared profiles at λ/d = 1 → measure once at
λ/d = 2 before abandoning (larger period = squarer feasible profiles);
document either way.

## 5. What this does NOT touch

No change to sweep-007, the hybrid-v3 gate, or the corrugated-family
protocol. The champion pipeline continues independently; free-form is
a second track that inherits its calibration (and its honesty rules:
internal-only until independently validated, QI/F3 static-config
statement per row, every optimum re-verified).
