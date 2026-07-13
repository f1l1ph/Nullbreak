---
tags: [foundry, t1, surrogate, data, qc, mesh]
type: analysis
date: 2026-07-13
---

# T1 sweep-005: mesh ladder + 25 nm gap + λ/d=0.25 corner (T1-06 audit)

**Dataset:** `data/t1_surrogate/sweep-005.jsonl` — 10 rows (4 flats, 6
corrugated), 8 `ok` + 2 `QC_FLAG` (both benign, see below). Launched
2026-07-12 10:21 UTC (setsid, PID 529930), `SWEEP-005 COMPLETE`
2026-07-12 ~17:20 UTC; ~7 h wall vs 9.6 h estimate. Gate report:
`data/t1_surrogate/sweep-005-scoring.json` (regenerate:
`python scripts/score_sweep005.py`).

## Headline results

1. **Mesh ladder CONVERGED — h/d=1.6 zone UNLOCKED.** At the corner
   (Au, 50 nm, λ/d=0.5, h/d=1.6): η(ny8)=11.502 → η(ny16)=14.231 →
   **η(ny32)=15.310**; ny16→ny32 dev **7.58% < 10% gate**. The
   pre-registered Richardson p=2 estimate (15.14, interval (14.23, 17.0])
   landed **1.11%** off. Ladder ratio r≈0.40 ⇒ ny16 values carry ~6–9%
   residual softness (biased LOW — conservative for enhancement floors);
   ny8 at slope πh/λ ≳ 8 stays untrainable.
2. **Gap-transfer FAILED (the interesting way): η is gap-dependent.**
   Pre-registered hypothesis η(25nm)=η(50nm)=2.480 within ~10% at the
   trusted point (Au, λ/d=0.5, h/d=1.0): measured **η(25nm)=2.229 =
   0.899×** — at the edge of the band, and the ny8 h/d=1.6 pair shows
   0.720×, so the deviation GROWS with depth. v2 has no gap feature;
   below 50 nm it now has a measured, depth-coupled error.
3. **New absolute record (internal-only):** (Au, 25 nm, λ/d=0.5,
   h/d=1.6, ny8): η=8.278, **E/A=−5.13e-5 J/m², u=−2054 J/m³** at min
   local gap exactly 5.0 nm — **41.7× the S2 target row** (−1.233e-6,
   real Au flat @50 nm). This is a mesh-soft FLOOR (ny8 at slope 10.1;
   true value est. ~+24% deeper). PEC-at-min-gap ratio 0.0148 — two
   orders of headroom, no A5/F3 concern.
4. **Si > Au ranking at the corner is REAL (mesh-converged):** Si ny16
   15.556 > Au ny16 14.231 — the sweep-004 "material ranking inverted"
   observation survives mesh convergence; the material-independent
   mesh-shift hypothesis scored 1.02%.

## QC gates

- **A1 status:** 8 ok, 2 QC_FLAG, 0 BUG.
- **A2 ξ decay:** max xi_top_frac 4.0e-6 (tol 1e-3). Pass.
- **A3 (G8 ladder):** 7.58% < 10% — PASS/UNLOCKED (headline 1).
- **A4 physics band:** all η ∈ (0.5, 25); corner rows at 0.92–0.95× the
  PFA reference (no λ/d≥4 rows, so no strict-PFA gate applies).
- **A5 PEC honesty bound:** every row ≪ PEC at min local gap (worst
  ratio 0.0148). **QI/F3:** static configurations — no Ford–Roman
  sampling-time bound; no anomalies.

## The 2 QC_FLAG rows — investigated, benign, usable

`Au-50nm-lod0.25-hod1.6-w2-ny16` (η=16.131, G8 dev +19.1% vs own ny8)
and `Si-50nm-lod0.5-hod1.6-w2-ny16` (η=15.556, +25.0% vs sweep-004 ny8).

