---
tags: [decision, t1, scuff-em, quadrature, iridium, m03, q66, q67, qc]
type: decision
status: active
date: 2026-08-29
---

# Q-67 — the scuff-cas3D ξ-rule ruling, and the supersession of the Q-66 side finding (Claude-decided)

**Authority:** Filip's 2026-07-31 directive delegates scientific/QC rulings
with precedent to Claude directly. Precedent: `2026-07-31-t1-23-g8-fail-ruling`
(mesh-gate adjudication), `2026-08-26-m03-floor-forensics` (cause attribution
for the same failure). This note is the ruling, not a proposal.

## The question

Two entries in the frozen record make incompatible-sounding claims about the
same measurement — the flat Ir/vacuum pair at a 0.7 nm gap under `scuff-cas3D`:

- **M-03 (2026-08-25):** measured E/E_TMM = **0.6185**, graded FAIL, which put
  "certified 12.64" under review.
- **Q-66 (2026-08-29) side finding:** "SCUFF's dielectric two-current REGIONS
  path is not mesh-converged at 0.7 nm — the flat Ir pair moves **−32 %** under
  one mesh halving, *away* from TMM (ending at 0.662 of it) — while **PEC** at
  the identical cell and mesh is +8.3 % of the exact analytic answer. Nobody
  should read that miss as evidence about Lifshitz until this is understood."

Q-67 was dispatched to decide between (a) a SCUFF material-path bug, (b) a
mesh-scale issue, and (c) evidence that Lifshitz extrapolates too far below
bulk film quality.

## Ruling 1 — the failure class is (a), compounded by (b). (c) is excluded.

Evidence (`scripts/t1_q67_m03_diag.py --scuff`, artifact
`data/artifacts/m03/q67_m03_diagnostics.json`):

- The runner's ξ-rule is GL-10 on [0, 6c/s]. At 0.7 nm the lowest node sits at
  **22.07 eV**, and **82.9 %** of iridium's ξ-integrand weight lies below it.
  For PEC in the same cell only **8.6 %** does.
- Same rule, same mesh, same cell: quadrature factor **Ir 0.6292**, **PEC
  1.0001**. Ir at GL-32 → **1.0033**.
- With that factor charged, both **fine-mesh** flat-Ir rows agree with the
  exact answer: M-03 (square cell) **0.983**, Q-66 (rect cell) **1.053** of
  prediction. Mean +1.8 %; the 7.1 % spread between them is the cell-shape
  systematic Q-66 logged as its own G1 miss, and the whole residual sits inside
  the PEC control's **+8.3 %** mesh error at the identical mesh.
- **(c) is excluded structurally, not statistically.** On a flat pair
  `scuff-cas3D` and the TMM reference solve the identical boundary-value
  problem and consume the identical ε (`MATERIAL_BLOCKS['Ir']` is pinned to
  `lifshitz_ref.EPS['Ir']` to < 1e-4 by `foundry/tests/test_ir_dielectric.py`).
  Any error in the *physics* moves both sides and cancels in the ratio. A
  flat-pair SCUFF/TMM ratio therefore cannot carry information about Lifshitz
  extrapolation, film quality or nonlocality — in either direction.

## Ruling 2 — the Q-66 side finding is SUPERSEDED, not withdrawn.

The −32 % is real and correctly measured. Its *interpretation* is reversed:
the fine mesh is not drifting away from the right answer, it is converging
**onto the correct answer of the protocol as configured**. The coarse-mesh
row's apparent 0.978 agreement with TMM was two errors cancelling — a mesh
running ≈1.55× high against a ξ-rule running 0.63× low.

Consequences:

- **The dielectric two-current REGIONS path is not under suspicion.** No work
  should be spent debugging it on the basis of the −32 %.
- Q-66's instruction "nobody should read that miss as evidence about Lifshitz"
  **stands and is strengthened** — now with a structural reason rather than a
  caution.
- STATE.md's Q-66 block carries an inline `[SUPERSEDED …]` pointer. Nothing was
  deleted.

## Ruling 3 — protocol change, binding on future dielectric SCUFF rows.

The GL-10-on-[0, 6c/s] ξ-rule was inherited from the PEC validation, i.e. from
the one material whose ξ-integrand is broad and retardation-dominated. It is
**not** validated for dispersive materials and must not be reused unexamined.

Binding on any future `scuff-cas3D` row with a `MATERIAL` block:

1. **Choose the ξ-rule from the target material's own ξ-weight**, computed
   CPU-side before the run (GL-32 is the minimum for Ir at 0.7 nm; a
   log-spaced rule matched to the material is better).
2. **Pre-flight guard:** compute the fraction of the CPU-side ξ-weight below
   the rule's lowest node and **refuse the run** if it exceeds ~10 %. Cost:
   seconds. It would have caught M-03 before ~5 h of container time.
3. **Film / multilayer rows additionally need the self-energy fix** (add
   2·E_self to the reference, or difference two gaps) — unchanged from the
   M-03 forensics ruling. Both fixes, or the re-run fails again, worse.

## What this does NOT license

- **M-03 remains OPEN.** What closed is "does the SCUFF miss mean iridium or
  Lifshitz is wrong below 1 nm?" — no, and it structurally could not have said
  so. The 3-D BEM verification of the floor cell is still owed.
- **No number of record moves.** u\*(0.7 nm) = 1.4559e7 J/m³ = 12.636 orders;
  buildable 15.24. The ε-input band computed alongside this ruling
  (12.533–12.664 orders, six variants) contains the record and does not
  displace the published band.
- **No QI claim attaches.** Everything in the supporting work is static, T = 0
  equilibrium Casimir energy — no sampling time, no Ford–Roman quantity. F1–F4
  clean.

## References

- Report: `data/research/agent_reports/theorist/2026-09-12-q67-m03-diagnostics.md`
- Script: `scripts/t1_q67_m03_diag.py` (8 pins, `--check`, no Docker)
- Artifacts: `data/artifacts/m03/q67_m03_diagnostics.json`, `q67_eflat_ir_sub_nm.png`
- Superseded interpretation: Q-66 side finding, STATE.md + `2026-09-15-q66-interdigitated-casimir.md`
- Prior cause attribution (same conclusion, opposite direction): `2026-08-26-m03-floor-forensics.md`
