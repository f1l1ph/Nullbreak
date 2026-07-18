## Queue (T1 search loop, per ADR-003 + Blueprint 20/40)

### Task T1-10 — Run sweep-007 (the hybrid v3 confirmation gate) [STATUS: DONE]
Complete 2026-07-18 (~6.1 h wall). 12/12 rows ok, zero QC flags. Container is FREE.

### Task T1-10a — Sweep-007 audit + prereg scoring + v3 confirmation [STATUS: DONE]
Done 2026-07-18. scripts/score_sweep007.py → sweep-007-scoring.json; report docs/t1-sweep-007.md.
- QC: A1-A5 + G8 + cost gate ALL GREEN (12/12 ok; G8 pair 7.7%; ny8 corr mean 13.2 min).
- Scoring (n=5 thresholded): median 6.59% / max 13.57%.
- **v3 gate: T1 FAIL** — Si-25 corner err 13.57% > 7% (per frozen rule: R3 material-transfer
  leg demoted to T2, v3 stays PROVISIONAL, prereg to re-derive). SiO₂ T1 passed 6.6%;
  T2 rows 4.65% / 0.42%; aggregate median 5.62% ≤ 6% but the per-row T1 test decides.
- **NEW CHAMPION: Au-10nm λ/d=1 h/d=1 ny8 — E/A −7.346e-5 J/m² (1.141×, 59.6× S2),
  u −7346 J/m³ (2.85×).** #2: Si-25 corner η=13.13, E/A −6.968e-5 (also beats old champion).
- Discriminators: g>0 → gap-form LIN wins (1.8%); h/d=1.8 → η=40.80 in [27.9,89.3],
  floor-side; PFA fraction collapses to 0.457 at the min-gap floor. No E/A record from it.

### Task T1-13 — Iteration 5 propose (after v3 prereg re-derivation) [STATUS: PENDING]
Inputs queued by the T1-10a audit (docs/t1-sweep-007.md §Consequences): demote R3 material
leg to T2; adopt lin gap-form for g>0 and floor-anchored h→hod_max (fraction 0.457);
G8 ladder pair at the new 10 nm champion (ny16); candidate row Si-10nm λ/d=1 h/d=1.0.
Do NOT dispatch Docker until the T1-12a batch decision is made (one-container rule).

### Task T1-11 — Level-set / free-form geometry infrastructure (Blueprint 40, Phase 2) [STATUS: DONE]
Done 2026-07-17 (design-only, zero Docker, parallel to sweep-007).
docs/t1-levelset-design.md. See T1-12 for implementation.

### Task T1-12 — Implement profile mesher + feasibility batch runner + CMA-ES loop [STATUS: DONE]
Done 2026-07-17 (CPU-only, zero Docker, parallel to sweep-007). 34 new tests, fast suite 121 green.
Delivered: foundry/src/foundry/profile_mesh.py (sinusoid byte-identical to legacy generator;
trapezoid/sawtooth/Fourier; adaptive corner meshing; η_pfa; G-sin/G-PFA/G9 gates; 640-panel cap),
scripts/run_feasibility_batch.py (F1-F5 + optional F5m mirror; prereg FROZEN in
feasibility-batch-prereg.json; decision rule in decide(); refuses to run without --go or while
a sweep pidfile is live), scripts/t1_cmaes.py (pop-8 CMA-ES, conditional bounds squashing,
JSONL cache resume, --verify-winner G8 ladder incl. its own ny16 flat).
COST REVISION (honest mesher estimates vs design): batch ~7.8 h not ~1.4 h; 60-eval CMA
~118 h not ~16 h (corner-resolved trapezoids ≈ 460-500 panels/row). Knobs: ny, elems_per_r.

### Task T1-12a — Physicist review of free-form cost revision [STATUS: REVIEWED — awaiting Filip]
Advisory written 2026-07-18: **docs/t1-cost-review-advisory.md** (costs re-calibrated ×0.89
against measured sweep-007 ny16 walls). Options on the table:
- (a) accept: batch ~5.9 h (epr=4 everywhere; +F5m mirror ~7.0 h); 60-eval CMA ~3.8 d.
- (b) RECOMMENDED: elems_per_r=2 for trapezoid/sawtooth rows + one F2 repeat at epr=4
  (an epr-ladder that MEASURES corner-mesh error) → batch ~4.6 h; CMA ~2.0 d;
  winner G8-verified at ny16 AND epr=4. Fallback: 40 evals ≈ 31 h.
- (c) trim to F1/F2/F4 at epr=4 → ~3.3 h; loses F3 duty-gradient + F5/G9 check.
η_pfa prereg is resolution-independent — stays frozen and valid under every option.
Mechanics ready: run_one_profile(..., elems_per_r=...) threaded; sweep-007 done, container
FREE. On Filip's pick + go: python scripts/run_feasibility_batch.py --go [--with-g9].
Decision output → feasibility-decision.json (LAUNCH_L1a / PROBE_L2 / INCONCLUSIVE).
