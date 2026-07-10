---
tags: [diary, ignition, t2, search, adr]
type: diary
status: active
date: 2026-07-10
---

# Diary — 2026-07-10: ADR-001 accepted; T2 search harness built + first run

## What was done

1. **ADR-001 flipped to ACTIVE** (Filip accepted): T2 primary / T1 background.
   Sprint 0 formally complete.
2. **T2 search harness** (`ignition/search.py`, per blueprint 30):
   - Seeded CMA-ES over normalized [0,1]² → Alcubierre shape params
     R ∈ [2,7] m, σ ∈ [0.25,4] /m.
   - **Fixed transport spec** (v=0.1c, Ns=25, box 20 m): v and the grid are
     pinned, otherwise the optimizer trivially "wins" by v→0 (no warp, no
     violation). The R floor (2 m) is a payload-realizability constraint; the
     σ floor keeps the wall grid-resolvable.
   - Objective: `log10(1+|NEC_min|) + log10(1+|WEC_min|) + log10(1+|neg_energy|)`
     — log-compression tames the ~40-order dynamic range; a clean metric
     scores exactly 0. Failed evals get PENALTY=1e3 (search survives crashes).
   - JSONL per-eval logging + summary.json; fully reproducible from
     (seed, reference, bounds). Injectable evaluator → fast tests need no Docker.
   - Lentz S3 baseline computed at the same v on its R3-validated geometry,
     cached at `data/t2_search/lentz_baseline.json`.
   - CLI: `python -m ignition.search` / `scripts/run_t2_search.sh`.
3. **Tests** (`ignition/tests/test_t2_search.py`): 8 fast (objective math
   hand-checked, bounds mapping, JSONL logging, failure penalty, seeded
   reproducibility, improvement over gen-1) + 1 slow real smoke (Lentz baseline
   + one CMA generation on Ns=13, passed in 16.5 s). Repo fast suite: 22 green.

## First real run — data/t2_search/run-001-seed1

- 20 evals, 0 failures, **5.9 s/eval** (Ns=25; better than the 15 s estimate —
  ~2.4× cheaper search than ADR-001 assumed).
- Lentz baseline (v=0.1): score 126.69, NEC_min = −6.35e41.
- Best candidate: score **121.87** at R=5.58 m, σ=0.262 /m,
  NEC_min = −1.37e40 (found in gen 1; later gens confirmed, didn't beat).

## Physics read (honest)

- **σ pinned at its lower bound** — the optimizer rediscovered the known
  analytic scaling: peak violation ∝ (f′)² ∝ σ², so gentler walls always win
  pointwise. The "optimum" is bound-constrained, not interior; widening the σ
  bound would just chase thicker walls until the wall stops fitting the box.
  Correct behavior, known physics — a validation of the loop, not a discovery.
- **"Below Lentz baseline" is NOT an S3 claim.** Grids differ (box 20 vs 30)
  and R3 showed Lentz's violation magnitude is dominated by finite-difference
  spikes at its piecewise-constant region edges. S3 needs a common-grid
  re-evaluation protocol — next task.
- Sanity: NEC_min scales as v² against R3's v=2 numbers (400× ✓).

## Addendum (same day): common-grid S3 protocol built + first verdict

`ignition/s3.py` (+ 6 tests, all green; slow real test 19.4 s): candidate and
Lentz evaluated on ONE grid (box 30 m, same Ns, same v=0.1), same objective,
at two resolutions; verdict requires strictly-below at BOTH.

First real comparison — run-001 best (R=5.58 m, σ=0.262 /m) vs Lentz scale-5:

| Ns | dx (m) | candidate | Lentz | margin |
|----|--------|-----------|-------|--------|
| 25 | 1.250  | 121.85    | 126.69| +4.83  |
| 33 | 0.938  | 121.85    | 126.39| +4.53  |

**Verdict: candidate below Lentz at both resolutions** (margin ~4.5–4.8 in
log10 units ≈ 10^4.5–4.8× less combined violation). Margin does NOT widen with
Ns (4.83 → 4.53, mildly narrows — Lentz's peak NEC deepens with resolution per
R3 but its *integrated* negative energy shrinks as the template-edge spikes
narrow; the score nets slightly down). Direction is stable; magnitude is
grid-flavored.

**What this is:** the discretized gentle-wall Alcubierre concentrates far less
violation than Lentz's piecewise-constant template on a common grid at equal v.
**What this is NOT:** a continuum claim about Lentz's physics, or any evasion
of the energy conditions — both metrics still violate NEC/WEC (F3 intact).
Report: `data/t2_search/run-001-seed1/s3_common_grid.json`.

## Next steps

1. ~~Common-grid S3 comparison protocol~~ ✅ done (this session).
2. Richer metric families beyond Alcubierre morphs (shape-function
   generalizations; Bobrick–Martire class; WF's WarpShell) — the interesting
   search space is *family* space, not Alcubierre's 2 params.
3. Longer seeded runs (40–200 evals ≈ 4–20 min each at measured cost).
4. Background T1: start slow-batch SCUFF-EM surrogate data generation (ADR-001).
5. Add a third resolution (Ns=41) to S3 runs when a candidate is worth the
   ~40 s — two points can't distinguish margin trend from noise.
