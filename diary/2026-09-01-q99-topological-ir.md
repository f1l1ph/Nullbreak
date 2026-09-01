# 2026-09-01 — Q-99: topological Ir surface states, closed by counting electrons

Q-99 asked whether engineering iridium's gap-facing 5d surface into a
Dirac-cone or topologically protected state could raise ε_eff(iξ) by
≥ 0.05 orders at 0.7 nm. CPU-only, no Docker. Researcher (Sonnet) did the
2024–2026 literature sweep; physicist (Opus) built the machinery and priced.

## What happened

- **Literature: a null.** Nobody has ever published ε(iξ), ε(ω) or σ(ω)
  for any Ir surface state. The only Ir surface band with hard numbers is
  Varykhalov's Ir(111) Rashba state (PRL 108, 066804 (2012)): parabolic,
  E_B = 0.34 eV, α_R = 1.3–1.5 eV·Å — not a Dirac cone, "protection"
  asserted from spin texture only. No Bi/Pb/Au-on-Ir ARPES, no Ir Weyl
  semimetal (only bulk IrO₂/IrTe₂ nodal lines), no Casimir paper on a
  measured Dirac surface band. SrIrO₃/IrO₂ excluded: no data, not
  buildable as Ir + ≤ 3 nm overlayer.
- **Physics: closed by a bound, not enumeration.** A surface state cannot
  add electrons; it redistributes the top Ir(111) layer's f-sum
  (1.4103e20 e⁻/m²). Remove that layer, re-emit all its weight as an
  undamped zero-thickness sheet at the pointwise-max placement (ω→0):
  **−0.0106 orders @0.7 nm, −0.0211 @5 nm.** The supremum of the class is
  negative. Removal costs −0.44; the best sheet recovers 0.43 of it.
- Measured candidates are ×450 below the bound: Rashba state +0.0017 @0.7 nm
  (gate +0.05, ×29 short); under graphene +0.0009; island-gated +0.0008.
  Sheet response depends only on E_B/πħ² — α_R drops out entirely.
- A single Dirac cone is exactly ¼ graphene (σ = g e²/16ħ). Graphene on Ir
  was already closed by Q-51/Q-69.
- Un-priced sliver, flagged not closed: the gyrotropic θ-term channel
  (outside scalar Lifshitz; O(α), repulsive per the 2026-07-18 review).
- Physicist side-note for P8: ×24 electron density on the flat |E_flat|
  path buys +0.797 orders, not +1.85 — different accounting, worse rate.

## Judgment calls

- Two G6 sub-gates failed as first written (constant-σ Dirac arms exceed
  the 1/ξ² one-layer ceiling at high ξ — real geometry: an uncut constant σ
  has infinite f-sum). Replaced with a crossing-frequency gate (172 eV g=1,
  43 eV g=4, both above the 1–35 eV band). Documented in the report §4.
- N ≥ 2 redistribution rows (collapse 2–4 atomic layers into a plane) go
  positive; graded "not-a-surface-state", routed to P8's fifth door.

## Files

Report `data/research/agent_reports/theorist/2026-09-01-q99-topological-ir.md`;
lit `data/research/agent_reports/researcher/2026-09-01-q99-topological-ir-lit.md`;
script `scripts/t1_q99_topological_ir.py` (38 gates PASS, 1.9 s);
artifact `data/artifacts/q99/t1_q99_topological_ir.json`. Frozen numbers
untouched; F1–F4 clean.
