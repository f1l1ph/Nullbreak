---
tags: [t1, foundry, surrogate, propose]
type: diary
date: 2026-07-12
---

# T1-05 — Iteration-2 propose: sweep-005 pre-registered (not launched)

## What happened

Rewrote `scripts/t1_propose.py` for the loop's second iteration: v2 ridge
(v3 gate failed yesterday, v2 stays production) + measured sweep-002/003/004
truth overrides, over the enlarged domain — Au/Si/SiO₂ × gap 25–100 nm ×
λ/d × h/d, dual objective (η and absolute E/A). The min-feature rules are
now *encoded*, not documented: `hod_max(gap) = 2(1 − 5nm/gap)` and
`lod_min(gap) = 10nm/gap`. That algebra killed candidate axis (a) outright:
h/d ≥ 2.0 needs a min local gap ≤ 0 nm — infeasible at every gap. The
deepest feasible groove is 1.8 at 50 nm, 1.9 at 100 nm, both sitting at the
5 nm boundary inside the mesh-soft no-trust zone: no point measuring until
the ladder lands.

## The axis decision (EIG, full numbers in the predictions JSON)

- **PRIMARY — mesh ladder.** The h/d≥1.6 zone holds our measured optimum
  and is untrainable (G8 +23.7%). ny32 at the Au corner + Si ny16 probe
  converts four existing mesh-soft rows into v3 training data. Richardson
  pre-registration: η(ny32) ≈ 15.14, range (14.23, 17.0], gate dev < 10%.
  Si ny16 → 15.40 under a material-independent mesh shift; tests whether
  the Si > Au ranking inversion is physics.
- **SECONDARY — 25 nm gap.** ref(Au, 25 nm) = 5.03× ref(Au, 50 nm). If η
  gap-transfers (unmeasured! every 25 nm row is gap_extrapolation-flagged),
  the *trusted-zone* row (λ/d=0.5, h/d=1.0, measured η=2.480) already beats
  the absolute record: −1.54e-5 vs −1.418e-5 J/m². The boundary row
  (h/d=1.6, min gap exactly 5 nm) projects −5.8e-5 J/m², u ≈ −2334 J/m³ —
  exploratory, double-flagged.
- **TERTIARY — λ/d=0.25 × h/d=1.6 corner pair.** v2 claims +30% over the
  0.5 column; measured h/d=1.0 gradient is only +6.2%. The ny8/ny16 pair
  measures whether the gradient amplifies with depth.
- Sphere–plate excluded — it's T1-07, and the bring-up script already
  exists staged.

## Two self-corrections worth recording

1. **PFA is not a universal ceiling.** I initially pre-registered
   "η(ny32) must not exceed η_PFA=16.98". Wrong: measured η already
   exceeds η_PFA by 7–14% at λ/d ≤ 0.5, h/d = 1.0. PFA binds only in its
   validity regime (λ/d ≥ 4, the G5 gate). Flags now fire only there.
2. **2.650 was a prediction, not a measurement.** The measured η at
   (Au, 50, 0.5, 1.0) is 2.4795 (sweep-002); 2.65 was v2's number. Caught
   while wiring the seeded ladder priors — the measured λ-gradient at
   h/d=1.0 is +6.2% toward small λ, which flips the corner-row framing
   from "gradient-sign test" to "gradient-amplification test".

## Runner

`scripts/run_t1_sweep5.py` reuses the sweep-002/004 machinery. Deltas:
per-tier container timeouts (the mandated ny32 corrugated row projects
3.8–7.5 h — sweep-002's hard-coded 7200 s would kill it), a generalized
consecutive-ny G8 ladder seeded from committed sweeps, same G1/G2/G3
gates and the 25-min cost gate. `--dry-run` (no Docker) validates grid
feasibility, rid uniqueness and seed availability: PASSED, 10 rows,
est ~9.6 h.

QI/F3: static configurations throughout; PEC-at-min-gap structural ratios
all ≪ 1. Sweep NOT launched — that is T1-06.

Commit: 3161c98.
