# 2026-08-06 — N3/Q-4: the nonlocal floor — s^-2.2 growth survives to 1 nm

Ran the N3 mission from the 2026-08-05 new-physics report: drop the
self-imposed 5 nm fab floor and ask what *physics* stops the
|E_flat,Au(s)| growth below it.

Implemented the Kliewer–Fuchs specular-reflection model with a
hydrodynamic-Drude longitudinal response in `scripts/lifshitz_ref.py`. The
pleasant surprise: both surface-impedance q_z integrals are elementary
(partial fractions over K²), so the nonlocal reflection coefficients are
closed-form — no third quadrature dimension, and β=0 collapses to the local
Fresnel path *algebraically*, which made the sharpest possible self-check
(bit-exact energy agreement on the shared grid) free. The closed form is
additionally pinned against direct q_z quadrature (8e-5 worst; first attempt
of that check was silently missing the screening-wavevector feature at
q_s = ω_p/β ≈ 1.3e10 m⁻¹ — the check was wrong, not the physics; fixed by
putting q_s inside the quadrature breakpoints).

Verdict: **the 5 nm floor is fab, not physics.** The correction is −5.2% at
5 nm, −22% at 1 nm; the running exponent at 1 nm is still 1.79. The model's
saturation knee is at ~0.1–0.3 nm (the screening length β/ω_p = 0.079 nm),
two orders below the ~1 nm tunneling edge that is the actual physical floor.
§N3's falsifier (saturation onset ≥ 4 nm) is refuted, and its ×4–15 [est]
for a 1–2 nm floor computes to ×5.8–21 (Drude) / up to ×32 (KK model).

Two findings worth remembering beyond the headline:
1. The whole SRM correction is equivalent to a rigid reflection-plane
   recession of +0.064 nm/surface, *gap-independent* from 10 nm to 1 nm —
   so the validation gate against the ±0.1 nm rigid-shift band was almost
   tautological once computed (recomputed band matches the committed JSON
   to 1e-6; SRM lands at 0.64× the inner edge). One-line rule for any
   ceiling table: s → s + 0.128 nm.
2. With the Task-A primary-source Au ε(iξ) (interband electrons as a local
   background), the nonlocal correction *shrinks* ~6× (−0.8% at 5 nm).
   Realism makes the local extrapolation safer, not shakier.

Honesty items: the HDM has no electron spill-out, so its shift can only
weaken binding — one-sided model evidence; the two-sided ±0.1 nm band stays
the honest systematic. Sub-nm rows are diagnostic only (tunneling,
granularity). `lifshitz_multilayer.py` deliberately not extended (vertical
stacks closed per T1-28 — no consumer for a nonlocal TMM); recorded as a
scoping ruling in the report per the Claude-decides convention.

Concurrency note: Q-2 (materials screen) landed its STATE entry while I was
mid-edit; merged around it and repaired the header paragraph its edit had
left dangling mid-sentence.

Report: `data/research/agent_reports/theorist/2026-08-06-nonlocal-floor.md`.
Suite: 218 fast tests green (5 new). CPU-only, no Docker touched.
