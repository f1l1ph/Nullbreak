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

### Task Y — sweep-002 completion QC audit [STATUS: DONE]
When sweep-002 finishes (~35 rows): full gate audit before the data is used.
Prompt: "Audit data/t1_surrogate/sweep-002.jsonl: all 7 QC gates per row (any BUG/QC_FLAG rows -> investigate + document); eta-vs-PFA physics review across the grid (eta must be sub-PFA, >1, PFA-approaching at lambda/d=4); width-probe (G6) convergence check; commit data + docs/t1-sweep-002.md summary in the sweep-001 style (incl. honest incident ledger if any gates fired)."

### Task Z — T1 surrogate retrain on real geometry data [STATUS: DONE]
Gated script exists (scripts/retrain_surrogate.py, refuses <20 clean corrugated
rows). The deliverable is the HOLDOUT number — the project's first honest
generalization measurement (material-transfer split per blueprint 40).
Prompt: "After Task Y: run scripts/retrain_surrogate.py. Report train vs HOLDOUT (Si+SiO2 corrugated) median relative error separately — the holdout number is the one that matters and gets recorded even if it is bad. Update blueprints/40_surrogate.md status + STATE. Commit."

### Task W — Anisotropic pressure warp shell [STATUS: DONE] [FABLE]
**WARNING: previous "DONE" was a false-positive (autopilot saw idle+other commits). This task was NEVER actually implemented.** EOS polytrope moves the TOV floor 38-42% at Gamma~1.7. The physicist identified pressure anisotropy as the next lever: polytropes are isotropic (P_r = P_t), and the BM program's remaining headroom plausibly lives in anisotropic stress. If anisotropy moves the floor further (e.g. another 30-50%+), that IS extraordinary.

CRITICAL: the source fluid itself must remain physical — check NEC/WEC/DEC on the shell matter, not just the total spacetime. Otherwise anisotropy just smuggles exotic matter into the shell and the result is circular.

Implementation approach: add a new `warp_shell_aniso` family to ignition/metrics/families.py that wraps a pressure-anisotropic TOV solve in Octave. The metricGet_PolyWarpShell shim at /opt/warpfactory-octave-shims/metricGet_PolyWarpShell.m is the reference — start from its code. Bowers-Liang-style anisotropy parameter lambda where P_t = P_r * (1 + lambda * f(r)) is a standard ansatz; verify literature for the correct anisotropic-TOV equations (they differ from isotropic TOV). The Octave shim layer already has smooth.m, besselj0.m, and bessik.m — check if additional deps are needed.

Requirements:
(1) Anisotropic TOV solved self-consistently in the Octave shim
(2) Source-fluid energy conditions checked at every design point (shell matter must itself be physical)
(3) Anchor: lambda=0 reproduces warp_shell_poly at the Gamma=1.7/rsf=0.8 headline point (NEC ~ -4.0e40)
(4) Headline experiment: anisotropy sweep at fixed (M, R1, R2, Gamma=1.7)
(5) Boundary + causality + horizon checks as standing protocol
(6) <= 4 CMA-ES params (mass, R1, thickness, lambda)
Container-validate in the Octave container; NO raw repo edits.

Prompt: "Implement a pressure-anisotropic TOV warp shell family in the Octave shims (/opt/warpfactory-octave-shims/) as metricGet_AnisoWarpShell.m, wire it into ignition/metrics/families.py as warp_shell_aniso. Bowers-Liang-style anisotropy: P_t = P_r*(1+lambda). Solve the anisotropic TOV equations (which differ from isotropic TOV when P_r != P_t — the TOV equation gains a term from the pressure anisotropy). Start from the metricGet_PolyWarpShell.m code at /opt/warpfactory-octave-shims/. Lambda=0 must reproduce warp_shell_poly at Gamma=1.7, R1=6, Rthick=5, M=2e27 to within machine precision. After implementation, run a single-point container validation at the anchor point and a lambda sweep [0, 0.5, 1, 2, 5] at fixed geometry to see directional effect. 6 CMA-ES params: Mshell, R1, Rthick, Gamma, lambda. Do NOT modify existing families. Commit Octave shim + Python family + test + diary."

