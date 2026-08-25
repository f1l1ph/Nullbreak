---
tags: [simulationist, t2, s1-d, demand, supply, crossing, chart, f3]
type: report
date: 2026-08-25
task: S1-D — supply-vs-demand crossing chart (ADR-004 Task S1-D; docs/s1-vdb-design.md)
scripts: scripts/t2_crossing_chart.py
artifacts: data/t2_search/s1d/crossing_chart.{json,png}
compute: pure-CPU, no Docker/Octave. Every number is a number of record from a
         cited source (N8 floor-volumetric, Q-18 demand-side, S1-A this wave).
status: final
---

# S1-D — the supply-vs-demand crossing chart

## §0 What this is

The chart the literature does not have (docs/s1-vdb-design.md §1, ADR-004 Task
S1-D): every known **supply** of negative energy density, every **demand** a
warp metric family places on it, the **QI ceiling** at transport durations,
and the orders between all of them — on one log10 axis. Pure-CPU synthesis;
nothing new is computed beyond the recorded numbers.

## §1 The chart (log10 J/m^3)

| side | quantity | value (J/m^3) | log10 | source |
|---|---|---|---|---|
| supply | certified Casimir floor (0.7 nm Ir stack) | 1.456e7 | 7.16 | N8 |
| supply | buildable today (5 nm Ir stack) | 3.615e4 | 4.56 | N8 |
| supply | dark energy (cosmological) | ~1.8e-9 | -8.74 | order-of-mag |
| **target** | **SHIP (700 kg/m^3)** | **6.291e19** | **19.80** | ruling |
| demand | lentz_smoothed champion | 2.2105e40 | 40.34 | Q-18 |
| demand | gen_alcubierre best | 2.2010e39 | 39.34 | Q-18 |
| demand | warp_shell_tov best | 1.4628e39 | 39.17 | Q-18 |
| demand | warp_shell_poly eos-floor | 6.03e38 | 38.78 | Q-18 |
| S1-A | TOV best floor (this wave) | 4.19e40 | 40.62 | S1-A |
| S1-A | POLY best floor (this wave) | 1.43e40 | 40.16 | S1-A |
| QI | ceiling @ tau=1e-8 s | -3.7e-38 | — | Ford-Roman |
| QI | ceiling @ tau=1e-6 s | -3.7e-46 | — | Ford-Roman |

## §2 The orders of magnitude (the whole story on one table)

| gap | orders |
|---|---|
| ship above certified floor | **12.64** |
| ship above buildable | **15.24** |
| dark energy below ship | 28.5 |
| worst demand (lentz) above certified supply | 33.2 |
| best demand (poly) above certified supply | 31.6 |
| S1-A best floor above zero | 40.2 |
| QI ceiling @ 1 us below ship | 57.2 |

The chart makes the two walls visible at once:
1. **Supply side:** the certified floor is 12.6 orders below the ship, and the
   only "free" supply the universe offers (dark energy) is 28.5 orders below —
   16 orders worse than our own best Casimir floor.
2. **Demand side:** every T2 family needs its negative density 31.6–33.2 orders
   ABOVE our supply — i.e. the demand curve sits ~19 orders above the ship
   target itself. The S1-A floors (positive-energy branch, this wave) sit ~40
   orders above zero, i.e. no structural lever gets a soliton near zero
   violation.
3. **QI:** the ceiling falls as tau^-4 — at a 1 us transport duration it is 57
   orders below the ship target. Static Casimir survives only because it is a
   ground state at its own light-crossing time (the roadmap's ×1.44
   coincidence).

## §3 Reading for the mission

The chart is the one-slide answer to "where does the ~15 orders come from":
- it does not exist on the supply side (all levers priced and closed, dark
  energy 16 orders worse than our floor),
- it does not exist on the demand side (demand is 31+ orders above supply —
  shrinking the required *density* is the only axis with orders-scale room,
  and S1-A just bounded that axis too),
- the S1-A/S1-C3/R3 results (all positive-energy soliton routes closed or
  bounded) mean the demand side has no known mechanism to bring it within
  reach either.

Consistent with M-04's "wall proven on both sides" branch. The chart is the
deliverable that travels with any M-04 verdict.

## §4 F3 / firewall

No new physics claimed; every number is a recorded value on a shared log10
axis. No QI violation claimed (QI rows are ceilings, negative = the density
that would be QI-legal). No propulsion claim, no FTL claim, no bare-eta
framing.
