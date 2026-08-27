---
date: 2026-08-27
tags: [t1, n8, q37, adhesion, floor]
type: diary
---

# Q-37 — sub-0.7 nm adhesion ceiling priced and closed on premise

Walked the N8 record path (u_of, SRM + worst-variant tunneling, t\*
re-optimized per gap) over s ∈ [0.5, 1.0] nm. u(0.5)/u(0.7) = 1.939 = +0.288
orders, and the gain is unusually robust — the ε source band cancels in the
ratio to ±0.0004 orders, and the image-force, percolation and continuity
brackets all keep ≥ +0.21. The queue falsifier (≤ 0.15 orders → close as
engineering-limited) does NOT fire.

Closed the lever anyway, on its premise: at 0.5 nm the gap is 1.84 Ir atomic
diameters, t\* = 2.12 ML (deeper below every measured percolation threshold
than the record's 2.35), and the Casimir energy is 0.53 % of 2γ_Ir — adhesion
is not the binding constraint, granularity is, and termination chemistry that
would reduce adhesion adds ~0.2–0.3 nm of matter per surface into a 0.5 nm
gap. Ruling: 0.7 nm floor is granularity-limited, not adhesion-limited;
+0.29 recorded as a conditional ceiling (Q-34 precedent), 12.64 unchanged.

Also quantified N8's "image force bites much harder at 0.5" for the first
time: at FIXED W_eff = 2 eV the fractional charge is gap-flat (−46 % both
gaps); only a gap-scaled ΔW ∝ 1/s (W_eff(0.5) = 0.69 eV [calc]) makes it
bite harder (−55 %), and even that branch keeps +0.21 orders of gain.

T_μν audit at 0.5 nm clean: η = 2.033 (pair) / 2.312 (stack gap), exact
−dln|E|/dln s identity to 2e-7, all envelopes and F3 direction gates pass —
no worldline-QI anomaly.

Verify-briefs: dispatch said "via lifshitz_ref.py" (the record path is
t1_floor_volumetric.u_of, built on it); TASK_QUEUE.md has TWO Task Q-37
entries (S1-D chart, BLOCKED — untouched; this adhesion entry) — numbering
collision flagged for the queue owner.

Deliverables: scripts/t1_adhesion_ceiling.py (15 pins + 3 report gates),
data/artifacts/q37/adhesion_ceiling.json,
data/research/agent_reports/theorist/2026-08-27-q37-adhesion-floor.md.
(diary/_index.md dirty/owned elsewhere — not indexed.)
