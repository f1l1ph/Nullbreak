# Q-105 — P2 Feibelman d-parameters for Ir(111): DISPATCH REFUSED (ruling)

**Date:** 2026-09-01 · **Session:** simulationist (Fable) · **Verdict: task
closed without execution — its central input does not exist, its premise is
stale, and the computation it asks for is already DONE and frozen. Third
dispatch of the same item (Q-24 executed, Q-80 refused, Q-105 refused).**

## Ruling

Q-105 asked: "Source Feibelman d-parameters (d_10, d_12, d_11) for Ir(111)
… prioritize ab initio (DFT + LEED fit) … Recompute E_flat for Ir/vacuum at
0.7 nm using the sourced d-parameter instead of ±0.1 nm bracket. Re-quote
floor ρ_floor … compare to the old ±0.4-order spread." Per the standing
verify-briefs policy it was cross-checked against the frozen record before
any Opus agent was dispatched. It fails on four counts:

1. **The input does not exist — re-checked today.** The frozen literature
   verdict (P2 2026-08-25 `2026-08-25-feibelman-ir.md`, 612 k characters of
   d-parameter literature, iridium zero times; Q-56 fresh sweep; Q-80 ruling
   2026-08-30) is that **no Feibelman d-parameters exist for Ir or any 5d
   transition metal**. Two fresh web searches on 2026-09-01 ("Feibelman
   d-parameter iridium Ir(111) d_perp ab initio TDDFT"; "d-parameter iridium
   surface response centroid induced charge 5d metal") return only the
   already-inventoried noble-metal / jellium sources (Gonçalves 2020;
   Optica 8, 710 (2021) Ag/Au/Cu; Nanophotonics 2021/2023 formalism papers;
   Zhang & Ding PRL 2025 Ag/Na) and unrelated Ir(111) magnetism/oxidation
   work. Nothing to "source", "validate" or date-stamp.

2. **"d_10, d_12, d_11" is not Feibelman notation — the brief conflates
   two different things.** Feibelman's surface-response functions are two
   complex frequency-dependent centroids, d⊥(ω) and d∥(ω) (P. J. Feibelman,
   Prog. Surf. Sci. 12, 287 (1982)). Subscripted d_12 / d_23 is the LEED
   *interlayer-spacing* notation (Δd_12 = relaxation of the first-to-second
   layer distance). A LEED I(V) fit yields a ground-state geometry number,
   which fixes where the *geometric* surface plane sits; it says nothing
   about the dynamical induced-charge centroid d⊥(iξ) that shifts the
   *reflection* plane. The former is already the definition of s in every
   repo E_flat; the latter is what P2 built machinery for and what does not
   exist for Ir.

3. **The premise is stale by three days short of a month.** "Currently T1
   supply uses rigid ±0.1 nm … ±0.4 orders" was true until 2026-08-29. The
   P2 floor integration (`2026-08-29-p2-dparam-integrated.md`,
   `scripts/t1_floor_volumetric.py` `--rp-mode dparam` DEFAULT) replaced the
   rigid proxy with the per-ξ Ir d⊥(iξ) curves of Q-39/Q-56 (four
   independent routes off iridium's own tabulated ε(iξ), 1–35 eV band
   carrying 83.0 % of the floor energy): governing band **12.5038–12.7861
   orders, half-width ±0.1411, ×2.17 narrower than the legacy ±0.3064** —
   a 54 % reduction. The brief's own success criterion ("tighten this
   systematic by ≥50 %") was met a month ago; ±0.1411 already IS the
   post-Feibelman band. Q-95 (2026-08-31) then bounded the same axis from
   the structural side (per-interface d-parameter Fresnel BC inside the
   Airy recursion; interaction ≤ 0.002 orders on the record path).

4. **The 0.7 nm recomputation is done and pinned.** `E_flat_dpar` in
   `scripts/t1_feibelman_ir.py` (Q-24, 11 pins) evaluates the Ir/vacuum
   flat pair at 0.7 nm with per-ξ d⊥; its energy-matched equivalent rigid
   shift δ_eq(M4, 0.7 nm) = +0.003385 nm is pinned to nine significant
   figures (P2 integration pin P12; Q-95 gate). Q-39 proved |d⊥| = 1 Å maps
   to ≤ 0.089 nm equivalent shift palette-wide. Every number the brief asks
   to "re-quote" is a frozen artifact: u\* = 1.4559003e7 J/m³, 12.6356 orders,
   ±0.1411 (`data/artifacts/p2-dparam/floor_dparam.json`).

## What remains genuinely open

Unchanged from Q-80: **RIG-P2** — a TD-DFT / jellium-plus-5d computation of
d⊥(iξ) for Ir. Error-bar job on ±0.1411, not a lever, filed as a rig. If
the queue wants this axis moved, the task is "fund RIG-P2", not another
literature lookup: three sweeps in five weeks have returned NULL.

## Recommendation to the queue writer

Retire "Feibelman d-parameters for Ir" as a dispatchable item. Before any
P1/P2 dispatch, grep STATE.md and `theorist/_index.md` for prior runs; the
±0.1 nm / ±0.4-order premise should not appear in a brief again.

## Headline invariants

12.6356 / ±0.1411 / 15.24 / u\* untouched. No computation run, no Opus
spent. F1–F4 clean.
