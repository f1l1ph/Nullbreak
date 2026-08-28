---
tags: [diary, t1, casimir, magnetic, ferromagnet, iron, null-result, q-62]
type: diary
date: 2026-08-29
---

# 2026-08-29 — Q-62: the FM-proximity hypothesis dies three separate deaths

Task Q-62 asked whether a ferromagnetic Fe layer next to the Ir spine,
operated near `T_C = 1043 K`, could beat the flat Ir pair at `s = 0.7 nm` by
more than **+0.05 orders**. Pre-registered gate. It did not fire. The answer
is **−0.131 orders** — a 26 % *loss* — and the interesting part is that it
loses for three independent reasons, each of which is worth keeping.

## First, the brief had a physics error and it had to be said out loud

The dispatch said "estimate `ε_eff` for Ir/Fe at `T_C` using published `χ(T)`
data and the Lorentz mixing rule." That routes a **magnetic** susceptibility
into an **electric** permittivity. There is no such route: `χ_mag` lives in
`μ = 1 + χ_mag`, the Lorentz–Lorenz rule homogenises *dielectric*
constituents of a composite, and the `T_C` divergence of `χ` is a `q → 0,
ω → 0` phenomenon while the 0.7 nm Casimir integral has its median at
**7.58 eV**. Nine to eleven decades apart. So the whole `χ(T_C)` story is
already priced by the frozen μ≠1 verdict, and Q-62 only had life through
`ε(iξ)`.

Writing that down first, before any number, is what made the rest of the
report honest rather than a search for a way to make the brief's method work.

## Death 1 — the μ channel, re-anchored and tightened

Two things the frozen 2026-08-03 report did not have:

**An FMR sum-rule bound.** All of a ferromagnet's magnetic spectral weight
sits below `ω_M = γ·4πM_s` (Fe: 60.2 GHz), so `μ(iξ) − 1 ≤ (ω_M/ξ)²` with no
fitted oscillator anywhere: **1.08e−09** at 7.58 eV, **3.12e−12** at 141 eV.
Two orders tighter than the 5 nm number.

**The critical-slowing-down sign argument.** The high-`ξ` tail invariant is
`F·ω₀²`, not `F`. Near `T_C`, `χ ~ F` diverges *and* `ω₀` collapses, at least
as fast. So **approaching `T_C` makes this channel weaker, not stronger** —
the `χ×100` row with slowing comes out *smaller* than the plain FMR row. The
"sweet spot at the transition" intuition is inverted.

And then the experimentalists had already said it. Banishev, Klimchitskaya,
Mostepanenko & Mohideen (PRL 110, 137401 (2013)) actually measured Casimir
between a Ni sphere and a Ni plate, and write: *"As μ(iξ) can be large only
at ξ < 10⁵ − 10⁹ Hz, its entire contribution to the Lifshitz formula is
through the zero Matsubara frequency."* Stricter than our own bound. So I
priced the `n = 0` term too: at 0.7 nm / 300 K it carries **1.6e−04** of the
total, and turning its TE part fully on — more than `μ(0) = ∞` can do — is
worth **+7e−05 orders**. Channel closed with the `T_C` divergence included.

## Death 2 — the geometry tax nobody had priced

This is the one that actually kills it, and it is embarrassingly simple.
**Any FM-proximity effect needs Fe at the gap-facing surface**, and at 0.7 nm
the Casimir integral is a surface probe. So the hypothesis *necessarily*
replaces Ir with Fe at the one place that matters.

