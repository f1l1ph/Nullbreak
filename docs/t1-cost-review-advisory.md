---
tags: [foundry, t1, freeform, cost, advisory]
type: advisory
date: 2026-07-18
---

# T1-12a — Free-form mesh cost review (advisory for Filip)

**Question under review:** the T1-11 design estimated the F1–F5
feasibility batch at ~1.4 h and the 60-eval L1a CMA-ES at ~16 h,
assuming trapezoid rows cost like sinusoid ny8 rows (~950 s, 192 total
panels). The implemented mesher (T1-12), resolving the mandatory 5 nm
corner fillets at ≥4 elements per corner radius, produces 460–500 total
panels per trapezoid row. Honest projections at that resolution:
**batch ~6–8 h, CMA ~4 days**. Decision needed before launch.

**Calibration update (sweep-007, measured 2026-07-18):** ny16 corrugated
rows (384 panels) ran 2910–3598 s vs the N² model's 3800 s — the model
is ~10% conservative at exactly the panel range in question. Calibrated
per-row numbers below use ×0.89.

## Where the cost comes from

The corner fillets. At λ/d=1 (50 nm period) a trapezoid has 4 fillet
arcs per period; at spacing r/4 each arc takes ~6 elements, so corners
alone contribute ~24 of ~33 elements/period (sinusoid ny8: 8). Flats
and walls are already near-minimal (the "flat facets are cheap" part of
the design estimate was right — the corner count is what it missed).
The knob `elems_per_r` (4 → 2) halves corner resolution; nothing else
in the protocol changes. η_pfa pre-registrations are geometry-only and
unaffected by mesh resolution — the frozen prereg stays valid under
every option.

## Options

| | batch config | batch wall | 60-eval CMA | risk |
|---|---|---|---|---|
| (a) accept | epr=4 everywhere | **~5.9 h** (+F5m mirror: ~7.0 h) | **~3.8 d** | none new — one overnight batch; CMA duration is the real pain |
| (b) relax | epr=2 for trapezoid/sawtooth rows | **~3.1 h** (+ recommended F2 repeat at epr=4: ~4.6 h) | **~2.0 d** | corner geometry fidelity unmeasured — mitigated by the F2 epr-ladder below |
| (c) trim | F1/F2/F4 only, epr=4 | **~3.3 h** | unchanged (~3.8 d) | loses the duty-gradient sign (F3) and the G9 solver check (F5); decision rule itself unaffected |

Per-row calibrated costs (ny8 tier, w2): F1 sinusoid ~0.8 ks;
trapezoids epr4 5.3–5.8 ks / epr2 2.6–3.0 ks; sawtooth epr4 3.8 ks /
epr2 1.9 ks.

## Recommendation: (b) with a built-in resolution ladder

Run the batch at `elems_per_r=2`, plus **one repeat of F2 at
`elems_per_r=4`** (~4.6 h total). Reasoning:

1. The decision rule's margins are wide (≥+20% to launch, ±10% to
   probe); plausible corner-mesh error is far smaller — and the F2
   epr2-vs-epr4 pair MEASURES it instead of assuming it, exactly the
   G8 ladder philosophy applied to the new knob. If the pair deviates
   ≥5%, epr=4 becomes the batch tier and we accept option (a) costs
   with evidence.
2. F1 (the G-sin anchor) is unaffected — it uses the legacy
   byte-identical sinusoid path at either setting.
3. If the batch says LAUNCH_L1a, run the CMA at epr=2/ny8 (~2 days)
   and G8-verify the winner at ny16 AND epr=4 (standing rule: no
   optimum exists until re-verified at the next mesh tier — now in
   both knobs). Fallback if 2 days is still too long: 40 evals
   (pop 8 × 5 gens) resolves the h/f/α gradient directions, ~31 h.
4. Not recommended: silently coarsening to hit the design's 1.4 h/16 h
   numbers — those assumed a corner-free mesh that cannot represent
   the profiles being measured.

Everything gating stays as implemented regardless of option: prereg
frozen (η_pfa values unchanged), `--go` + container guards, G-sin abort
on F1 failure, G-PFA per row, decision rule in `decide()`.

**Mechanics:** `run_one_profile(..., elems_per_r=2)` is threaded
through; sweep-007 is COMPLETE so the container is free — the batch is
runnable the moment Filip picks an option and gives the go.
