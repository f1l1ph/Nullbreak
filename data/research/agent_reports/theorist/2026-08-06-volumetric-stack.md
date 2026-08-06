---
tags: [t1, theorist, casimir, volumetric, n2, stack]
type: agent-report
date: 2026-08-06
task: N2 (queue) — periodic-stack volumetric optimum
script: scripts/t1_volumetric_stack.py (--check PASS; standing CI candidate)
artifact: data/artifacts/t1-volumetric-stack.json
status: delivered — coordinator merges; no frozen doc edited
---

# N2 result: the volumetric number of record — u has a real interior optimum; t\* ≈ 0.5·s, not "as thin as possible" and not "opaque"

**TL;DR.** Computed the true periodic [Au(t) | vacuum(s)] stack (two-sided
layered TMM, semi-infinite periodic mirror on the far side of every gap,
4-pin battery PASS incl. the envelope gate). The verdict the queue asked
for: **u(s,t) = |E_add|/(s+t) is NOT monotone in t — every gap has an
interior optimum**, and the numbers of record (model-of-record ε, Drude
Au) are:

| s | t\* | t\*/s | φ(t\*) = per-gap fraction of bulk | **u\* (J/m³)** | **ρ\* (kg/m³)** |
|---|---|---|---|---|---|
| **5 nm** | **2.7 nm** | 0.54 | 0.710 | **1.912e4** | **2.13e-13** |
| 10 nm | 5.0 nm | 0.50 | 0.739 | 2.339e3 | 2.60e-14 |
| 25 nm | 11.3 nm | 0.45 | 0.824 | 1.410e2 | 1.57e-15 |
| 50 nm | 17.5 nm | 0.35 | 0.883 | 1.612e1 | 1.79e-16 |

**Mission arithmetic:** the best static volumetric density the palette can
sustain, stacked at the floor, is ρ\* = 2.13e-13 kg/m³ — **15.5 orders of
magnitude below ρ = 700 kg/m³** (log₁₀(700/2.128e-13) = 15.52). This is
the honest denominator-fixed version of the project's scale gap: a
*volumetric, buildable-in-principle, theorem-consistent* number, not a
single-gap J/m² quoted against a mass target. u\* scales as **s^−3.07**
across the grid — every factor of 2 on the floor is worth ×8.4 volumetric.

## 1. What was computed

Per-period energy of the infinite periodic stack, by the thermodynamic-
limit argument (E_N/N → E_add; surface terms vanish per period):

```
E_add(s,t) = E[ Au(t) slab, vacuum above | gap s | semi-infinite periodic stack ]
u = |E_add| / (s+t)        φ = E_add / E_flat,bulk-Au(s)
```

The TMM evaluates E_add exactly — through-film coupling to *all* deeper
plates and multiple scattering included, which is precisely the
"inter-gap coupling degrades per-gap |E|" term the queue asked about.
Tooling: a two-sided generalization of `lifshitz_nlayer_E_per_A` (both
sides of the gap layered), kept local to `scripts/t1_volumetric_stack.py`
to avoid editing the shared module mid-flight; P1 pins it to the one-sided
function at machine precision.

