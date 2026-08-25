---
tags: [t1, prereg, casimir, m03, iridium]
type: prereg
date: 2026-08-25
status: FROZEN — not yet run
---

# M-03: N8 0.7 nm Ir floor cell in scuff-cas3D — pre-registration

**Frozen 2026-08-25. Do not edit the predictions below after the run.**
Runner: `scripts/t1_m03_scuff.py`. Reference calc:
`scripts/t1_m03_prereg_calc.py` → `data/artifacts/t1_m03_prereg_calc.json`.
Informed by T1-28 (`2026-08-25-t1-28-pec-localize.md`): **2D lattice
mandatory**, BZ-order-corrected QC bands, GL-8-vs-10 ξ immaterial.

## 1. Question and scope

M-03 (due 2026-09-15): "0.7 nm Ir floor geometry verified in scuff-cas3D
(or explicit fail with cause)." N8's number of record u\* = 1.456e7 J/m³
lives on the **[Ir(t\*=0.5203 nm) | vacuum(0.7 nm)]** periodic stack.

**Scope**: 3D BEM cannot build N8's semi-infinite stack (`E_add`, M=24
periods, thermodynamic-limit argument) and cannot apply the SRM/tunneling
theory corrections. What scuff-cas3D CAN verify is the **local Lifshitz
core at the floor cell's own scale and materials**: (i) the protocol at
gap 0.7 nm, (ii) bulk-Ir dispersion at 0.7 nm, (iii) the finite-thickness
physics of a t\* = 0.5203 nm Ir film (the φ suppression). The stack
extrapolation and the SRM/tunneling charges remain N2/N3/N3b theory —
stated openly. Verifying (i)-(iii) is what "verified in scuff-cas3D"
means here; failing them fails M-03 with cause.

## 2. Protocol (sweep-001-validated, T1-28-corrected)

| knob | value | source |
|---|---|---|
| lattice | **2D**, VECTOR (L,0) + (0,L), L = 2·gap | T1-28 verdict; legacy `run_t1_sweep.scuffgeo` |
| mesh | `plate_geo(L)`, MESH_N = 4 (film rows also N = 6) | sweep-001 controls (+2.714% vs analytic) |
| BZ | CC, order 9 | sweep-001 |
| ξ | GL-10 on [0, 6/gap_um] | sweep-001 (MIN-GAP rule; flat ⇒ mean gap) |
| materials | PEC branch; `MATERIAL_BLOCKS` **with all `#` comments stripped** | T1-ML retry root cause: full-line comment in a MATERIAL block → `plates.scuffgeo:13: syntax error` |
| image | `nullbreak/scuffem:latest` | unchanged |

Film row geometry (new, first multi-region run since the T1-ML fix): 5
regions (Below/LowerFilm/Gap/UpperFilm/Above; vacuum–Ir–vacuum–Ir–vacuum),
4 surfaces, all `plate.msh` displaced to z = −t, 0, gap, gap+t.

