---
tags: [diary, t1, materials, lateral, bound, prereg]
type: diary
date: 2026-08-05
---

# 2026-08-05 — T1-ML lateral contrast: bound-first design closes it on CPU

**Task:** design + pre-register the T1-ML lateral-contrast experiment
(the open half after T1-28 closed vertical multilayers), with an explicit
mandate to attempt an analytic bound *before* designing any SCUFF-EM row,
and to recommend cancellation if the bound closes the question. It does.

## What happened

1. **The theory question resolved cleanly.** The brief asked whether the
   G-CA "same material" hypothesis leaves lateral contrast in a void. It
   does not: the §3 envelope corollary's Step-2 domination
   `χ_Ω(x,ξ) ≤ χ_env(ξ)·1_H(x)` is pointwise in *space*, so it is
   arrangement-agnostic — stripes and checkerboards are covered exactly
   as vertical stacks are, with no homogenization step anywhere in the
   proof (the same constituents-not-effective-medium structure that
   closed the μ≠1 hatch). The brief's other suggested route — "does a
   lateral composite reduce to an effective ε that is a Stieltjes
   average?" — turns out to be unnecessary for the bound and useful only
   as a sharpening (Wiener brackets) where EMT is valid.

2. **Committed the brackets as a script**, not scratchpad arithmetic:
   `scripts/t1_lateral_contrast_bounds.py --check` (~4 min, PASS).
   Asymmetric flat-pair Lifshitz (new, pinned to `lifshitz_ref` at
   1e-12), additive-limit convex-combination supremum, Wiener
   arithmetic/harmonic EMT brackets, per-gap envelope ceilings,
   χ-monotonicity spot checks.

3. **The numbers form a pincer.** Additive limit (Λ≫d): lateral strictly
   dilutes; supremum = best bulk at every gap. EMT limit (Λ≪d): at most
   +5.7% over best bulk at d=10 nm, +0.06%/+0.00% at 25/50 nm, and
   exactly nothing for Au/SiO₂ at any gap — while needing Λ ≤ d/100
   (sub-atomic vs the 10 nm minimum period the 5 nm floor allows). Bulk
   Si/Au crossover at d\*=12.60 nm, so every meshable gap is Au-side.
   The one unmeasured quantity (intermediate-Λ correlation-term sign) is
   bounded below the solver protocol class, the G8 tolerance, and the
   reflection-plane systematic — unresolvable by the instrument.

4. **Deliverable:** `docs/t1-lateral-contrast-design.md` — frozen P1–P5
   (sign-first; P1's falsifier is a (B2) violation = solver bug, the CI
   convention), full geometry parameterization (stripe inlay Variant L
   incl. the new-plumbing cost it would need; Variant E = existing
   etched-coating prereg left standing), 14–20 eval-hour cost estimate,
   and the recommendation: **CANCEL the lateral Docker batch**; descope
   any T1-ML retry to the 3-row plumbing-validation subset only if
   multi-region plumbing is ever needed, after the diagnostic-swallowing
   bug fix.

## Non-obvious findings worth remembering

- **Cross pairs can dip below BOTH parents near the crossover** (Au/Si at
  10–15 nm): the frequency-domain winner switches, so the pointwise-
  between integrand integrates below the min. Only the upper inequality
  is a theorem; the check gates accordingly.
- The arith-EMT optimum is a *percolating-metal* mixture (f_Au 0.1–0.3
  near d\*) — a realizable approximation to the envelope's unattainable
  corner, reaching 90.7% of the ceiling at 5 nm. Physically pretty;
  practically irrelevant (unbuildable by two orders in period).
- No Docker touched: run-002 still owns the container (`goofy_shaw` up,
  no `summary.json` yet at write time).

## State

STATE.md top section updated (new entry + T1-28's "lateral still open"
line superseded in place). No edits to any existing doc's conclusions.
Next container-window queue unchanged: T1-26 PEC limit, then §6b Si batch
— nothing from this task joins the queue, which is the point.
