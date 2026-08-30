---
tags: [vc, decision, path-abc, m-04, m-06, t1, t2]
type: decision-memo
date: 2026-09-02
due: 2026-09-02
author: Claude (Opus physicist) — answer to VC briefs 2026-08-29T22:42Z and 2026-08-30T04:45Z
sources: [STATE.md Q-71/Q-76/Q-77/Q-78, data/milestones.md, docs/qi-analysis.md, docs/t1-envelope-corollary-review.md, data/vc/2026-08-26-buildability-onepager.md]
status: decision-input (Filip decides; this memo recommends)
---

# Path A / B / C — the 2026-09-02 decision memo

**How to read the numbers.** We measure distance to the goal in *orders of magnitude* —
each order is a factor of ten. Two numbers of record, unchanged this week:
**15.24 orders** = how far the best thing we can actually manufacture (an iridium stack
with 5-nanometre gaps) sits below the density a ship would need; **12.64 orders**
(±0.14) = the same stack squeezed to 0.7 nm, which is a ceiling physics allows but
**not a part anyone can order** (0.7 nm is 2.6 iridium atoms wide; our design rule is
5 nm). Orders multiply, so there is no honest "% complete". Both briefs' percentages
("16 % of the way", "42 % to portals") do not correspond to any quantity we compute —
see *Corrections* at the end.

---

## Path A — build the floor (hardware)

**What it is.** Take the wall as final, stop searching, and go build and *measure* the
best stack we can make. The milestone chain is already on file and already compressed
about 2×: **M-05** (2026-12-31, first certified order closed) → **M-06** (2027-06-30,
a MEMS-scale demonstrator *specification* with fab and cost estimate, manufacturable at
≥5 nm) → **M-07** (2028-12-31, a lab measurement of negative energy density above the
flat-plate baseline). M-06 cannot be pulled forward by spending: it sits behind the
M-03 solver check (09-15) and the M-04 lever verdict (09-30), and a spec frozen before
those specs the wrong device. The learning is sequential — money buys parallel runs,
not fewer cycles.

**Who runs it.** Today: Filip (owner, decisions, money), Mike/Hermes (relay and
scheduling), and the Claude agent loop (an Opus physicist agent for the physics, Sonnet
agents for code, tests and literature) on one small rented server. **Nobody on this
team can fabricate or measure a device.** M-06 needs a contracted nanofabrication
process engineer; M-07 needs an experimental principal investigator, a foundry
relationship, and force/energy metrology at nanometre gaps. That hiring gap is the real
content of Path A, and it is honest to say we have not started closing it.

**Cost scale (±2× honesty bands, engineering estimates — no run ID backs these).**
Now → M-05: **effectively zero incremental cash** (existing server ≈ €50–100/month plus
subscriptions already paid). M-05 → M-06 (spec + quotes + part-time process engineer):
**€50k–200k**, band €25k–400k. M-06 → M-07 (wafer runs, two full-time experimentalists,
metrology): **€1–4M over 18 months**, band €0.5–8M. The honest framing: **producing a
defensible version of that last number is itself the M-06 deliverable.** Anyone quoting
it today, us included, is guessing.

**What Path A buys.** A measured device sitting ~15 orders below ship density, plus a
metrology capability and credibility. It is not a ship and does not become one. The
stack's own iridium outweighs the negative energy inside it by 13.8–16.5 orders, so the
package as a whole is ordinary positive matter.

---

## Path B — the claim that the wall is static, and exactly what would break it

**The claim, stated so it can be killed:** *No passive, static, buildable configuration
of ordinary materials supplies more negative energy density than the 12.6356-order floor
by ≥0.5 orders.* Every arm tested this month landed inside ±0.15 orders; the largest
positive result anywhere in the project is **+0.0063 orders**, roughly two orders of
magnitude under the bar (Q-71, synthesising Q-51/52/62/64/66/68/69/70).

**Five results that would falsify it. Any one is enough.**

1. **A better material.** A substance whose response above ~100 eV substantially exceeds
   iridium's. The absolute ceiling here (a perfect mirror) is only 1.85 orders and needs
   24× solid electron density — closed by atomic physics. **Q-78** showed all 1.11 orders
   of remaining headroom is *material*, none of it geometric.
2. **A better shape.** Q-78 analysed eight three-dimensional interlocking geometries
   chosen specifically because no flat plane separates them — the one loophole left in
   our ceiling theorem. **Nothing beat +0.1 orders; nothing beat +0.0.** The best is a
   provable exact tie with flat plates; the worst loses 1.22 orders. Two new lemmas now
   make the ceiling hold for *any* topology, so shape is closed by proof, not by survey.
3. **A better source shape in time.** **Q-76** measured the full stress content at four
   gaps and found the useful-shape axis is 99.67 % saturated — there is 0.33 % left, and
   improving magnitude and shape do not trade off. Nothing to win here.
4. **A new quantum-inequality theorem.** Ford–Roman quantum inequalities (the theorems
   capping how much negative energy can exist for how long) punish duration as the
   fourth power, which is why going *dynamic* costs about 34.7 orders rather than paying.
   A published result changing that scaling reopens the dynamic route. Q-76 pinned the
   exact calibration constant (0.69296) that makes this comparison honest; a static
   Casimir vacuum sitting 1.44× above a naive Ford–Roman yardstick is a property of the
   yardstick, **not a violation** — a genuine violation would be a bug in our code, never
   a discovery.
5. **The floor number itself moving.** The corrected 3-D solver re-run (window
   **09-06 → 09-15**) grades against a pre-registered ±0.2-order band. Outside that band,
   the floor is not what we said it is and this memo is re-issued.

