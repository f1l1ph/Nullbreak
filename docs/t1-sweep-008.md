---
tags: [foundry, t1, surrogate, data, qc, mesh]
type: analysis
date: 2026-07-31
---

# T1 sweep-008 QC audit (T1-23)

**Dataset:** `data/t1_surrogate/sweep-008.jsonl` — 7 rows, all `status: ok`
(autopilot-dispatched, 2026-07-28 03:00–05:22Z, see TASK_QUEUE T1-09).
This is the first dedicated QC pass on the file; closes the "not yet
audited" flag from T1-09's close-out.

## QC gates (all 7 rows)

- **A1 status:** 7/7 ok. No BUG/QC_FLAG rows.
- **A2 ξ decay:** max `xi_top_frac` 1.263e-5 (SiO2 hod1.6 row) — well
  under the 1e-3 tolerance. Pass, all rows.
- **A4 physics band:** all `eta` ∈ (0.5, 25); no row is at lod≥2 so the
  strict PFA-ceiling gate (sweep-004's "applies at λ/d≥2 only") does not
  fire on any row — recorded as diagnostic only.
- **A5 PEC honesty:** every row's min local gap ≥ 5 nm fab floor, every
  `E/A` far under the PEC bound at that gap (worst case below, still
  >100× headroom). No F3 concern on any row.
- **G8 (in-sweep):** only one row carries a direct ny8→ny16 pairing —
  `Au-10nm-lod1.0-hod1.0-w2-ny16` (`g8_mesh_dev=3.87%`, seeded from the
  sweep-007 ny8 partner) — PASS, comfortably under the 10% tolerance.

## Centerpiece: SiO2-25nm-lod0.5-hod1.6-w2-ny16, η=10.1245

Flagged at close-out against the sweep-005/T1-06 "h/d≥1.6 no-trust zone"
(`data/surrogate/eta_ridge.json` `no_trust`: *"h/d >= 1.6 at ny8: SCUFF
truth mesh-soft (G8 +19-30%); ny16/ny32 rows converged (ladder 7.6%) but
residual ~6-9% low"*). This row runs at ny16, the finer tier — audit
question was whether that makes it trustworthy.

**Finding: no direct G8 pairing exists for this exact geometry.**
Checked every seed sweep (2–7) plus sweep-008 itself for a
`(SiO2, 25nm, lod0.5, hod1.6, ny8)` companion row: none exists. The only
SiO2-25nm rows anywhere are this sweep's own hod0.0/hod1.6 pair (both
ny16) and sweep-007's hod0.0/hod1.0 pair (ny8, doesn't reach hod1.6).
`run_t1_sweep8.py`'s own G8 pairing logic (`eta_by_ny` lookup against
seed sweeps 2–7) confirms this — this row is the *only* one of the 7
with no `g8_mesh_dev`/`g8_pair` field written. Unlike the Au-10nm row,
there was never a matching ny8 measurement to pair against; the "no
ny8 truth exists for this row" situation is structurally different from
"ny8 truth exists and disagrees," which is what the original no-trust
zone actually documents.

**Indirect evidence supporting provisional trust:**
1. Same slope regime as the mesh-ladder-verified corner. `hod/lod =
   1.6/0.5 = 3.2` here, identical ratio to the Au/Si (Au 50nm, Si 50nm)
   corner geometries sweep-005 mesh-ladder-verified (`docs/t1-sweep-005.md`
   headline 1: ny8→ny16→ny32 = 11.502→14.231→15.310, ny16→ny32 dev
   7.58% < 10% — CONVERGED). The controlling parameter for mesh
   difficulty (corrugation slope πh/λ) is set by hod/lod, not by
   absolute gap, so a 25nm/0.5/1.6 point sits in the same difficulty
   class as the 50nm/0.5/1.6 point that's already been ladder-verified.
2. **Material-independence of the mesh-shift was directly tested and
   held.** sweep-005 headline 4: "the material-independent mesh-shift
   hypothesis scored 1.02%" comparing Au and Si at this exact corner.
   That is affirmative evidence (not proof) that the same residual bias
   (~6–9% low at ny16 vs the true ny32 value) transfers to SiO2 rather
   than being Au/Si-specific.
3. **Gap-transfer is a separate, already-measured axis** (sweep-005
   headline 2: η(25nm)/η(50nm) ≈ 0.899 at hod1.0, deepening to ≈0.72 at
   hod1.6 for the SAME material/mesh tier) — that's a physics effect on
   the magnitude of η, not a mesh-convergence effect, and doesn't bear
   on whether ny16 is converged at 25nm.
4. **v3.1 prereg gate C** (`v31_prereg`, this row): predicted
   eta_pred=8.5099, threshold 20%. Measured dev = |10.1245−8.5099|/8.5099
   = **18.97%** — passes, but by only 1.03 percentage points. This is a
   model-prediction gate, not a mesh gate, so it doesn't confirm
   convergence directly, but it does rule out a gross outlier/bug: the
   measurement lands within the pre-registered physical expectation.

**Verdict: PROVISIONAL TRUST, not certified — same class as the run-001
G8-FAIL ruling (`decisions/2026-07-31-t1-23-g8-fail-ruling.md`).**
η=10.1245 is citable as the current best-available estimate for this
geometry with the caveat "ny16, no direct ny8 G8 pairing; by analogy to
the Au/Si hod=1.6/lod=0.5 corner, true value is plausibly ~6-9% higher
(≈10.7-11.0), not lower." It is NOT the same failure mode as the
original no-trust zone (that zone is about ny8 measurements at
h/d≥1.6 being mesh-soft; this row was never measured at ny8, so that
specific finding doesn't apply to it) — but it is also not yet a closed
loop the way the Au-10nm row is.

**Recommended (non-blocking) follow-up:** a retroactive ny8 companion
run at `(SiO2, 25nm, lod0.5, hod1.6)` is cheap (~14 min per the sweep's
own `COST_S[("corr", 8)]=850s` estimate, vs the 3392s this row already
cost at ny16) and would fully close the G8-pairing gap for this row the
next time the container is free. Not urgent — nothing currently depends
on a fully closed-loop number here.

## Other 6 rows

No other row raised a flag: 3 flat baselines (Si-10nm, Au-50nm-ny16,
Au-10nm-ny16 — no eta computed, used as reference points), Si-10nm-hod1.0
(η=1.8433, no G8 pair available — first Si-10nm-corr row ever run, same
"no companion exists" situation as the SiO2 row but at a much shallower,
historically well-behaved hod=1.0, so lower concern), and the two
Au-10nm rows (flat + hod1.0, the latter G8-PASS per above). All 7 rows
are usable as currently logged; only the SiO2 row carries the
provisional-not-certified flag.
