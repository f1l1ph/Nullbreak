---
tags: [diary, surrogate, t1, hybrid-v31, prereg, freeform]
type: diary
date: 2026-07-18
---

# T1-13 — v3.1 prereg re-derivation (while the feasibility batch runs)

Filip picked option (b) for the shape batch. When I went to launch it,
`docker ps` showed a SCUFF container already 13 minutes old: Mike had
launched `scripts/run_feasibility_recommended.py` at 12:37Z — a wrapper
over the T1-12 machinery implementing exactly option (b). I did NOT
launch a duplicate (that's the race the pidfile guards exist for);
instead I armed `feasibility-batch.pid` post-hoc so `container_busy()`
sees the wrapper, and verified its first row: **F1 G-sin dev 0.008%**
(η = 2.217823816618929, exactly the sweep-002 anchor — byte-identical
geometry + deterministic solver = the strongest possible generator
regression). One wrapper caveat noted in the queue: it only WARNs on an
epr-ladder deviation ≥5%, it does not auto-escalate F3–F5 to epr4 —
check at audit time.

## The re-derivation (Filip's ask: the uniform 7% T1 threshold is wrong)

`HybridV31` (surrogate/src/surrogate/hybrid_v3.py), with the v3 rule
policy isolated into four hook methods so the frozen v3 class still
reproduces the sweep-006 benchmark bit-for-bit (`--dry` green, pinned
by tests). Changes, each anchored to a sweep-007 measurement:

1. **R3 tier split.** The cross-gap ratio is material-dependent,
   ordered by coupling strength: corner 25/50 ratio Au 0.730 < Si 0.844
   (+15.7%); hod-1.0 ratio Au 0.899 ≈ Si 0.896 < SiO₂ 0.961 (+7%).
   Same-material transfers keep T1/7% (observed 0.3–4.6%);
   cross-material transfers are T2 with per-band thresholds — 12% at
   hod ≤ 1.0 (obs 0.32%/6.6%), 20% at hod ≥ 1.3 (obs 13.57%). The
   thresholds now follow the measured error structure instead of one
   number pretending universality.
2. **R1b hod-matched mesh lift.** The measured ny8→16 shifts group by
   hod, not lod (×1.020 / ×1.077 / ×1.19–1.30 at hod 1.0/1.3/1.6), so
   a same-material donor at the same hod is a far better lift than the
   R2 bracket midpoint. First live test = the champion's own ny16
   ladder row: R1b says ×1.020 where old-R2 said ×1.127 — the
   measurement discriminates the rules.
3. **R4 for g > 0: lin only** (the 100 nm discriminator: lin 1.8%,
   quad 18.6%), support extended to g ≤ +0.301 but restricted to
   hod ≤ 1.6 — at hod 1.8 the measured η/η_pfa collapses to 0.457, so
   hod_max rows at unmeasured gaps stay in fallback tiers. The
   fraction anchor is recorded, not rule-ified (one point).
4. Forms auto-refit on the 2–7 pool: lin_A 0.150→0.185, quad
   (−0.042, 0.206)→(0.088, 0.098), 6→10 ratio points (the g=−0.699
   10 nm point moves them substantially — worth remembering when
   comparing old form predictions).

## The frozen sweep-008 gate

`data/t1_surrogate/sweep-008-hybrid-prereg.json`, frozen before any
sweep-008 measurement; `--prereg8` refuses to overwrite frozen files.
Three rows, each doing double duty:

- **Au-10nm λ/d=1 h/d=1 ny16**, pred 1.5796 (thr 15%): the new
  champion's G8 mesh ladder AND the first R1b test.
- **Si-10nm λ/d=1 h/d=1 ny8**, pred 1.5639 (thr 12%): the demoted
  cross-material leg at its longest transfer (g=−0.699) in the band
  where it held. If it lands: **E/A −7.65e-5 J/m² = 1.041× the
  champion, u −7646 J/m³** (Si's flat reference at 10 nm is slightly
  stronger than Au's in our Lifshitz models — the champion could fall
  to Si).
- **SiO₂-25nm corner ny16**, pred 8.510 (thr 20%): maps the
  material-dependence that broke v3, with a falsifiable ordering
  hypothesis (η ≥ Si-like 9.129; landing at/below Au-like 7.891 kills
  the coupling-strength ordering, not just the mean).

Gate: every row within its per-leg threshold AND median ≤ 7%; on fail,
the failing leg demotes one tier — "thresholds only ever move to match
measured errors, never to rescue a rule."

Tests: 11 hybrid (5 new), repo fast suite 126 green. eta_ridge.json
gains the 'v3_1' block; production pointer moved to v3.1 (provisional).
Iteration-5 grid assembly waits for the batch decision (one-container
rule + the shape track may claim the next slot).
