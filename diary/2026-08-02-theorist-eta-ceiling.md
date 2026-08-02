---
tags: [diary, t1, theorist, bound, pfa, casimir]
type: diary
date: 2026-08-02
---

# 2026-08-02 — Theorist: the η ceiling becomes a theorem, and the PFA
# story turns out to be backwards

CPU-only session, no Docker. run-002 has owned the container since
2026-08-01 (PID 2193811, ~27 h in at write-up, container
`compassionate_wu`) and I did not go near it. Three tasks: close the
`eta_max(s_min, material)` bound the 2026-07-23 Theorist report left as a
sketch, cross-check the g>1 sinusoid rows against Emig et al., and
pre-register (not run) the PEC-limit rerun.

## The bound

I derived the candidate bound and its numerics directly, and dispatched
an Opus `nullbreak-physicist` in parallel for the literature and the
proof chain. That split turned out to matter: I got as far as reducing
the exact-energy statement to a monotonicity-in-permittivity lemma and
had written it up honestly as "not closed, 160/160 empirical support" —
the sub-agent came back with the lemma actually closed, via **Kenneth &
Klich, PRB 78, 014103 (2008), Lemma B.1**. `T⁻¹ = χ⁻¹/ξ² + G₀`, inversion
is operator-antitone, so `χ ≤ χ′ ⇒ T ≤ T′`; then Weyl monotonicity on the
isospectral positive `M` gives `−tr ln(1−M)` monotone. The corrugated
plate is a subset of the half-space at `s_min`, and that half-space *is*
a flat plate at `s_min`. So

    |E/A|_structured(d) ≤ |E/A|_flat,m(s_min)
    eta_max = |E_flat,m(s_min)|/|E_flat,m(d)| = (d/s_min)³ · ρ(s_min)/ρ(d)

We agreed independently on every shared number (ρ_Au(5.146 nm) = 0.0614,
eta_max = 158.35, eta_pfa,mat = 49.72, diffraction 1.700, worst row
82.4%), which is most of why I believe it.

Two literature corrections worth remembering. The Kenneth–Klich *2006*
and Bachas *2007* attraction theorems — the ones an earlier framing
gestured at — require a **mirror-symmetric** pair and genuinely do not
apply to flat-vs-corrugated; the load-bearing result is the *2008* paper,
a different one. And the bound is **void for μ ≠ 1**: after Wick rotation
the magnetic term is a negative operator (this is where Boyer repulsion
comes from), so Step 2 breaks. That caveat lands directly on my own
T1-ML recommendation and I attached it there rather than letting the
recommendation read stronger than it is.

## The number that was wrong

The 2026-07-23 headline `η ≲ (d/s_floor)³ = 1000×` at Au/50 nm is PEC
scaling applied to a real-material problem. Real Au at 5 nm keeps only
**6.0%** of PEC. The corrected ceiling is **168×**, and the champion
(η = 84.541) sits at **50.3%** of it, not 8.5%.

The root cause is a single estimate: that report guessed `ρ_Au ≈ 0.18` at
`s_min ≈ 6 nm`, flagging it as extrapolated below Table B's 10 nm floor.
`lifshitz_ref.py` is CPU-only, so I just computed it — 0.0704 at 6 nm,
0.0614 at 5.146 nm, converged to 5 s.f. and <1% sensitive to
Drude-vs-plasma. The old guess was ~3× high, which is nearly the whole
5.9× error. Closing a flagged extrapolation turned out to be the highest
value-per-minute thing in the session.

Also caught: the brief's "s_min ≈ 5.8 nm" is the **older n=31** champion
(hod 1.7796). The current one is at 5.146 nm. Not pedantry — 5.8 → 5.146
moves eta_max from ~197 to 158.

## Why this matters more than a tighter number

Since `s_min ≥ 5 nm` and `|E_flat|` falls with gap, every family ceiling
collapses to `|E_flat,m(5 nm)|` — **independent of the mean gap d**. So
the achievable *absolute* energy doesn't depend on `d` at all; only the
ratio does. Optimizing η at large `d` is partly optimizing the weakness
of its own denominator. The pipeline already dual-reports absolute |E/A|;
this is the first principled reason why that convention has to stay.