### Task AB — Gamma x compactness ridge map [STATUS: DONE]
The optimum Gamma tracks compactness (physicist observation, 2 points). Map
the ridge properly — it characterizes the EOS-optimal shell and feeds both
the preprint and the anisotropy design.
Prompt: "Sweep warp_shell_poly on a Gamma x rsf grid (Gamma in {1.6,1.7,1.9,2.2,3}, rsf in {0.35,0.5,0.65,0.8,0.88} at fixed R1=6, Rthick=5): ~25 evals at Ns=21 (~30 min). Record NEC_min + neg_E per point; identify the optimal-Gamma ridge vs compactness; check 2-3 ridge points at Ns=25 for stability. Write data + a short analysis to docs/. Commit."

### Task AC — Joint EOS+anisotropy search [STATUS: DONE] [FABLE]
After both warp_shell_poly and warp_shell_aniso are validated: search the combined 6-param space (M, R1, Rthick, Gamma, lambda, shift?) under the intensity objective. The EOS result (38-42%) + anisotropy (unknown) together could be where the extraordinary result lives.
Prompt: "After Task W is merged: run a joint search on warp_shell_aniso (6 params: Mshell, R1, Rthick, Gamma, lambda) under intensity objective, 80 evals, seed 1. Compare the best result to the warp_shell_poly intensity champion (73.72 @ M=3.52e27, R1=8.0, Rthick=6.57, Gamma=1.84). Report whether anisotropy moves the floor below the polytrope-only bound. If margin > 10% further reduction: this IS the extraordinary result — write a strong diary entry. Commit."
Result (2026-07-11, Claude Code): NOT extraordinary. Best 73.62447
(NEC −2.664e40, new intensity best) but attribution shows λ contributes
~nothing (λ=0 at same geometry: −0.005 score / −0.54% NEC — noise); the
gain over poly is geometry refinement (Rthick→bound, 80 vs 40 evals).
λ*≈0.11; large λ harmful (score-λ corr +0.76). Box-45 matched-dx: peak
NOT boundary-inflated (−2.4%, conservative direction). F3: all 80 evals
violate NEC/WEC. Diary: 2026-07-11-joint-aniso-search.md.

### Dead tasks (removed)
- ~~Task AA — Preprint v9~~ (removed per Filip: no paper noise until extraordinary result)
- ~~Task O — Full preprint under option (b)~~ (done, staged, on Filip)
- ~~Task Q — Paper figures~~ (done, staged)
- ~~Task R — Co-author outreach~~ (done, staged, on Filip)

---

## Completed (previous tasks)

### Task W (old) — Pressure-anisotropy shell design [STATUS: DONE]
(False-positive from autopilot. Replaced by new Task W above with actual implementation.)

### Task X — warp_shell_poly first search + headline robustness [STATUS: DONE]
Result: intensity best 73.72 (NEC -2.96e40, Gamma=1.84 interior optimum,
box-45-clean peak); Ns=41 verdict: 38-42% claim HOLDS (38.2/42.0/38.3%).
Diary: 2026-07-11-task-x-poly-search-ns41.md.

### Task S — T1 corrugated sweep-002 [STATUS: DONE]
35-row SCUFF-EM sweep over (lambda/d in [0.25,4], h/d in [0.1,1.0]).

### Task T — EOS polytrope design [STATUS: DONE] [FABLE]
D3: constant-density TOV saturates at -6.2e40. Does polytropic EOS
(P = K rho^Gamma) move that floor? YES: 38-42% below constant density at Gamma=1.7.

### Task U — qi-winner re-derivation -> paper addendum [STATUS: DONE]
Withdrawn: the "~4 orders" was a grid-floor artifact. Documented as exploit #4.

### Task V — D4 synthesis [STATUS: DONE]
ADR-003 three-gap attack synthesis (D1, D2, D3, EOS, QI).

---

## Strategic Direction

**Next: T1 pipeline (Y->Z) then the big physics (W->AB->AC)**

The extraordinary result chain:
1. ✅ EOS polytrope: floor moves 38-42% at Gamma~1.7 (done, verified at Ns=41)
2. ❌ Anisotropy: unknown — if this adds another 30-50%+, that's genuinely surprising physics
3. ❌ Joint EOS+anisotropy: the combined headroom could be substantial
4. ❌ Then joint EOS+anisotropy+shift search for the truly optimized shell