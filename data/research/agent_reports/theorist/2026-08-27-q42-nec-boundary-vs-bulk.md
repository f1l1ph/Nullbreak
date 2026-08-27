---
date: 2026-08-27
task: Q-42 (F-3 follow-up — S1-A nec_min boundary-vs-bulk)
type: analysis
tags: [t2, s1-a, warp_shell_poly, nec, localization, f3]
status: done
---

# Q-42 — The S1-A NEC minimum is BOUNDARY-localized: relabel the 1.36e40 floor as a boundary-transition cost

**Verdict in one line.** The S1-A NEC-minimum region is **BOUNDARY-localized
(strong, 4 independent lines, 0 dissenting)** — it sits at the **outer shell
surface R2**, in a layer **4–6 % of the wall thickness** and **sub-grid**, it
is **not** in the payload interior (structurally impossible for this family),
and it is **not** set by the shell's matter content (|nec_min| ∝ M^−0.22 at
fixed geometry while |T00_min| ∝ M^+1.50). **Per Q-40's instruction, the S1-A
floor of record — |nec_min| = 1.3638e40 J/m³ — is hereby relabelled a
BOUNDARY-TRANSITION COST**, not a bulk negative-energy requirement.

Script `scripts/t2_nec_boundary_vs_bulk.py` (CPU-only, no Docker, no Octave,
no new solver runs, ~1 s); artifact
`data/t2_search/boundary/poly_mshell_ext/nec_boundary_vs_bulk.json` — local
and **gitignored** (`.gitignore:27 data/t2_search/*`, the same convention
that keeps the Q-27 raw data out of the repo); regenerate in ~1 s with
`.venv/bin/python scripts/t2_nec_boundary_vs_bulk.py`.
F-3: **CLEAN** — all 135 usable S1-A evals violate NEC (`nec_min < 0`); no
eval reports NEC satisfaction, so no verify-required event and no F-3 bug.

## §0 Verify-briefs corrections (frozen-doc cross-check)

1. **"from existing poly_mshell_ext/evals.jsonl"** — the brief (and Q-40's
   spawn note) assumed the per-eval log carries the NEC-minimum's location.
   **It does not.** The Warp Factory driver *does* compute the two
   localization diagnostics — `min_cell_radius` (radius of the most-negative
   T00 cell) and `t00_half_cells` (cells deeper than half that peak) — in
   both the custom-metric and the S1 templates of `ignition/driver.py`, and
   `_package_result` returns them. But the S1-A boundary-map logger
   `scripts/t2_boundary_map.py` (~line 197) writes only
   `{n, x, params, score, nec_min, transport_volume, status, t_wall_s}` per
   eval — **both diagnostics are dropped at the logging layer.** A repo-wide
   grep confirms no file under `data/` for the poly family carries a radius.
   The question was therefore answered by four other routes (below), and a
   **zero-cost harness fix** is recommended so the next S1 campaign answers
   it directly:

   ```python
   # scripts/t2_boundary_map.py, inside the per-eval record dict
   "min_cell_radius": result.get("min_cell_radius"),
   "t00_half_cells": result.get("t00_half_cells"),
   ```

2. **"boundary vs bulk"** needs sharpening for this family (see §1): the
   payload-interior "bulk" option is *structurally excluded*, so the live
   question is **edge-localized (at R1 or R2) vs wall-filling (spread across
   the compactSigmoid ramp)**. Both were tested.

3. **Provenance pin.** `scripts/t2_demand_vs_ceiling.py` attributes the
   `qi_winners_eval.json` `warp_shell_tov` entry's Δ to `util30-seed4`
   (Rthick 5.386). It is actually the **qi-seed1** winner: the re-eval
   `nec_min = −8.4665e40` matches `family-warp_shell_tov-qi-seed1`'s
   `−8.4694e40` to **0.03 %** (util30-seed4 is −8.0157e40, 5 % off), and
   `docs/preprint/addendum-qi.md`'s table row "tov qi-winner" independently
   lists Δ = 0.25 / 0.36 m — the exact values recomputed here. This matters:
   the two candidates have R2 = 9.374 m vs 12.34 m, which is the difference
   between "at the outer surface" and "40 % into the wall". Geometry used:
   **R1 = 3.3946 m, Rthick = 5.9795 m, R2 = 9.3741 m.**

## §1 Method and pre-stated criterion

