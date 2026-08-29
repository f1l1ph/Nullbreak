---
tags: [decision, vc, roadmap, t1, t2, s1b, m04, lever]
type: decision
status: active
date: 2026-08-30
---

# Next-lever plan — answer to VC COMMAND 2026-08-29T19:39Z

**Deliverable demanded:** one page, three sections, one choice, one date.
**Authority:** Filip's 2026-07-31 directive (scientific/QC rulings with
precedent decided directly). Precedent: `2026-08-29-q67-scuff-xi-rule-ruling`.

## 0. One arithmetic correction that must travel with this memo

The command (`data/vc/2026-08-29T19:39Z.md`, lines 12, 43, 66) states
"remaining gap: 2.36 orders." That is the wrong direction. **12.64 IS the
remaining gap** — it is the certified floor's distance *below* the ship target
(Q-65 brief correction, STATE lines 286–288, reproduced by that run's gate G3;
roadmap §11.1 flagged the same class of error in the 2026-08-19 update).
The ~2.4–2.6 orders are what has already been **banked**, moving from the
buildable stack (15.24) to the physics floor (12.64). Two further riders:
the floor is **not buildable** (roadmap §1.2 caveat 2), and the same stack's
iridium rest-mass exceeds the negative Casimir density by **13.8 orders**
(§1.2 caveat 1), so this is a component, not a net. Any plan sold against
"2.36" is sized ~5× too small.

## 1. Next Lever — **prove the wall.** Close M-04 on its second branch.

There is no supply-side lever left to pull, so the next unit of work is not a
lever — it is the **bound**. M-04 (2026-09-30) was written with two branches:
"≥1 candidate mechanism with ≥1 order of certified headroom beyond the 0.7 nm
floor, **OR** an explicit proof the static wall holds" (roadmap §0). Branch 1
is now empirically dead; we deliver branch 2, as a publishable bound.

The evidence that branch 1 is dead, all pre-registered and all fired negative:
roadmap §0 already priced every identified lever at **≤0.4 orders**, with
metamaterials, nonlocality, driven/dynamic schemes and vacuum-state preparation
closed by theorem. Since then, seven more hypotheses were run against a
pre-registered **+0.05-order** gate and **not one passed**: Q-51/Q-52 (2D metal,
semiconductor class), Q-62 (ferromagnetic proximity, **−0.131**), Q-64
(superconductors), Q-66 (interdigitated topology, **−0.146** — this was the
*only formal void* the roadmap §9 left open, and it is now measured and
negative), Q-68 (cryogenic ε, **+0.0037** best arm), Q-69 (2D coating and
doping, **+0.0002…+0.0063**), Q-70 (oxide/nitride passivation,
**−0.49…−1.19**, with a model-free ceiling of −0.28 even for a coat of iridium
itself). The single largest *positive* number anywhere in that set is
**+0.0063 orders** — roughly two orders of magnitude below a 0.5-order bar.
Q-67 removed the last doubt in the other direction: the M-03 SCUFF miss was a
ξ-quadrature bug in our runner, not evidence against the floor.

**S1-B is not the lever, and I am not naming it as one.** It is the last
missing *measurement* feeding the bound, it is already scheduled, and it runs
to completion inside this plan — see §3.

## 2. Upside Bound — **< 0.5 orders, honestly, against a 12.64-order gap.**

Supply side. Two items remain in the roadmap's PURSUE column, and one of them
has already been spent. **P2 (reflection-plane metrology) is done** (2026-08-29,
STATE lines 549+): the rigid ±0.1 nm proxy is retired in favour of measured
Feibelman d-parameters, the systematic band **tightened ×2.17** (±0.31 → ±0.14
orders) — and the sign came back **against us**, all four screened models
putting the floor **0.079–0.140 orders deeper**. That was the ±0.4-order item;
it bought error bar, not headroom. What is left is the **sub-0.7 nm gap
bracket: +0.4 orders [calc], uncertified**, sitting below two iridium atomic
diameters and exposed to a −46 % image-force risk (roadmap §11.2). Above it,
the theorem cap is the perfect-mirror limit at the same gap, **~1.85 orders**,
which requires a solid with **24× iridium's electron density** (roadmap §0,
§10) — no such material is known or proposed.

