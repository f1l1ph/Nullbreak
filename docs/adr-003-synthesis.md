---
tags: [ignition, phase6, synthesis, adr]
type: analysis
status: living
date: 2026-07-11
---

# ADR-003 synthesis — the two-gap attack: results to date

**Program** (decisions/2026-07-11-adr-003-two-gap-attack.md): attack the
two obstructions the paper quantified — (i) the negative-energy requirement
itself via the TOV mass/pressure mechanism; (ii) the Ford–Roman duration
penalty via QI-aware objectives.

## D1 — QI-violation-factor objective: BUILT, then closed (see D2)
Driver-level wall-thickness proxy + `qi` score; 3 unit tests; the objective
functions correctly as code and fails as physics at search-affordable
resolutions (below).

## D2 — QI-weighted searches: ATTEMPTED → WITHDRAWN
Initial salvage suggested ~4 orders of QI-factor improvement; the
per-optimum re-derivation (docs/preprint/addendum-qi.md) showed the gains
were thickness-proxy artifacts at the grid floor — the one resolvable
comparison shows ≈ no improvement, and the kill trigger is tripped.
Deliverable that survives: the objective design, its hardening
requirements, and the fourth documented objective-exploit — the τ⁴
*analysis* stands; the τ⁴ *search* needs finer grids than this hardware
affords.

## D3 — TOV compactness map: COMPLETE, robustness-gated
The constant-density route is **bounded**: 37% peak-NEC reduction
saturating hard near Buchdahl (floor ≈ −6.2e40 at R1=6; last step buys
2.5–3.3%), while integrated negative energy grows 27×. Resolution- and
geometry-checked. The floor is the result; the peak-vs-total trade is the
paper's measure-dependence lesson reappearing inside one family's mass
axis. Data: data/t2_search/compactness_sweep.json.

## EOS extension (Phase 7): COMPLETE — THE FLOOR MOVES
A causal polytrope at Γ≈1.7 lowers the peak-NEC floor **38–42%** below
constant density AND total negative energy 43% — both metrics together, no
trade. Resolution-stable at the optimum (+0.1%) vs +6.5% baseline drift;
generalizes across compactness (−27% at rsf=0.5); anchored (Γ=8 → native to
4.1%); boundary-clean by construction. D3 reframed: constant density is the
worst causal polytrope — its "saturation" was the acausal idealization's
property. Family `warp_shell_poly` integrated. Next levers: pressure
anisotropy; joint EOS+shift search. Diary: 2026-07-11-eos-floor.md.

## Program scoreboard
| line | status | citable output |
|---|---|---|
| (i) matter-structure route | **productive — headline result** | bounded const-density TOV + EOS-mobile floor (−38–42% at Γ≈1.7); anisotropy axis open |
| (ii) duration route | closed on this hardware | objective design + exploit taxonomy entry #4 |

The honest pattern of Phase 6: one route produced a bound, the other
produced a documented failure mode — both are publishable, and both were
separated from wishful readings by the same gates that built the paper.
