---
tags: [diary, t1, materials, review, bound, casimir]
type: diary
date: 2026-08-03
---

# 2026-08-03 — Reviewing the envelope corollary: confirmed, with one
# finding that matters for the next container run

CPU-only, no Docker. run-002 still owns the container (no `summary.json`
yet), untouched. Task: the Month-1 item at the top of
`docs/t1-material-levers-plan.md` §8 — independently reproduce the §3
envelope corollary's ×1.025 and ×1.275 before those numbers get cited
anywhere else, check the derivation against theorist §1.3 Steps 2/4/5, and
commit a script plus a verdict.

## Outcome

Confirmed. Both ratios reproduce to 0.001% and 0.000% against the doc, on
two quadratures that share nothing but physics: the log-grid trapezoid in
`lifshitz_ref.py` and the Gauss–Legendre/Möbius family in
`lifshitz_multilayer.py`. Deliverables: `scripts/t1_envelope_review.py`
(has a `--check` CI mode) and `docs/t1-envelope-corollary-review.md`.

The derivation holds. The corollary's claim that it needs no hypotheses
beyond the parent theorem's is right, and the reason is slightly nicer than
the doc says: the envelope doesn't *drop* hypothesis (vi) "both bodies the
same material," it **restores** it — the comparison configuration is
`ε_env | vacuum | ε_env`, symmetric, so the corollary lands back inside
(B1)'s hypothesis set instead of extending it.

## Five things worth writing down

**The one that could actually bite: (B2) is about a pair, not a body.** §3
says "any body composed of those materials." It has to be *both* bodies. The
next container job in the queue is T1-26, the PEC-limit rerun — a PEC plate
against a palette plate. Its predicted `|E/A|` sits far above the 2.64e-4
envelope cap and that is entirely correct; the applicable ceiling there is
the PEC one, 3.4672e-3. If someone reads §3 quickly and gates a PEC row
against an envelope cap, they'll flag a good run as a bug.

**The ceiling is provably unreachable.** `ε(iξ)−1` is a Stieltjes transform
for any passive medium, hence real-analytic; `ε_env` has a corner where the
max switches material (Au→Si at 5.30e15 rad/s, slopes differing ~7×), so no
passive material has that response. The bound is still valid — the proof
only ever dominates the integrand pointwise in (ξ,k) — but ×1.275 is a
strict cap, not a target. Best *realizable* stack found: Si(10nm)/Au on both
plates, ×1.133, which independently reproduces §6b's ×1.133 as a by-product.

**SiO₂ is doing no work in the full-palette envelope, and ×1.275 died the
same afternoon.** `ε_Si > ε_SiO₂` at every frequency — no crossing anywhere
— so `env{Au,Si,SiO₂}` is identically `max(ε_Au, ε_Si)`. That makes ×1.275
an Au/Si number, fully exposed to §6b caveat 1's Si model risk. I estimated
that risk by patching the old model's `ε_inf` from 1.035 to 1, and got
×1.260 — 1.2% *softer*. Then the parallel session landed a real Si `ε(iξ)`
(4-oscillator Franta/Henke fit) mid-task, and the true answer is ×1.3036 —
2.2% *harder*. The `ε_inf` offset was the smaller error and pointed the
wrong way; what the example model was really missing was high-frequency
oscillator strength. Lesson worth keeping: a one-parameter patch estimates
the *size* of a model risk, not its *sign*. Number of record is now
×1.304 / 2.7022e-4 J/m². ×1.025 contains no Si and is untouched.

**A phrasing trap in the T1-ML demotion.** "At most 2.5% headroom over the
pure-Au number" compares *ceilings*. The champion sits at 49.0% of the
{Au,SiO₂} ceiling, so the corollary still permits ×2.04 over the champion —
the same ~2× shape headroom (B1) already allows any Au design. The demotion
is correct as physics (multilayering buys no material prefactor) but the
sentence reads like "a multilayer can gain at most 2.5%," which isn't what
was proven.

**The falsification attempt found nothing, and that's informative.** 3321
stack pairs at 5 nm, both plates varied over bulks, coatings and periodic
stacks; worst case 88.71% of the full-palette ceiling, and 97.58% of the
{Au,SiO₂} ceiling — reached by plain bulk Au. So the {Au,SiO₂} envelope is
nearly saturated by the trivial configuration: a real constraint, not a
loose one. Scope limit stated in the note: 1-D flat stacks only, so the
corrugated/3-D reach of the corollary rests on the analytic argument alone.

## Process notes

Wrote a general N-layer TMM inside the review script because both existing
scripts only reach one coating on one plate, and the falsification test
needs stacks on *both*. Mid-task a parallel session committed
`lifshitz_nlayer_E_per_A` into `lifshitz_multilayer.py` (a different Month-1
item), so I pinned against that too — three implementations, 8/8 pins at
≤0.002%. The duplication is deliberate here: an independent review that
imports the thing it's reviewing isn't independent.

Also caught and fixed a bug in my own stress test before it could flatter
the result: the {Au,SiO₂}-only subset was selected by substring matching on
labels, and `"Au(1)/SiO2"` contains `"/Si"`, so every SiO₂-substrate stack
was being silently excluded from the sub-palette check. Replaced with an
explicit material set carried alongside each stack, and halved the loop by
plate-swap symmetry while I was there.

## Handoff

**Not updated: `STATE.md`, `diary/_index.md`, and
`docs/t1-material-levers-plan.md`.** All three had uncommitted in-flight
edits from the parallel §5.1 reflection-plane task at write-up time, and
staging them would have committed another session's unfinished work. Only
my three new files are committed. Outstanding, for whoever lands next:

- point the plan doc's honesty note ("the §3 envelope corollary … has had
  **no independent review**") at `docs/t1-envelope-corollary-review.md`;
- restate §3's ×1.275 row as **×1.304 / 2.7022e-4 J/m²** on the new Si
  model (and §6b's ×1.133 as ×1.156) — whoever owns the Si-`ε(iξ)` change
  should sweep the plan doc for legacy-Si numbers generally;
- fold F1 (both bodies must be palette-composed) into §3's wording before
  T1-26 runs;
- consider wiring `scripts/t1_envelope_review.py --check` into the fast
  suite as a standing gate, same convention as G-CA.
