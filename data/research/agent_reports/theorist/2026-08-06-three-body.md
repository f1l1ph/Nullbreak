---
tags: [t1, theorist, casimir, three-body, n4, bound]
type: agent-report
date: 2026-08-06
task: Q-1 (N4 — 1D three-body superadditivity)
script: scripts/t1_three_body_1d.py (--check PASS; standing CI candidate)
artifacts: data/artifacts/t1-three-body-1d-{au,si}.json
status: delivered — coordinator merges; no frozen doc edited
---

# N4 result: 1D three-body test — superadditive in the queue's sense, but CAPPED; the planar three-body class is NOT a void

**TL;DR.** Ran the full A | g | C(t) | g | B sweep (t ∈ [1,50] nm,
C ∈ {Au,Si,SiO₂}, g ∈ {5,10,25} nm, outer plates Au/Au and Si/Si,
model-of-record ε, `lifshitz_nlayer_E_per_A`, 4-pin battery PASS).
Four findings:

1. **Queue superadditivity: YES, everywhere** — E(A|g|C|g|B) is more
   negative than E(A|g|C) + E(C|g|B) at every (t, C, g) tested. But the
   mechanism is *transmission* (A sees B through a translucent C), and it
   is **rigorously capped**: a grouping argument (§2) shows the envelope
   corollary bounds every planar N-body stack *per gap*. Verified
   numerically (P4 gate, 9/9). So this superadditivity cannot beat the
   per-gap ceiling — **§N4's "only remaining static void" claim is hereby
   corrected: the planar three-body class is inside the proven bounds.**
2. **The irreducible three-body term is screening-type (weakens binding)
   for Au and Si interiors** — up to 8.3% of E_tot, largest for thin
   metallic C at large g. One genuine sign surprise: a **SiO₂ interior at
   g = 5 nm, t ≳ 6 nm gives a small *attractive* irreducible term**
   (≤ 0.11% of E_tot, quadrature-converged to 4 digits at n = 64/96/128 —
   real within the model, but model-fragile; see §5).
3. **The payload is volumetric, not per-gap**: |E_tot|/(2g+t) has a real
   interior optimum at **t\* ≈ 2.5 nm (Au interior): u\* = 2.73e4 J/m³**
   at g = 5 nm — 3.3× the t = 20 nm stack and within 8% of the idealized
   opaque-thin-plate tiling limit. Thin *films* (unlike lateral features)
   are not obviously blocked by the 5 nm floor. This routes directly into
   N2.
4. **Ruling (per the 2026-07-31 "Claude decides" convention): the queue's
   trigger condition for the 3-D SCUFF follow-up is met literally but NOT
   in spirit — recommend NO 3-D SCUFF row.** The justifying mechanism is
   capped by the same grouping argument in 3-D for any planar-separable
   arrangement; the residual formally-open sliver (§2b) is not reachable
   by a meshable row. Route the effort into N2 (periodic-stack optimum,
   CPU) instead.

## 1. Setup and definitions

Configuration: outer half-space A | vacuum gap g | slab C(t) | vacuum gap
g | outer half-space B, computed with the T1-28 N-layer TMM by placing an
interior vacuum layer in the stack. All quantities per unit area, negative
= binding; model-of-record ε(iξ) from `lifshitz_ref` (Drude Au — Task-A
caveat applies to absolute values, §5).

```
E_full = E[A vs (C|g|B)] at gap g      (nlayer: layers = [C(t), vac(g)])
E_AC   = E[A vs isolated C(t) slab]    (nlayer: layers = [C(t)], sub = vac)
E_AB   = E[A vs B] across 2g+t vacuum
E_tot  = E_full + E_CB                 (= E_full + E_AC when A = B)

dE_queue = E_tot − (E_AC + E_CB) = E_full − E_AC     (queue's question)
dE3      = E_full − E_AC − E_AB                      (irreducible 3-body)
u        = |E_tot| / (2g + t)                        (volumetric density)
```

Pin battery (`--check`, PASS): thick-C → two-body A|g|C_bulk (8e-6);
thick interior vacuum → isolated slab (2e-7); t→0 → dE3 → 0 (5e-3, the
E_AB cancellation limit); envelope gate 9/9 (below).

## 2. Theory first: the grouping (gap-splitting) argument — why this class was never a void

**Claim.** For any planar stack A | g₁ | C | g₂ | B (and by induction any
planar N-body palette stack), each gap gᵢ obeys the envelope corollary's
ceiling: the interaction energy across that gap satisfies
|E| ≤ |E_flat,env(gᵢ)|.

