---
tags: [coordinator, strategy, vc, t1, t2, qi, decision-gate]
type: agent-report
date: 2026-09-02
run_date: 2026-08-19
task: VC COMMAND 3 (data/vc/commands/2026-09-02-decision-gate.md) — strategic
      decision memo for Filip ahead of the 2026-09-02 gate. Restates the
      position honestly, maps the VC's Paths A/B/C to the evidence, includes a
      recommendation, makes NO decision. Filip's decision file is
      decisions/2026-09-02-vc-strategic-pivot.md (his, not ours).
inputs: 2026-08-26-lever-roadmap.md (VC cmd 1), N8
        (2026-08-06-floor-volumetric.md), docs/adr-003-synthesis.md,
        docs/qi-analysis.md, data/milestones.md,
        data/vc/2026-08-19T20:27Z.md, STATE.md
compute: CPU-only, no Docker, no solver runs. Every number is a number of
         record from a cited source; nothing new is computed here.
status: delivered — input to Filip's decision, not a decision
---

# Strategic decision memo — where we are, and what is actually being decided

**For:** Filip, ahead of the VC's 2026-09-02 decision gate.
**From:** coordinator. **This memo recommends; it does not decide.**

---

## 1. Current position, stated honestly

We are **12.15 to 15.24 orders of magnitude short of the ship target**
(700 kg/m³ equivalent negative energy density), depending on which honest
accounting you use [N8]:

- **Buildable today** (Ir stack, 5 nm gaps — inside current fab):
  4.02e-13 kg/m³ → **15.24 orders short**.
- **Certified physics floor** (0.7 nm, set by atomic granularity + adhesion,
  NOT buildable — 0.7 nm is ~2.6 Ir atoms): 1.62e-10 kg/m³ →
  **12.64 orders short**, worst-on-worst band **12.15–13.00** (the ±0.1 nm
  reflection-plane systematic dominates the error bar).

Two caveats that must travel with any quote of these numbers:

1. **Component, not net.** The certified floor is the negative-energy
   *component*; the Ir carrying it outweighs it by **13.8 orders** (N8 §8.2).
   Net energy of the stack is positive.
2. **The supply side is measured to a wall.** The lever roadmap (VC cmd 1)
   priced every known door: best remaining certified headroom **~0.4 orders**
   (sub-0.7 nm bracket, uncertified); theorem cap **~1.9 orders** (perfect
   mirror, needs ~24× solid electron density — closed by atomic physics);
   metamaterials / nonlocality / driven schemes / engineered states all
   **closed by theorem or adverse sign**. The remaining ~10.7–12.2 orders
   have **no identified mechanism**.