Rows, in this order (each row's QC gates abort the remainder on failure):

| # | row | panels/surface (est) | timeout | role |
|---|---|---|---|---|
| R1 | flat PEC, gap 0.7 nm | 32 | 3600 s | scale certification (14× below tested 10 nm) |
| R2 | flat Au bulk, gap 50 nm | 32 | 3600 s | material path + ρ_Au anchor |
| R3 | flat Ir bulk, gap 0.7 nm | 32 | 3600 s | floor-gap Ir dispersion |
| R4 | Ir films t\*, gap 0.7 nm, N=4 | 32×4 | 7200 s | finite-thickness core |
| R5 | Ir films t\*, gap 0.7 nm, N=6 | 72×4 | 14400 s | mesh-drift check |

## 3. Frozen predictions

References E_ref (J/m², converged, `lifshitz_ref` eps ≡ SCUFF blocks):
R1 −1.263555e0 (analytic PEC ×1.0000) · R2 −1.232487e−6 (ρ_Au 0.35547) ·
R3 −2.777127e−2 · R4/R5 −1.883971e−2. Predicted SCUFF/ref = CC-9 BZ model
factor × sweep-001 mesh residual (0.99308):

| # | prediction | center | CI (±10%) | falsifier |
|---|---|---|---|---|
| P1 | R1 E/E_ref | **1.0317** | [0.9285, 1.1348] | outside → protocol broken at sub-nm scale → **abort, M-03 fail with cause** |
| P2 | R2 E/E_ref | **1.0605** | [0.9545, 1.1666] | outside → material path broken → **abort, fail with cause** |
| P3 | R3 E/E_ref | **0.9598** | [0.8638, 1.0558] | outside → Ir dispersion wrong in SCUFF at floor gap |
| P4 | R4 E/E_ref | **0.9767** | [0.8790, 1.0744] | outside → finite-t film physics wrong (or multi-region geometry bug) |
| P5 | φ = E(R4)/E(R3) | **0.6903** | [0.6213, 0.7594] | the load-bearing check: BZ+mesh systematics cancel in the ratio; φ_TMM = 0.6784 |
| P6 | mesh drift E(R5)/E(R4) | 1.000 | [0.90, 1.10] | outside → film rows mesh-unconverged, P4/P5 provisional |

Per-row QC in addition: `scuff_warnings = 0` expected (any > 0 flags the
row), `xi_top_frac < 1e-3` (G3), peak RSS recorded (OOM at the tiny-element
scale is a **known risk**: periodic-GF tables scale with the finest mesh
element — 2026-07-18 incident).

## 4. Verdict mapping (M-03)

- **P1–P5 pass** → M-03 **VERIFIED**: the local Lifshitz core of the N8
  floor cell reproduces in 3D BEM; N8's u\* keeps its N2/N3/N3b theory
  status on a scuff-verified base.
- **P1 or P2 fail** → M-03 **explicit fail with cause**: protocol/scale or
  material path — document, no Ir claims.
- **P3/P4/P5 fail (P1, P2 pass)** → M-03 **fail with cause**: the floor
  cell's local physics does not reproduce — this DEMOTES N8's u\* pending
  diagnosis; escalate per milestones.md ("premise dies → escalate to
  Filip with options").
- OOM/timeout on R1 → fail with cause (sub-nm scale infeasible in
  scuff-cas3D as configured); on R4/R5 only → bulk results stand, film
  check incomplete: **partial**, escalate.

## 5. Dispatch

```bash
source .venv/bin/activate
python scripts/t1_m03_scuff.py --dry-run     # gates, no Docker
setsid python scripts/t1_m03_scuff.py --go \
    > data/artifacts/m03/t1_m03_scuff.log 2>&1 &
```

Self-gates: container free (`container_busy()`), no live runner pidfile,
own pidfile `data/t1_surrogate/t1-m03.pid`. Failure logs preserved to
`data/t1_surrogate/m03-failures/` (T1-ML pattern). Output (incremental,
after every row): `data/artifacts/m03/t1_m03_scuff.json`. Est ≈ 0.5–3 h
total; disk footprint trivial (<10 MB); sequential rows only (2-core box).

---

## 6. AMENDMENT v2 — frozen 2026-08-25, after grading R1–R5 (v1 predictions above UNCHANGED)

R1/R2 passed. R3/R4 failed their v1 CIs; post-hoc diagnosis (recorded in the
M-03 report before this amendment was frozen):

- **R3 (0.6185 vs pred 0.9598)**: v1 prediction DERIVATION BUG — the frozen
  centers omitted the GL-10 ξ-grid factor (it cancels inside the CC-9 model
  but not in measured/dense-ref). At gap 0.7 nm, ξ_max = 6/gap = 189·ω_p(Ir):
  GL-10's lowest node sits above ω_p and under-resolves the metallic region;
  computed factor 0.6293. Reconstruction 0.6293×0.9665×0.99308 = 0.604 vs
  0.6185 measured (+2.4%): **SCUFF's Ir bulk physics is consistent**; the v1
  number was graded against a wrong center. (R1/R2 unaffected: factors
  1.0003/1.0038.)
- **R4 (3.997 vs pred 0.9767)**: real geometry defect — the measurement
  matches the **materials-inverted stack** Ir∞|vac t\*|Ir 0.7|vac t\*|Ir∞
  (additive estimate −8.22e-2 vs −7.53e-2 measured; every alternative ≥16%
  off). The film REGIONS assignment in the 4-surface scuffgeo is inverted.

### v2 protocol changes

1. ξ grid → **GL-32** on [0, 6/gap_um] (factors: Ir bulk 1.0035, film 1.0023).
2. Film REGIONS order set by an **A/B diagnostic at a benign scale** (Au
   films t = 25 nm, gap 50 nm, GL-10 fine there): variant A = current
   (`REGIONS LowerFilm Below` / `UpperFilm Above`), variant B = outer
   surfaces vacuum-first. Prediction for the CORRECT variant:
   **1.0620** [0.9558, 1.1682] (E_ref = −1.160394e-6 J/m², TMM). The wrong
   variant is expected near the inverted-stack value (~2× |E_ref|,
   two 25 nm Au–Au gaps). Decision rule: the variant inside the CI wins;
   both inside or both outside → M-03 film check fails with cause.

### v2 frozen predictions (rows `--set v2`, winner variant)

| # | row | center | CI | note |
|---|---|---|---|---|
| P3′ | flat_ir_0p7_gl32 E/E_ref | **0.9631** | [0.8668, 1.0594] | E_ref = −2.777127e-2 |
| P4′ | film_ir_0p7_n4_gl32 E/E_ref | **0.9790** | [0.8811, 1.0768] | E_ref = −1.883971e-2 |
| P5′ | φ = film/bulk (gl32 rows) | **0.6903** | [0.6213, 0.7594] | unchanged from v1 |
| P6′ | mesh drift n6/n4 (gl32) | 1.000 | [0.90, 1.10] | unchanged |

Verdict mapping unchanged (§4) with P3′–P6′ in place of P3–P6; the A/B
diagnostic must pick a unique winner first. v1's P3/P4 grades stand as
FAILED-as-frozen (cause: prereg derivation bug / geometry defect) — this
amendment does not retro-grade them.
