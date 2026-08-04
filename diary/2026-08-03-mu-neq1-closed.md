---
tags: [diary, t1, theorist, casimir, magnetic, metamaterial, bound]
type: diary
date: 2026-08-03
---

# 2026-08-03 — The μ≠1 escape hatch: it was never a hatch

CPU-only, no Docker. run-002 still owns the container (no `summary.json`),
untouched. Second task of the day after the envelope-corollary review.

STATE.md has carried a caveat since 2026-08-02: the G-CA ceiling is proven
for μ=1 and **VOID for μ≠1**, because after Wick rotation the magnetic term
is a negative operator and Kenneth–Klich Step 2 breaks. The caveat was
written as genuinely two-sided — "the theorem neither forbids nor protects a
magnetic metamaterial." The question was whether a passive magnetic
metamaterial could get through that hole and beat `|E_flat,Au(5 nm)|`.

## Answer: no, three times over

The order matters, because the first two answers are the ones I expected to
find and the third is the one that actually settles it.

**Something survives the void.** The monotonicity argument dies completely —
with μ≠1 there is no single susceptibility in which `T` is monotone, because
raising ε and raising μ push the two polarization channels opposite ways.
But a *weaker and completely independent* bound survives for flat plates,
and it needs no T-operator at all: passivity gives `ε(iξ) ≥ 1`, `μ(iξ) > 0`,
so both reflection coefficients have the form `(a−b)/(a+b)` with `a,b > 0`,
hence `|r_p| < 1`. That alone caps any magnetodielectric pair — symmetric or
not — at the PEC value. Verified over 5401 `(ε_A,μ_A,ε_B,μ_B)` configurations
spanning 1→1e8 in each argument: max 0.998 of PEC, never exceeded.

So the void costs us the *material-specific* ceiling (2.07e-4), not the
universal one (3.47e-3). The hole is ×16.7 wide. That is a big enough hole
that the question deserved the day.

**Nothing gets into it, because 5 nm means 20 eV.** The Casimir integral at
a 5 nm gap is dominated by `ξ_c = c/2s = 3.0e16 rad/s ≈ 19.7 eV`. Magnetic
response has to exist *there*; a resonance lower down contributes only
through the KK tail, which falls as `(ω₀/ξ_c)²`. Every demonstrated magnetic
material lands at `μ(iξ_c)−1 ≤ 1.1e-7` → ×1.0001. The prettiest number in
the set: a ferromagnet with μ(0) ~ 10⁵ does *worse* than a THz metamaterial
with μ(0) = 2, because oscillator strength at 1 GHz is a million times
further from ξ_c than strength at 1 THz. Magnitude is irrelevant; only
location matters. And metamaterial magnetism has a hard ceiling of its own —
SRR resonance saturates once kinetic inductance dominates (Zhou 2005), which
pins ω₀ below the constituent plasma frequency, and `ω_p(Au) = 1.37e16` is
**2.19× below ξ_c**. Wrong side of a wall, not merely undemonstrated.

**And then the argument that makes the other two decorative.** I had been
treating "EMT is invalid at a 5 nm gap" as an accuracy caveat. It is not —
it is the whole answer, read the other way round:

> *A metamaterial built from nonmagnetic constituents is microscopically
> μ = 1.*

Effective magnetism is emergent — circulating currents in nonmagnetic
constituents mimicking a magnetization. The exact Maxwell problem, the one
SCUFF-EM and nature both solve, has μ=1 at every point. G-CA's hypothesis
(iii) constrains the *constituent* constitutive relation, and Steps 2 and 5
never assumed homogeneity — Step 2 handles arbitrary χ(x), Step 5 is domain
inclusion for arbitrary Ω. That is exactly the freedom the envelope
corollary already exploits for heterogeneous palette bodies. So any
patterned Au/Si/SiO₂ structure is bounded at 2.7022e-4 J/m² *whatever
effective μ it exhibits*.

The void is reachable only by a material with **intrinsic** magnetic
response at the constituent level — and §3's frequency argument measures
that as `μ−1 ≤ 1.1e-8` at 20 eV. The hatch opens onto a large hole through a
door no known material can pass.

STATE.md's "neither forbids nor protects" is therefore too generous, and I
amended it: the theorem *does* protect every metamaterial buildable from the
palette.

## Boyer is a hazard, not a lever

Worth stating plainly because the framing invites the opposite reading. The
negative operator that voids G-CA is precisely the thing that produces
repulsion — and repulsion is `E > 0`, the wrong sign for a project
maximizing negative energy. Measured: +3.0e-3 J/m² for an electric|magnetic
pair at 5 nm. It also requires asymmetry, so the standing design rule (keep
μ-configurations mirror-symmetric) is right. There is no third option:
`r_A r_B` is either positive (attraction, capped at PEC) or negative
(repulsion).

