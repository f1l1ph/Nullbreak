---
tags: [t1, simulationist, casimir, scuff, qc]
type: report
date: 2026-08-25
task: Q-19 / T1-28
status: final
---

# T1-28: the T1-26 PEC −13.5% localized — strip-lattice geometry convention

**Verdict: geometry convention, not a SCUFF PEC-path bug.**
`run_t1_sweep2.scuffgeo()` declares only ONE lattice vector (`VECTOR lx 0.0`),
so every sweep-2+ row — including both T1-26 flat rows — models plates
**periodic in x but a FINITE, free-edged strip of width W = nwave·λ = 2d in
y**. sweep-001's legacy template declares TWO vectors (fully periodic) and its
PEC controls hit analytic to +2.7%. At d/W = 0.5 the strip's edge deficit is
large and material-dependent — that differential is the entire P4 miss.
All CPU-only; no container used.

## 1. Evidence chain

**(a) sweep-001 legacy PEC controls are clean and scale-invariant.**
`PEC-10nm` and `PEC-500nm` (`data/t1_surrogate/sweep-001.jsonl`, `control:
true`): rel_err vs analytic **+2.714% / +2.715%** — identical to 4 digits
across a 50× gap change → deterministic, scale-invariant systematic, not mesh
noise. My 2D-lattice Clenshaw-Curtis model (below) predicts **+3.4%** for
their BZI-9 protocol; residual mesh term ≈ −0.7%. The PEC path through a
2D-periodic geometry is fine.

**(b) unit-converting the T1-26 rows splits the miss unevenly.**
`energy_cell` is in ħc/μm per cell (validated against sweep-001's recorded
J/m² columns; T1-26 cell = lx × nwave·λ = 0.1 × 0.1 μm):
SCUFF-PEC/analytic = **0.8237** (−17.6%); SCUFF-Au/Lifshitz = **0.9519**
(−4.8%). Their ratio 0.8654 = 2.4346/2.8134 exactly — the P4 miss lives
mostly in the PEC row.

**(c) ξ-quadrature (GL-8, MIN-GAP cutoff): innocent.**
Applied to the exact flat-plate integrand (`scripts/t1_pec_quadrature_check.py`,
dense ref reproduces analytic PEC to 1.0000 and ρ_Au = 0.35547 vs the frozen
0.35544): GL-8 PEC 1.0003, Au 1.0051, PEC/Au ratio −0.5%. n_xi = 8 vs
sweep-001's 10 explains nothing.

**(d) the lattice declaration differs.** sweep2 `scuffgeo()` PEC and
dielectric branches both emit a single `VECTOR lx 0.0`; the mesh template
(`profile_mesh._legacy_sinusoid_geo`) spans y ∈ [0, 2λ] with free edges and
no y-periodicity. The legacy sweep-001 `scuffgeo()` emits two vectors.

**(e) decomposition of the T1-26 flat rows.** Modeling the 1D-lattice BZ
folding (CC-7 over kx, exact ky): PEC +2.67%, Au +4.70%. Removing that from
(b) leaves the **strip-edge residual: PEC 0.802, Au 0.909** — a −20% / −9%
free-edge deficit at d/W = 0.5, with the right material ordering (PEC's
lateral field correlations extend ~d and spill past the edges; Au's finite
reflectivity truncates them) and the right sign (mode leakage weakens the
attraction). Reconciliation: 2.8134 × 0.9806 (1D-CC7 ratio) × 0.8825 (edge
ratio) = **2.435** = the measured qc_flat_ratio.

Full numeric table: `data/artifacts/t1_pec_quadrature_check.json`
(ξ-GL 8/10/16; BZ 2D-CC9/2D-CC7/1D-CC7/1D-CC9 for PEC and Au).

## 2. What this means

- **T1-26 re-read**: the P4 FAIL was a reference-convention artifact — the
  frozen 2.813 is correct physics for INFINITE plates, but the runner never
  builds infinite plates. The SCUFF PEC path behaved. P1–P3 stay VOID per the
  frozen protocol (grading unchanged; the champion row separately carries 187
  corner warnings), and the G-PFA ruling (no switch to `eta_pfa_material`)
  stands.
- **Correction to the frozen 2.813 reference**: no numeric edit to the frozen
  prereg (it stays as graded). For the current strip + 1D-CC7 protocol the
  expected flat ratio is ≈ 2.43–2.45, but the edge part of that number is
  measured, not modeled — the honest fix is to change the geometry, not the
  reference.
- **Blast radius**: within-protocol eta ratios share the strip and largely
  cancel it — the canonical eta dataset stays internally consistent. But any
  ABSOLUTE J/m² read off a sweep-2+ `energy_cell` carries a material-dependent
  −5…−20% strip systematic. (Project absolute numbers — N8 floor, volumetric
  ceilings — come from Lifshitz theory, not SCUFF; unaffected.)

## 3. M-03 prereg design (the payoff; Q-20, due 09-15)

1. **Declare a 2D lattice** (second `VECTOR`) in the M-03 scuffgeo — M-03
   verifies an ABSOLUTE energy (0.7 nm Ir floor), where the strip convention
   would immediately sink a ±10% gate.
2. **Grade the flat-plate QC control against a BZ-order-corrected
   expectation**: CC-9 overcounts by +3.4% (PEC) / +5.4% (Au) at this scale —
   either budget that band or run BZIOrder 9→11→13 and gate on the trend.
3. ξ handling (GL-8, MIN-GAP xi_max) is fine as-is (<1%).
4. Keep the per-row `scuff_warnings` gate (T1-24/T1-26 corner pathology is a
   separate, still-live failure mode for corrugated geometries).