For a shell with inner radius R1, outer radius R2 = R1 + Rthick, grid spacing
dx, extremum radius r_min, and half-depth layer thickness
Δ = V_half /(4π r_min²) (the driver's own geometry-agnostic wall-thickness
proxy):

    d_edge  = min(|r_min − R1|, |r_min − R2|)
    BOUNDARY  iff  d_edge ≤ max(2·dx, 0.15·Rthick)  AND  Δ ≤ 0.25·Rthick
    BULK      iff  d_edge >  0.25·Rthick            AND  Δ ≥ 0.50·Rthick
    otherwise INTERMEDIATE

The 2·dx allowance is the finite-difference stencil width; the 0.15/0.25/0.50
fractions were written into the script docstring **before** the numbers were
looked at. Both the loose (2·dx) and tight (0.15·Rthick) edge forms are
reported.

Four lines of evidence, in decreasing directness:

**S — Structural (exact, from the metric definition).**
`metricGet_PolyWarpShell` confines all matter to [R1, R2] (`mask =
rsample>=R1 & rsample<=R2`), so M(r < R1) = 0: the interior is flat space
carrying a **constant** shift (`compactSigmoid` ≡ 1 for r ≤ R1 + Rbuff, with
Rbuff = 0.2, σ = 0.5 as fixed by `ignition/metrics/families.py`) — i.e.
boosted Minkowski, T_μν ≡ 0 — and the exterior is vacuum Schwarzschild,
T_μν ≡ 0. Every energy condition is **exactly saturated** in both regions for
*every* null direction. The NEC minimum is therefore confined *by
construction* to the shell/transition annulus plus ≤ 2 cells of stencil
bleed. **Payload-interior bulk localization is structurally impossible for
the S1-A family.** → boundary.

**A — Direct positional** (`data/t2_search/qi_winners_eval.json`, the one
on-disk dataset in this project that preserved `min_cell_radius` /
`t00_half_cells`), on a WarpShell-class configuration at two resolutions.

**C — Matter-independence** (`data/t2_search/compactness_sweep.json`): shell
mass scanned 8.80× at **fixed** geometry. Bulk hypothesis ⇒ d log|nec_min| /
d log M ≈ +1; transition hypothesis ⇒ ≈ 0.

**D — S1-A regression** on the 135 usable `poly_mshell_ext` evals themselves:
does log|nec_min| follow bulk mean density or the boundary/compactness
predictors? Observational (CMA-ES sampling, correlated predictors) →
tertiary weight only.

## §2 Results

### A. Direct positional — the extremum sits on the outer surface

| Ns | dx (m) | r_min (m) | R1 / R2 (m) | nearest edge | d_edge/Rthick | d(wall mid)/Rthick | Δ (m) | Δ/Rthick | Δ/dx | class |
|---|---|---|---|---|---|---|---|---|---|---|
| 25 | 1.250 | 10.155 | 3.395 / 9.374 | **R2** | **0.131** | 0.631 | 0.254 | **0.042** | 0.20 | **BOUNDARY** |
| 33 | 0.9375 | 10.010 | 3.395 / 9.374 | **R2** | **0.106** | 0.606 | 0.356 | **0.060** | 0.38 | **BOUNDARY** |

Both grids pass the *tight* edge form (0.131, 0.106 ≤ 0.15) without needing
the 2·dx allowance, and both are far from the wall midpoint (0.61–0.63
Rthick away). The extremum sits **0.78 / 0.64 m outside R2** — i.e. inside
the smoothed matter surface (smoothFactor smears ρ over ~±0.4 m), moving
*toward* R2 under refinement. The half-depth layer is 4–6 % of the wall and
**sub-cell** (Δ/dx = 0.2–0.4), which is the same fact `docs/preprint/
addendum-qi.md` recorded as "Δ sub-cell" when it withdrew the D2 QI claims.

*Caveat (the one soft joint in the chain):* `min_cell_radius` locates the
**T00** extremum, not separately the NEC extremum, and the configuration is
`warp_shell_tov` (constant-density parent) rather than `warp_shell_poly`.
The poly shim is *byte-identical downstream* of the source profile — same
compactSigmoid shift, same 4-pass smoothing, same metric assembly; only
ρ(r), P(r) inside the wall differ — so the localization mechanism is the
same. Strong, not airtight; §0's harness fix closes it for free.

