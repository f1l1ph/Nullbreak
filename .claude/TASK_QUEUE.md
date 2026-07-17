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
docs/t1-levelset-design.md. See T1-12 for implementation.

### Task T1-12 — Implement profile mesher + feasibility batch runner + CMA-ES loop [STATUS: DONE]
Done 2026-07-17 (CPU-only, zero Docker, parallel to sweep-007). 34 new tests, fast suite 121 green.
Delivered: foundry/src/foundry/profile_mesh.py (sinusoid byte-identical to legacy generator;
trapezoid/sawtooth/Fourier; adaptive corner meshing; η_pfa; G-sin/G-PFA/G9 gates; 640-panel cap),
scripts/run_feasibility_batch.py (F1-F5 + optional F5m mirror; prereg FROZEN in
feasibility-batch-prereg.json; decision rule in decide(); refuses to run without --go or while
a sweep pidfile is live), scripts/t1_cmaes.py (pop-8 CMA-ES, conditional bounds squashing,
JSONL cache resume, --verify-winner G8 ladder incl. its own ny16 flat).
COST REVISION (honest mesher estimates vs design): batch ~7.8 h not ~1.4 h; 60-eval CMA
~118 h not ~16 h (corner-resolved trapezoids ≈ 460-500 panels/row). Knobs: ny, elems_per_r.

### Task T1-12a — Physicist review of free-form cost revision [STATUS: PENDING]
Before launching the feasibility batch: review the panel/cost projections in
feasibility-batch-prereg.json + both --dry-run outputs. Options: accept ~7.8 h batch;
or relax elems_per_r/ny for trapezoid rows; or trim the batch. Then, AFTER "SWEEP-007
COMPLETE" + Filip's go: python scripts/run_feasibility_batch.py --go [--with-g9].
Decision rule output lands in feasibility-decision.json (LAUNCH_L1a / PROBE_L2 / INCONCLUSIVE).