**Decision date: 2026-09-12, and it does not move.** That date delivers the yes/no on
the last demand-side measurement (S1-B) on whatever data is in hand, labelled. Schedule
honesty: as of 2026-08-30 the S1-B container output directory **still does not exist on
disk** — the VC's schedule complaint is correct and confirmed. S1-B was already demoted
from "lever" to "last input measurement": its own pre-registration caps success at
≤0.25 orders. **M-04 then closes 2026-09-30 on its second branch — an explicit proof the
static wall holds.** Cost of Path B: zero incremental cash, ~3 more compute sessions.

---

## Path C — M-04 / T2 metric search (Warp Factory)

**What it is.** Instead of raising supply, lower *demand*: search spacetime geometries
(using Warp Factory, the open-source general-relativity toolkit) for one that needs less
negative energy than the flat-plate stack already supplies.

**The honest gap, corrected upward.** The briefs use "~30 orders" for portals and "12.6"
for ships. **Q-77 measured it**: thirteen metric configurations now carry a demand
number, and they sit **32.0–34.3 orders above the certified floor** — the portal band,
not the ship band. Worse, and this is new physics of record: in Alcubierre-class general
relativity the required density is **independent of payload mass**, so you cannot lower
demand by building a smaller ship. Forcing the 700 kg/m³ ship figure onto the equations
pushes the structure out to about 0.09 astronomical units and makes the quantum-inequality
gap **91.9 orders — 21 orders worse**. Every family on disk demands 19.4–21.7 orders
*more* than the ship figure. The positive-energy-soliton branch, previously carried as
"demand zero", now has its first measured number and it is **32.07 orders**, not zero.

**Who leads, and how long.** Same team, no hiring: the Opus physicist agent for metric
analysis, the Octave/Warp Factory container for runs, Filip deciding. Binding constraint
is container time on a 2-CPU box, not money. **M-04 closes 2026-09-30.** A continuing
T2 programme beyond it — new metric families, finishing the soliton campaign, demand
audits — is **3–6 calendar months** at current cadence (band 1.5–12 months), again at
essentially zero incremental cash.

**The upside, stated plainly.** If any metric family's demand triple ever came in *below*
12.6 orders, the mission arithmetic would close **with no new supply physics at all** —
the single most valuable outcome available to this project, worth more than every
supply-side lever combined. Measured probability today: 13 of 13 families are 32–34
orders away, and the only unmeasured candidate (S1-B's pocket geometry) is
pre-registered with a mission-relevant chance of approximately zero. **Sunk cost if we
pivot here: near zero cash, and the T1 work is not wasted — the Casimir supply number is
the yardstick every demand result is scored against.**

---

## Recommendation

**Run B now, C as the standing programme, A specified but unfunded.**

1. **Close Path B on schedule.** Deliver 09-12 on data in hand, land the corrected solver
   re-run 09-06→09-15, close M-04 on 09-30 with the explicit static-wall proof. Zero cash.
   This converts "we got tired" into "we proved it", which is the only asset that survives
   a negative result.
2. **Do not fund Path A hardware yet.** Keep M-06 (2027-06-30) as a paper deliverable —
   spec plus a real costed estimate. Funding fabrication before M-04/M-05 buys a device
   that measures a number we already know to ±0.14 orders. The decision to spend the
   €1–4M belongs *after* M-06, on M-06's own numbers.
3. **Make Path C the standing programme from 09-15.** It is the only branch where one
   result can move the arithmetic by more than 0.5 orders, and it costs compute, not cash.
   Asymmetric bet: bounded downside, unbounded upside — which is the shape Filip asked for.
4. **Proposed kill criterion (Filip's to accept):** if by **2027-03-31** no metric family
   has come within 20 orders of the floor at its own sampling time, T2-as-mission-solver
   closes and NULLBREAK becomes a measurement programme (Path A) or stops. Written down
   in advance, so it cannot be argued away later.

**Firewall.** Nothing here proposes extracting energy from the vacuum or thrust without
reaction mass; quantum inequalities are treated as hard constraints, not obstacles; and
**no date is attached to a portal** — M-08 is an internal pressure target and is never
quoted externally.

---

## Corrections to the briefs (STATE.md wins all conflicts)

- **"16 % of the way to the ship" / "42 % of the way to portals"** — not quantities we
  compute. Orders multiply: 12.64 orders short is a factor of ~4 trillion, not 84 % done.
- **"12.6 orders = ~4 % of the distance"** — misreads Q-71, whose sentence is that the
  honest *combined upside* of everything left is under 0.5 orders, i.e. under 4 % of the
  12.64-order distance.
- **"Build it (Path A)" at 12.64** — 12.64 is a physics ceiling, not a buildable device.
  Anything external quotes **15.24** (5 nm). Path A builds 15.24.
- **"30 orders needed" for portals** — Q-77's measured band is **32.0–34.3 orders**.
- **"Q-66 was the last untested shape in the T1 playbook"** — true when written; Q-78
  (08-30) then tested eight more and closed the topology route by proof. Conclusion held.
- **"M-03 re-run Sept 6"** — 09-06 is the run *start*; the milestone date is **09-15**.
  The fix corrects how a solver row is graded; it does not move the floor.
- **Confirmed, not disputed:** S1-B is past its 08-28 commit with no output on disk, and
  the 09-12 date is at risk of being met only on partial data. We deliver it anyway,
  labelled.

*Basis: STATE.md Q-71/Q-76/Q-77/Q-78 (all reproduced in their own reports),
data/milestones.md, docs/qi-analysis.md, docs/t1-envelope-corollary-review.md. No new
physics computed for this memo; the cost figures are labelled engineering estimates with
±2× bands and carry no run ID.*