### B. Grid behaviour — a surface (thin-shell) violation, not a wall-filling one

Same `warp_shell_poly` configuration (Γ=1.7, R1=6, Rthick=5, M=3.23e27 kg) on
three grids (`data/t2_search/eos_ns41_check.json`):

| dx (m) | \|nec_min\| (J/m³) | \|T00_min\| (J/m³) | \|E_neg\| (J) | δ_eff/Rthick |
|---|---|---|---|---|
| 1.50 | 4.005e40 | 6.819e40 | 1.148e44 | 0.371 |
| 1.25 | 4.010e40 | 1.294e41 | 1.017e44 | 0.173 |
| 0.75 | 4.734e40 | 1.725e41 | 6.082e43 | **0.078** |

Log-log slopes vs dx: **d log|nec_min| / d log dx = −0.26** (18 % spread over
a 2× refinement — near-converged), **d log|T00_min| / d log dx = −1.17**
(≈ 1/dx — an under-resolved point feature at a discontinuity), **d log|E_neg| /
d log dx = +0.94** (≈ dx). A fixed-density layer whose *measured* thickness
follows the grid while its *density* converges is the signature of a
**distributional surface violation** — negative energy concentrated on a
zero-measure shell at the outer boundary, not spread through the wall. The
participation thickness δ_eff = |E_neg|/|T00_min| /(4π r̄²) collapses from
0.37 → 0.08 of Rthick as the grid refines, consistent with the same picture.
(44 poly/tov records scanned; median δ_eff/Rthick = 0.365, min 0.060.)

### C. Matter-independence — nec_min does not track the matter

`compactness_sweep.json` (warp_shell_tov, R1=6, Rthick=5, Ns=21, v=0.1),
M from 4.04e26 → 3.56e27 kg (**8.80×**):

- |nec_min|: 9.990e40 → 6.321e40 — **falls 1.58×**; **d log|nec| / d log M = −0.218**
- |T00_min|: 5.834e39 → 1.558e41 — **rises 26.7×**; **d log|T00| / d log M = +1.497**
- |E_neg|: 9.840e42 → 2.621e44 — rises 26.6×; slope +1.494

The bulk-matter observables scale ∝ M^1.5; the NEC floor is essentially
**decoupled from the matter content** (slightly *decreasing* with mass). The
NEC violation is a property of the transition geometry, which the matter only
re-shapes. → boundary.

### D. S1-A regression — the outer-surface compactness is the top predictor

135 usable evals, log₁₀|nec_min| vs single predictors (Pearson R²):

| predictor | R² | class |
|---|---|---|
| log χ(R2) = log[2GM/(R2 c²)] | **0.730** | boundary (outer surface) |
| log M | 0.592 | — |
| log(1/Rthick) (ramp steepness) | 0.579 | boundary |
| log ρ̄ (shell mean density) | 0.570 | bulk |
| log R1 | 0.207 | — |
| Γ | 0.040 | — |
| log χ(R1) | **0.021** | boundary (inner surface) |

Multivariate OLS (n=135, R² = 0.795) standardized coefficients:
χ(R2) **+0.76**, 1/Rthick **+0.42**, Γ +0.06, ρ̄ **−0.25** — the bulk mean
density enters with the *wrong sign* for the bulk hypothesis once the
boundary predictors are present. Boundary-only model R² = 0.780 vs bulk-only
R² = 0.570 (Δ = +0.21 ≫ the 0.10 decision margin). χ(R2) beating χ(R1) by
35× in R² independently points at the **outer** surface, matching test A.

*Weight:* tertiary. The sampling is CMA-ES, not designed, and at fixed
Mshell_p, ρ̄ is a pure geometry variable (∝ 1/V_shell) carrying no
independent information about matter content — which is why the clean
matter-vs-geometry discriminator is test C, not this one.

### Per-Mshell_p ledger (S1-A extension, the dataset under test)

| Mshell_p (kg) | usable evals | best \|nec_min\| (J/m³) | failed |
|---|---|---|---|
| 3.6e27 | 39 / 40 | **1.3638e40** (global S1-A floor) | 1 |
| 4.397e27 | 39 / 40 | 2.1835e40 | 1 |
| 5.371e27 | 35 / 40 | 2.8114e40 | 5 |
| 6.55e27 | 22 / 40 | 1.8738e41 | 18 |
| 8e27 | 0 / 8 | — (both seeds `all_failed`) | 8 |

