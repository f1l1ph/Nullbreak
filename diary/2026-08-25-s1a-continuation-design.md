---
tags: [diary, t2, s1-a, design, prereg]
date: 2026-08-25
---

# S1-A continuation pilot designed & pre-registered (CPU-only, no Docker)

Deliverable: `docs/s1-a-continuation-pilot.md`.

The brief recommended walking Gamma_p or Mshell_t — but the 08-25 first
campaign (simulationist boundary-hunt report) already walked exactly those
two, both BOUNDED at ~40 orders with ≤0.32-order lever response. Verify-
briefs reconciliation: re-read of the campaign's raw `points.jsonl` showed
the real open direction — the optimizer pinned Mshell_p at its 3.6e27 kg
registered bound (and Rthick at its bound) at the best floors, so the mass
curve was terminated by the search box, not physics.

Pilot: walk `Mshell_p` in `warp_shell_poly` (Γ stays free — tests whether
the two confirmed levers stack) over 3.6e27 → 8e27 kg, 5 geometric points ×
2 seeds × 20 evals = 200 evals, ~2.5–3 h container, protocol/harness
unchanged (extrapolation-points feature of t2_boundary_map.py; family
bounds NOT edited; --dry-run validated, zero Docker). Pre-computed wall:
Buchdahl M ≈ 5.99e26·R₂ ⇒ TOV failures expected somewhere in points 3–5 —
that onset IS the measurement (physics edge of the strongest S1-A lever).

Pre-registered: total extension gain ≤ 0.5 orders, floor stays ≥ 5e39 J/m³;
existence-proof escalation threshold made well-posed as floor ≤ 1.5e19 J/m³
(12 orders above the N8 supply floor, per roadmap §9 — the brief's "12
orders of zero" is dimensionally ill-posed). lambda_an avoided on evidence
(dead knob per Tasks W/AC), noting the brief mischaracterized it as a
global scale (that is the excluded exact-λ rescale of s1-vdb-design §1.3).

Launch is a separate container-gated dispatch (one-container rule; harness
self-refuses on live T1 pidfiles). `diary/_index.md` dirty/owned elsewhere —
entry not indexed.
