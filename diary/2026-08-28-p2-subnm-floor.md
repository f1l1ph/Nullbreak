---
tags: [diary, t1, n8, n3b, floor, exponent, granularity, f3]
date: 2026-08-28
---

# 2026-08-28 — P2 sub-nm axis: the bound holds, and p_u(s) turns around at 0.47 nm

Task via Mike: extend Q-37's adhesion-ceiling analysis to the full sub-nm gap
axis (0.7 / 0.6 / 0.5 / 0.4 / 0.3 nm; 0.6 and 0.4 new), audit the running
volumetric exponent p_u(s) = −d ln u/d ln s, cross-check against N3b's
"growth dies at 0.4–0.7 nm", and say whether Q-37's verdict survives.
CPU-only, no Docker, 1–2 h.

## Headline

**The verdict survives, and the exponent audit found something real.** The
0.7 nm floor is still granularity-limited, not adhesion-limited; every
sub-0.7 row is still a conditional ceiling; 12.636 orders reproduces
bit-exactly (dev 0.00e+00) against both the Q-37 artifact and the
tunneling-verify pin. Central 12.64 / buildable 15.24 untouched.

The new physics is in **p_u(s)**. It is **not monotone**. It falls from 2.98
at 1.0 nm to a genuine interior minimum of **1.504 at s = 0.469 nm** and then
climbs back to 2.32 at 0.3 nm. One turning point, no sign anomaly, p_u > 0
everywhere — the growth never dies for Ir.

## What the decomposition showed

This is the part I did not expect to be so clean. Because t\* is defined by
du/dt = 0, the envelope theorem makes the local exponent computable at
**fixed t = t\*** — no differentiating the golden-section optimiser. I
verified it directly (re-optimise t\* at s·e^{±0.02}: dev 1.3e−4 at 0.7 nm,
1.7e−4 at 0.4 nm), then split p_u exactly into three terms (residual
7.8e−14):

    p_u = p_E,srm  +  p_F  +  p_cell
          untunneled   tunneling   cell shrink
          growth       drag

- **p_E,srm** is smooth and monotone: 2.417 → 2.250 over 1.0 → 0.3 nm.
- **p_cell** is smooth and monotone: 0.589 → 0.448.
- **p_F is the only non-monotone term**, minimum −1.314 at 0.475 nm — the
  same gap as p_u's minimum, to the grid step.

So the *untunneled* envelope goes as **s^−2.70…−3.01** — the naive s^−3 is
essentially right — and everything else, including Q-37's published s^−1.97
(which I reproduced to 4 d.p.: 1.9681 over 0.7 → 0.5), is the QCM junction
dragging. That reframes Q-37 §1's "deep in the softened (vdW + tunneling)
regime": it is not vdW at all, it is 100 % tunneling.

The mechanism for the turnaround is that F(s) is a sigmoid in ln s. Its
steepest log-log slope is at its inflection (~0.47 nm); below that the
junction saturates, the drag relaxes, and p_u climbs back toward the
untunneled value. **The recovery is a model-scope systematic, not headroom**
— it is the same free-carrier saturation m03-forensics flagged below 0.2 nm,
visibly starting at 0.3–0.4 nm — and it lives entirely inside the
model-diagnostic zone anyway. Labelled as such; no |E| claim derived from it.

## N3b cross-check

Graded at Ir's W = 5.27 eV per the tunneling-verify ruling (N3b §3's
baseline-independence sentence stays **withdrawn**; Au numbers are context
only). The >10 % gate now fires at **7 of 15** points, up from 4 of 9. The
new 0.4/cond_WKB point is the interesting one: **+10.02 %**, and it sits
exactly where N3b's Drude-Au curve *dies* (s\* = 0.38–0.40 nm, exponent
crossing zero between 0.40 and 0.35). On Ir the same variant is still at
F = 0.980 there, and the envelope exponent is +1.68 and **rising**. Ir's
per-area exponent bottoms at ≈ 1.00 near 0.47 nm and never approaches zero.
**N3b's "growth dies at 0.4–0.7 nm" is a Drude-Au statement.** Same
mechanism as before: ε_b(0) = 76 — iridium is hard to short.

## Granularity — 0.4 nm gets 0.3 nm's grading

0.4 nm = **1.47 Ir atomic diameters**, which is N3b §4's own "≈1.4 = not a
continuum gap" line; τ_mid = 8.5e−3 is at the QCM edge; t\* has fallen to
exactly 2.00 ML. **MODEL-DIAGNOSTIC ONLY, same as 0.3 nm. Do not quote
12.198 or 11.948 as achievable.** 0.6 (12.485, +0.151) and 0.5 (12.348,
+0.288) stay conditional ceilings. Naive s^−3 from 0.7 → 0.3 would have
promised +1.104 orders; the corrected value is +0.688.

I also split the grading into two independent axes in the code, because the
old single flag list would have graded the *record* row model-diagnostic on
its 2.35 ML film. Model validity (atomic diameters, τ) and buildability
(ML vs the 3 ML continuity floor) are now separate — the ML flag fires on
0.7 nm too, and that is precisely why buildable is 15.24 and not 12.64.

## Process notes

- First `--subnm` run tripped its own R4 gate at 2.9e−6: I had written the
  identity with an *analytic* p_cell = s/(s+t\*) against *finite-difference*
  p_u. The residual was pure O(h²) truncation, not physics. Fixed by taking
  p_cell with the same central difference (residual → 7.8e−14) and carrying
  the analytic value separately. Good reminder: a gate that mixes estimators
  measures the estimators.
- Kept `S_GRID_NM` and `adhesion_ceiling.json` frozen; `--subnm` writes its
  own artifact. Added pins P7/P8/P9 rather than touching any of the 15
  existing ones — `--check` is 24 gate lines, ~30 s, all dev 0.00e+00 on the
  bit-exact ones.

## Artifacts

Script `scripts/t1_adhesion_ceiling.py` (`--check --subnm --json`, ~35 min);
artifact `data/artifacts/q37/subnm_floor.json`; report
`data/research/agent_reports/theorist/2026-08-29-p2-subnm-floor.md`
(brief-specified filename; work done 2026-08-28). Fast suite 109 passed,
3 deselected. F1–F4 clean: static T = 0 throughout, max worst-rung F =
0.99788 ≤ 1, all 9 rungs suppress at every new gap (P9).