The portal (T1) mission gap is separately anchored at **~33 orders** (certified
floor vs the repo's computed metric-wall demand of 2.2105e40 J/m³) — consistent
with your 2026-08-19 ship=15 / portal=30 ruling.

## 2. Why T2 stays parked (ADR-003; the QI theorem)

T2 is parked on evidence, not neglect:

- **The QI wall is ~70 orders, not a tuning problem.** Our own optima are
  Ford–Roman-forbidden by **~1e70** (lentz champion 1e70.4, robust
  1e68.5–1e72.3; gen_alcubierre 1e73.4 — thicker walls are *worse*, QI ∝ τ⁴)
  [docs/qi-analysis.md]. A compliant v=0.1 wall must be ≲0.1 Planck lengths
  thick. And at transport durations, holding −700 kg/m³ is QI-legal only for
  τ ≤ 4.9e-21 s — going dynamic is a **−34.7-order penalty** vs static, not a
  loophole [roadmap §2].
- **ADR-003 ran the two-gap attack and got its answer.** The duration route
  (QI-aware objectives) was withdrawn — the apparent ~4-order gain was a
  grid-floor artifact; kill trigger tripped. The productive route (TOV
  mass/pressure + EOS) is real but **percent-scale**: 38–42% peak-NEC
  reduction, not orders. Every T2 configuration we ever produced still
  violates NEC/WEC (F3 intact), and the box-45 program falsified the S3
  margin at scale.
- **What "parked" does not mean:** closed. The one T2-relevant computation
  never run is the demand-side audit (P1 below), and it is deliberately
  scheduled *before* M-04 — it needs no Octave, no Docker, ~2 CPU sessions.

This is also why the VC's Path B ("pivot all resources to T2") is not
supported by current evidence: the exotic-metric branch is 68–75 orders
QI-forbidden, and the positive-energy soliton branch has **no demand number of
record yet** — pivoting to it before P1 runs would be betting on an
unquantified axis when quantifying it costs two sessions.

## 3. Why "declare the ceiling" (Path C) is premature — today

Path C may well be where the evidence lands. But declaring it **now** would
preempt three cheap, scheduled verdicts:

1. **P1 — demand-side alignment (the only unrun computation that can change
   the mission arithmetic).** Nobody has written down the stack's full stress
   tensor (we optimize ⟨T₀₀⟩; warp metrics buy pressure *combinations*
   ρ + pᵢ — the Casimir slab has p_z = 3ρ), and nobody has plotted the
   positive-energy soliton families' demand against the QI ceiling at their
   own sampling time. ~2 CPU sessions. If it comes back negative, the wall is
   proven on both sides; if positive, the effective gap changes.
2. **M-03 (2026-09-15)** — 3-D SCUFF verification of the 0.7 nm floor
   geometry. The floor number is currently Lifshitz-arithmetic; M-03 is its
   independent check.
3. **M-04 (2026-09-30)** — the lever verdict gate this board was built
   around. The roadmap already supplies its second branch ("static wall
   holds"); ruling before P1/M-03 land would decide the gate with its named
   deciding inputs unrun.

The roadmap's falsifiers (a >100 eV super-Ir material, a QEI result changing
τ⁻⁴, a T2 family whose demand lands within ~12 orders of supply) are stated
in advance and testable inside this window. Six weeks of scheduled work
separates "the wall looks proven" from "the wall is proven."

## 4. The real decision points ahead

| Trigger | When | What it decides |
|---|---|---|
| **Lever found** — P1 positive: a soliton family's demand triple lands within reach of the N8 supply floor at its own τ, or component alignment shrinks the effective gap | P1 result, before M-04 | Mission arithmetic changes; T1 supply work re-prioritized around the component T2 actually buys; Path A/B distinction dissolves (supply and demand become one program) |
| **Wall proven** — P1 negative + M-03 verifies floor + M-04 confirms second branch | 2026-09-30 (M-04) | No known physics closes the remaining ~12 orders. The honest reading becomes: a world-class, theorem-backed ceiling measurement + a nanofab capability. Funding decision made on that basis (roadmap §12 admission) — this is Path C, entered with proof instead of fatigue |
| **Byproduct pivot** — independent of the above | any time, strongest after M-03/M-06 | The assets are real regardless of verdict: the measured ceiling (publishable), the KK/Lifshitz + SCUFF pipeline, the Ir palette result, MEMS-scale Casimir engineering (M-06/M-07 remain meaningful as *measurement* milestones even under Path C) |

## 5. Recommendation (no decision — that is yours)

**Hold the course through M-04 (2026-09-30); decide then, not now.**
Concretely:

- **Do not pivot to T2 (reject Path B as posed).** Run **P1 first** — it is
  the decision input the roadmap itself names for this gate, it costs ~2 CPU
  sessions, and it converts Path B from a bet into a measurement.
- **Do not declare the ceiling yet (defer Path C).** Path C entered at M-04
  with P1 + M-03 in hand is a *proof*; entered today it is a plausible guess.
- **Continue Path A only in its bounded form.** The honest Path A is not
  "hunt 14 orders" — that hunt is finished and priced. It is P2 metrology
  (±0.4-order error bar), M-03 verification, and the cheap literature watch.
  Anything larger on the supply side is spending against a theorem.

If you want a single sentence for the VC: *the supply wall is measured and
priced; the last computation that can change what the mission is asking for
runs before the M-04 gate; the pivot decision is scheduled for the day it can
be made on proof.*

The decision — which path, why, what changes, what the new north star is —
is yours, in `decisions/2026-09-02-vc-strategic-pivot.md`.

## Sources

N8 floor: `data/research/agent_reports/theorist/2026-08-06-floor-volumetric.md`
(run 2026-08-19). Lever roadmap: `.../theorist/2026-08-26-lever-roadmap.md`.
QI verdicts: `docs/qi-analysis.md`. T2 history: `docs/adr-003-synthesis.md`,
`decisions/2026-07-11-adr-003-track-pivot.md`. Gates: `data/milestones.md`.
VC framing: `data/vc/commands/2026-09-02-decision-gate.md`,
`data/vc/2026-08-19T20:27Z.md`.
