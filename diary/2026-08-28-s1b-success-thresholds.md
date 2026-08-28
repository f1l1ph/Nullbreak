---
tags: [diary, s1, t2, vdb, thresholds, pre-registration, vc]
type: diary
date: 2026-08-28
---

# 2026-08-28 — S1-B success thresholds pre-registered before the run

The VC command (2026-08-28T16:22Z) asks for a kill date and a backup plan;
the right answer to both is a decision framework written down *before* S1-B
produces a single number, so the goalposts can't move afterwards. Dispatched
the physicist agent to build it. Three findings worth the diary.

## 1. The demand-to-supply arithmetic, finally in one currency

The frozen 12.64 is not a ratio to demand — it is log10(700·c²/u*) with
u* = 1.4559e7 J/m³. Put the S1-B sweep in the same currency (Γ_ρ =
log10(ρ_demand/u*)) with the demand law |E⁻| = (1/9)(c⁴/G)v²R²/Δ — validated
against both logged anchors (0.977 on the gen_alc total, 0.805 on peak
density) — and every V_min point lands at **~31 orders** (31.28–31.69,
envelope 30.62–31.72). Supplying even the V_min = 100 m³ baseline from
certified N8 stack would take 4.9e13 Earth volumes. No surprises, but now
it's a table, not a vibe.

## 2. The falsifier came back clean — and caught a citation bug

No published S1-class geometry reaches < 15 orders under consistent
normalization. The scary candidate, Krasnikov's "kg-scale" total, dissolved
twice over: the design doc's arXiv ID (gr-qc/9909078) is a wrong paper
entirely (the real one is gr-qc/0207057), and the actual number is 1.1e-6 kg
achieved with a Planck-density exotic layer (ρ/ρ_Pl = 1.28) — 106.61 orders
in density currency. The "few orders" readings floating around are
free-choice-of-device-volume artifacts. Deeper: exact λ-scaling says totals
∝ λ while densities ∝ λ⁻², so every shrink-the-exterior trick buys one order
of total at the cost of two orders of density — the binding number moves the
wrong way at exactly 2:1. That's a structural verdict on the whole VdB
family, not just one paper.

## 3. N-1c — the one item that changes the run

The vdb_pocket family is geometrically infeasible at its own Ns=33 reference
grid: R_min = 11·dx = 10.31 m against the family bound R_v ≤ 10.0 m. So the
pre-registered amp_v → 0 collapse (§4.3 of the design doc) is *confounded*
at Ns=33 and only counts as a null result if reproduced at Ns ≥ 51. Without
this guard, S1-B would have "confirmed" its own prediction by construction.

Thresholds on the record: SUCCESS = paired lever ≤ 0.25, slope break ≤ −0.15
(CI excluding 0), P2/F7 ≤ 10 %, mission-relevant Γ_ρ < 15 (prob ≈ 0). NULL =
amp collapse (Ns ≥ 51 only), lever > 0.25, no break, < 3/8 ladder survivors.
Kill date **2026-09-12** (container 09-05, backstop 09-16). Report at
`data/research/agent_reports/coordinator/2026-08-29-s1b-success-thresholds.md`,
commit 5cb11c3. Central 12.64 / buildable 15.24 untouched; F1–F4 clean —
every curve point carries its ~70-order QI violation report, as required.
