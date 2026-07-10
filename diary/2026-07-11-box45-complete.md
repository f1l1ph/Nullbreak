# Box-45 Program Complete

**Date:** 2026-07-11 (cron autopilot)
**Related:** S3 ruling, domain-clipping falsifier, ADR-001

## What happened

The cron autopilot dispatched to check on the NULLBREAK project and found the box-45 program IDLE mid-task. Phase A (re-search) and Phase B (boundary audit) were complete, but Phase C (offset continuum) was partially done — 7 of 16 cells computed.

## Execution

- Resumed the box-45 script under `.venv` (first attempt failed due to missing venv activation)
- Phase C ran to completion: 9 remaining cells (Ns=49/k=3, Ns=61/k=0-3, Ns=73/k=0-3)
- Total wall time: ~28 min (Phase C resumed portion)
- 0 failures across all 16 offset solves

## Key Results

### Phase A — Re-search
Seeds 1,2,3 all converged (0 failed). Winner: seed 2, utility=0.02157 at (scale=5.0, smooth=0.421, ar=1.50). All seeds converged to ar=1.5 bound — the cap is active.

### Phase B — Boundary Audit
Winner's |g01|/v = 1.98 on box-45 faces. **NOT CLEAN.** The ar=1.5 cap was intended to keep the template within the 22.5m half-width, but at scale=5, `3*5*1.5=22.5m` exactly fills the domain. The boundary condition is still violated.

### Phase C — Offset Continuum

| Ns | dx | Mean margin | σ | All +? |
|----|-----|-------------|---|--------|
| 37 | 1.25 | +0.00798 | 0.00122 | ✓ |
| 49 | 0.94 | -0.00017 | 0.00150 | ✗ |
| 61 | 0.75 | +0.00083 | 0.00048 | ✓ |
| 73 | 0.63 | +0.00198 | 0.00031 | ✓ |

**Continuum extrapolation** (best model: inv2, AICc):
- c = +0.00038
- 95% CI = [-0.00758, +0.00834]
- **verdict_survives_continuum = False**

### Comparison: box-30 vs box-45

| Metric | Box-30 | Box-45 |
|--------|--------|--------|
| Extrapolated margin | +0.0077 | +0.00038 |
| 95% CI | [+0.0048, +0.0106] | [-0.00758, +0.00834] |
| Excludes zero? | ✓ | ✗ |
| Survives? | ✓ | ✗ |

The Ns=49 cell is anomalous (negative mean), likely the same grid-alignment oscillation seen in the box-30 analysis. The weighted fit accounts for this, but the CI remains wide.

## Significance

The domain-clipping falsifier now fully fires: the utility margin over stock Lentz does NOT survive continuum extrapolation on the unclipped box-45 domain. The box-30 result was a genuine protocol result but the margin was partly boundary artifact.

The preprint's box-30 result is still valid as a protocol result (under the stated box-30 protocol), but the unclipped extrapolation is ~zero. The paper's §gate-5 needs updating to reflect this honestly.

## Next Steps

1. Update preprint §gate-5 with box-45 continuum result
2. ADR-002 outreach sequence decision
3. Violation-weighted objective for TOV mass mechanism
4. T1 surrogate data (Task D, still pending)

## Files

- Results: `data/t2_search/box45/`
- Offset rows: `offset_rows.jsonl` (20 rows including duplicates from resume)
- Aggregated: `offset_averaged.json`, `offset_averaged_fit.json`
- Boundary audit: `boundary_audit.json`
- Winner: `winner.json`