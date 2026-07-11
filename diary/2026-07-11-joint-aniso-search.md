---
tags: [diary, ignition, phase8, eos, aniso, search]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11 (Task AC): joint (Γ,λ) search — anisotropy is a passenger

80-eval CMA-ES (seed 1, intensity objective) over the full 6-param
warp_shell_aniso space (M, R1, Rthick, Γ, λ, smoothF), Filip's direct
go-ahead. Pre-registered question: does anisotropy move the peak-NEC floor
>10% below the polytrope-only champion (73.72, NEC −2.96e40)?

## Verdict: NOT extraordinary — the anisotropy lever is dead under intensity

Best: **73.62447** (new intensity-leaderboard best) at M=3.56e27 kg,
R1=7.91 m, **Rthick=7.0 m (bound)**, Γ=1.84, **λ=0.109**, smoothF=326;
NEC −2.664e40 — nominally 10.0% below the poly champion's peak. But
attribution (`scripts/aniso_attribution_check.py`, 3 container solves,
`attribution_check.json` in the run dir) kills the anisotropy reading:

1. **Determinism:** winner re-run reproduces the search score to 4.4e-6.
2. **λ contribution ≈ zero:** the winner's exact geometry at λ=0 scores
   73.62916 (Δ = −0.005) with NEC −2.679e40 (Δ = −0.54%) — noise level.
   The 10% peak improvement over poly comes from GEOMETRY (Rthick at
   bound; poly's 40-eval search had stopped at 6.57) plus the doubled
   eval budget — not from anisotropy.
3. **Landscape:** score–λ correlation +0.76 over all 80 evals (large λ is
   actively harmful); elite-10 λ scatters 0.07–0.86 with a 0.11 score
   spread. λ* is indistinguishable from 0.
4. **Boundary check (Rthick→bound puts R2≈14.9 m on a 15 m half-width):**
   box-45 matched-dx re-eval shifts peak NEC by −2.4% — the box-30 peak is
   not boundary-inflated (unclipped value is slightly SMALLER; conservative
   direction). Volume identical.

This closes the loop the λ-sweep opened (2026-07-11-aniso-shell.md): the
NEC/WEC minima are momentum-dominated, so Bowers–Liang tangential stress —
which demonstrably fixes the radial-pressure problem (−5.7×) and cuts peak
T00 (−40% at λ=2) — buys nothing on the NEC floor even when a joint
optimizer is free to trade it against Γ and geometry. Combined with EOS:
Γ≈1.84 re-confirmed as the interior optimum (elite Γ ∈ 1.55–1.84);
mass toward bound; payload geometry dominates.

**Residual open question (5th objective-is-physics data point):** λ's
T00-peak benefit is real but invisible to NEC-based objectives. A
T00-targeted intensity variant would be the honest way to exploit
anisotropy, if peak energy density (rather than NEC) ever becomes the
binding design quantity.

**F3:** all 80 evals violate NEC/WEC (NEC range −1.21e41 … −2.35e40);
1 CMA-ES eval failed and was penalized, 0 crashes. Leaderboard
regenerated — warp_shell_aniso leads the intensity table with the λ≈0
caveat recorded here.

Bookkeeping: run dir `data/t2_search/family-warp_shell_aniso-intens-seed1/`
(evals.jsonl, summary.json, attribution_check.json). Ran concurrently with
sweep-003 (2 containers, RAM headroom held). ~2.5 min/eval under
contention.
