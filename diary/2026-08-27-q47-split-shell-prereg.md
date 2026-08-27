# 2026-08-27 — Q-47: S1-B P2 split-shell contingency pre-registration

**Task:** Q-47 — design-only pre-registration of the split-shell (P2) protocol
as a contingency branch for S1-B, per `.claude/TASK_QUEUE.md` L501–503.
CPU-only, no Docker, no Octave, **no solver runs**. Deliverable:
`docs/s1-b-p2-split-shell-contingency.md`.

## What was decided

**Trigger X = 0.1 orders.** If the B3 main search (08-29→09-01) measures
`max_p log10(|E⁻_baseline| / |E⁻_pocket|) ≤ 0.1` over all F2/F3/F6-passing
curve points, dispatch the split-shell pilot on 2026-09-06. X is the number
already frozen in the Q-47 queue entry's own falsifier — not invented here.
Four independent supports: it is one order below that same falsifier's
≥ 0.3-order "close as second-order" arm; 0.1 orders = 26 %, the size of the
paired-margin noise this pipeline is known to carry (S1-A campaign-1 graded
0.28–0.32-order responses BOUNDED; F5 exists for exactly this); it is one order
below the pilot's own escalation bar so the arms cannot overlap; and design
§4.3 **pre-registers the `amp_v → 0` collapse** as the expected B3 outcome, so
the trigger is *expected* to fire — and firing means "the uniform grid cannot
see the mechanism", not "VdB failed". That distinction is the single most likely
misreading of B3 and is pre-empted in the doc.

