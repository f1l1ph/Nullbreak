---
tags: [diary, t1, casimir, finite-temperature, matsubara]
type: diary
date: 2026-08-26
---

# 2026-08-26 — finite-temperature Lifshitz: T = 300 K does not move the T1 floor

CPU-only, no Docker, no solver container. ~35 min of compute on one core.

## What was asked

Extend `scripts/lifshitz_ref.py` with a finite-T Lifshitz free energy via the
Matsubara sum, then quantify the thermal correction to the T1 floor
quantities (flat bulk-Ir pair, N8 stack per-period E_add) at s = 0.7, 1, 5 nm.

## What was found

`|F(300 K)|/|F(0)|` = 1.0000028 / 1.0000026 / 0.9999886 (flat pair at
0.7/1/5 nm) and 1.0000295 / 1.0000320 / 1.0000417 (bare stack, t = 0.5201 /
0.700 / 2.985 nm). In the currency of the record that is **1.2e-6 to 1.8e-5
orders** — four orders of magnitude below the narrowest systematic already
carried (±0.11 orders reflection plane). The 12.636-order floor becomes
12.63599. Room temperature is closed as a T1 question.

Report: `data/research/agent_reports/theorist/2026-08-26-finite-temp-lifshitz.md`.

## The three things that were nearly wrong

**1. The T = 0 baseline.** The finite-T Matsubara sum *is* the trapezoidal
rule for the T = 0 integral with step ξ₁. The effect is 1e-5; the committed
T = 0 routines use different quadratures and disagree with the Matsubara
pipeline by 6–8e-6 — the same size as the signal. Differencing them would
have produced a confident, meaningless number. Fix: `sub` divides the
Matsubara step, and the T = 0 baseline is the Richardson limit of the same
pipeline (sub = 1..16, observed order p = 1.89–2.01, residual 1e-8). Every
quadrature error is then common to numerator and denominator. The committed
routines survive as cross-checks, not as the denominator.

**2. `ε k₀² → 0` at n = 0 is model-specific.** The obvious n = 0 implementation
— set k₀ = 0 everywhere — is right for Drude and for dielectrics and silently
wrong for the plasma model, where ε ~ w_p²/ξ² keeps ε k₀² → w_p²/c² finite and
the n = 0 TE reflection alive. That *is* the Drude/plasma split. Evaluating
that one product at a probe ξ makes the limit correct for all three at once;
a test pins it.

**3. `ε = 1e8` is not an ideal metal at nm gaps.** Its TE reflection only
switches on above ξ ≈ ck/√ε, a feature narrower than ξ₁ that the Matsubara sum
under-resolves — it reports a 6.4e-4 thermal deviation at 5 nm, three orders
too big. Replaced with the exact ideal-metal free energy (κ integral and n sum
both done analytically; hits PEC at T → 0 to 1e-11 and the classical limit to
1e-16, ~10³ terms at any T). Related: the task's classical pin
−ζ(3)k_BT/(16πd²) is the **TM-only** limit and is correct for the ε = 1e8
dielectric it specifies; a true ideal metal is exactly twice that.

## The result that looked like a bug and was not

Several ratios exceed 1: at 300 K |F| is *slightly larger* than at T = 0.
Per the task's F3 instruction this was treated as a bug first. It survives:
the shift equals the Euler–Maclaurin defect `ΔF = −(ħξ₁²/48π²) I′(0)`,
reproduced from `I′(0)` alone to 3–6 % at 0.7/1 nm; `I′(0)` is a competition
between a positive TM term ∝ 1/s² and a **gap-independent** negative TE term
(the Drude TE turn-on, −0.5824/−0.5853/−0.5855 across a factor 7 in gap), so
the flat-pair sign flips between 2.5 and 3.0 nm. It is invariant under every
knob tested (k-grid lower cutoff 1e4→1e2, 400→800 points, ξ cutoff ×2,
M = 12/24, n_κ = 32/96 — all ≤6e-8 in ratio), and the internal energy U flips
the sign back. Reported as physics with a mechanism, not as a lever.

Also killed one wrong assumption of my own: I first asserted the stack T-ratio
is t-independent and made it a pin. It failed. It is not — a thinner Ir film
loses TM reflectivity with ξ faster than a half-space (while staying a perfect
screen exactly at ξ = 0, which is why the stack's n = 0 term equals
−ζ(3)/(4s²) for any t). The pin was rewritten as the t → ∞ limit, which
reproduces the flat-pair ratio to 2.0e-7, and the t-dependence is reported as
a systematic with t quoted per row.

## Shipped

* `scripts/lifshitz_ref.py` — `lifshitz_E_per_A_T`, `lifshitz_E_per_A_T0_matsubara`,
  `_flat_I`, `_richardson`, `matsubara_spacing`, `thermal_wavelength`
  (the commit also carries the pre-existing uncommitted Q-9 Ir block, which
  matches the record).
* `scripts/t1_finite_temp.py` — stack Matsubara TMM, exact ideal-metal closed
  form, plasma variant, 26-gate battery, table, scans, plots, `--replot`.
* `foundry/tests/test_finite_temp_lifshitz.py` — 11 fast pins (~12 s).
* `data/artifacts/t1_finite_temp/` — JSON + 2 plots.

F1–F4 clean. Fast suite for the touched modules: 51 passed + 11 new.