The repo had no Fe, so I built one — same recipe already committed for W
(Ordal far-IR + Werner 2009 REELS + Henke), five gates PASS, f-sum closing at
**0.981 of Z=26** (better than Ir's 0.87), cross-checked against Johnson &
Christy 1974 at median ratio 0.948. Then:

```
Ir | Ir  2.7775e-02 J/m^2   2.20 % of PEC
Fe | Fe  2.0093e-02 J/m^2   1.59 % of PEC     -0.1406 orders
```

And the bilayer scan is **monotone decreasing in Fe thickness**. The optimal
Fe thickness is **zero**. Subtask 3 said "design a SCUFF-EM point with
optimized Fe thickness"; the optimizer's answer is *remove the Fe*. Even
0.1 nm of Fe costs 0.015 orders — 30 % of the whole gate budget — before a
single word about magnetism.

Fe's f-sum is *better* than Ir's and it still loses, because Ir's 5d/4f
strength sits in 10–35 eV where the sensitivity peaks (`S = 0.352`) while
Fe's 3d weight sits at 0–8 eV (`S = 0.114`). Where the strength is beats how
much of it there is. Third or fourth sighting of that lesson in this repo.

## Death 3 — a second-moment theorem, and a bug that nearly hid it

The legitimate question was: does the magnetic transition change Fe's
*electronic* structure in the 1–200 eV window? I modelled the Stoner picture
as an f-sum-conserving redistribution of 3d weight and got **+0.0008 orders
for a full 2 eV exchange-splitting collapse**. The reason is a theorem:

> `ε(iξ) − 1 = (2/π)[M₀/ξ² − M₂/ξ⁴ + …]`. The f-sum rule fixes `M₀`. So any
> *redistribution* of weight over a width `a` well below `ξ` changes `ε(iξ)`
> only at relative order `(a/ξ)²` — 1.7 % at `a = 1 eV`, `ξ_med = 7.58 eV`.

That is **the same `(ω₀/ξ)²` structure that killed the μ channel**, now
showing up on the electric side. The Casimir integral at 0.7 nm is a moment
probe, and magnetic ordering conserves exactly the moment it would need to
move. I think this generalises well beyond ferromagnets and I put it in the
report's §10 as the first check for the next "exotic material state" idea —
the analogue of what `√3/2` became for "better tensor match" after P1.

**And the bug.** My first C2 resampled `ε₂(ω ± Δ/2)` on the grid. For a Drude
metal that drags the `ε₂ ~ ω⁻³` far-IR divergence into the window: the f-sum
came out at **×2.67** and C2 reported **+0.19 orders** — which *would have
fired the gate on a pure artefact*. Gates G8 (f-sum conservation, now
`0.0e+00`) and G9 (the `a²·M₀` second-moment law, ratio 0.982) caught it and
the number fell by a factor of 240.

Note the direction: the bug was **favourable to the hypothesis**. That is the
whole reason pre-registered gates exist. Same species as P1's "a caveat
written down but not propagated into the headline is still a bug" and P2's "a
documented trap that still catches the next person is a missing guard" — here
it is *a perturbation claiming to model a redistribution must be tested
against the conservation law it claims to respect, in the code, not the
prose*.

## The temperature dependence is backwards

The brief asked for sensitivity to `|T − T_C|`. Here is the punchline. Any
magnetic contribution to the **diagonal** `ε_xx` must be even in `M`
(time-reversal — the linear term is the off-diagonal MOKE response, which
doesn't enter an unmagnetised Lifshitz calculation). So
`Δε_xx ∝ M(T)² ∝ (1 − T/T_C)^{0.73}`:

| `1 − T/T_C` | fraction of the `T=0` effect |
|---|---|
| 0.1 | 0.186 |
| 0.01 | 0.035 |
| 0.001 | 0.0065 |

**Maximal at `T = 0`, vanishing at `T_C`.** Operating near the Curie point
monotonically destroys the only electric handle the hypothesis has. The thing
that diverges at `T_C` (`χ_mag`) lives in `μ`, priced at `≤7e−05` orders. The
thing that *peaks* at `T_C` (spin-disorder resistivity, `γ ×10`) has the
**wrong sign**: **−0.012 orders**. There is no temperature at which this is
better off than at `T = 0`, and at `T = 0` it is still −0.13.

And Fe doesn't even do the transition the hypothesis needs. Pickel, Schmidt,
Weinelt & Donath (PRL 104, 237204 (2010)): the Fe exchange splitting
*persists to 1.2 T_C*, and *"the spin-integrated linewidth shows no signature
of the magnetic phase transition."* Spin-integrated is exactly what `ε_xx`
sees. There is no discontinuity at `T_C` to exploit.

## Scoreboard, and what I did not do

```
mu channel                 +0.000335
n=0 mu(0) upper bound      +0.000069
eps channel (defensible)   +0.009343
Fe-for-Ir surface swap     -0.140607
best bilayer thickness     +0.000000   (t = 0 -> pure Ir)
------------------------------------
MOST GENEROUS TOTAL        -0.130860   GATE (>+0.05) NOT FIRED
```

To clear the gate the `ε` channel alone would need a **uniform +57.6 %** lift
of `(ε−1)` at every frequency (+15.1 % ignoring the swap). The best
defensible `T_C` number is worth about **+1.2 %** equivalent. Short by one and
a half to two orders in its own currency.

**So I did not design the SCUFF-EM point.** The pre-registered logic said
skip on a null, and spending container time on a configuration whose best case
is 0.18 orders below the gate would be theatre. A clean null is the
deliverable.

Central 12.64 / buildable 15.24 untouched, no frozen doc edited, 294 fast
tests pass. What the repo gains: a tightened μ bound, a priced `n=0` route the
frozen report never quantified, an Fe `ε(iξ)` reference with Fe now measured
at −0.14 orders vs Ir, and a second-moment rule I expect to reuse.