Finding: **the G8 flag lands on the finer row but indicts the ny8
partner.** The runner flags whichever row completes a ≥10%-deviating
ny pair; both deviations are the EXPECTED soft→converged transition
(pre-registered for the Au pair: "expect mesh shift ≥ the +23.7% seen
at slope 10"). Both rows pass every other axis: ξ decay 3.8–4.0e-6,
η below the PFA reference (0.95×/0.92×), negative energy, wall times
(~3600 s) in the ny16 band, deviation direction matches known ny8
under-resolution. **Verdict: no re-run needed; these are the
best-available truth at their geometries** (residual ~6–9% low per the
ladder ratio). They now train (v3 pool) and score. `score_sweep005.py`
was fixed to treat G8-pair flags as benign (see Fixes); the sweep-006
runner annotates such rows `g8_expected_transition` at write time.

## Pre-registered prediction scoring (n=6)

| row | ny | pred | true | err | what it tested |
|---|---|---|---|---|---|
| Au 25nm 0.5/1.0 | 8 | 2.651 | 2.229 | 18.9% | gap transfer (v2, gap-blind) |
| Au 25nm 0.5/1.6 | 8 | 9.407 | 8.278 | 13.6% | v2 deep extrap + gap |
| Au 50nm 0.25/1.6 | 8 | 12.237 | 13.549 | 9.7% | λ/d=0.25 gradient (v2) |
| Au 50nm 0.25/1.6 | 16 | 12.237 | 16.131 | 24.1% | same, vs converged truth |
| Si 50nm 0.5/1.6 | 16 | 15.398 | 15.556 | **1.0%** | mesh-shift transfer |
| Au 50nm 0.5/1.6 | 32 | 15.140 | 15.310 | **1.1%** | Richardson p=2 |

Median 11.7%, max 24.1%. Structure: **mechanistic hypotheses (mesh-shift
transfer, Richardson) score ~1%; the gap-blind v2 scores 10–24%.** The
λ/d=0.25 gradient is real but ~HALF of v2's +30% claim: measured +17.8%
(ny8) / +13.4% (ny16) over the λ/d=0.5 corner.

## v3 retrain, attempt 2 (2026-07-13): gate FAILED — v2 kept

Pool: 39 corrugated rows (sweeps 2+3+4+5; finest ny per geometry;
QC_FLAG-G8 rows accepted; 3 ny8-only h/d=1.6 geometries excluded as
mesh-soft: Au-25nm, Au-lod1, SiO₂). New feature candidates: cubic h/d
(now justified — converged h/d=1.6 targets exist) and gap terms g·h,
g·h², hinge min(g,0)·h with g=log10(gap/50nm) (bare g excluded: η(h=0)=1
at every gap). Machinery check: `--dry` reproduces v2's 2.22%/15.65%.

Best form `v2+h3+gmh`: **LOO median 4.05% / max 32.9% vs gate
≤2.22%/≤16% → no ship.** The failure is a DATA gap, not a form gap:
worst LOO rows are Si corner 32.9%, SiO₂ diffraction point 25.3%, Au
λ/d=0.25 corner 23.8% — with 3 mesh-converged h/d=1.6 rows across 3
materials and ONE trusted 25 nm row, leave-one-out at those rows is a
leave-out-the-only-example extrapolation test. `eta_ridge.json` keeps
v2 byte-identical + updated `no_trust` zones + `v3_attempt_2026-07-13`.

**Data needed to unblock v3** (= sweep-006, pre-registered in
`data/t1_surrogate/sweep-006-predictions.json`): ≥4 trusted 25 nm rows
spanning h/d (gap feature), ≥2 mesh-converged h/d=1.6 rows per material
(LOO becomes interpolation), 1 converged λ/d=0.25 row outside the
corner. 11 rows, est ~5.5–5.9 h, no ny32.

## Fixes made during this audit (honest ledger)

1. `score_sweep005.py` excluded QC_FLAG rows from scoring/A4/A5 —
   contradicting the flag investigation; the Si 1.0% pre-registration
   hit was missing and the ny16 corner prediction silently scored
   against ny8 truth (duplicated row, `eta_true=13.549` twice).
   Fixed: G8-benign classification, ny-aware matching, real `run_id`s;
   scoring JSON regenerated (median 9.7%→11.7% over n=5→6 — the OLD
   number was flattered by the dup + the missing 24.1% row).
2. `run_t1_sweep5.py` imported `SWEEP5_GRID` from `t1_propose.py`,
   which iteration 3 rewrites — grid inlined (frozen) into the runner;
   both dry-runs re-validated.
3. T1-07 note: `run_t1_sphereplate.py` was UNTRACKED (never committed)
   despite T1-07 marked DONE; committed now. Its `--row MAT` dielectric
   stage is documented in the docstring but NOT implemented — only
   `--budget`/`--timing-probe`/`--pec-anchor` exist.
