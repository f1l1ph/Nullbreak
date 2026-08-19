---
tags: [diary, t1, theorist, casimir, volumetric, iridium, n8]
type: diary
date: 2026-08-19
task: N8 — volumetric number of record for Ir/vacuum stacks at the tunneling floor
---

# 2026-08-19 — N8: the volumetric number of record (Ir stacks, 5 nm → 0.7 nm)

CPU-only, no Docker, no SCUFF. Chained N2 (the u = |E_add|/(s+t) metric and
its exact two-sided periodic TMM), N3 (nonlocal SRM correction as a rigid
reflection-plane shift), N3b (QCM tunneling junction medium) and the Ir
promotion audit's ε(iξ) into one J/m³ number, with bands.

## What I built

`scripts/t1_floor_volumetric.py` — generalizes N2's two-sided TMM to allow an
**arbitrary gap medium**, so the tunneling correction is charged *exactly*
(the junction medium fills every gap of the stack) instead of as a
multiplicative half-space factor. Nonlocality is carried in N3's own
currency, the per-surface rigid plane shift δ, applied period-preservingly
(s → s+2δ, t → t−2δ) because in a stack the plane recedes into the film from
both sides. 10-pin `--check` battery (~10 s), all green, including the
static-F3 envelope gate and a pin that bounds the SRM × tunneling cross-term
(9.6e-3, one-sided) so the factorization is legitimate.
`foundry/tests/test_n8_floor_volumetric.py`: 10 fast + 2 slow.

Pin discipline paid off twice. The Ir audit pin (4.12925e-4 J/m² at 5 nm vs
the audit's 4.129e-4) confirmed Q-9's registry entry before I trusted
anything, and the N2 regression pin (Au stack s=5/t=2.7 → E_add dev 0.0,
u = 1.9124e4 vs N2's 1.912e4) proved the generalized code is the same
machinery.

## The three numbers

* (a) buildable, 5 nm gap / 5 nm film: **3.615e4 J/m³ = 4.02e-13 kg/m³**,
  15.24 orders below 700 kg/m³.
* (b) 2.5 nm litho roadmap, t\* = 1.63 nm: **3.312e5 J/m³ = 3.69e-12**, 14.28
  orders.
* (c) 0.7 nm physics floor, worst-variant tunneling, t\* = 0.52 nm:
  **1.456e7 J/m³ = 1.62e-10 kg/m³**, 12.64 orders; defensible range
  12.15–13.00 orders, dominated by the ±0.1 nm/surface reflection plane
  (−54 %/+142 % at that gap), not by the material band (×0.94–1.25).

## Four things I did not expect

1. **The floor lever is ×403 volumetrically, not ×30.** N3b priced 5 → 0.7 nm
   per-area. In J/m³ the period shrinks too: u\* ∝ s^−3.02 (N2 measured
   s^−3.07 for Au). That makes the sub-nm floor by far the biggest remaining
   static knob.
2. **The buildable stack is 0.83× STATE's own legacy anchor.** The "Casimir
   @ 10 nm ≈ −4.3e4 J/m³" anchor is PEC mirrors with *zero plate volume*. A
   real Ir stack at the 5 nm fab floor lands just below it. Materials and
   geometry have not beaten the legacy number — only the gap does.
3. **N3b's tunneling death bracket does not transfer to Ir.** On Ir's own ε,
   W = 5.27 eV (Michaelson 1977, read from the source) and the γ_t bracket,
   the worst-variant |E(s)| never turns over above 0.2 nm; it just flattens
   (p = 0.95) near 0.45 nm. Attribution at 0.7 nm: material 0.902 → 0.948,
   work function → 0.954, γ_t → 0.967–0.992. So for Ir the 0.7 nm floor
   stands on **granularity (2.58 Ir atomic diameters) and adhesion**, not
   tunneling. Same number, different reason.
4. **The brief's multilayer-proximity worry has the wrong sign and was
   already exact.** N2's E_add is the true periodic per-period energy;
   cross-talk through the film *adds* 1.5–3.3 % of binding at t\*. No
   correction owed.

Also: Ir's nonlocal plane recession is +0.0031–0.0037 nm/surface vs Drude
Au's +0.064 — 17–20× smaller, because Ir's interband background (ε_b = 76 as
ξ → 0) screens the hydrodynamic plasmon. N3 saw a 6× shrink for KK-Au; the
trend is that realistic ε keeps making nonlocality irrelevant. And Ir's
t\*/s is 0.60 (5 nm) rising to 0.74 (0.7 nm), not N2's Drude-Au 0.5 — a
refinement worth 1–4 % thanks to the broad plateau.

## Traps found

* The naive "τ = 1 must kill the energy" pin **fails** (ratio 0.269) for any
  material with an interband background, if the junction medium is
  free-carrier-only — the gap medium never equals the plate. Model-scope
  artifact, not physics. Pin restated as "gap filled with the *plate
  material*" (bound background included → 9.1e-18). N3b's version was exact
  only because Drude Au has no bound part; anyone extending `--tunneling` to
  KK-Au or Ir must not read that residue as binding.
* γ_t is not a free choice: it enters as γ_t/τ and *smaller* γ_t shorts
  harder, so the maximin has to include a pessimistic anchor. Ir's fitted γ
  is a film value (0.224 eV) and using it alone would have understated the
  tunneling charge by 5.2 % at 0.7 nm.
* No published Ir Fermi velocity or hydrodynamic β exists. Used the
  free-electron value self-consistent with the fitted Drude plasma
  (1.389e6 m/s); ±1 % on u over a factor-2.4 range in β, so not
  load-bearing. Recorded as a data gap of the same class as the audit's
  missing Ir Hamaker constant.

## Honesty items I made sure are in the report

The 0.7 nm t\* is 2.35 Ir(111) monolayers and nobody has measured ε(iξ) for
a 3-monolayer Ir film — after the reflection plane, that is the assumption
the headline leans on hardest (direction: real ultrathin ε is weaker, so (b)
and (c) are upper bounds). The stack's own iridium outweighs its negative
Casimir energy density by 13.8–16.5 orders, so ρ\* is a supply-side ceiling
measurement and must never be relayed as a warp-metric source density. And
STATE/CLAUDE.md's "gap ≈ 30 orders" does not follow from its own anchor pair
(4.3e4 J/m³ vs 700 kg/m³ is 15.2 orders, in either unit) — flagged for the
ceiling-table owner, not edited here.

## Housekeeping

Committed only my own new files (report, script, tests, artifact, this
diary). `STATE.md`, `.claude/TASK_QUEUE.md` and `diary/_index.md` were
already dirty from concurrent sessions and were left untouched — indexing
and the STATE header belong to whoever owns them. Fast suite in
`foundry/tests`: **98 passed, 3 deselected** (88 passed / 1 deselected
before this task; +10 fast, +2 slow). `surrogate/tests` unaffected (57
passed). One extra guard: the script and its tests would have hard-depended
on the Q-9 *uncommitted* `lifshitz_ref.EPS["Ir"]` entry, which would have
broken the suite on a clean checkout — so the script now carries its own
bit-identical copy of the Ir constants (t1_nonlocal_floor precedent) and pin
P0 asserts bit-equality against the registry when present, with the matching
test skipped if Q-9 has not landed.