**Proof sketch.** Split at either vacuum gap. Splitting at g₁: the upper
body is A (half-space), the lower "body" is the composite {C, B} — *all of
whose material lies below the plane* bounding g₁ from beneath. The
envelope corollary's Step-2 domination χ_Ω(x,ξ) ≤ χ_env(ξ)·1_H(x) is
pointwise in space and never references connectedness or arrangement of Ω
(same logic that closed lateral contrast); the comparison configuration
ε_env | vacuum(g₁) | ε_env restores hypothesis (vi). Hence
|E_full| ≤ |E_flat,env(g₁)|. Splitting at g₂ bounds E_CB the same way.
Total: |E_tot| ≤ |E_flat,env(g₁)| + |E_flat,env(g₂)| — i.e. **per-gap the
old ceiling, tiled**. Hypothesis (v) "two-body" in the G-CA machinery
means *two disjoint scattering regions*, and a composite region is a
legitimate body; nothing in Steps 2/4/5 breaks when the lower body is
disconnected. □

Numerical verification (P4 gate): max |E_full| over t vs the pair-envelope
cap ×1.02, all 9 (g, C) combinations PASS — e.g. g=5, C=Si: max 2.118e-4
≤ cap 2.756e-4; g=5, C=Au: 2.073e-4 ≤ 2.114e-4 (saturates, as it must —
thick Au C is bulk Au).

**(2b) What formally remains open** — stated so it isn't over-claimed
later: the grouping argument needs *some* vacuum plane that separates the
bodies into two groups each confined to a half-space. A genuinely
interdigitated **three**-body 3-D arrangement (e.g. body C's fingers
threaded between A's and B's such that no plane separates the material
into two half-space-confined groups) escapes the *corollary's premise* —
not because of three-body physics but because of geometry. No proven bound
covers it; but no meshable SCUFF row reaches it either (it is exactly the
high-aspect interlocking topology the mesh pipeline cannot build), and
G-CA's own s_min accounting strongly suggests nothing lives there. Left
open, low priority, recorded.

**Correction of record:** my 2026-08-05 report §N4 called interior bodies
"a genuine void in the proven bound structure — the only *static palette*
void left standing." That was wrong for every planar arrangement, by the
argument above (supersede-don't-delete: this section is the superseding
statement). The correction *strengthens* the program's bound structure:
the static palette book is now closed one notch tighter.

## 3. Numerical results (Au/Au outer; Si/Si qualitatively identical, see artifact JSON)

Condensed table — full grids in `data/artifacts/t1-three-body-1d-au.json`
(+ `-si.json`); signs: dE_queue < 0 = queue-superadditive, dE3 > 0 =
screening (weakens), dE3 < 0 = genuine attractive three-body.

| g | C | t range | dE_queue/E_tot | dE3/E_tot | reading |
|---|---|---|---|---|---|
| 5 | Au | 1→50 | −7.4% → −0.005% | +6.6% → +0.2% | transmission gain dies with opacity; screening term always repulsive-type |
| 5 | Si | 1→50 | −12.8% → −0.09% | +4.0% → +0.09% | same, softer |
| 5 | SiO₂ | 1→5 | −37% → −11% | +0.5% → +0.06% | weak mirror: huge relative transmission gain |
| 5 | SiO₂ | 7→50 | −8% → −0.4% | **−0.04% → −0.02%** | **sign flip: attractive irreducible term** (peak −0.11% at t=15) |
| 10 | Au | 1→50 | −9.5% → −0.01% | +7.6% → +0.6% | |
| 25 | Au | 1→50 | −11.5% → −0.02% | +8.3% → +1.8% | screening fraction *grows* with g |
| 25 | SiO₂ | all | −70% → −4% | +0.5–1% | no sign flip at 10/25 nm |

Structure worth recording:

- **dE_queue < 0 at all 216 grid points** (both outer materials). The
  queue's literal question has an unambiguous answer: yes, superadditive,
  always. Magnitude is largest exactly where the bound argument says it
  must be paid back: a weak/thin C leaves the A-side gap far below its
  envelope cap, and B-behind-C simply claws back toward the two-body
  A|g|B value it can never exceed.
- **dE3 > 0 (screening) for all metallic/Si interiors** — the classic
  many-body sign (the pairwise sum over-counts the A–B channel because C
  actually blocks it). Fraction grows with g (2g+t retardation window) —
  up to 8.3% at g = 25. Any future pairwise-additive surrogate for stacks
  should expect ~5–8% systematic in this direction.
