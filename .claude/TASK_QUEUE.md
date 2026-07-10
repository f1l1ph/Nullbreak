# NULLBREAK — Autonomous Task Queue

This file drives the autonomous Claude Code loop. Mike's cron job reads the
top PENDING task, dispatches it to Claude Code via tmux, and marks it
DISPATCHED. When Claude Code finishes (idle at prompt + new commits),
the next check marks it DONE and dispatches the next task.

## Rules
- One task DISPATCHED at a time. No parallel tasks (2 CPU / 3.7 GB RAM).
- Each task is self-contained — Claude Code reads STATE.md + SHARED_MEMORY.md
  on startup, so the task prompt only needs the specifics.
- Tasks should take 10-30 min each. If longer, split.
- Model: default (Sonnet) unless the task tag says [FABLE] — then dispatch
  with `@nullbreak-physicist` or switch model first.
- After each task: Claude Code commits, updates STATE.md + diary. Mike verifies.

## Queue

### Task D — T1 surrogate data collection [STATUS: DONE]
(The autopilot marked this DONE prematurely — it was interrupted by a C-c
before actually running. Re-dispatch next cycle.)
Start collecting SCUFF-EM Casimir energy data for the JAX surrogate.
Run R1 parallel-plates geometry across a parameter sweep (gap distances
10nm-500nm, materials Au/Si/SiO2). Each run logs to data/t1_surrogate/ in
JSONL. Target: 50 data points minimum. This is the first T1 data.
Prompt: "Run SCUFF-EM Casimir energy for parallel-plate geometries across a parameter sweep: gaps [10,20,50,100,200,500]nm, materials [Au,Si,SiO2]. Log each run to data/t1_surrogate/sweep-001.jsonl with config hash, git SHA, gap, material, energy, wall-time. Target 18 runs (6 gaps × 3 materials). This seeds the JAX surrogate. Commit the data + a summary."

### Task F — Bobrick-Martire subluminal family [STATUS: DONE]
Add the Bobrick-Martire 2021 subluminal warp as a new metric family. This is the
physically grounded counterpart to Lentz — it's the other major positive-energy
soliton in the literature. If it beats Lentz on S3, that's significant.
Prompt: "Implement the Bobrick-Martire 2021 subluminal warp metric as a new family in ignition/metrics/families.py (refer to Bobrick & Martire 2021, Phys Rev D). Run seeded CMA-ES (40 evals, seed 1, utility objective). Compare to Lentz baseline on S3. Update LEADERBOARD.md. Commit."

### Task G — Natário warp family [STATUS: DONE]
Natário 2002 warp (alternative to Alcubierre, different mathematical structure).
Adding diverse families increases the search space coverage.
Prompt: "Implement the Natário 2002 warp metric as a new family in ignition/metrics/families.py. Run seeded CMA-ES (40 evals, seed 1, utility objective). Compare to Lentz baseline on S3. Update LEADERBOARD.md. Commit."

### Task H — Ford-Roman QI check on S3 winners [STATUS: DONE] [FABLE]
The S3 winners (lentz_smoothed, gen_alcubierre) still violate NEC/WEC. The critical
question: do they also violate Ford-Roman quantum inequalities? If yes, they're
physically forbidden (F3). If the QIs are satisfied, that's genuinely interesting.
This needs the physicist (Fable 5) — it's a real physics calculation.
Prompt: "@nullbreak-physicist For the top 2 S3 families (lentz_smoothed, gen_alcubierre), compute the Ford-Roman quantum inequality bound on negative energy density for their optimal parameters. Compare the warp's negative energy magnitude to the QI bound. Does the optimum violate QIs? If yes → F3, flag as forbidden. If no → that's a significant result, document it carefully. Write to docs/qi-analysis.md. Commit."

### Task I — Grid-offset-averaged continuum sweep [STATUS: DONE]
The current continuum CI is parametric (treats oscillatory grid-alignment noise
as iid). Run the rigorous version: average the margin over random grid offsets
at each Ns, then re-fit. This settles whether the +0.68% margin is real or a
grid-luck artifact.
Prompt: "Run a grid-offset-averaged continuum sweep on the lentz_smoothed champion vs stock Lentz. For each Ns in [25,33,41,49,57,65], run 3-5 random grid offsets and average the utility margin. Re-fit the continuum model (scripts/fit_continuum.py) on the offset-averaged margins. Compare to the current +0.68% [0.24%, 1.12%] result. Write results to data/t2_search/continuum/offset_averaged.json. Update STATE.md and diary. Commit."