Demand side. S1-B's own pre-registration (2026-08-28, STATE lines 418–457) caps
its success criterion at a paired lever **L ≤ 0.25 orders**, and rates the
mission-relevant threshold (demand-to-supply below 15) at **probability ≈ 0**.
The measured demand-to-supply distance across the S1-B volume ladder is
**31.28–31.69 orders** (envelope 30.62–31.72), and Q-65 generalises this: all
six on-disk metric families sit **+17.0…+19.3 orders above the supply floor**
and **+40.4…+45.8 above their own Ford–Roman ceiling at their own sampling
time**; the least-demanding configuration anywhere on disk is still 31.40
orders above the floor. Worse, S1-B's exact λ-scaling means **one order of
total-energy reduction costs two orders of demand density** — the shrink-the-
exterior family moves the binding number the wrong way at 2:1.

**Honest maximum, both sides combined: under 0.5 orders**, and the most likely
realised value is ~0 with a small negative sign risk. Against 12.64 that is
under 4 % of the distance. The Ford–Roman inequality is treated here as a
hard constraint and a CI test, not as something to be beaten (F3).

## 3. Timeline — **yes-or-no on 2026-09-12. Formal gate 2026-09-30.**

| date | commitment |
|---|---|
| **2026-09-05** | S1-B container work complete (Q-29 frozen schedule; buffer 09-09, 2× overrun backstop 09-16) |
| **2026-09-06 → 09-15** | M-03 corrected 3-D SCUFF re-run with the Q-67 protocol fix (Q-72 prep, Q-32 launch). The floor is not "certified in 3-D BEM" until this lands |
| **2026-09-12** | **THE YES-OR-NO DATE.** S1-B report + S1-D supply-vs-demand crossing chart (Q-37). This is also S1-B's pre-registered kill date. If no family reaches the crossing zone, the answer is NO and it is final |
| **2026-09-30** | M-04 gate closed on branch 2: the wall proof, with the bound, the error bar, and the falsifiers |

**Schedule risk, stated up front rather than discovered later:** S1-B phases B1
and B2 were committed for 2026-08-28 and as of this memo
`data/t2_search/demand/` does not exist on disk — no container output yet. Add
to that the pre-registered **N-1c confound**: the reference grid (Ns=33) has a
minimum resolvable radius of 10.31 m against a family radius of ≤10.0 m, so an
amplitude collapse at Ns=33 does not count as a null and the campaign must run
at **Ns ≥ 51**, which is more container time than budgeted. If either bites,
the 09-12 answer is delivered on the data in hand and labelled as such; the
date does not move.

**What would overturn this memo** (stated in advance, per roadmap §9): a
published material with ε(iξ) far above iridium above 100 eV; a quantum energy
inequality result that changes the τ⁻⁴ duration scaling; or an S1-B/T2 family
whose demand lands within ~12 orders of the supply floor at its own sampling
time. Any of those re-opens the game. Nothing on the current board does.

## Consequences accepted

The honest read is that T1's static supply side is a measured wall and the
project's remaining value on that track is the **bound itself** — a
publishable, falsifiable, pre-registered negative result with the numbers of
record attached. That is the M-04 deliverable and it is worth writing. It is
also the input Filip needs for the Path A/B/C strategic memo due 2026-09-02.
Central **12.64** / buildable **15.24** untouched by this memo. F1–F4 clean:
no energy extraction, no reactionless claim, no QI-violating result asserted,
no date attached to a portal.

## Sources

Roadmap §0/§1.2/§8/§9/§10/§11
(`data/research/agent_reports/theorist/2026-08-26-lever-roadmap.md`) ·
VC command `data/vc/commands/2026-08-29T19:39Z.md` + brief
`data/vc/2026-08-29T19:39Z.md` · STATE.md digests for Q-62, Q-65 (P1 Test 2),
Q-66, Q-67, Q-68, Q-69, Q-70, P2 d-parameter integration, and the S1-B
success-threshold pre-registration · `.claude/TASK_QUEUE.md` Q-29 schedule
(S1-B), Q-32, Q-37, Q-71, Q-72 · `.claude/SHARED_MEMORY.md` Q-69 entry.
