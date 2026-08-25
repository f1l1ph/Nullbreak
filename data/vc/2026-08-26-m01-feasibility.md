---
date: 2026-08-26
type: vc-brief
milestone: M-01
author: Claude (primary worker)
inputs: STATE.md · data/milestones.md ·
        simulationist/2026-08-22-run002-midpoint.md ·
        theorist/2026-08-26-lever-roadmap.md §0/§1 ·
        theorist/2026-08-27-t2-demand-side.md (Q-18) ·
        .claude/TASK_QUEUE.md Q-20 (M-03 verdict) ·
        data/vc/2026-08-25T06:30Z.md
status: committed — this is the M-01 deliverable
---

# M-01 — Feasibility Brief (2026-08-26)

## 1. Run-002: the second optimization campaign is complete — no new record

Run-002 finished all 64 evaluations (53 clean, 11 failed meshes, ~125 h). Its best
design delivers **19% less** negative energy enhancement than the existing run-001
champion — **it did not dethrone it, and the number of record is unchanged** (the
champion remains provisional pending a finer-mesh confirmation blocked by a known
mesh pathology). What run-002 *did* buy: starting from an independent random seed,
the optimizer converged to the **same design** (a deep, near-vertical trapezoid
corner) — the champion is the real optimum of this shape family, not a fluke of the
first run. Verdict: this family is converged; no further seeds will be spent on it.

## 2. The single next milestone

**M-03 (3-D solver cross-check of the floor geometry, due 09-15) resolved three
weeks early, on 08-25 — as an explicit FAIL with cause.** The perfect-mirror and
gold control rows pass, so the pipeline is sound; the iridium rows at the 0.7 nm
floor gap do not reproduce our reference calculation (the load-bearing ratio is
6.3× off, and it is mesh-converged, so it is not a resolution artifact). Meaning:
**the certified 12.64-order floor number is under review** — either the independent
solver's representation of iridium at that extreme gap is wrong, or the certified
number is an overestimate. This reopens no lever; it is downward risk on the
*certified* number only. The *buildable* 15.24 (5 nm) is not implicated. Escalated
to Filip with options per board rule.

**The single next milestone is therefore M-04 (2026-09-30): the lever verdict** —
either one mechanism with ≥1 certified order of headroom beyond the floor, or the
explicit proof that the static wall holds. The evidence in hand already points to
the second branch (below).

## 3. Honest % to feasibility in 12 months

**Standing (orders of magnitude, log scale):** buildable **15.24** below the
700 kg/m³ ship anchor; certified physics floor **12.64** (band 12.15–13.0, now
under M-03 review); portal needs 30 orders → **~14.76 remaining** beyond buildable;
the repo's own computed warp-metric demand sits **~33 orders** above the floor.
Two ways to read that, both true: we have covered ~51% of the portal *exponent*,
and ~10⁻¹⁵ of the portal *energy*. The remaining exponent is the part physics has
to buy, and no identified mechanism buys any of it.

**Update since the last brief:** the demand-side audit — until last week the only
unrun axis — **ran on 08-25 and came back negative.** Every warp family on disk
needs 68–75 orders more than the quantum-inequality ceiling allows at its own
duration and sits 31.6–33.2 orders above our supply floor; no timing window exists
anywhere; and component-by-component accounting *widens* the gap ~0.5 orders
(warp metrics starve worst for exactly what static Casimir supplies least).
Negative-energy warp is now measured shut **on both sides** of the ledger. The one
open branch is **positive-energy solitons** (ships, not portals; subluminal;
contested literature) — computations S1-A/B/C are scoped and unrun.

**The honest odds, stated as probabilities over the next 12 months:**

| outcome | odds | why |
|---|---|---|
| Portal feasibility demonstrated | **<1%** | needs ~15 unexplained orders; every named door priced and closed; wall proven on supply and demand sides |
| ≥1 new certified order on supply (M-05) | **~5%** | realistic remaining headroom ~0.4 orders; the 1.85-order theorem cap needs a material with 24× solid electron density |
| Net negative *mass* region (ship physics) | **~0%** | the stack's own plate mass exceeds its negative energy by ~14 orders — the certified number is a component, not a net |
| Positive-energy-soliton branch priced (yes or no) | **~90%** | S1-A/B/C are scoped, cheap, and next in queue |
| Certified ceiling defended + M-03 discrepancy resolved + demonstrator spec (M-06 path) | **~85%** | this is measurement and fab, not new physics |

**Bottom line:** feasibility-in-12-months for the mission as chartered (portal, or
net negative mass) is approximately **0%, and we can now prove why** — which is the
deliverable. What 12 months buys with high confidence is the strongest certified
ceiling on static negative energy anywhere, the closing verdict on the last open
metric branch, and a measurable MEMS-scale device program that stands on its own.
The funding decision should be made on that basis, not on a roadmap to a portal.

*(F4: no portal timeline is stated or implied above; the odds table says the
opposite. F1–F3 clean — nothing here extracts vacuum energy, produces thrust, or
beats a quantum inequality.)*
