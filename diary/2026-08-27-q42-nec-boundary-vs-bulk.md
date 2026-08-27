---
date: 2026-08-27
tags: [t2, s1-a, nec, localization, q42, f3]
type: diary
---

# 2026-08-27 — Q-42: the S1-A NEC minimum lives on the outer surface

The brief said "read the nec_min location out of
`poly_mshell_ext/evals.jsonl`". It isn't there. The Warp Factory driver
computes exactly the two diagnostics needed — `min_cell_radius` and
`t00_half_cells`, with a comment in `ignition/driver.py` explaining that
together they give a geometry-agnostic wall-thickness proxy — and
`_package_result` returns them. Then `scripts/t2_boundary_map.py` writes
eight fields per eval and neither of those two is among them. The
measurement was made and thrown away at the logging layer. A repo-wide grep
found exactly one on-disk file in the whole project that ever preserved
them: `data/t2_search/qi_winners_eval.json`, from the QI search that was
later withdrawn.

So the answer had to come from four routes instead of one, and the pleasant
surprise is that all four say the same thing.

The one that actually settles it is structural, and it took reading the
shim rather than the data: `metricGet_PolyWarpShell` confines all matter to
[R1, R2], so M(r < R1) = 0 and the shift is constant there — the interior is
boosted Minkowski, T_μν ≡ 0 — and the exterior is vacuum Schwarzschild,
T_μν ≡ 0. Every energy condition is *exactly saturated* in both regions for
every null direction. "Bulk-localized" in the sense the question meant
(violation filling the payload volume) isn't a hypothesis this family can
even express. That reframed the task: not boundary-vs-bulk, but
edge-vs-wall-filling inside the annulus.

The `qi_winners_eval` WarpShell entry answers the reframed question. Its
most-negative cell sits at r = 10.155 m (Ns=25) / 10.010 m (Ns=33) for a
shell with R1 = 3.395, R2 = 9.374 — i.e. just *outside* the matter surface,
0.13 and 0.11 wall-thicknesses from R2, and 0.61 wall-thicknesses from the
wall midpoint, moving toward R2 under refinement. The half-depth layer is
4–6 % of the wall and sub-cell. Pinning the provenance mattered more than I
expected: `t2_demand_vs_ceiling.py` attributes that entry to `util30-seed4`,
whose R2 is 12.34 m — under that reading the extremum would sit 40 % into
the wall and the verdict flips. The nec_min matches the qi-seed1 winner to
0.03 % and `addendum-qi.md` independently lists the same Δ values, so
qi-seed1 it is.

The two supporting lines are the ones I'd keep if I had to drop the rest.
At *fixed* geometry, scanning shell mass 8.8× moves |T00_min| by 26.7× and
|nec_min| by −1.6×: d log|nec_min|/d log M = −0.218. The NEC floor simply
does not care how much matter is in the shell. And under grid refinement the
same poly configuration gives a converging |nec_min| (18 % over 2×) while
∫E_neg ∝ dx^0.94 and |T00_min| ∝ dx^−1.17 — fixed density, thickness
following the grid, integral vanishing linearly. That is a distributional
surface term, a thin-shell violation, not a wall-filling one.

The regression on the 135 usable S1-A evals is the weakest line and I've
labelled it so — CMA-ES sampling isn't a designed experiment, and at fixed
Mshell_p the "bulk mean density" predictor is secretly a pure geometry
variable. Still, it independently fingers the *outer* surface: χ(R2)
explains R² = 0.73 against χ(R1)'s 0.02, and once the boundary predictors
are in, mean density enters with a negative coefficient.

So: relabel, per Q-40's standing instruction. 1.3638e40 J/m³ is unchanged
and still 33.0 orders above supply — but it is the price of the shell's
*surface*, not of filling its wall with exotic matter. What that buys us is
a re-aimed lever list: profile smoothing, ρ/ρ′ continuity at R2, ramp
placement — surface knobs. It also explains, after the fact, why Q-27's mass
axis was never going to work; we walked a lever the floor was measurably
indifferent to (−0.218) until the TOV solver fell over at the compactness
wall.

F-3 clean: 135/135 evals violate NEC, zero report satisfaction, and saying
*where* a violation lives does not make it smaller. Data quality logged
honestly — 33 null `nec_min`, including the 2 `TypeError` null-guard crashes
STATE.md already had flagged, all concentrated at high mass where the
physics edge is, none of them load-bearing for this verdict.

The cheapest deliverable is the two-line one: put `min_cell_radius` and
`t00_half_cells` back into the boundary-map logger and the next S1 campaign
answers this by direct measurement instead of by four-route inference.
