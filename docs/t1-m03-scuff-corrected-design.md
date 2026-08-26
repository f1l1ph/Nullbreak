---
tags: [t1, prereg, casimir, m03, iridium]
type: prereg
date: 2026-08-26
status: FROZEN — not yet run (Q-33 design; Q-32 launches it)
---

# M-03 corrected re-run (v3): the floor cell with the two Q-28 fixes — design & pre-registration

**Frozen 2026-08-26. Do not edit the predictions below after the run.**
Runner: `scripts/t1_m03_scuff.py --set v3`. Reference calc:
`scripts/t1_m03_corrected_calc.py` (`--check` 7 pins, all PASS, incl.
bit-reproduction of the Q-28 forecast 1.016313/6.227567 and the FIX-2
self-term cancellation identity to 4e-15) →
`data/artifacts/m03_scuff_corrected/prereg_calc.json`.
Supersedes the v2 amendment of `docs/t1-m03-scuff-prereg.md` §6 (which is
NOT run: Q-28 pre-registered that v2-as-frozen fails worse — film row 6.23
vs a 0.979 centre — and refuted v2's inverted-REGIONS hypothesis via the
bit-identical A/B rows). v1/v2 frozen text unchanged, per supersede-don't-
delete.

## 1. What this run answers

M-03's open substance: does the **local Lifshitz core of the N8 floor cell**
([Ir t\* = 0.5203 nm | vacuum 0.7 nm], bulk-Ir dispersion, finite-thickness
φ suppression) reproduce in 3D BEM? Q-28 (forensics,
`theorist/2026-08-26-m03-floor-forensics.md` §5) accounted for the entire
v1 disagreement with two harness causes — neither is physics — but
explicitly did **not** verify the floor: "3D BEM verification of the floor
cell remains OPEN." This run applies the two fixes and closes it either way.
Scope riders from v1 §1 unchanged (stack extrapolation + SRM/tunneling stay
N2/N3/N3b theory; the run verifies the local core only).

## 2. The two fixes (from Q-28 §5.4)

1. **ξ-quadrature (rank-1 cause):** GL-32 on [0, 6/gap_um] everywhere
   (GL-10's lowest node at 21.9 eV sat above 90 % of the Ir integrand;
   GL-32 factor 1.0033). Same as the v2 amendment.
