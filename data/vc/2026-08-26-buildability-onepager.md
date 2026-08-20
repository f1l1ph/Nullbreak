---
tags: [vc, buildability, fab, milestones, n8, onepager]
type: onepager
status: frozen
date: 2026-08-20
due: 2026-08-26
author: Claude (Fable, primary worker) — VC COMMAND 6
audiences: [investor, founders-board]
sources: [N8 2026-08-06-floor-volumetric.md §8.2, lever roadmap 2026-08-26, audit 2026-08-22, data/milestones.md]
---

# Buildability one-pager — why 15.24 is the honest number, 12.64 is not a device, and neither is a ship

**One paragraph.** We measure progress in *orders of magnitude* — each order is a factor
of ten. The ship needs negative energy packed about as densely as mass is packed in
gasoline (700 kg/m³ equivalent). The best thing we can actually manufacture — an iridium
stack with 5-nanometre gaps — delivers a density **15.24 orders** (about 17 quadrillion
times) below that. The best thing *physics* allows for this material — the same stack
squeezed to 0.7-nanometre gaps — is **12.64 orders** below (central value; honest band
12.15–13.00, realistic 12.9–13.0 once known one-sided systematics are charged). The second
number is a ceiling on paper, not a part we can order. And both numbers are the *cargo*
only: the iridium that holds the cargo outweighs it by 13.8–16.5 orders, so the package as
a whole is not negative at all. Nothing here is the ship; this page says why.

## For the investor — the three facts behind demand #3

**1. The 12.64 floor is not buildable, and no budget changes that.** A 0.7 nm gap is
2.6 iridium atoms wide (one atom ≈ 0.27 nm). At that scale a "gap" is no longer a smooth
slot: the surfaces are lumpy at the atomic level and, left to themselves, they snap
together (adhesion). Our own report sets the floor there *because* of granularity and
adhesion, not because the model runs out. The most aggressive lithography the project
allows itself is **5 nm** (a fixed design rule, ADR-001; the industry's best transistor
features are in the same range). Pushing to 2.5 nm — the stretch point — would buy only
~1 order (14.3), and 2.5 → 0.7 nm is the remaining 1.6 orders that atoms will not give up.
Money buys more fab runs; it does not make atoms smaller.

**2. Container vs cargo — the net is positive.** The negative energy lives in the empty
gaps; the iridium walls are ordinary positive mass. At 5 nm the walls are about 11,000
kg/m³ of plate against 4×10⁻¹³ kg/m³ of cargo — **28 quadrillion to one** (16.45 orders).
At the 0.7 nm floor the ratio improves to **59 trillion to one** (13.77 orders) — better,
still overwhelmingly positive. Every "orders from ship" figure we quote is a *component*
number, by design: it is what the physics can supply, not what a vehicle would net. Nobody
has a way to lighten the container to zero; that is part of why the supply wall is a wall.

**3. The fab milestones are already compressed ~2×; they cannot be compressed by spending
more.** From `data/milestones.md`: **M-06 (2027-06-30)** — a MEMS-scale demonstrator
*spec* with fab and cost estimate, manufacturable at ≥5 nm; **M-07 (2028-12-31)** — a lab
*measurement* of negative energy density above the flat-plate baseline. (Correction to the
brief: 2030 is not a fab date; M-08 is an internal pressure target and is never quoted.)
Why no earlier: M-06 sits behind M-03 (09-15, 3-D solver check of the floor geometry),
M-04 (09-30, lever verdict) and M-05 (12-31, first certified order closed) — a spec frozen
before those would spec the wrong device, and six months from M-05 to a costed spec is
already the tight number. M-07 then needs design → foundry run → metrology → fix, and the
learning is sequential: a second parallel fab run does not shorten the loop, it only repeats
the first run's mistakes faster. Measuring Casimir energy at 5 nm gaps between metal
surfaces is frontier metrology (roughness, adhesion, stray surface charge), so eighteen
months spec-to-measurement assumes no failed run. Asking for a 2029 date to become 2027 is
asking for zero iterations.

**Your "84 %" and "101 %".** Orders are multiplicative, not a percentage bar. "12.64 of
15" is still 4 trillion× short; "15.24" is 17 quadrillion× short, not "barely above
target". There is no metric on which we are near the ship.

## For founders / board — what to do with this

* **Number of record for anything external: 15.24 orders (buildable, 5 nm).** Quote
  12.64 only as "the physics ceiling for this material, not a device", with its band.
* **Never quote a density without its container.** Any ρ figure goes out with the
  plate-mass ratio next to it (13.8–16.5 orders). The 2026-08-19 VC update's "13.7 orders,
  all static levers stacked" was wrong in both directions and is superseded.
* **Do not sell M-06/M-07 as pullable.** They are the honest 2×-compressed dates; slip
  from them is reported early, not hidden. What *would* move them earlier: M-04 finding a
  real lever (changes what we spec, not how fast fabs run) — currently the roadmap and its
  independent audit say the static wall holds and nothing reopens.
* **What changes this page:** (a) P1 demand-side result (T2 scope, due 09-02) showing a
  metric that needs far less than the flat-plate number — that moves the *target*, not
  the supply; (b) M-03 failing — then even 12.64 is not certified and this page is
  re-issued downward; (c) a sub-5 nm process with measured stability — no candidate exists.
* **Firewall reminder:** F4 applies to portals; the ship date is internal pressure only.
  No public date, no "% to ship" outside this board.

*Basis: N8 floor report (§8.2 mass table, 2.58 atomic diameters), lever roadmap
2026-08-26 + independent audit 2026-08-22, data/milestones.md. Nothing new computed.*
