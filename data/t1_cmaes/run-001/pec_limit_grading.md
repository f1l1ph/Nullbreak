---
tags: [t1, casimir, pfa, prereg-grading]
type: report
date: 2026-08-21
status: final
---

# T1-26 PEC-limit rerun — prereg grading (2026-08-21)

Grades `data/t1_cmaes/run-001/pec_limit.json` (run 2026-08-20T21:28Z →
2026-08-21, flat 371 s + champion 14 684 s ≈ 4.2 h) against the FROZEN
predictions in `docs/t1-pec-limit-prereg.md` (2026-08-02, untouched).

## Raw result

| quantity | value |
|---|---|
| E(flat_pec), ny16 | −0.9033396 (scuff_warnings **0**, legacy path, 384 panels) |
| E(champion_pec), ny16 | −167.22961 (scuff_warnings **187**, corr panels 936 vs 492 est) |
| eta_PEC | **185.124** |
| g_PEC = eta_PEC/eta_pfa | **0.6808** |
| qc_flat_ratio = E_flat,PEC/E_flat,Au | **2.4346** |

## Grades (P4 first — it gates the rest)

| # | frozen prediction | result | grade |
|---|---|---|---|
| P4 | flat ratio 2.813 ±10% ([2.532, 3.094]) | 2.4346 (dev −13.5%) | **FAIL** |
| P1 | g_PEC = 1.70 [1.3, 2.2] | 0.6808 | miss — **VOID per P4** |
| P2 | sign: g_PEC > 1 | 0.6808 < 1 (falsifier direction) | **VOID per P4** |
| P3 | eta_PEC = 462 [354, 598] | 185.1 | miss — **VOID per P4** |

Prereg §2 P4 falsifier, verbatim: "outside → PEC material path is wrong,
discard P1–P3." Prereg §5: "P4 is the detector — if the flat PEC row does
not land at 2.813× the Au flat, stop." **The run is void by its own
pre-registered QC gate.** (The runner lacks the mid-run abort the prereg
described, so the expensive row ran anyway; the numbers above are recorded
for diagnosis only.)

## Red flags beyond P4

1. **scuff_warnings = 187 on the champion row** (flat: 0). The T1-24
   corner-mesh pathology (sliver panels at α=88.7°, r=5.37 nm) is present
   at ny16 in the PEC branch even though the Au ny16 row completed
   cleanly. Prereg §5 named a large count "a red flag on the result even
   if it completes."
2. **Mesh not the estimated one**: actual corrugated panels 936 vs
   `panels_corr_est` 492 (dry-run showed 684 total vs 1128 actual). The
   PEC branch (`OBJECT`/`MESHFILE`) evidently meshes/counts differently
   than the dielectric path the estimate was calibrated on — the "only
   changed variable is the material" premise is not verified.
3. **Reference reproduced**: `rho('Au', 50) = 0.35544 → 1/ρ = 2.8134`
   re-computed today from `t1_closest_approach_bound`/`lifshitz_ref` — the
   frozen 2.813 is not a transcription error. The −13.5% is a genuine
   SCUFF-PEC-path vs Lifshitz-model discrepancy (implied ρ_meas = 0.4107):
   candidates are the Au eps(iξ) model in `lifshitz_ref`, the GL-8
   ξ-quadrature interacting differently with PEC vs Au, or the untested
   PEC `OBJECT` branch of `profile_geo` itself.

## Ruling on the G-PFA gate (the question this run was to settle)

**Do NOT switch `g_pfa_check` to `eta_pfa_material` on this evidence, and
do NOT treat the 2026-07-23 screening attribution as restored either.**
The run cannot adjudicate: P2's sign came back < 1, but the run is void
per P4 and the champion row carries 187 mesh warnings, so the sign cannot
be trusted; conversely nothing here validates the 1.70 diffraction
factor. Note the face value g_PEC = 0.68 sits BETWEEN the two competing
predictions (screening ~0.3–0.5 vs dispersion-decomposition 1.70) — the
prereg's "cannot come back ambiguous" claim assumed a clean P4.

Independent context (T1-27 claw refit): eta ≈ 1.579·eta_pfa_material with
cv 3.3% across 79 Au evals remains the strongest argument FOR the
material-aware reference, but it is a fit-quality argument, not the
pre-registered experimental test. Gate stays as-is pending diagnosis.

## Follow-up (proposed T1-28, CPU-first)

1. Cross-check the flat PEC row against sweep-001's legacy-template PEC
   controls (existing data, no Docker) to localize the 13.5% between
   "SCUFF PEC path" and "lifshitz_ref Au model".
2. Check SCUFF flat-PEC against the analytic PEC plate value in the run's
   own unit convention (fixes ρ ambiguity from the other side).
3. Only then decide whether a corrected P4 reference + smoother-corner
   (larger r_nm) PEC rerun is worth another ~4 h container slot.