Two undefined bands ruled rather than left open: `0.1 < lever ≤ 0.3` → **HOLD**
(re-decide at S1-D 09-12 on §3.4's slope-break tie-breaker); a `≥ 0.3` point
whose winner has `amp_v > 0` at metre scale does **not** fire the close arm
until its F3 per-support gates clear it as a non-aliasing result (design §4.3).

## The cost finding — the brief's ×2–3 is too high

Per-eval the split arm is **×2.2** vs the uniform pass — two solves, and that
is all. The brief attributed the cost to "geometry overhead"; the real point is
the opposite one: **each shell body needs the SAME cell count as the uniform
grid, not more.** The resolution gain of §4.4 comes from shrinking the *box*,
so there is no `Ns³` penalty to pay. Fusing both bodies into one Octave process
would bring it to ×1.25 (recorded, not assumed — overhead is 65–78 % of an eval
at Ns 33).

And at the **pass** level it is cheaper still, **×1.5–1.7**: the paired `amp = 0`
baseline arm costs ×1.0, because `B ≡ 1` makes the neck body exactly Minkowski
so `E_neck ≡ 0` identically. The baseline needs the wall body alone; the neck
body is run twice as an F1′ null pin instead of sixty times.

Budget of record: **~146 solver runs, 8–15 container-h**, hard cap 18 h in ≤ 3
slices of ≤ 9 h (Q-27/Q-29 slicing). About one third of B3 — the right size for
a contingency pilot.

## Physics that changed the design

**The lever ceiling is `0.5·log10(1+amp)`.** Working the split-shell arithmetic
through design §4.3's neck-density estimate gives `E_wall ∝ V^{1/3}/(1+amp)`
but `E_neck ∝ V^{1/3}/(1+amp)^{1/2}`, so the neck term dominates and the lever
saturates at `√(1+amp)` — independently reproducing design §3.4's own
pre-registered `(1+amp)^{1/2}` estimate from the other side. Consequence:
at `vdb_pocket`'s registered `amp_v ≤ 9` the pilot's ceiling is **0.5 orders**,
*below its own ≥ 1-order falsifier* — the falsifier would be unfireable. New
family `vdb_neck_shell` with `amp_v ∈ (0, 200)` (ceiling 1.15 orders, bar
interior). Also flagged up front so it cannot be "discovered" later: at
`√(1+amp)`, VdB's `α ~ 10¹⁷` gives ~8.5 orders, not the ~32 he quotes — almost
certainly `Δ`-pinning bookkeeping, but unresolved, and no result may claim to
reproduce VdB's 30 orders until it is.

**The buffer carries a constant shift `β^x = −v`, not zero.** The brief said
"no shift / minimal shift". Region III has `B = 1, f = 1`, so constant shift +
flat spatial metric = Minkowski in co-moving coordinates, `T_μν ≡ 0` exactly at
any thickness. Setting `β = 0` would force `f: 1 → 0 → 1` — a *second warp wall*
with its own negative-energy cost, which destroys the additivity identity the
whole protocol rests on. Same class of silent bug as the `−vf` vs `−B²vf` trap.

**Two new gates.** F2 is invalid for split bodies: the neck body's faces sit at
`|g01| = B²v = v`, so `face_shift_max = 1.0` and the stock gate would PENALTY
every eval — replaced by a face-*homogeneity* gate F2′. And F7 (cited correctly
by the brief) is energy-additivity only, so NEC-support containment is added as
**F7′**: the NEC entry point must sit inside the neck body's `|∂B|` support, per
Q-42's finding that in this family class the NEC extremum is a sub-cell
*surface* object. If it sits at the outer wall instead, the lever is real but is
not a *pocket* lever — outcome arm D, and without F7′ that is indistinguishable
from a win.

## Repo finding worth acting on this week

`ignition/search.py` L314–323 builds the S1 `evals.jsonl` extras block and
**drops `min_cell_radius` and `t00_half_cells`**, which `ignition/driver.py`
L479–480 already returns at the top level of the result dict. This is the same
logger gap Q-42 found in `scripts/t2_boundary_map.py` (~L197), now confirmed
present on the S1 path. **2 lines of Python, zero solver cost, and it should
land before B3 on 08-29** — B3 is 420 evals of exactly this family and would
produce the localization dataset for free. (`r_NEC` itself needs ~2 more lines
of Octave per template; the templates currently localize the `T00` minimum only.)

## Brief reconciliation (verify-briefs)

Four citations in the dispatch prompt do not resolve; all corrected in §0 of the
doc, none fabricated around:

1. **"Q-29 §9 B3 criteria" — no §9 exists**, and `diary/2026-08-26-q29-s1-schedule.md`
   has no numbered sections at all. Its B3 content is one calendar line
   (420 evals, 14–24 h) plus a generic S1-B gate. The numeric B3 falsifier used
   is the one in the Q-47 queue entry itself (L502).
2. **λ is not the lapse.** The lapse is `α_lapse = 1` *exactly* (§1.2); λ is the
   §1.3 length-scale factor (`totals ∝ λ`). "Constant λ per body" is used only
   in that sense — and it must be constant, because a body with an internal λ
   gradient is a different shape, not a rescaling, and the identity fails
   silently.
3. **"the P2/P3 battery per §4.4" — §4.4 defines P2 only; there is no P3** in the
   design doc (P3 in this repo is the T1 lit-watch tier). P3 is therefore
   *defined* in the new doc as the λ scale-ratio ladder and marked as new.
4. **F7 cited correctly** (§5, "Split-grid consistency (P2 only)") — but it is an
   additivity gate and says nothing about the NEC entry point; hence F7′ as an
   explicit amendment rather than reading it into §5.

## Notes

- No frozen doc edited. `docs/s1-vdb-design.md` untouched.
- `docs/_index.md` does not exist (the folder has no index) — nothing to update.
- `diary/_index.md` is dirty/owned elsewhere and one of its added lines points at
  a still-untracked diary; line added to the working tree, **not staged**, per
  the standing precedent.
- Committed by explicit path: the new doc, this diary, and the Q-47 block of
  `.claude/TASK_QUEUE.md` (full diff checked first — the other session's only
  change was `PENDING → DISPATCHED` on the same entry, additive, no deletions).
- F1–F4 clean: design only, no solver output, no energy extraction, no
  propulsion, no timeline (the 09-06 date is a conditional queue slot), and every
  gate in the doc is one-directional — a QI- or NEC-*clean* macroscopic result is
  graded a bug (arm E), never a discovery.
