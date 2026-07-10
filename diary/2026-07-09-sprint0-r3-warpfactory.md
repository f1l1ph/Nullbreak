---
tags: [diary, sprint0, r3, warp-factory, octave]
aliases: [sprint0-r3-warpfactory]
type: diary
status: active
date: 2026-07-09
---

# Diary — 2026-07-09: R3 numerical test (Warp Factory energy conditions)

## Goal

Implement and run the R3 reproduction: build the Alcubierre (1994) and Lentz
(2021) warp-drive metrics with Warp Factory in the GNU Octave container, solve
the Einstein field equations, and check the pointwise energy conditions —
deterministic, convergence-backed, mirroring R1 (SCUFF-EM). Result lives in
`ignition/tests/test_r3_warp_factory.py` (marked `slow`), driven by
`ignition/driver.py`.

The container groundwork was already done by the orchestrator: image
`nullbreak/octave-warpfactory:latest` has Warp Factory
(github.com/NerdsWithAttitudes/WarpFactory, pinned commit 03b10cb) at
`/opt/warp-factory` plus an Octave shim layer. I only did physics + the test.

## Outcome — ✅ GREEN

`test_alcubierre_energy_conditions` and `test_lentz_energy_conditions` both
PASSED in **67 s** (two metrics × two grid resolutions).

## Key physics / numerics decisions (the non-obvious part)

1. **Single time slice = static Hamiltonian constraint.** The clean trick.
   Warp Factory's finite-difference stencil (`takeFiniteDifference1`) returns a
   *zero* derivative along any axis with fewer than 5 samples. Using
   `gridSize(1) = 1` therefore zeroes the time derivatives and the solver
   returns the static Hamiltonian-constraint energy density — exactly the
   quantity Alcubierre wrote in closed form. This also sidesteps a genuine unit
   trap: WF's spatial grid step is metres but the time step is seconds while the
   metric is geometrized (`c = 1`) form, so ∂_t terms would be off by a factor
   of `c`. Killing them makes the static snapshot exact. (The orchestrator's
   confirmed smoke test `[1,20,20,20]` was already a single slice.)

2. **Units — WF returns SI J/m³.** `einE` multiplies the Einstein tensor by
   `c⁴/(8πG)`. With lapse `α = 1` (true for both Alcubierre and Lentz here), the
   Eulerian energy density measured by normal observers equals the contravariant
   `T^{00} = energy.tensor{1,1}` directly. No frame transform needed.

3. **Sign convention.** `getEnergyConditions` returns the most-violating value
   at each gridpoint; **negative ⇒ condition violated**. Report the per-map min.

## STRONG validation (Alcubierre) — R1-style analytic match ✅

Alcubierre's Eulerian energy density in this convention (SI):

    rho = c⁴/(8πG) · [ -(v²(y²+z²)/(4r²)) (f'(r))² ]  ≤ 0

with `f` the WF shape function `(tanh(σ(R+r)) + tanh(σ(R-r)))/(2 tanh(Rσ))` and
`f'` its analytic derivative. The driver computes this on the grid and returns
the L2 relative error vs WF's `T^{00}` over the appreciable interior.

- Fine grid (Ns=45, box 20 m): **L2 error 1.35%** (< 5% tol; cf. R1's 2.7%).
- Convergence: coarse Ns=25 → 9.2%, fine Ns=45 → 1.35%. Error shrinks. ✅
- Peak value: WF T⁰⁰ min −1.174e42 vs analytic −1.204e42 → 2.5%.
- Localization: most-negative cell at **r = 4.92 ≈ R = 5** — negative energy
  sits in the bubble WALL, not the centre or far field. The positive `max`
  (~1e27) is ~15 orders below the negative wall — pure finite-diff noise.

## Lentz (2021) — contested positive-energy soliton

Lentz claimed a *positive-energy* soliton. Warp Factory (Helmerich et al. 2024,
arXiv:2404.03095) re-solved the full stress-energy numerically and found
energy-condition violations. R3 **reproduces that**:

- NEC min −1.6e44 (Ns=25) → −2.6e44 (Ns=41); WEC similar. Both strongly negative
  ⇒ violated at both resolutions.
- `T^{00}` has both signs (max +9.8e42, min −3.7e42) with net negative integrated
  energy — genuine negative energy density present.
- The Lentz shift is a **piecewise-constant** template
  (`getWarpFactorByRegion`), so its finite-diff derivatives spike at region
  boundaries: the violation *magnitude* does not converge (it grows with
  resolution), only its *presence* is robust. The test asserts the violation
  persists and does not shrink toward zero under refinement — it does NOT assert
  magnitude convergence, and does NOT present the positive-energy claim as
  settled (firewall F3/F4).

## Deliverables

- `ignition/driver.py` — `evaluate_metric("alcubierre"|"lentz", params)`:
  renders an Octave script, runs it in the image, parses a `jsonencode`'d blob
  (Octave 8.4 has `jsonencode`) delimited by `@@@JSON@@@` markers. Returns
  energy-density stats, the four EC min-values + booleans, total/negative energy,
  min-cell radius, and (Alcubierre) the analytic L2 comparison.
- `ignition/tests/test_r3_warp_factory.py` — two `slow` tests, `_octave_available()`
  guard, deterministic, convergence-backed.
- `ignition/metrics/{alcubierre,lentz}.m` — rewritten as pointers to the WF
  source of truth (signatures, shape fn, closed form, contested-Lentz note).
- `ignition/pyproject.toml` — registers the `slow` marker (pytest rootdir=ignition).

## What was fiddly

1. **Time-coordinate c-factor.** Almost went down a rabbit hole reconciling SI
   magnitude with moving-bubble time derivatives. The single-slice trick made it
   moot and gave a clean 1.35% analytic match instead of a qualitative-only
   fallback.
2. **Lentz `scale` units.** `scale` is compared to `x = i·gs − wc` (metres)
   directly, so it's in METRES — pass it fixed (5 m) across resolutions to keep
   the physics constant while refining the grid. The default `max(gridSize)/7`
   would silently change the soliton with the grid.
3. **Marker registration.** `ignition` has no editable install (imported via
   cwd); added a minimal `ignition/pyproject.toml` so pytest registers `slow`
   without an "unknown mark" warning.

## Numbers

| quantity | Alcubierre | Lentz |
|---|---|---|
| NEC min (fine) | −2.42e43 | −2.59e44 |
| WEC min (fine) | −2.69e43 | −2.77e44 |
| SEC min (coarse) | −4.96e42 | −2.80e43 |
| DEC min (coarse) | −3.66e42 | −2.51e43 |
| T⁰⁰ min (fine) | −1.17e42 | −6.55e42 |
| analytic L2 (fine) | **1.35%** | n/a (non-convergent) |
| most-neg cell radius | 4.92 (R=5) | 14.5 (soliton edge) |

Test runtime: 67 s.

## Next steps

- All three Sprint 0 reproductions (R1/R2/R3) are GREEN. Next is **ADR-001**:
  present the R1–R3 evidence and pick the T1/T2 emphasis.
