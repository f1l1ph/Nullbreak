---
tags: [decision, adr, sprint0]
aliases: [ADR-001]
type: decision
status: proposed
date: 2026-07-10
---

# ADR-001 — Track emphasis after Sprint 0: T1 (foundry) vs T2 (ignition)

**Status: PROPOSED — decision belongs to Filip.** This ADR presents the R1/R2/R3
evidence and a recommendation. It takes effect only when Filip accepts it (flip
`status:` to `active` and note the choice).

## Context

Sprint 0 required three reproductions before committing compute emphasis:

- R1 — SCUFF-EM Casimir vs analytic (T1 toolchain validation)
- R2 — QuTiP squeezed vacuum negative-energy windows (ground-truth / QI gate)
- R3 — Warp Factory energy-condition maps in Octave (T2 toolchain validation)

All three are green. The question: where does the search compute go first —
T1 (Casimir inverse design, negative-energy foundry) or T2 (metric search,
positive-energy soliton ships)?

Hardware reality: 2 CPU cores, 3.7 GB RAM (mike-01-srv). This matters more than
any physics preference below.

## Evidence

### R1 — SCUFF-EM (T1 solver) ✅ green, but expensive per evaluation

- PEC parallel plates vs analytic `u = −π²ħc/720d⁴`: **2.7% error** (< 5% tol),
  convergence-backed (BZ order, mesh, frequency quadrature all studied).
- **Measured cost: 386 s per evaluation** — for the *cheapest possible* geometry
  (flat plates, 33 panels, exact scale invariance exploited).
- Realistic inverse-design geometries (corrugations, sphere-plate at ≥5 nm
  features) need 10²–10³× more panels. BEM cost is O(N²) assembly / O(N³) solve,
  and the dense BEM matrix exceeds 3.7 GB RAM somewhere around ~10⁴ unknowns
  (estimate) — finer T1 geometries are **RAM-blocked on this box**, not just slow.
- Search budget math: CMA-ES needs ~2×10³–10⁴ evaluations. At the flat-plate
  *floor* of 6.4 min/eval that is 9–45 days serial; at realistic 30–120 min/eval
  it is months-to-a-year. **T1 search is compute-infeasible here today.**

### R2 — squeezed vacuum (ground truth, track-agnostic) ✅ 11/11

- Negative-energy windows exist and behave exactly per Ford–Roman: ε_min = e^(−2r) − 1,
  bounded below (never < −1), cycle-average always positive.
- Confirms the **QI ceiling is real and enforced in our CI**: no dynamic scheme
  time-averages its way past it. This caps T1's upside as much as anything:
  - Best static Casimir at the 5 nm feature floor: u ≈ −6.9×10⁵ J/m³
    ≈ −7.7×10⁻¹² kg/m³ equivalent — still **~29–30 orders of magnitude** short
    of the ~700 kg-scale target. Geometry optimization buys factors, maybe an
    order; it does not buy 30 orders.
  - Honest T1 near-term product is therefore a **bound** (map the achievable
    frontier), which is squarely inside the working goal ("find, **or bound**")
    and publishable — but it is not a search sprint.

### R3 — Warp Factory (T2 solver) ✅ green, fast, and the baseline just broke

- Alcubierre: WF Eulerian energy density matches the closed form to **1.35% L2**,
  converging with resolution; NEC/WEC/SEC/DEC all violated, negative energy
  localized in the bubble wall. Toolchain is quantitatively trustworthy.
- Lentz: the field's flagship "positive-energy soliton" **violates NEC/WEC under
  WF's full numerical solve** (NEC min ~ −2.6×10⁴⁴ at Ns=41, robust across
  resolutions) — reproducing Helmerich et al. 2024. The T2 baseline is not a
  solved floor; it is an **open problem our tooling can attack**.
- **Measured cost: ~15 s per metric evaluation** (small grids; the whole 2-test,
  4-solve suite runs in 64 s). CMA-ES-scale search (10³–10⁴ evals) is
  **hours-to-days on this box, feasible now**. Grids fit comfortably in RAM.

### Cost-per-information summary

| | T1 (SCUFF-EM) | T2 (Warp Factory) |
|---|---|---|
| Solver validated | ✅ 2.7% | ✅ 1.35% |
| Cost / evaluation (measured) | 386 s (floor; realistic ≫) | ~15 s |
| 10³-eval search on this box | weeks–months, RAM-blocked | hours–days |
| Near-term deliverable | frontier **bound** (paper) | metric **search** (S3) |
| Fundamental ceiling | QI + ~30-order gap | unknown — that's the point |

## Options

1. **T1 emphasis** — chase the bigger prize (T1 success unlocks ships *and*
   portals; T2 says nothing about portals). Rejected for now: the blocker is a
   30-order physics gap plus per-eval compute/RAM that this hardware cannot
   sustain; expected information per compute-hour is minimal.
2. **T2 emphasis, T1 kept warm** — put the search loop where evaluations cost
   15 s and the state-of-the-art baseline just failed. **Recommended.**
3. **50/50 split** — rejected: 2 cores can't run two search loops; splitting
   starves both.

## Recommendation (Option 2): T2 primary, T1 background

- **T2 (~80% of effort):** parameterize metric families (Alcubierre-like shape
  functions, Lentz/WarpShell variants, Bobrick–Martire class) and run CMA-ES /
  BayesOpt over `ignition.driver.evaluate_metric` minimizing energy-condition
  violation magnitude and total |E|. Success metric S3: a metric measurably
  below the (now WF-quantified) Lentz violation level at fixed grid/params.
  Every claim convergence-tested; QI/EC checks stay CI gates (F3: a "zero
  violation" result is a bug until proven otherwise).
- **T1 (~20%, background):** (a) generate SCUFF-EM training data slowly in
  batch for the JAX surrogate — the surrogate, not the BEM solver, is the only
  plausible route to T1 search on this hardware; (b) draft the Casimir frontier
  **bounding note** (QI + 5 nm floor + material set ⇒ best achievable density),
  which is publishable and directly serves the "or bound" mission clause.
- R2 stays as-is: permanent CI gate for both tracks.

This ordering also matches the stated strategy: **ships first (T2 floor),
portals after (T1 stretch)** — and F4: no portal timelines.

## Consequences

- Next sprint: T2 search harness (driver batching, result parquet, CMA-ES loop,
  violation-metric definition) — blueprint 30 governs.
- T1 foundry stays green (R1 in CI) but gets no interactive compute until the
  surrogate exists or hardware grows.
- Revisit triggers: (a) hardware upgrade ≥16 cores / ≥32 GB RAM, (b) JAX
  surrogate reaches useful accuracy, (c) T2 search saturates (no improvement
  over N sweeps), (d) new physics result moving either ceiling.

## Evidence trail

- `foundry/tests/test_r1_scuff.py` + diary `2026-07-09-sprint0-r1-scuff`
- `surrogate/tests/test_r2_squeezed_vacuum.py` + diary `2026-07-09-sprint0-r2`
- `ignition/tests/test_r3_warp_factory.py` + diary `2026-07-09-sprint0-r3-warpfactory`
- Helmerich et al. 2024 (arXiv:2404.03095, CQG) · Ford & Roman QIs · Lentz 2021