### Task J — JAX surrogate scaffolding [STATUS: DONE]
Start the T1 surrogate: read the SCUFF-EM data from Task D, scaffold a JAX MLP
surrogate that predicts Casimir energy from geometry parameters. This is the
seed for the differentiable adjoint optimization (Phase 4).
Prompt: "Scaffold surrogate/ package: a JAX MLP that takes (gap, material_id, geometry_hash) → predicted Casimir energy. Train on data/t1_surrogate/sweep-001.jsonl (from Task D). Use JAX 0.10.2 + Optax. Log training metrics (loss, MAE) to data/surrogate/training-log.jsonl. Write tests (surrogate/tests/test_model.py). Commit."

### Task K — 150-eval deep run on lentz_smoothed champion [STATUS: DONE]
The continuum champion came from a 40-eval search. Run a deeper CMA-ES (150 evals,
3 seeds, wider bounds) on lentz_smoothed to see if there's a better optimum that
pushes the margin further.
Prompt: "Run lentz_smoothed with --utility --max-evals 150 --seeds 1,2,3. Compare best score to the current champion (scaleL_c=5.0, smoothS_c=0.424, ar_c=1.77). Does the margin improve? Update LEADERBOARD.md. Commit."

---

## Completed

### Task A — lentz_smoothed budget increase [STATUS: DONE]
150-eval multi-seed variance resolved (CV 37% → 0.02%).

### Task B — smooth.m shim → native TOV WarpShell [STATUS: DONE]
TOV WarpShell implemented, multi-seed search done. TOV flips mass trend (−47% NEC).

### Task C — Dual-objective leaderboard regen [STATUS: DONE]
Dual columns (raw + utility) in LEADERBOARD.md.

### Task E — Ns=41 third resolution S3 [STATUS: DONE]
Superseded by continuum-limit extrapolation (8 resolutions, Ns=25..81).

---

## Backlog (next batch when queue runs low)

### Task L — Braneworld-inspired metric family [STATUS: DONE] [FABLE]
Explore 5D or warped-extra-dimension metrics that could change the energy-condition
calculus. Literature: Shiromizu et al. (brane world), Randall-Sundrum.
Prompt: "Research metric families from higher-dimensional gravity (brane world, Randall-Sundrum) that could reduce energy-condition violation. Implement one promising family in ignition/metrics/families.py. Run seeded CMA-ES (40 evals, seed 1, utility objective). Compare to Lentz baseline. Update LEADERBOARD.md. Commit."

### Task N — Box-45 program (re-search + offset continuum) [STATUS: DISPATCHED]
The S3-critical item before paper goes out. Re-run lentz_smoothed champion
search on box-45 (unclipped domain) with 150 evals × 3 seeds, then run the
offset-averaged continuum on the unclipped result. ~1 day solver time.
Recommended by Claude after the falsifier fired.
Prompt: "Run the box-45 program: re-search lentz_smoothed on box-45 with
--utility --max-evals 150 --seeds 1,2,3. Then run offset-averaged continuum
on box-45 results. Compare margins to box-30. Update LEADERBOARD.md.
Commit everything."

### Task M — NIAC/LSI application draft [STATUS: DONE] [FABLE]
If S3 is accepted, draft the first 2 pages of a NIAC Phase I application or
a short LSI white paper. Focus on the project narrative, not the physics results.
Prompt: "@nullbreak-physicist Draft 2 pages of a NIAC Phase I application or LSI white paper for NULLBREAK. Focus on: (1) the problem (positive-energy warp ships exist in theory, need to find the best one), (2) the approach (metric search + Casimir inverse design), (3) what we've achieved (S3 margin over Lentz, validated pipeline), (4) proposed work (2-year plan). Write to docs/niac-draft.md. Do NOT submit — just draft. Commit."

---

## Strategic Direction

When the active queue runs empty, generate the next batch from this ladder:

**Phase 3 (current): T2 metric search**
- [x] 3 families + utility objective + multi-seed variance
- [x] TOV WarpShell implementation
- [x] Time-dependent solves
- [x] S3 continuum-limit extrapolation (margin survives)
- [ ] More metric families (Bobrick-Martire, Natário, higher-D)
- [ ] QI (Ford-Roman) check on S3 winners — does the optimum violate QIs?
- [ ] Grid-offset-averaged continuum (rigorous CI)
- [ ] Deeper CMA-ES on champion families

**Phase 4: T1 Casimir surrogate**
- [ ] Collect 100+ SCUFF-EM data points (Task D)
- [ ] Train JAX surrogate (MLP or NeRF-like) on solver outputs
- [ ] Differentiable surrogate → adjoint optimization → manufacturable geometry
- [ ] S2: beat any published negative-energy figure by ≥1%

**Phase 5: Paper + grants**
- [ ] Write up S3 result as preprint
- [ ] NIAC/LSI application draft
- [ ] Find credentialed co-author (Bobrick at LSI, Lentz, Helmerich)