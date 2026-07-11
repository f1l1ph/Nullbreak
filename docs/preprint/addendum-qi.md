---
tags: [ignition, phase6, qi, addendum]
type: analysis
status: draft
date: 2026-07-11
---

# Addendum A — QI-aware optimization: attempted, withdrawn, and what it taught

## A.1 The objective

Following the duration-domination finding (§3.5 of the paper: the Ford–Roman
penalty scales as τ⁴, opposing the violation-score gradient), we implemented
a `qi` objective: minimize log₁₀ F, F = |T⁰⁰_min|/ρ_QI(τ), τ = Δ/(vc), with
the wall thickness Δ estimated as V½/(4πr²_min) — the volume of cells deeper
than half the peak negative density over the shell at the reported violation
radius. Searches ran on three families (40 evals, seed 1).

## A.2 The apparent result, and its withdrawal

The searches reported large gains (champion family: log₁₀F 70.4 → 66.4,
"~4 orders"). Per-optimum re-derivation at two resolutions under a single
consistent thickness convention shows those gains were **artifacts of the
thickness proxy at the grid floor**:

| configuration | Δ (measured), Ns=25/33 | Δ in dx | log₁₀F, Ns=25/33 | verdict |
|---|---|---|---|---|
| lentz qi-winner | 0.043 / 0.051 m | 0.03 / 0.05 | 66.40 / 66.96 | invalid: wall at grid scale, T⁰⁰ non-convergent (2×), min at box corners |
| tov qi-winner | 0.25 / 0.36 m | 0.2 / 0.4 | 68.27 / 68.89 | grid-limited: Δ sub-cell, +41% drift |
| gen_alc qi-winner | 1.40 / 1.20 m | 1.1 / 1.3 | 70.67 / 70.45 | resolvable — but see next row |
| gen_alc utility-opt (reference) | 0.81 / 0.73 m | 0.7 / 0.8 | 70.51 / 70.36 | **qi search bought ≈ nothing** (Δlog₁₀F ~ −0.15, within drift) |
| lentz champion (reference) | 0.047 / 0.026 m | 0.04 / 0.03 | 66.54 / 65.62 | reference itself grid-floor-limited |

The one resolvable comparison (gen_alcubierre, both configs ≥0.7 dx) shows
no significant improvement; every other configuration's thickness is below
what the grid can measure, so its F is not a physical number. **The D2
quantitative claims are withdrawn.** ADR-003's pre-declared kill trigger
(<2 orders → document and stop) is tripped on re-derivation.

## A.3 What stands, and the exploit taxonomy

- The τ⁴ duration analysis itself (paper §3.5) is untouched: it uses
  parameter-derived wall widths on smooth, resolved configurations.
- The optimizer exploited the Δ-proxy exactly as it exploited size
  neutrality (utility), volume jitter (intensity blindness), and the domain
  boundary (clipping): it pushed wall thickness below the measurement floor,
  where F is spuriously small. This is the **fourth documented instance** of
  an objective being gamed by its own optimizer in this project, and the
  second caught by the two-resolution discipline.
- Hardening requirements before any future qi search: (i) Δ ≥ 2·dx hard
  guard (else penalty); (ii) two-resolution agreement as an in-loop gate,
  not a post-hoc audit; (iii) evaluation grids fine enough to resolve the
  thin walls the objective inherently seeks — which is precisely what a
  2-core box cannot afford in a search loop. The qi line is CLOSED on this
  hardware; the objective design and its failure mode are the deliverable.

Data: data/t2_search/qi_winners_eval.json (all six configurations, two
resolutions, one convention).
