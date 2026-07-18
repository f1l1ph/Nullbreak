---
tags: [foundry, t1, surrogate, data, qc, mesh, hybrid-v3]
type: analysis
date: 2026-07-18
---

# T1 sweep-007: hybrid-v3 confirmation gate + push rows (T1-10a audit)

**Dataset:** `data/t1_surrogate/sweep-007.jsonl` — 12 rows (5 flats, 7
corrugated), **12/12 `ok`, zero QC flags**. Launched 2026-07-17 (setsid,
PID 975023), `SWEEP-007 COMPLETE` in log; ~6.1 h wall vs ~6.8 h
estimate. Gate report: `data/t1_surrogate/sweep-007-scoring.json`
(regenerate: `python scripts/score_sweep007.py`). Predictions were
frozen BEFORE measurement: gate values 2026-07-15 in
`sweep-007-hybrid-prereg.json`, full row set 2026-07-17 in
`sweep-007-predictions.json`.

## Headline results

1. **NEW CHAMPION on both axes (internal-only, as always): the 10 nm
   double-boundary row landed.** (Au, 10 nm, λ/d=1.0, h/d=1.0, ny8):
   η=1.548, **E/A=−7.346e-5 J/m² = 1.141× the sweep-006 champion =
   59.6× the S2 target row; u=−7346 J/m³ = 2.85× champion**. This is
   the deepest-gap feasible corrugated point in the whole domain
   (hod_max(10)=1.0 AND lod_min(10)=1.0 — both C1/C2 boundaries at
   once). Prediction err 11.2% (pred 1.722, true 1.548) — within its
   pre-registered T2-wide 15% band, and the miss direction (measured
   BELOW the gap-form extrapolation at g=−0.70, 2.3× beyond fitted
   support) is itself a v3.1 data point. Caveats: ny8 tier (slope
   π·h/λ=3.14 → trusted by the standing slope rule, but no ladder pair
   exists at 10 nm yet); min local gap exactly 5.0 nm; PEC-at-min-gap
   ratio 0.026 — no A5 concern.
2. **The hybrid-v3 confirmation gate FAILED on its T1 row — by its own
   frozen rule.** Si-25 corner (T1, ≤7%): pred 11.349, true 13.132,
   **err 13.57% → FAIL**. Frozen consequence applies:
   **R3-gap-ratio's material-transfer leg demoted to T2, v3 stays
   provisional, prereg re-derived next iteration.** Diagnosis: the
   50→25 nm corner gap-ratio is **material-dependent** — Si's implied
   ratio is 0.844 vs the Au-derived 0.730 the rule used (+15.7%).
   SiO₂ (weakest coupler) passed at 6.6%, so the break is specific to
   strong coupling × corner, not universal. Note the miss direction:
   Si UNDER-predicted — the physics is better than the model said.
3. **Gate aggregate: median 5.62% ≤ 6% ✓, max 13.57% ≤ 15% ✓, but the
   T1 per-row test decides** (that is what pre-registration is for —
   the aggregate would have flattered the model).
4. **Si-25 corner is the new #2 row and beats the old champion:**
   η=13.132, E/A=−6.968e-5 J/m² (1.082× old champion, 56.5× S2),
   u=−2787 J/m³. The champion's material swap paid off exactly as the
   physics (Si > Au at corners) kept hinting.
5. **Both no-trust discriminators resolved, defining v3.1 rules:**
   - **g>0 (100 nm):** η=16.512. Winner: **gap-form lin** extrapolation
     (16.814, err 1.8%) vs flat-transfer (14.966, 9.4%) and quad
     (19.584, 18.6%). The lin gap-form extends above the fitted support.
   - **h→hod_max (h/d=1.8):** η=40.800 — inside the pre-registered
     interval [27.9, 89.3], on the floor side. Winner: const-log-slope
     floor (27.9, err 31.6%) over PFA-fraction transfer (80.5, 97%).
     The measured PFA fraction **collapses** approaching the min-gap
     floor: η/η_pfa = 0.457 at h/d=1.8 vs 0.902 at 1.6 (trend
     1.07→0.98→0.90→0.457). E/A=−5.03e-5 J/m² — does NOT take the
     record (the prereg "ceiling would take the record" scenario did
     not materialize).
6. **The L1 lin-vs-quad mesh confound is settled:** Au-25 h/d=1.3 ny16
   landed 4.128 vs the R2 bracket-midpoint 4.320 (4.65%); G8 ny8→ny16
   dev 7.7% < 10% — converged, no flag.

## QC (all gates green)

| Gate | Result |
|---|---|
| A1 status | 12/12 ok, 0 BUG, 0 QC_FLAG |
| A2 ξ decay | all top-node fractions ≤ 1e-5 (tol 1e-3) |
| A3 G1 band | all η inside PFA-anchored bands (hod1.8 row: 40.8 < 116) |
| A4 η vs PFA | all η > 1; no λ/d≥2 rows in grid |
| A5 PEC bound | worst ratio 0.026 (10 nm row) ≪ 1 |
| G8 ladder | one pair (Au-25 hod1.3): 7.7% < 10% |
| Cost gate | mean ny8 corr 13.2 min < 25 |
| QI/F3 | static configurations — no Ford–Roman sampling-time bound applies; A5 checked per row |

Wall-time note for the free-form track: measured ny16 corrugated rows
ran 2910–3598 s (est 3700–4500) and ny16 flats 767–825 s — the N²
panel-scaling model used in the T1-12 cost projections is ~10%
conservative at this tier (see docs/t1-cost-review-advisory.md).

## Prediction scoring trajectory

sweep-004 17.8%/60% → sweep-005 11.7%/24.1% → sweep-006 3.03%/9.76% →
**sweep-007 median 6.59% / max 13.57%** (n=5 thresholded). The
regression from sweep-006 is concentrated in exactly the two rows that
probed beyond measured support (material-transfer at the corner,
gap-form at g=−0.70) — the interpolating rules (R2 midpoint 4.65%, R4
gap-form 0.42%) stayed sharp. The loop is measuring its own trust
boundary, which is the design intent of tiered predictions.

## Consequences queued (iteration 5)

1. v3 stays **provisional**; demote R3's material-transfer leg to T2;
   re-derive the prereg with the two new rules (lin gap-form for g>0;
   floor-anchored h→hod_max with the measured 0.457 fraction).
2. The new champion coordinate (Au, 10 nm) has no mesh ladder — an
   ny16 pair at 10 nm is the obvious G8 row next sweep.
3. Champion swap propagates to the feasibility-batch context: the
   shape-lever batch (T1-12) still runs at (Au, 50 nm, λ/d=1) — the
   λ/d=1 lever question is unchanged, but a 10 nm-gap shape probe
   (λ=10 nm period is BELOW the C2 floor for trapezoids: f·λ ≥ 10 nm
   forces f→1) is geometrically impossible — the shape track stays at
   ≥25 nm gaps by construction.
4. Si-25 corner (η=13.13) suggests Si-10nm λ/d=1 h/d=1.0 as a
   candidate champion-beater (Si > Au held at every overlap) — needs
   the demoted material rule re-derived first.

QI/F3 statement: all rows are static Casimir configurations; no
Ford–Roman bound applies; nothing here is a claim of transportable
negative energy. Internal-only until independently validated.