Consequence: shape has **≤1.99×** left at Au/50 nm, material has 33×
(Au is 16.7× below PEC at 5 nm). That's a first-principles argument for
weighting T1-ML over more trapezoid search — with the μ≠1 caveat, which
cuts both ways: the theorem doesn't forbid a magnetic metamaterial, but
it also offers it no protection.

## The PFA story is backwards

Building the pre-registration, I went to compute what the PEC rerun would
actually distinguish, and the decomposition fell out: `eta_pfa` uses PEC
`d³/(d−z)³` scaling while η is normalised to a **real-material** flat
baseline, so `g = η/eta_pfa` multiplies two unrelated things. Introducing
the material-aware PFA (Emig Eq. 24 with the same material's flat
Lifshitz energy) factors it exactly — champion: dispersion **0.183**,
diffraction **1.700**.

So the champion is **+70% above** PFA, not 69% below it. Across the 22
canonical sinusoid rows with an `eta_pfa`, the diffraction factor exceeds
1 in **19/22** (median 1.55) — and it is *largest* for the deep grooves
the 2026-07-23 report called most screened. The "deep-groove screening"
narrative in our docs is mostly a PEC denominator.

Sharpest single diagnostic: `eta_pfa = 271.92` at the champion **exceeds
the proven ceiling of 158.35**. A reference that violates a theorem is
not a valid reference.

I deliberately did *not* rewrite the docs on the strength of an
arithmetic reinterpretation of an approximation. It went into the
pre-registration as a frozen **sign** prediction (`g_PEC > 1`, 1.70
[1.3, 2.2]) with the competing reading (~0.3–0.5) explicitly named as the
falsifier. The two are ~5× apart, so the run can't come back ambiguous.

## Emig

Convention pinned: their `x = H/λ` with H the *mean* separation, so
`kH = 2π/lod` — the prior report's "kd ≳ 1" rule of thumb is
quantitatively right, exact crossing `kH = 0.886`. Sign and trend match
our data. But at our amplitudes (`a/λ` up to 3.2) the second-order
formula over-predicts 2.5–6×, and extrapolating it produces η values that
**violate the Task-1 bound** in two rows. That's a clean out-of-regime
proof rather than a judgement call, and a nice demonstration that the new
bound has teeth as a referee.

Substantive correction: the "g>1 only for lod ≲ 0.5" pattern is ordered
by **amplitude**, not period (every g>1 row has hod ≤ 1.0; every hod ≥ 1.3
row has g ≤ 0.98). Our small-hod rows just happen to cluster at small
lod. This undermines **design rule 1** of the 2026-07-23 report; rules
2–4 are untouched.

## Housekeeping

The sub-agent had committed `scripts/t1_closest_approach_bound.py`
(6843fd6) covering the same ground as my own `t1_eta_max_bound.py`. Two
scripts computing one bound is how a repo rots, so I merged them into its
version (better physics name, already committed), ported my CMA-ES
coverage and absolute-ceiling table in, and deleted mine. The G-CA gate
now spans **166 measured rows** (61 canonical + 105 CMA-ES evals),
0 above the ceiling, worst 82.4%. Recommended it as standing CI: a row
above `eta_max` is a solver bug, the static analogue of the F3
convention.

`data/research/` was gitignored (`data/*`), so the 2026-07-23 reports had
never been committed at all. Rather than a one-off `git add -f` that a
future session would find inexplicable, I added a `!data/research/`
negation with the same rationale the neighbouring negations use — small
markdown, cited by `docs/`, and these reports supersede each other so
history matters. That brought both prior reports under version control
alongside mine.

Full fast suite 200 passed. Commit `1d2e781`. Diary index had no
`## 2026-08` section and the 2026-08-01 entry was never indexed —
fixed both.

## Left undone, flagged

The P1 c-law fit (`η = 1.816·η_pfa^0.661`, `docs/p1-c-law-grade.md`)
almost certainly has the material factor baked into its sub-linear
exponent — it is fitted against the PEC-scaled `eta_pfa`. I did not
re-fit it; it wants `eta_pfa_material` and its own task. Same for the
"PFA breakdown" language scattered through `docs/`, which should not be
rewritten until the PEC run rules on the sign prediction.
