---
tags: [t1, casimir, q-66, interdigitated, scuff-em, null-result, diary]
type: diary
date: 2026-08-29
task: Q-66 — interdigitated-topology Casimir gap
---

# Q-66: I measured the last formal void, and it is worth less than nothing

Q-34 closed the N4 §2b interlocking void on paper in August: a generosity
ledger gave the realizable ceiling **+0.061 orders** over the 12.6356 planar
floor, and the brief-scale cell was shown unmeshable. What Q-34 could not do
was *measure* the one factor it had to grant — the beyond-planar
non-additivity allowance `X_beyond`, set to 1.15 from our own +7–14 %
corrugated-sweep excesses. Q-66's whole job was to replace that grant with a
number.

**The number is 0.714.** Not 1.15. Below one.

## What I actually did

Designed a nanoscale interdigitated comb — period 2.8 nm, teeth 0.7 nm wide
and 2.8 nm deep, sidewall gap and tip-to-floor gap both 0.7 nm, upper comb
offset half a period so the teeth interlock by 2.1 nm — meshed it as two
structured gmsh extrusions, and ran it against a flat Ir pair at the same
gap, same panel size, same ξ grid, same BZ order, same material block, same
image. Five SCUFF rows, 4.8 h of container, peak RSS under 50 MB.

Local additivity says this comb should deliver **2.0165 × the flat pair per
unit footprint** (its facing area at 0.7 nm is exactly twice its footprint).
It delivered **1.4393 ×**. X = 0.7138, gain = **−0.1464 orders**. The coarse
mesh says 0.7583. The gate was +0.05. It is not close: to fire, the comb
would have had to be 57 % stronger than it is.

## The three things I did not expect

**1. The interior of an interdigitated comb IS the planar stack.** Standing
deep inside the interlock and looking along x, the structure reads
`Ir(0.7) | vac(0.7) | Ir(0.7) | vac(0.7) | …`. That is the N8 multilayer
rotated 90°. The topology that was supposed to escape planar additivity is
*locally planar everywhere except at its edges*. Once I charged the sidewalls
the alternating-stack energy instead of the bulk-pair energy (φ_slot = 0.805,
a TMM number whose helper reproduces the frozen record's φ_film(t\*) = 0.6808
as 0.6784), **46.5 % of the entire shortfall evaporated into physics the N8
record already charges itself.** The remaining 53.5 % is the only genuinely
topological part — and it is negative too, because every facing patch here is
1–3 gap widths wide, so every patch pays an O(s/L) edge deficit. The only new
thing interdigitation brings at this scale is edges, and edges cost energy.

**2. Q-34's own mechanism reproduced itself channel by channel.** Q-34 wrote,
from stereology alone: "interlocking walls are lateral features, films are
vertical ones — a planar film can be t\* = 0.52 nm thin while a
self-supporting finger cannot, so interdigitation *loses* packing at every
buildable scale." Measured: the comb **wins +5.7 % on energy per unit facing
area** (0.7 nm teeth are less translucent than a 0.52 nm film) and **loses
46 % on facing area per unit volume** (Σ = 0.4405 vs 0.8195 nm⁻¹). Net −0.246
orders in the record's currency. I did not set out to test Q-34's stereology;
it fell out of the ledger.

**3. SCUFF's dielectric path is not mesh-converged at 0.7 nm — and I only
found it because of a control I nearly skipped.** The flat Ir pair moves
**−32 %** under one mesh halving, *away* from the TMM reference, ending at
0.662 of it. That looked like it might invalidate everything. So I ran a PEC
flat at the identical cell and mesh, where the answer is known exactly: it
came out at **+8.3 %** (M-03's square cell: +2.7 %). So the geometry, mesh,
lattice and BZ machinery are sound at the few-percent level, and the large
M-03 Ir miss (ratio 0.6185, the thing that put the floor "under review") is
**specific to the two-current dielectric REGIONS path**, where refining makes
it worse. That is a Q-67 finding I was not looking for, and it cuts against
the comfortable reading: nobody should treat the M-03 Ir miss as evidence
about Lifshitz until this is understood.

## Judgment calls, logged

The brief nominated period ~1 µm. I refused it with arithmetic and replaced
it, on my own authority (precedent: rule directly, write it down). At panel =
gap/2 that cell is 3.27e7 panels, 9.8e7 unknowns, a **154 PB** matrix and
~8e8 years of LU — 7.8 orders past the box's RAM. But the *physical* reason
matters more than the cost: at Λ/s = 1429 non-additivity is confined to
~7e−4 of the facing area, so the brief's geometry is a null **by
construction** — it is PFA territory where flat-plate physics trivially
dominates. Measuring the bound where it cannot break is not a test. At
Λ = 4s every point of the structure is within ~1.5 gaps of a corner, which is
where the effect is maximal. If it does not appear there, it does not appear.

I also killed a PEC-comb control after it started. It would have isolated the
topology residual with zero modelling — genuinely nice — but at ~2.7 h for a
confirmation that could not change any verdict, against a decomposition
already validated two ways against the frozen record. Traded it for a 40-min
depth-trend row instead. Recorded rather than quietly dropped.

## What went wrong, honestly

The pre-registered G1 gate (rectangular-cell flat within ±5 % of M-03's
square-cell flat) **missed, at +7.1 %**. I did not re-band it. The PEC control
explains it as a unit-cell-shape systematic of the same sign and size that
cancels in the ratio — which is the argument, not an excuse, and the report
says "MISS" in the table. My cost model also underestimated the fine comb by
40 % (predicted 2.6 h, actual 3.7 h) and I had to restart the driver twice to
reorder the queue; the second restart was to raise a timeout that would have
killed the headline row 90 minutes in. Catching that before it fired was
worth more than the 5 minutes it cost.

## Where this leaves T1

Every correction found today went against the hypothesis: the G1 miss, the
translucency charge, the edge deficit, the packing loss. That is the F3
signature of a real result rather than a bug. The static bound structure had
exactly one unpriced void left; it now has a measurement, and the measurement
is negative. 12.64 and 15.24 are untouched — nothing here moves the floor. It
removes the last reason to believe the floor can be beaten by **rearranging**
matter. If the floor moves, it will be because someone changes the material's
optics, not its shape.