Pins (`--check`, PASS): P1 one-sided reduction (dev 0); P2 thick-slab →
bulk pair (2e-14); P3 stack truncation M=24 vs 48 (1.0e-6, worst case
s=5/t=1); P4 envelope gate |E_add| ≤ |E_flat,Au(s)|·1.02 at all (s,t) —
by the N4 grouping argument a pure-Au stack can never beat per-gap bulk
Au, so the gate doubles as the F3-static CI (violation = bug). Quadrature
n=64 (the family's validated tier).

## 2. The physics of t\*

Two regimes, cleanly visible in the t\*/s column:

- **s < c/ω_p ≈ 22 nm (gap-limited opacity).** The dominant modes have
  transverse momentum κ ~ 1/s; inside the metal they decay as
  exp(−2κ_m t) with κ_m ≈ √(κ² + ω_p²/c²) → the *gap*, not the skin
  depth, sets the opacity scale, so t\* locks to the gap: **t\*/s ≈ 0.5**
  (0.54 at 5 nm, 0.50 at 10 nm). A film half as thick as its gap is
  already "opaque enough": φ(t\*) ≈ 0.71–0.74 — the optimum happily pays
  ~26–29% per-gap energy for the volume it saves.
- **s ≳ c/ω_p (skin-depth-limited).** κ ~ 1/s drops below ω_p/c and the
  plasma skin depth δ = c/ω_p ≈ 22 nm takes over: t\* detaches from the
  gap (t\*/s → 0.35 at 50 nm, t\* = 17.5 ≈ 0.8·δ) and φ(t\*) rises — at
  large gaps opacity is cheaper relative to the period.

Sanity vs the N4 book-end teaser: the periodic u\*(5 nm) = 1.91e4 sits
below the three-body unit's 2.73e4, as it must — the book-end
configuration had a bulk mirror on one side of each gap and did not pay
for its outer half-spaces; the periodic number is the honest one. Gains
over naive designs: ×2.33 vs a t = 20 nm stack (8.21e3), ×5.1 vs t = 50.

## 3. Consequences

1. **Design rule for any future stacked/foam configuration: film
   thickness ≈ half the gap.** Both "make plates opaque" (t ≳ 20 nm) and
   "make plates as thin as possible" are wrong — u(t) falls off on both
   sides of t\* (at s = 5: −35% by t = 0.5·t\*, hmm precisely: u(1.25 nm)
   = 1.72e4, −10%; u(0.5) = 1.24e4, −35%; u(10) = 1.31e4, −31%).
   The plateau is broad (t ∈ [2, 3.5] nm all within 2% of u\*) —
   fab-tolerant.
2. **The static ceiling of the whole program, volumetrically:** with the
   floor at 5 nm and the palette as-is, no static configuration consistent
   with the proven bounds exceeds ~2e4 J/m³ sustained (P4 gate: per-gap
   never beats bulk Au; volume packing is optimal at t\*). The remaining
   static multipliers from the open directions: Task-A corrected Au
   ε → u\* ≈ 3.7e4, ρ ≈ 4.1e-13 [est — recompute when Task A lands; t\*
   will shift down slightly as interband absorption raises film opacity];
   N1 material screen → tens of % [est]; N3 floor-to-1-nm → ×8.4 per
   halving if fab follows (s^−3.07). Stacking all optimistically: ~1e6
   J/m³ [est] — still ~13.7 orders from 700 kg/m³. **The static gap is
   structural; further static optimization buys prefactors only. This is
   the quantitative case for weighting N5/N6 (dynamic/QI) and T2-side
   demand reduction.**
3. **Engineering caveat, recorded:** a real stack needs lateral spacers
   holding the vacuum gaps. Sparse dielectric posts at ~5 nm lateral scale
   dilute u by roughly their area fraction (the lateral-contrast closure
   says patterning can't *gain*, only dilute) — a few % at plausible fill
   factors, not a physics problem, but the number of record above is for
   the ideal spacer-free stack. Also the t\* films at s ≤ 10 nm are 2.7–5
   nm thick: routine as *deposited films* (T1-28 swept t = 2 nm), but the
   floor-scope ruling requested in the N4 report (does the 5 nm minimum
   apply to vertical film thickness?) is still pending — if it does apply,
   the constrained optimum is t = 5 nm: u = 1.759e4 (−8% from u\*),
   ρ = 1.96e-13, and nothing qualitative changes.

## 4. Caveats

- **Model-conditioned:** Drude Au throughout (model of record). Task A's
  interband correction raises every |E| (×1.94 at 5 nm flat [in-flight])
  and will move u\*, t\* — structure (interior optimum, two regimes,
  t\*/s ≈ 0.5 gap-limited law) is robust; rerun is one command.
- T = 0, ideal planar films, no roughness. Roughness at 2.7 nm film /
  5 nm gap scale is a real fab question bundled with the floor-scope
  ruling.
- The stack is pure Au/vacuum. Mixed-material periods (e.g. Si films at
  small s where Si beats Au under the model of record) were not swept —
  a one-line change if wanted, but the lateral/vertical closures say the
  best single material wins, and the Si-vs-Au ranking is about to be
  re-decided by Task A anyway.

## 5. Repro

```
python scripts/t1_volumetric_stack.py --check   # pins + envelope gate (~1 min)
python scripts/t1_volumetric_stack.py --json data/artifacts/t1-volumetric-stack.json
```

Fast suite after change: unchanged (new standalone script; suite was 213
passed at the N4 commit earlier today).
