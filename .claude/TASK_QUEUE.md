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

### Task A — lentz_smoothed budget increase [STATUS: DONE]
The 37% CV from multi-seed is a red flag — the best score may be a lucky draw.
Run lentz_smoothed with 150 evals, seeds 1-5, utility objective. Compare CV
before/after. If CV drops below 10%, the result is trustworthy. If not, the
landscape is genuinely rugged and we flag it. Update LEADERBOARD.md with
the new aggregated results.
Prompt: "Run lentz_smoothed with --utility --max-evals 150 --seeds 1,2,3,4,5. Compute CV across seeds. Compare to the 37% CV from the 40-eval run. Update LEADERBOARD.md with aggregated utility results (median, best, CV). Write a short variance analysis to docs/variance-analysis.md. Commit."

### Task B — smooth.m shim → native TOV WarpShell [STATUS: DISPATCHED]
The warp_shell family currently uses a smoothing approximation. The real
Bobrick-Martire test needs the TOV solver. Write a smooth.m shim that bridges
Warp Factory's expected interface to our Octave environment, then re-run
warp_shell with native TOV. This is the physically meaningful version of that
family.
Prompt: "Implement smooth.m shim in the Octave Warp Factory environment (image nullbreak/octave-warpfactory) so warp_shell can use native TOV instead of the smoothing approximation. Re-run warp_shell family search (seed 1, 40 evals, utility objective). Compare NEC/WEC violation to the smoothed version. Update ignition/metrics/families.py and LEADERBOARD.md. Commit."

### Task C — Dual-objective leaderboard regen [STATUS: PENDING]
Regenerate LEADERBOARD.md with both raw and utility scores side by side,
so we can see whether utility normalization changes rankings.
Prompt: "Regenerate ignition/LEADERBOARD.md with a dual-objective table: both raw score and utility score columns for all families (lentz, lentz_smoothed, gen_alcubierre, warp_shell) across seeds 1-3. Note any ranking changes. Commit."

### Task D — T1 surrogate data collection [STATUS: PENDING]
Start collecting SCUFF-EM Casimir energy data for the JAX surrogate.
Run R1 parallel-plates geometry across a parameter sweep (gap distances
10nm-500nm, materials Au/Si/SiO2). Each run logs to data/t1_surrogate/ in
JSONL. Target: 50 data points minimum. This is the first T1 data.
Prompt: "Run SCUFF-EM Casimir energy for parallel-plate geometries across a parameter sweep: gaps [10,20,50,100,200,500]nm, materials [Au,Si,SiO2]. Log each run to data/t1_surrogate/sweep-001.jsonl with config hash, git SHA, gap, material, energy, wall-time. Target 18 runs (6 gaps × 3 materials). This seeds the JAX surrogate. Commit the data + a summary."

### Task E — Ns=41 third resolution S3 [STATUS: PENDING]
Run S3 comparison at Ns=41 (third resolution) for the top 2 families vs Lentz.
If the S3 verdict holds at Ns=41, it's robust. If not, discretization artifact.
Prompt: "Run ignition/s3.py at Ns=41 for lentz_smoothed and gen_alcubierre (top 2) vs lentz baseline. Compare to Ns=25 and Ns=33 verdicts. If verdict holds at all 3 resolutions, mark S3 as robust in LEADERBOARD.md. Commit."

---

## Strategic Direction (for auto-replenishment)

When the active queue above runs empty, generate the next batch from this ladder.
The goal: T2 metric search → S3 result → preprint + NIAC/LSI application. T1 surrogate in parallel.

**Phase 3 (current): T2 metric search**
- [x] 3 families + utility objective + multi-seed variance (done)
- [ ] Tasks A-E (in queue above)
- [ ] More metric families: Bobrick-Martire (subluminal), Natário warp, higher-dimensional metrics
- [ ] QI (Ford-Roman) check on best S3 candidates — does the optimum violate QIs?
- [ ] Longer CMA-ES runs (200+ evals) on top 2 families
- [ ] Convergence study: Ns=49, Ns=57 (does S3 verdict stabilize?)

