# theorist — agent reports

Physics-reasoning memos written by the `@nullbreak-physicist` (theorist)
agent: Casimir/Lifshitz analysis, warp-metric and energy-condition work, QI
checks, and the priced-uncertainty ledger entries behind the T1 floor.

This index was created 2026-08-29 alongside Q-57; the folder pre-dates it
with 27 reports that are indexed by date/filename only. New entries should
be added here by their author with a one-line verdict.

- `2026-08-29-q57-ir-oxidation.md` — **Q-57**: does partially oxidic
  ultrathin Ir (Paul et al. 2023, 32 % oxidic at 0.9 nm ALD Ir) move the
  0.7 nm volumetric floor? Bruggeman + Hashin–Shtrikman + Wiener mixing of
  the record Ir ε(iξ) with measured IrO₂ (Kim, cond-mat/0607027).
  **Falsifier NOT FIRED** — every oxidation fraction is one-sided down
  (−0.116 / −0.180 / −0.235 orders at 30/50/70 %), the maximum over all
  microstructures is bounded by pure Ir, and the whole tunneling-junction
  budget is +0.028 orders. Floor 12.636 UNCHANGED; band coincides with
  Q-36's, so charge one not both. Script `scripts/t1_ir_oxidation_floor.py`;
  artifact `data/artifacts/q57/oxidation_floor.json`.

- `2026-08-29-p2-dparam-integrated.md` — **P2**: integrate the per-ξ Ir
  d-parameters into the 0.7 nm volumetric floor, replacing the rigid ±0.1 nm
  reflection-plane proxy. **Both falsifiers PASS, no escalation.** Central
  **12.6356 UNCHANGED**; band **12.3745–12.9874 → 12.5038–12.7861**, a ×2.17
  tightening (±0.3064 → ±0.1411). New signed statement the proxy could not
  make: all four screened models are spill-IN, so the floor is 0.079–0.140
  orders *deeper* than the record, and the record's SRM plane sits on the
  d-parameter family's lower bound (M4, +8.3 %). F3 flag raised on the ±0.11
  gate under an orders reading only (clear in the shift currency); the M5
  unscreened-jellium spill-out row is carried as sign risk, never headroom.
  Script `scripts/t1_floor_volumetric.py` (`--dparam`, `--rp-mode`); artifact
  `data/artifacts/p2-dparam/floor_dparam.json`.

Earlier reports (not yet summarised here):
`2026-08-06`…`2026-08-27` Ir promotion / N3 nonlocal / N4 interdigitated /
Q-34 / Q-37 adhesion / tunneling-verify / Q-42 NEC boundary-vs-bulk /
QI volumetric audit / T2 demand-side; `2026-08-29` MoS₂ floor, P1 T^μν,
P2 Ir d-parameter, P2 sub-nm floor; `2026-09-12` graphene–Ir hypothesis.
