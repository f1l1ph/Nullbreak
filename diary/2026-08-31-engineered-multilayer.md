# 2026-08-31 — Engineered multilayer, or: a sweep whose job was to fail

Task: does an engineered A/B multilayer, with the effective plasma response
"synthesised" by period and filling fraction, beat bulk iridium at T1 gaps?

The honest framing, and the one I was given: **Q-82 already closed this**
yesterday, and closed it with a bound rather than a search. So this was a
reproduction, not an investigation, and I priced it accordingly — one script,
8 gates, 51 s of CPU, no container.

## Result

1440 candidates × 2 gaps. **Zero above bulk Ir.** Best anywhere:
−0.0000066 orders at 0.7 nm (LOCAL), −0.000145 at 5 nm. Both are
`Ir/Au, N = 3, Λ = 20 nm, f_A = 0.9` — 18 nm of iridium, a 2 nm gold defect,
18 nm more iridium. The optimiser, given a 1440-point design space,
rediscovered "be bulk Ir" and then got as close to it as the grid allowed.
That is the entire physics of the axis in one row, and it is exactly what
Q-82's admittance squeeze says has to happen.

The measured maximum sits *below* Q-82's design-space supremum (+0.00004 /
+0.00014), which is the check that mattered: a sweep that came out above a
proved bound would have been a bug (F3), and the script exits non-zero on
anything above +0.001 orders for precisely that reason. It never fired.

## What was worth the run

**G6.** I gated the script on Q-82's own headline row (Ir/Si 5/5 ×8 on Ir),
and an independently written driver lands on its published digits: −0.0096 at
5 nm, −0.0009 at 0.7 nm. That is the strongest cross-check available to us —
two reports, two code paths, same four decimals. This is the finite-T report's
lesson from yesterday applied one day later: *when a new script re-enters an
old regime, promote the old report's headline number to a gate.* It costs one
assert.

**G7.** The Au-beats-Ir crossing on the imaginary axis comes out at
**0.6033 eV** against the frozen 0.602 — reproduced, not copied. That window
is the only place where mixing *raises* ε_eff (the 0.30 eV row of the ε table
shows ε_eff/ε_Ir = 1.04), and it is therefore the sole source of Q-82's
+1e-4-orders supremum. It buys nothing because both metals are already
near-perfect mirrors down there.

## Two things I corrected instead of asserting

1. **The brief's 1e-6 gate tolerance on the empty-stack identity is
   unmeetable.** `lifshitz_nlayer_E_per_A([])` sits +7.77e-6 from the frozen
   4.129250e-4, and the offset is *stable to 7 significant figures from
   n = 64 through n = 200* — it is quadrature-family bias between the
   multilayer TMM's Gauss–Legendre log substitution and `lifshitz_ref`'s
   log-grid trapezoid, not a model difference. Q-82's own cross-pin of the
   same two paths measured −1.6e-5. I gated at 2e-5, recorded the measured
   number, and quoted every reported order against a **same-machinery**
   Ir reference so the bias cancels rather than propagates. Tightening a
   tolerance the numerics cannot meet would have produced a red gate that
   means nothing.

2. **I nearly repeated Q-82 §5 item 4 — "the substrate is irrelevant
   (2e-5)" — as a general statement.** It is not. It is true for Q-82's
   8-period stacks, and I checked it on mine before writing it down: max
   |Δ orders| between an Ir and an Au substrate is **0.082 at <5 nm of total
   stack**, 0.040 at 5–10 nm, 0.015 at 10–20 nm, 0.0019 at ≥20 nm, and
   9.3e-6 for the winner. The correct statement is "the substrate is screened
   exponentially by the stack above it, and is invisible for every candidate
   that is competitive". Refinement of the record, not a contradiction — but
   I would have got it wrong by quoting a neighbouring report's number without
   checking its scope.

## Housekeeping

Fourth consecutive brief carrying the "4.129e-4 is the 0.7 nm record"
misattribution (Q-80 → Q-81 → Q-82 → here). Pre-corrected in the dispatch this
time, which is the system working; still worth a line, because four
repetitions of an artifact means it lives somewhere upstream that nobody has
fixed. 4.129250e-4 is the **5 nm** Q-9 record; 2.77750e-2 is the 0.7 nm LOCAL
comparator; u\* = 1.4559e7 J/m³ is nonlocal and was not touched by any part of
this work.

Report: `data/research/agent_reports/theorist/2026-08-31-engineered-multilayer.md`.
Script: `scripts/t1_engineered_multilayer.py`.
Artifact: `data/artifacts/engineered_multilayer/`.
