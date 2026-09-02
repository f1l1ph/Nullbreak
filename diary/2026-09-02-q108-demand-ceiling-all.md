---
date: 2026-09-02
task: Q-108 — P1 Test 2 demand-ceiling audit, all T2 families
tags: [t2, demand, qi, ford-roman, p1, consolidation]
---

# Q-108 — all T2 families on one demand-vs-ceiling axis

Consolidation job, not a discovery. Q-77 had the six on-disk repo optima;
Q-104 had the six published-literature soliton rows. They were in different
sampling conventions (τ = Δ/(0.1c) vs τ = Δ/c) and different artifacts, so
nobody could read one margin table. Now they can.

Twelve families, primary convention τ = Δ/(0.1 c):
**Γ_ρ = 28.67 – 36.30 orders above u\***, and every QI-bounded row
**70.38 – 77.06 orders above its own Ford–Roman ceiling**. Least demanding of
the twelve is the Helmerich 2024 Alcubierre control at Γ_ρ = 28.67; the
independent robustness floor over all 119 logged `t00_min` is Γ_ρ = 31.40,
unchanged from Q-77.

Nothing was recomputed. Q-77 and Q-104 densities are *read* from their
artifacts and gated to ≤ 0.05 orders (measured 0.0432 against the rounded
frozen quotes, 0.00e+00 against the artifacts' own stored margins); the
robustness scanner is imported verbatim from the Q-77 script rather than
rewritten. 25/25 gates PASS, 2.6 s, CPU-only.

S1-B `vdb_pocket` is still **NOT AVAILABLE** — `data/t2_search/demand/` does
not exist, checked at runtime. Row emitted with nulls, no number invented,
exit 0. It lands on the S1-D chart 09-12 or it is labelled "not run".

Three brief corrections logged: the "Ford–Roman wall §2" lives in
`2026-08-26-lever-roadmap.md`, not the 09-05 roadmap; Q-104's 73.1–73.3
Alcubierre band is its τ_R column specifically; and "±1.9 orders per decade"
is really ±1.908 over a factor-3 bracket — per decade the τ⁻⁴ law gives
exactly ±4.00, which the τ = Δ/c column now demonstrates directly.

F3 gates armed and never fired. The ~70-order excess is the expected frozen
result; the bug condition would be the opposite. Table frozen 2026-09-09
for S1-D.
