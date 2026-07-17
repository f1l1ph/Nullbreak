## Queue (T1 search loop, per ADR-003 + Blueprint 20/40)

### Task T1-10 — Run sweep-007 (the hybrid v3 confirmation gate) [STATUS: DISPATCHED]
12 rows, ~6.9 h. Launched 2026-07-17. Log: data/t1_surrogate/sweep-007.log; output sweep-007.jsonl.
KEY ROWS:
- Au-10nm λ/d=1.0 h/d=1.0 ny8 (double boundary: 1.27× champion if lands)
- Au-50nm λ/d=0.5 h/d=1.8 ny16 (no-trust discriminator [27.9, 89.3])
- 5 frozen hybrid-v3 gate rows (Si-25nm, SiO₂-25nm, Au-25nm h/d=1.3, Au-40nm, Au-100nm discriminator)
GATE: "SWEEP-007 COMPLETE" marker in log. No other Docker work until then.
DISABLE AUTOPILOT before dispatching else it may kill and re-dispatch (the runner is setsid, survives tmux restart, but the autopilot doesn't know that).

### Task T1-10a — Sweep-007 audit + prereg scoring + v3 confirmation [STATUS: PENDING]
AFTER "SWEEP-007 COMPLETE" in log: (1) Audit all 12 rows (QC gates A1-A5, G8 mesh, cost gate). (2) Score the 7 pre-registered predictions in sweep-007-predictions.json vs SCUFF truth. (3) Hybrid v3 confirmation gate: all frozen gate rows pass their per-row thresholds. (4) Report: confirmed or which rule broke. (5) Write docs/t1-sweep-007.md. (6) Update STATE.md + diary + TASK_QUEUE. Commit.
No Docker work (CPU-only analysis).

### Task T1-11 — Level-set / free-form geometry infrastructure (Blueprint 40, Phase 2) [STATUS: DONE]
Done 2026-07-17 (design-only, zero Docker, parallel to sweep-007).
docs/t1-levelset-design.md. Decision: STAGED parameterization, not a
raw level-set — L1a trapezoid family (4 fab-native params, 60-eval
CMA-ES ≈ 16 h) → L1b Fourier K≤5 → L2 two-sided (Wang 2021 anchor) →
L3 level-set DEFERRED behind explicit escalation criteria. Physics:
all 46 measured rows are sinusoids; PFA puts the shape axis at ~2–3×
(square 62.6 vs sinusoid 16.98 at the corner), but 5 nm corner
rounding kills squareness below λ/d=1 → feasibility batch at λ/d=1.
Protocol: curvature-adaptive profile mesher, panel budget = sweep-007
ny16 envelope, G-sin regression anchor, G-PFA profile integral, NEW
G9 mirror-consistency check. 5-row feasibility batch (~1.4 h)
pre-specified with decision rule (≥+20% ⇒ CMA-ES; ±10% ⇒ one λ/d=2
probe then close). R-PFA surrogate = init heuristic only, never an
eval gate. NEXT (post-sweep-007, needs Filip's go): implement mesher +
run the feasibility batch.
DESIGN ONLY — no Docker. While sweep-007 runs.
Read the sweep-007-design rationale (docs/t1-sweep-007-design.md) and Blueprint 40. Then: (1) Propose the free-form geometry representation (level-set on a unit cell, polygon, or spline parameterisation). (2) Design the SCUFF-EM protocol: mesh generator, panel budget constraint for the 2-core box, PFA anchor. (3) Sketch the CMA-ES or Bayesian optimisation loop over the shape parameters. (4) Identify the first feasibility run (a few shapes, not a full sweep) to validate the pipeline. (5) Write docs/t1-levelset-design.md. (6) Update STATE.md, diary. Commit. Do NOT run any SCUFF-EM — the sweep container is running.