The monotone worsening of the floor with mass, and the total TOV-solve
collapse at the compactness wall, are the Q-27 result of record; this task
adds *where* that floor lives, not a new floor. **The number of record is
unchanged: 1.3638e40 J/m³ ≈ 33.0 orders above the N8 supply floor.**

## §3 Data quality

- 168 eval records across 10 runs; **135 usable**, **33 with null `nec_min`**
  (all skipped, all counted).
- Error classes: `TimeoutExpired` 16 (the 17 high-compactness per-eval
  timeouts of the Q-27 ledger), `RuntimeError` 15 (`no JSON payload` — the
  `findK: no bracket` TOV failures at the compactness wall), **`TypeError` 2**
  (`bad operand type for abs(): 'NoneType'` — the two harness null-`nec_min`
  crashes STATE.md already flagged for the harness owner; both PENALTY-scored
  and non-blocking, both reproduced here).
- The 33 nulls are concentrated at high mass (18 of 40 at 6.55e27, 8 of 8 at
  8e27), i.e. they are the physics edge, not random loss. They do not bias the
  localization verdict, which rests on tests S/A/B/C, none of which uses the
  failed points.

## §4 F-3 firewall

All 135 usable evals have `nec_min < 0`; worst −1.7504e44, best (least
negative) −1.3638e40 — the latter being precisely the S1-A floor of record,
a consistency check that the ledger and the floor agree. **Zero** evals
report `nec_min ≥ 0`, so no
`verify_required` event and **no F-3 bug**. Nothing in this analysis reduces
a violation to zero, moves a floor downward, or produces a Ford–Roman-beating
number: reclassifying *where* the violation lives does not make it smaller.
F1/F2/F4 not engaged (static semiclassical bound-mapping; no propulsion, no
FTL, no date claim).

## §5 Implication and recommendation

**Relabel (per Q-40's note, now triggered).** The S1-A floor of record —
|nec_min| = 1.3638e40 J/m³ — should be described as a **boundary-transition
cost**: the energy-condition price of the shell's *surface*, not a bulk
negative-energy density requirement filling the wall volume. This matches
Q-40's reading of Le (arXiv:2605.25417): violations are boundary-localized
and persist at v₀ = 0, i.e. they are owed to the transition geometry rather
than to the shift/motion.

What this does and does not change:

- **Does not change the gap.** 33.0 orders stands. A surface-localized
  violation is still a violation, and the pointwise floor is the quantity the
  supply side must meet. No escalation, no falsifier fires.
- **Does re-aim the T2 lever list.** If the cost is a *surface* term, the
  productive levers are surface/interface ones — profile smoothing
  (smoothFactor, already the `warp_shell_aniso` 6th knob), matching order at
  R2 (ρ, ρ′ continuity, i.e. a soft-crust EOS rather than a truncated one),
  and Rbuff/σ ramp placement — not more shell mass or more EOS softening.
  Q-27 already terminated the mass lever at the compactness wall; this
  explains *why* mass was never the right axis (test C: |nec_min| ∝ M^−0.22).
- **Does supply a cheap falsifier for the next campaign.** If the violation
  is a surface term at R2, then a configuration whose density profile goes to
  zero *smoothly* at R2 (ρ(R2)=ρ′(R2)=0) must show a materially lower
  |nec_min| at fixed M, R1, Rthick. That is a single-family sweep, not a new
  search.
- **Costs one line of harness.** The §0 fix restores `min_cell_radius` /
  `t00_half_cells` to the S1 logs, turning this indirect four-route argument
  into a direct measurement at zero solver cost.

## References

- `data/research/agent_reports/coordinator/2026-08-27-soliton-landscape.md` (Q-40; Le arXiv:2605.25417)
- `data/research/agent_reports/simulationist/2026-08-26-s1a-continuation.md` (Q-27, the dataset)
- `docs/preprint/addendum-qi.md` (independent Δ values, D2 withdrawal)
- `docker/warpfactory-octave/shims/metricGet_PolyWarpShell.m`; `ignition/driver.py`; `ignition/metrics/families.py`; `scripts/t2_boundary_map.py`
- Helmerich et al., CQG 2024 (Warp Factory); Bobrick & Martire 2021 (WarpShell class)
