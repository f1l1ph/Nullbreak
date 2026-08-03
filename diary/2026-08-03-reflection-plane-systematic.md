---
tags: [diary, t1, casimir, nonlocality, systematics, bound]
type: diary
date: 2026-08-03
---

# 2026-08-03 — Putting a number on the ceiling's soft spot

CPU-only, no Docker, no SCUFF-EM. run-002 still owns the container and I
did not go near it. One task, the experiment specified in
`docs/t1-material-levers-plan.md` §5: recompute `E_flat,Au(s)` for
s ∈ {3,5,10,25,50} nm with the reflection plane displaced ±0.1/±0.3 nm and
report the induced spread as a systematic on the ceiling table.

Script: `scripts/t1_reflection_plane_systematic.py` (~18 s).
Output: `data/artifacts/t1_reflection_plane_systematic.json`.
Write-up: `docs/t1-material-levers-plan.md` §5.1, plus the systematic
column added to the §0 ceiling table and a paragraph in STATE.md.

## The one piece of physics worth writing down

Displacing a surface's reflection plane by `δ` multiplies its `r` by
`exp(−2κδ)` at imaginary frequency — the same factor on TM and TE, because
κ is the evanescent decay constant of the round trip, not a polarisation
property. With both surfaces displaced symmetrically that factor merges
with the propagator `exp(−2κs)` and the whole effect becomes **exactly** a
gap relabelling `s → s + 2δ`. No residual frequency dependence survives.
So the "proxy" is not lossy at all *given* a rigid frequency-independent
d-parameter; the approximation is entirely in that word "rigid", which is
where the real Feibelman physics lives.

That exactness bought a real gate. The script computes both routes —
explicit per-surface phase factor, and plain relabelling — and asserts
agreement. First run: 21% disagreement. I had written `exp(−κδ)` instead of
`exp(−2κδ)`, dropping the round trip. The check caught it in one run. Then
the negative shifts came back NaN: `exp(+2κ|δ|)` overflows at the top of
the κ grid (1e12 m⁻¹ × 0.3 nm ⇒ e^600), and only the *sum* of the plane
exponent and the propagator exponent is bounded. Fixed by carrying the
plane factor in the exponent rather than multiplying it onto `r`. Both
failure modes are noted in the module docstring; neither is exotic, but
both would have silently produced a publishable-looking wrong band.

## The result, and the bit I got wrong going in

The band on the Au ceiling at the 5 nm floor is **−7.9%/+8.9% at ±0.1 nm**
(→ [1.91, 2.26]e-4 J/m²) and −21%/+31% at ±0.3 nm. The response scales as
`2δ/s`, so it is ±1% at 50 nm and −31%/+58% at 3 nm — i.e. **concentrated
exactly where T1's ceiling is defined**, which is the uncomfortable part.
This also sharpens §1's lever 5a (lower the fab floor): the ×6.6 claimed
at 2 nm sits in a regime where a 1 Å plane ambiguity is already worth tens
of percent, so that lever's headline number is softer than it reads.

I expected `η_max` to be immune, since it is a ratio and both ends move
together. **It is not.** The champion's numerator sits at s_min = 5.15 nm
and its denominator at d = 50 nm, and the response goes as `2δ/s`, so the
numerator moves ~10× more. The `η_max` band comes out **86% as wide** as
the absolute-ceiling band: 158.3 → [147.6, 170.4] at ±0.1 nm, i.e. the
theorist report's "≤1.99× remains from shape" is really **1.75–2.02×**.
The qualitative claim (shape is nearly exhausted) survives untouched; the
three-figure version should stop being quoted. Recording the wrong
expectation because the reflex "it's a ratio, it'll cancel" is exactly the
one that would have skipped this calculation.

Honest limit, stated in both the script and §5.1: the measured η = 84.541
would itself move under the same physics — its local gaps span 5.1–95 nm —
and that correlated shift is *not* quantified here. The headroom column is
an upper bound on the systematic, not a confidence interval.

## What it does not change

Nothing in §1's ranking. Every lever there is a *multiple* of the Au
ceiling, and the ceiling moving ±8% moves all of them together. No lever
is rescued: ×1.09 on the ceiling against a 30-order-of-magnitude gap is
noise. Firewall-clean throughout — the sign is genuinely two-sided (Au
spills in at some frequencies and out at others), so this is a band, not
a discovered enhancement, and I have written it as one.

Related: [[2026-08-02-theorist-eta-ceiling]].