Incidental but pretty: `ε = μ` is the *worst* case, 0.218 of PEC regardless
of magnitude — that is impedance matching, `Z = √(μ/ε) = 1`, a medium
matched to vacuum barely reflects. Any μ-design has to *break* matching, and
the productive way to do it turns out to be a purely magnetic mirror
(ε=1, μ→∞), which reaches 0.998 of PEC — the same ceiling an electric mirror
reaches, approached from the other side.

## Two things I had to correct in the plan doc

Not edited — another session owns `docs/t1-material-levers-plan.md` — so
both are recorded in the report and in STATE for whoever reconciles.

**The mechanism in §2 is misattributed.** Its table reproduces to four
decimals, all seven published entries, and its verdict ("small μ is a
penalty") is right. But the stated reason — TE gains at O(Δ²) while TM loses
at O(Δ) — is not what happens. At small Δ *both* channels lose, at the same
O(Δ) rate. The doc's `r_TE ≈ (μ−1)/(μ+1)` is the non-retarded limit `κ₁→κ`,
where `r_TE(μ=1) = 0` so any μ is a gain. At the frequencies that dominate a
5 nm Au gap, retardation is not negligible and `r_TE(μ=1) = −0.0127`. Raising
μ moves it *toward zero from below* — |r_TE| falls first, crosses zero near
Δ≈0.05, and only then grows. The whole table follows from one sentence: μ
enters only through `κ₁`, both coefficients decrease in `κ₁`, so raising μ
weakens TM outright and flattens TE toward its sign change.

**And the lever, if there were one, points the other way.** §2 examines only
μ>1 ("the hope is that μ>1 opens the TE channel"). Lowering μ lowers κ₁ and
strengthens *both* channels with no crossover penalty: μ=0.5 buys ×1.80 at
5 nm — an order of magnitude more than the same |1−μ| on the paramagnetic
side — and, unlike μ>1, it also helps at 50 nm where the champion actually
lives. It is unavailable (probably excluded by passivity outright; the
perfect-diamagnet realization is a superconductor, whose Meissner response
lives at ~meV and is absent at 20 eV). Recorded so nobody re-opens the μ
question from the μ>1 side without noticing the sign of interest was the
other one.

Also: break-even is Δ=0.16 at 5 nm and Δ=86.8 at 50 nm, not the doc's single
"Δ ≳ 0.3–0.5" — too pessimistic at 5 nm by 2–3×, wildly optimistic at 50 nm.

## Honesty note I want on the record

**Structured μ≠1 bodies are bounded by nothing proven.** Proposition M1 is
flat-only; for a corrugated magnetic body I have no proof of
`|E/A| ≤ |E_PEC(s_min)|`, because domain monotonicity is exactly what the
magnetic term destroys. The structural argument makes this moot for T1 —
nothing fabricable is microscopically magnetic — but it does not close the
gap in general. The route, if it ever matters, is the T-operator/passivity
bound family (Molesky, Venkataram, Chao & Rodriguez) rather than
Kenneth–Klich monotonicity; those are derived from material loss and are not
obviously μ=1-specific. I have **not** verified they extend to magnetic
media and did not claim it.

Also flagged rather than resolved: whether `μ(iξ) ≥ 1` is strictly required
for passive media. The standard KK argument says yes; diamagnetism (μ(0)<1)
is a known apparent counterexample with a contested resolution. It does not
bite here — M1 holds for any μ>0, and the frequency argument forbids
diamagnetic and paramagnetic response equally — but it is why the μ<1
numbers are written as "if it were allowed."

## What this does for the program

T1-ML priority unchanged: Au/SiO₂ is μ=1, inside G-CA and the ×1.025
envelope, and "hyperbolic metamaterial" imports no μ content — an HMM is an
*electric* anisotropy built from nonmagnetic layers. The reframing from this
morning's review (plumbing + lateral contrast, not magnitude) stands.

Recommendation: **cancel** the plan doc's specified 3-row `Mu(w)` batch
outright rather than deferring it. It was designed to check the [CPU-A] μ
table against SCUFF-EM; that table is now reproduced to four decimals on an
independent implementation, and the physical question it was meant to probe
cannot be posed with palette materials at all. `MATERIAL_BLOCKS` in
`scripts/run_t1_sweep.py` stays `Eps(w)`-only.

The one positive consequence: the μ≠1 void was the last stated gap in the
"material is binding, shape is exhausted" picture — the one place an exotic
route might still have beaten the ceiling. It is now closed for everything
T1 can fabricate, which strengthens the case for spending the coming months
on scale-up (plan §8b) rather than further material search.

## Process

Numerics are **[CPU-A]** per the plan doc's provenance convention —
scratchpad, no container, not SCUFF-EM-verified — but built on the committed
`lifshitz_ref.py` quadrature, validated against it at μ=1 to 0.002% and
against analytic PEC to 0.02%. The brief said commit only the report, which
would normally leave the numbers unreproducible; I inlined the generating
code as an appendix in the report instead and smoke-tested it standalone, so
every number is reproducible from that one file. Deliverable:
`data/research/agent_reports/theorist/2026-08-03-mu-neq1.md` (`5cd12e2`).