- **The SiO₂ anomaly**: at g = 5 nm only, t ≳ 6 nm, dE3 goes *attractive*
  — the real A–B coupling through a SiO₂ slab exceeds the vacuum-path
  pairwise reference. Physically sensible in direction (a transparent
  dielectric raises the effective coupling at low ξ where ε_SiO₂ ≈ 3.8;
  "dielectric waveguiding" of the near-field), and it is the *only* place
  in the scan where genuine three-body physics helps. Magnitude ≤ 0.11%
  of E_tot: **four orders below the per-gap headroom that matters**, and
  ~80× below the ±8–9% reflection-plane systematic. A curiosity for the
  record, not a lever.
- Convergence: n_xi = n_k = 64 vs 96 vs 128 identical to 4 significant
  figures on the smallest signal (the SiO₂ dE3); pins P1/P2 at 8e-6/2e-7.

## 4. The volumetric finding — and the ruling on the 3-D follow-up

`u(t) = |E_tot|/(2g+t)` at g = 5 nm has an interior maximum:

| interior C | t\* | u\* | vs t=20 stack | vs idealized opaque tiling |E_flat|/(g+t) |
|---|---|---|---|---|
| Au | 2.5 nm | **2.73e4 J/m³** | ×3.3 (8.3e3) | 92% of the t=2 idealization (2.96e4) |
| Si | 3.25 nm | 2.59e4 J/m³ | ×3.1 | — |

I.e. **the translucency penalty of a 2.5 nm Au film costs only ~8%
against a fictitious opaque film of the same thickness** — thin-film
coupling losses are nearly free, and volume savings dominate. Two
consequences: (i) N2's periodic-stack optimum will sit near t ≈ 2–3 nm
with u ≈ 2.5–3e4 J/m³ [est] — the honest mission-level volumetric number
wants that calculation (periodic boundary, not two half-space "book-ends";
one session with the same TMM); (ii) note the 5 nm floor governs *lateral*
features — vertical film thicknesses of 2–3 nm are routine deposition
(the repo's own T1-28 swept t = 2 nm coatings), so t\* is not obviously
fab-blocked. Flagged for Filip: confirm the floor's scope before anyone
treats 2.5 nm films as buildable-by-default.

**Ruling on Q-1's trigger ("1D superadditivity at any t justifies the 3-D
SCUFF follow-up"): condition met literally, follow-up NOT justified —
recommend against the 3-D row.** Reasoning: (a) the mechanism behind the
1D superadditivity is transmission, which §2 caps per-gap in any planar-
separable 3-D geometry — a SCUFF row would measure a bounded correction
we can already bracket; (b) the only escape from the cap (§2b,
interdigitated topology) is unmeshable — the exact instrument-vs-window
collision that closed lateral contrast; (c) the genuinely new physics
found (SiO₂ attractive dE3) is 0.1%-class — under every systematic the
instrument carries. The productive successor is the N2 periodic
calculation, CPU-only. Per the 2026-07-31 precedent this is my ruling,
written down, not bounced to Filip; override path is trivial (the queue
entry stays, marked with this recommendation).

## 5. Caveats

1. **Model-conditioned**: all absolute numbers use Drude Au (model of
   record). Task A's in-flight interband correction (×1.94 at 5 nm) will
   move E_tot and u\* up and could move t\* (interband absorption raises
   thin-film opacity → t\* likely shrinks). Signs and structure (which is
   the payload) are robust; re-run is one command once Task A lands.
2. **The SiO₂ attractive dE3 is model-fragile**: 0.1%-class, and SiO₂'s
   UV oscillator sits at ξ_c with a pending audit (Task A). Do not build
   anything on it; re-check after the SiO₂ reference lands.
3. This is 1D (specular, planar). The screening fractions (5–8%) are a
   *lower-bound intuition* for 3-D non-additivity, not a measurement of it.
4. t < 5 nm rows are physics scan, pending the floor-scope ruling above.

## 6. Repro

```
python scripts/t1_three_body_1d.py --check          # pins + envelope gate (~40 s)
python scripts/t1_three_body_1d.py --json out.json  # Au/Au sweep
python scripts/t1_three_body_1d.py --outer Si       # Si/Si sweep
```

Fast suite after change: 213 passed. `--check` recommended as standing CI
alongside the G-CA and lateral gates (same class: a violation of the P4
envelope gate is a solver bug by the F3-static convention, never a
discovery).