2. **Reference state (rank-2 cause, replaces v2's refuted REGIONS story):**
   scuff-cas3D's energy is relative to ALL surfaces separated, so each
   two-SURFACE free-standing film is charged its own interface–interface
   energy E_self = −5.0618e-2 J/m² (t\* Ir slab), which the TMM interaction
   reference omits (dense factor 6.372). Handled BOTH ways, pre-registered
   as independent routes:
   - **FIX 1 (reference):** grade the raw near-gap film row against
     E_ref,corr = E_int + 2·E_self = −1.2007e-1 J/m².
   - **FIX 2 (observable, load-bearing):** run the SAME film geometry at
     gap 7.0 nm with the near row's period (L = 1.4 nm), mesh and ξ grid
     frozen; ΔE = E(0.7) − E(7.0) cancels the self terms **exactly**
     (identity pinned to 4e-15 in the calc) and φ becomes directly
     measurable — no 6.4× subtraction to trust.

Plus the Q-19/Q-28 BZ requirement: record the CC-9 → 11 → 13 trend once on
the flat row (rank-3 residual systematic; model: factors 1.023 → 1.005 →
1.000, i.e. CC-13 is BZ-converged at this cell).

## 3. Rows (`--set v3`, in order; GL-32 ξ; 2D lattice; abort-on-QC as marked)

| # | row | gap | period | mesh | BZ | timeout | role | est wall |
|---|---|---|---|---|---|---|---|---|
| 1 | flat_ir_0p7_v3 | 0.7 nm | 1.4 nm | N4 | CC-9 | 3 h | bulk-Ir dispersion @ floor gap; **aborting QC** | ~31 min |
| 2 | film_ir_far7_n4_v3 | 7.0 nm | **1.4 nm (frozen)** | N4 | CC-9 | 6 h | FIX-2 far anchor (ξ grid = near row's) | ~51 min |
| 3 | film_ir_0p7_n4_v3 | 0.7 nm | 1.4 nm | N4 | CC-9 | 6 h | floor-cell film row | ~51 min |
| 4 | film_ir_0p7_n6_v3 | 0.7 nm | 1.4 nm | N6 | CC-9 | 12 h | mesh drift | ~4 h |
| 5 | flat_ir_0p7_v3_cc11 | 0.7 nm | 1.4 nm | N4 | CC-11 | 6 h | BZ trend (non-blocking) | ~47 min |
| 6 | flat_ir_0p7_v3_cc13 | 0.7 nm | 1.4 nm | N4 | CC-13 | 6 h | BZ trend (non-blocking) | ~66 min |

Est total ≈ 8 h worst case (GL-32 = 3.2× the measured GL-10 walls: flat
582 s, film n4 952 s, n6 4422 s), one ≤9 h slice. PEC/Au controls are NOT
re-run: v1's R1/R2 passed and the ξ change is immaterial there (factors
1.0003/1.0038, Q-28 §5.1).

## 4. Frozen predictions (centers = Q-28 reconstruction model × mesh residual 0.99308; CI ±10 %)

| # | observable | center | CI | falsifier reading |
|---|---|---|---|---|
| P1‴ | flat E/E_ref (E_ref −2.777127e-2) | **1.0163** | [0.9147, 1.1179] | outside → Ir dispersion/protocol wrong at floor gap → **abort set** |
| P2‴ | film(0.7) E/E_ref,corr (−1.2007471e-1) | **0.9771** | [0.8794, 1.0748] | FIX-1 route: outside → film physics or E_self model wrong |
| P3‴ | ΔE/ΔE_ref (ΔE_ref −1.8795415e-2) | **0.9205** | [0.8285, 1.0126] | FIX-2 route (self-free): outside → film interaction wrong |
| P4‴ | φ = ΔE/E_flat (φ_TMM 0.6768) | **0.6130** | [0.5517, 0.6743] | the N8 t\* suppression, directly measured |
| P5‴ | mesh drift n6/n4 (raw) | 1.000 | [0.90, 1.10] | outside → film rows unconverged, P2–P4 provisional |
| P6‴ | BZ trend cc11/cc9, cc13/cc9 | 0.9824 / 0.9774 | informational | trend away from these → BZ model wrong (does not gate P1–P5) |

Named model risks, pre-registered (so post-hoc attribution is honest):
- **Far-row BZ regime.** The far row sits at gap/L = 5, outside the
  gap/L = 0.5 regime where the Q-28 model was validated (0.4–6.9 % on five
  rows). CC-9 over the BZ overweights its residual interaction ~22× (dense
  share 0.24 % → modeled ~5 % of ΔE) — charged in P3‴/P4‴'s centers because
  SCUFF runs the identical CC-9 rule. **Decision rule: P2‴ is independent of
  the far row. P2‴ AND P3‴ pass → film core verified. P2‴ passes, P3‴ fails
  alone → the far-row BZ-regime model is the pre-named suspect: film verdict
  stands on P2‴, FIX-2 downgraded to diagnostic, record the residual.
  P2‴ fails, P3‴ passes → the E_self subtraction (6.4×) is the suspect:
  film verdict stands on P3‴ (the self-free route), flag E_self model.
  Both fail → film core does not reproduce → M-03 fail-with-cause stands,
  floor cell DEMOTED pending diagnosis, escalate to Filip.**
- E_self has "not been derived from SCUFF's BEM matrix directly" (Q-28 §6)
  — exactly why FIX 2 exists.

QC per row: `scuff_warnings = 0`, `xi_top_frac < 1e-3` (far row shares the
near ξ grid, so its top fraction is smaller still), peak RSS recorded.

## 5. Verdict mapping (M-03 record)

- **P1‴ + (P2‴ AND P3‴ per §4 rule) + P5‴ pass → M-03 substance CLOSED:
  the N8 floor cell's local Lifshitz core is verified in 3D BEM.** The
  2026-08-25 FAIL-with-cause stays on the record as a grading outcome
  (supersede-don't-delete); the "certified 12.64 under review" rider is
  lifted. Escalate the upgrade to Filip via Mike (milestone board rule).
- P1‴ fail → abort; bulk-Ir dispersion at 0.7 nm not reproducible →
  fail-with-cause stands, floor under review continues, escalate.
- Film routes both fail (§4 rule) → fail-with-cause stands, floor cell
  demoted pending diagnosis, escalate.
- Any measured deviation ≥ ×2.5 (0.4 orders, Q-32 falsifier) on a passing
  pipeline → floor DEMOTED outright, escalate immediately.
- OOM/timeout: on row 1 → sub-nm GL-32 infeasible as configured, partial,
  escalate; on film rows only → bulk verified, film incomplete, partial.

## 6. Dispatch (Q-32; window gated)

One-container rule per Q-29 schedule: S1-C3 (2026-08-27) and S1-B (through
2026-09-05) own the box. The runner **self-refuses before 2026-09-06** and
while any live pidfile exists in `data/t1_surrogate/` (the S1 harness
pidfiles don't match `container_busy()`'s cmdline patterns, so the v3 gate
scans ALL pidfiles); `--force` overrides, Filip-authorized only.

```bash
source .venv/bin/activate
python scripts/t1_m03_scuff.py --dry-run --set v3     # gates, no Docker
setsid python scripts/t1_m03_scuff.py --go --set v3 \
    > data/artifacts/m03_scuff_corrected/t1_m03_scuff_v3.log 2>&1 &
```

Output (incremental, per row):
`data/artifacts/m03_scuff_corrected/t1_m03_scuff_v3.json`; failure logs to
`data/t1_surrogate/m03-failures/` (T1-ML pattern); `--resume` keeps
completed rows. Grade against §4, write the report to
`data/research/agent_reports/simulationist/2026-09-XX-m03-scuff-corrected.md`,
commit, escalate per §5.
