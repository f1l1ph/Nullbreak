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

## Next steps

1. Common-grid S3 comparison protocol (candidate + Lentz, same box/Ns/v).
2. Richer metric families beyond Alcubierre morphs (shape-function
   generalizations; Bobrick–Martire class; WF's WarpShell) — the interesting
   search space is *family* space, not Alcubierre's 2 params.
3. Longer seeded runs (40–200 evals ≈ 4–20 min each at measured cost).
4. Background T1: start slow-batch SCUFF-EM surrogate data generation (ADR-001).
