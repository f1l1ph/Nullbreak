# 2026-08-06 — N3b/Q-7: the tunneling floor — growth dies at 0.4–0.7 nm

Follow-up to this morning's N3. The question left open there: nonlocality
doesn't regularize the |E_flat,Au(s)| divergence, so what does, and where?

Extended `t1_nonlocal_floor.py` with a tunneling gap-shorting channel: the
quantum-corrected model of plasmonics (Esteban–Nordlander–Aizpurua 2012)
applied to the Lifshitz gap — the barrier becomes a Drude junction medium
with WKB transmission τ = e^(−2κ_t s) from the Au work function. The SRM
surfaces from N3 combine with a dispersive ambient exactly in the impedance
language, so the committed `srm_r_coeffs` machinery carried over untouched
(z_p recovered algebraically from its vacuum r's). Both endpoint limits are
exact and test-pinned: τ=0 is bit-identical to the SRM path, τ=1 (metal-
filled gap) kills E to 1e-24.

The physics surprise came in two layers:

1. The naive prescription (density ∝ τ, the task's literal τ ~ e^(−κs))
   barely suppresses anything — −5.5% at 0.3 nm. Same reason nonlocality
   failed in N3: the T=0 Casimir energy lives at ξ ~ c/2s in the UV, and a
   dilute junction plasma is transparent there. Tunneling is a DC
   phenomenon; it eats the low-ξ tail, which carries almost nothing.
2. The QCM-faithful parametrization (full density, barrier as resistance,
   γ_g = γ/τ) is a different story: its diffusive 1/ξ response extends up
   to γ/τ and genuinely shorts the mid-ξ band. That variant kills the
   growth at s* = 0.38 nm; with the aggressive midgap-τ bracket, 0.73 nm.
   The honest answer is the bracket: s* ≈ 0.4–0.7 nm, set by the junction's
   frequency rolloff, not by κ_t.

Below ~0.25 nm every suppression curve turns back up, some past 1.0 — at
first glance a bug, actually the model's echo of metallic adhesion: the
junction medium is a third body attracted to both walls (the same interior-
body physics as N4). Flagged those rows as crossover and kept them out of
the knee logic. The s→0 anchor is contact cohesion 2γ_Au ≈ 3 J/m² — 130×
the largest clean fluctuation peak, but it's a closed gap: chemistry, not
harvestable negative field energy. T1's resource ends where the gap stops
being a gap.

The number of record: maximin over variants, tunneling charged, peaks at
**×30 vs the 5 nm ceiling at s ≈ 0.7 nm** — dead centre in the brief's
×21–32 [est] window, and 0.7 nm is still ~2.4 Au atomic diameters, so the
continuum model is marginal-but-meaningful exactly where the optimum sits.
Barrier-lowering sensitivity pushes the knee toward that same 0.55–0.65 nm
region from below. Three cutoffs (tunneling, granularity, adhesion) converge
on the same half-nanometre — that convergence is the real result.

Concurrency: Q-5 (N2 stack optimum), Q-6 (Ir promotion audit) landed while
this ran; STATE header prepended around the Ir entry, no collisions this
time.

Report: `data/research/agent_reports/theorist/2026-08-06-tunneling-floor.md`.
CPU-only, no Docker.
