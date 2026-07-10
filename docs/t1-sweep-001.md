---
tags: [foundry, t1, surrogate, data]
type: analysis
date: 2026-07-10
---

# T1 sweep-001: SCUFF-EM Casimir energies, parallel plates (Task D)

**Dataset:** `data/t1_surrogate/sweep-001.jsonl` — 18 production rows
(gaps {10,20,50,100,200,500} nm × {Au, Si, SiO₂}) + 2 PEC controls, each with
config hash, git SHA, protocol block, wall time. Committed (gitignore
exception: versioned training provenance).

## Protocol
R1-validated setup scale-mapped per gap (period = 2×gap, N=4 mesh, BZ CC
order 9, GL-10 on ξ∈[0, 6/d]); dielectric half-spaces via SCUFF REGIONS;
materials: Drude Au (ħωp 9.02 eV), SCUFF's Si model, 2-oscillator SiO₂ —
**all Eps(w) parameters in rad/s** (the units trap, see below).

## Validation — every row against an independent exact reference
PEC controls vs analytic −π²ħc/720d³: 2.71% / 2.72% (exact scale covariance).
Dielectrics vs zero-T Lifshitz (`scripts/lifshitz_ref.py`, self-check ε→∞ =
0.998 of PEC): **median 2.7%, max 7.8% (n=20)**. Si 0.0–0.4%; SiO₂ 0.7–4.7%;
Au 3.6–7.8% (systematically high — conductor-BEM discretization, consistent
with the PEC bias direction). Full table: `data/t1_surrogate/validation.json`
+ regenerate via `python scripts/lifshitz_ref.py`.

## Surrogate (Task J scaffold, retrained on full data)
20 rows → median interpolation rel. err ~1% (see data/surrogate/
training-log.jsonl). Interpolation only — generalization claims wait for
geometry variation (sweep-002, corrugated; blueprint 40).

## Incidents (honest ledger)
1. **Units bug (real):** scuff MATERIAL `Eps(w)` takes rad/s; `--XiFile`
   takes scuff units (3e14 rad/s). First 10 dielectric rows had scuff-unit
   plasma frequencies → transparent metals (~10³–10⁴× low). Caught by the
   in-flight PEC/physics gate; rows purged; fix validated (Au/PEC=0.546 at
   100 nm) before relaunch.
2. **False alarm (mine):** I killed a healthy sweep suspecting ξ-quadrature
   starvation at 10 nm; the Lifshitz check refuted my literature recollection
   (true Au energy ratio at 10 nm is 0.110, not ~0.4) and validated scuff.
   Cost ~30 min; upside: the exact-reference anchor now guards the whole
   dataset.

## Physics sanity (all hold)
|E|: PEC > Au > Si > SiO₂ at every gap; Au/PEC rises with gap toward the
conductor limit (0.118 @10 nm → 0.84 @500 nm — retardation regime entry);
Si/PEC ≈ 0.11–0.30; SiO₂/PEC ≈ 0.02–0.08.

## Costs
PEC 6.4 min/run; dielectrics ~9–10 min (2× BEM unknowns → 8× LU); total
~3.5 h wall (plus one restart). 20/20 runs succeeded post-fix.