**Phase 4: T1 Casimir surrogate**
- [ ] Collect 100+ SCUFF-EM data points (Task D starts this)
- [ ] Train JAX surrogate (MLP or NeRF-like) on solver outputs
- [ ] Differentiable surrogate → adjoint optimization → manufacturable geometry optimization
- [ ] S2: beat any published negative-energy figure by ≥1%

**Phase 5: Paper + grants**
- [ ] Write up S3 result as preprint (if S3 holds at 3 resolutions)
- [ ] NIAC/LSI application draft
- [ ] Find credentialed co-author (Bobrick at LSI, Lentz, Helmerich)

---

## Backlog (next batch when queue runs low)

### Task F — Bobrick-Martire subluminal family [STATUS: PENDING]
Add the Bobrick-Martire 2021 subluminal warp as a new metric family. This is the
physically grounded counterpart to Lentz — it's the other major positive-energy
soliton in the literature. If it beats Lentz on S3, that's significant.
Prompt: "Implement the Bobrick-Martire 2021 subluminal warp metric as a new family in ignition/metrics/families.py (refer to Bobrick & Martire 2021, Phys Rev D). Run seeded CMA-ES (40 evals, seed 1, utility objective). Compare to Lentz baseline on S3. Update LEADERBOARD.md. Commit."

### Task G — Natário warp family [STATUS: PENDING]
Natário 2002 warp (alternative to Alcubierre, different mathematical structure).
Adding diverse families increases the search space coverage.
Prompt: "Implement the Natário 2002 warp metric as a new family in ignition/metrics/families.py. Run seeded CMA-ES (40 evals, seed 1, utility objective). Compare to Lentz baseline on S3. Update LEADERBOARD.md. Commit."

### Task H — QI (Ford-Roman) check on S3 winners [STATUS: PENDING] [FABLE]
The S3 winners (lentz_smoothed, gen_alcubierre) still violate NEC/WEC. The critical
question: do they also violate Ford-Roman quantum inequalities? If yes, they're
physically forbidden (F3). If the QIs are satisfied, that's genuinely interesting.
This needs the physicist (Fable 5) — it's a real physics calculation.
Prompt: "For the top 2 S3 families (lentz_smoothed, gen_alcubierre), compute the Ford-Roman quantum inequality bound on negative energy density for their optimal parameters. Compare the warp's negative energy magnitude to the QI bound. Does the optimum violate QIs? If yes → F3, flag as forbidden. If no → that's a significant result, document it carefully. Write to docs/qi-analysis.md. Commit."

### Task I — JAX surrogate scaffolding [STATUS: PENDING]
Start the T1 surrogate: read the SCUFF-EM data from Task D, scaffold a JAX MLP
surrogate that predicts Casimir energy from geometry parameters. This is the
seed for the differentiable adjoint optimization (Phase 4).
Prompt: "Scaffold surrogate/ package: a JAX MLP that takes (gap, material_id, geometry_hash) → predicted Casimir energy. Train on data/t1_surrogate/sweep-001.jsonl (from Task D). Use JAX 0.10.2 + Optax. Log training metrics (loss, MAE) to data/surrogate/training-log.jsonl. Write tests (surrogate/tests/test_model.py). Commit."

### Task J — 200-eval deep run on top family [STATUS: PENDING]
After Task A resolves the CV question, take whichever family is the trusted winner
and run a deep CMA-ES search (200 evals, 3 seeds) to find the true optimum.
Prompt: "Based on the variance analysis (docs/variance-analysis.md), pick the family with CV < 10% and the best utility score. Run CMA-ES with --utility --max-evals 200 --seeds 1,2,3 on that family. Compare best score to the 40-eval and 150-eval results. Does it converge? Update LEADERBOARD.md. Commit."

---
