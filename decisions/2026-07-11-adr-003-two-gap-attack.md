---
tags: [decision, adr, phase6, physics]
aliases: [ADR-003]
type: decision
status: active
date: 2026-07-11
---

# ADR-003 — Phase 6: attack the two quantified gaps

**Status: ACTIVE** (Filip pre-authorized: "pick the most impactful direction
and go"). Supersedes nothing; extends ADR-001 (T2 primary / T1 background).

## Context

The paper quantified two distinct obstructions and named the honest routes
past them (§Discussion, "The quantum-inequality gap, quantified"):
(i) configurations needing less/no negative energy — the TOV mass/pressure
mechanism we isolated (−47% and monotone, mass bound ACTIVE in the intensity
search); (ii) objectives that price the QI directly — none of ours charges
for wall-crossing duration, and the τ⁴ term is the binding constraint,
running *counter* to the violation-score gradient. Phase 6 executes both.
This is physics with falsifiable outcomes either way, not paperwork.

## The program

**D1 — QI-violation-factor objective.** Extend the driver to measure the
negative-energy wall thickness Δ (FWHM of T00 < T00_min/2 along the motion
axis) and add a `qi` objective: log10 of the Ford–Roman violation factor
F = |T00_min| / ρ_QI(τ), τ = Δ/(vc) — i.e. minimize *distance to QI
compliance* rather than a grid-level violation proxy. Zero-transport →
penalty, as always.

**D2 — QI-weighted searches.** Run the leading families under `qi`.
Pre-registered expectations: the optimizer sharpens walls (τ⁴ beats the
peak-density increase) — quantify how many orders of magnitude the duration
channel buys back from the 1e70 baseline; and the `qi` winner should differ
qualitatively from the utility winner (thick-wall vs thin-wall), giving the
paper's "objective design is physics" thesis a third data point.

**D3 — TOV compactness mapping.** Sweep the TOV shell mass at fixed geometry
toward the compactness bound (WF caps 2GM/rc² at 0.9 ≈ Buchdahl 8/9): does
the NEC violation floor approach zero as the shell approaches maximal
compactness, or does it saturate? Either answer is a result: an approach to
zero sharpens the positive-energy program's target; a saturation floor is a
quantitative no-go statement for constant-density shells (next: EOS
parameterization). Includes horizon-safety audit at every point.

**D4 — synthesis.** Results feed a paper addendum (or the seed of paper #2:
"QI-aware optimization of warp spacetimes"), STATE, diary, leaderboard where
applicable. T1 continues in background per ADR-001 (surrogate; sweep-002
corrugated when compute is idle).

## Why this over the alternatives

- T1 sweep-002 (corrugated Casimir): required eventually for S2, but
  compute-heavy on this box (fine meshes, RAM ceiling) and its payoff routes
  through months of surrogate work. Background, not headline.
- More T2 families (higher-dim, hybrids): the landscape shows diminishing
  returns per family; the binding questions are now mechanism depth (D3) and
  objective physics (D1/D2), not breadth.
- Bigger-domain S3 chasing: the trend shrinks as constraints tighten;
  ADR-002/paper already position it honestly. Not worth compute now.

## Kill/revisit triggers

D2 buys < 2 orders of QI factor → the duration channel is weaker than the
τ⁴ scaling suggests; document and stop. D3 saturates AND EOS variation
(follow-up) doesn't move the floor → the constant-density positive-energy
route is bounded; publish the bound. Either way the results are citable.
