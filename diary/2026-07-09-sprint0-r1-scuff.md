---
tags: [diary, sprint0, r1, scuff-em]
aliases: [sprint0-r1-scuff]
type: diary
status: active
date: 2026-07-09
---

# Diary — 2026-07-09: R1 numerical test (SCUFF-EM vs analytic Casimir)

## Goal

Implement and run the R1 numerical reproduction: mesh parallel plates, run
`scuff-cas3D` in Docker, compare the computed Casimir energy density to the
analytic result from `foundry/casimir.py`, tolerance 5%.
Result lives in `foundry/tests/test_r1_scuff.py` (marked `slow`).

## Outcome — ✅ GREEN

`test_scuff_vs_analytic_parallel_plates` PASSED in 386 s (6.4 min).
SCUFF-EM Casimir energy density vs analytic PEC formula: **2.7% error** (< 5%).

## Key physics / numerics decisions (the non-obvious part)

1. **PEC, not Silicon.** The analytic `u = -π²ħc/(720 d⁴)` is the *perfect-
   conductor* limit. SCUFF-EM's bundled `SiliconSlabs` example uses finite
   dielectric silicon (smaller magnitude) and would NOT match. Each plate is a
   PEC surface = an `OBJECT` carrying only a `MESHFILE` (no MATERIAL/REGIONS).

2. **2D-periodic geometry.** Infinite plates are modelled as one periodic unit
   cell (`LATTICE` 2×2 µm) so there are no edge effects — a flat sheet tiled
   periodically IS an infinite flat plane.

3. **Units — reported energy is PER UNIT CELL.** SCUFF uses length = 1 µm,
   energy = ħc/µm. For the 2D-periodic slab the `.out`/`.byXi` "energy" is the
   energy per unit cell (= energy-per-area × cell area), in ħc/µm. Pinned
   empirically: the exact PEC run gave −0.0596; dividing by the cell area
   (4 µm²) → −0.0149 per area vs analytic −0.013708. The docs' "per unit area"
   phrasing is loose; you must divide by the cell area.

4. **Scale invariance handles the 10 nm target.** PEC Casimir is exactly
   scale-invariant (u·d⁴ = const), and numerically only the dimensionless
   gap/panel ratio matters. A literal 10 nm gap between µm plates is neither
   resolvable on 2 cores/3.7 GB nor necessary. We run at d_sim = 1 µm (well
   resolved) and rescale to 10 nm with the exact 1/d⁴ law before comparing.

5. **Fixed Gauss-Legendre frequency quadrature.** scuff-cas3D's adaptive
   frequency integrator is slow (a full order-11/RelTol-0.02 run took 35 min,
   1.25% error). Instead we evaluate F(ξ) at 10 fixed GL nodes on [0, 6] and do
   the outer 1D integral in Python — deterministic, bounded cost (exactly 10 BZ
   integrations), ~6.5 min, 2.7% error.

## Convergence study (why order-9 BZ / N=4 mesh / GL-10)

At ξ=0.5, F(0.5):
- BZ order 7 → −0.0407, order 11 → −0.039973, order 21 → −0.039946
  → order 11 converged to <0.1%; order 7 inflates magnitude ~1.8%.
- Mesh N=4 (33 panels) → −0.039973 vs N=8 (129 panels) → −0.040288 → ~0.8%.
  N=4 slightly *under*-estimates; acceptable.
- Order 9 chosen as the speed/accuracy compromise (final total 2.7%).

## What broke / lessons

1. **Dockerfile missing `ldconfig`** (found earlier this session): scuff-cas3D
   binaries built but failed at runtime with `libscuff.so.0: cannot open shared
   object file`. Fixed by adding `RUN ldconfig` after `make install`.
2. **gmsh 4.x defaults to msh4**; SCUFF-EM needs v2.2. Generate with
   `gmsh -2 plate.geo -format msh2`.
3. **numpy 2.x** removed `np.trapz` → use `np.trapezoid` (bit me in analysis
   scripts, not in the test).
4. **Zombie containers**: a foreground `docker run` that times out at the shell
   level leaves the container running and eating CPU. Kill with
   `docker kill $(docker ps -q)` before re-running on a 2-core box.

## Numbers

- SCUFF PEC energy/cell (GL-10, order-9): −0.056320 (ħc/µm)
- → energy/area −0.014080 ħc/µm³ → u(10 nm) = −4.45e4 J/m³
- analytic u(10 nm) = −4.334e4 J/m³ → error 2.72%
- test runtime: 386 s

## Next steps

1. R3: clone the Warp Factory repo into the Octave image (need repo URL) and
   test compatibility.
2. ADR-001 after R3: present R1/R2/R3 evidence, pick T1 or T2.
