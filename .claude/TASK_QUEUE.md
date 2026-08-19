## Queue (T1 search loop, per ADR-003 + Blueprint 20/40)

### Task Q-1 — N4: three-body superadditivity test (1D TMM) [STATUS: DONE 2026-08-06 — capped, no void; report: data/research/agent_reports/theorist/2026-08-06-three-body.md] [FABLE]
Filip 2026-08-06 "do crazy stuff" push. Drops hypothesis (v) two-body-ness — the only remaining static-palette void. Does E(A|g|C(t)|g|B) < E(A|g|C)+E(C|g|B) at any t/material of C? Uses lifshitz_nlayer_E_per_A.
Prompt: Run N4's 1D three-body TMM test — read §N4 of data/research/agent_reports/theorist/2026-08-05-new-physics.md first. Use lifshitz_nlayer_E_per_A: A | gap | C(t) | gap | B; sweep t∈[1,50]nm, C∈{Au,Si,SiO2}; test superadditivity of total E vs pairwise sums. 1D superadditivity at any t justifies the 3-D SCUFF follow-up. Save report to data/research/agent_reports/theorist/2026-08-06-three-body.md. Commit. CPU-only, no Docker.

### Task Q-2 — N1: high-ωp conductor screen at ξ_c [STATUS: DONE 2026-08-06 — VERDICT: Ir beats corrected Au ×1.044 @5nm (SCREEN-GRADE, inside ±8–9% band → promote, not certified); Al best ≥35nm; 7 others lose. Report: data/research/agent_reports/literature_miner/2026-08-06-materials-screen.md. Flipped by Q-4 session per Q-2's STATE note] [FABLE]
Filip 2026-08-06 "do crazy stuff" push. Palette expansion — moves inside the theorems, along the axis STATE says binds (material 8.6–33× vs shape ≤2×). Be/Rh/TiN/ZrN/W/Ir/Pt/diamond/Al ε(iξ) via Task-A KK pipeline → |E_flat(s)| map vs corrected Au.
Prompt: Run the Be/Rh/TiN Lifshitz calculation from lead 1 — read §5.1 of data/research/agent_reports/literature_miner/2026-08-05-dynamic-nonequilibrium-scan.md and §N1 of data/research/agent_reports/theorist/2026-08-05-new-physics.md. Use the Task-A KK pipeline (scripts/t1_au_eps_ixi.py, t1_kk_core.py, data/materials/au|sio2 as template). Materials: Be, Rh, TiN, ZrN, W, Ir, Pt, diamond, Al. Primary-source-check Be ω_p≈18.4 eV before using it. Deliver ε(iξ) tables, |E_flat(s)| for s∈[5,50]nm, best-material-vs-gap map vs corrected Au. Save report to data/research/agent_reports/literature_miner/2026-08-06-materials-screen.md. Commit. CPU-only, no Docker.

### Task Q-3 — N5: driven-cavity local redistribution (QuTiP) [STATUS: DONE 2026-08-06 — structural YES (lossless only), magnitude verdict NEGATIVE for T1] [FABLE]
Report: `data/research/agent_reports/theorist/2026-08-06-driven-redistribution.md`. Engine `scripts/t1_driven_redistribution.py` (exact Gaussian/Floquet covariance dynamics, QuTiP Fock cross-validated to 5e-10) + 11 fast tests. **Theorem T1: undriven, NO state sustains local rho below baseline (time-avg = sum N_n w_n, w_n>0). Theorem T2: the Floquet vacuum is the exact optimum over Gaussian states — the squeezing axis is closed analytically.** Driven lossless: sustained dip real, broadband, quasi-static-limited, delta0^2, best −6.8e-4 (0.5% of Casimir baseline; matched STATIC slab is ~600–2400× deeper) — no T1 lever. Any loss (tested to Q≈1600) buries the dip: hold time = coherence time ~Q cycles (N6 input: coherence budget, not QI). F3 CLEAN — the naive Flanagan crossing at sigma*≈15 L/c is cross-background (same status as static Casimir itself); two numerical pathologies (marginal Floquet points, RK45 symplectic noise ~1e-5) were caught by the hard gates (physicality + E>=0 invariant) and excluded; quantitative rows are DOP853/rtol 1e-12, N/M/tolerance-converged.
Filip 2026-08-06 "do crazy stuff" push. Drops equilibrium+staticity — the new-physics bet. Can a driven/squeezed state hold time-averaged local ρ(x₀) below the static Casimir baseline? FHR 2002 (PRD 66, 124012): spatial averages at one instant unbounded; DCE says time-averages go UP. Redistribution question is open; nobody has computed it. F3: worldline-QI violation = bug.
Prompt: Implement N5 — read §N5 of data/research/agent_reports/theorist/2026-08-05-new-physics.md and §1 of data/research/agent_reports/literature_miner/2026-08-05-dynamic-nonequilibrium-scan.md. In QuTiP (existing stack: surrogate/tests/test_r2_squeezed_vacuum.py): 1D multimode cavity with time-dependent boundary/ε(t), compute ⟨T₀₀(x,t)⟩ normal-ordered vs the static cavity vacuum, optimize drive/squeezing over Gaussian states for min time-averaged ρ(x₀). Structural question first: can local time-averaged ρ go below static baseline AT ALL? Any worldline-QI violation found → bug (F3), stop and report. Save report to data/research/agent_reports/theorist/2026-08-06-driven-redistribution.md. Commit. CPU-only, no Docker.

### Task Q-4 — N3: nonlocal Lifshitz floor to 1 nm [STATUS: DONE 2026-08-06 — VERDICT: floor is FAB, not physics; growth survives to 1 nm (×21–32); gate vs ±8–9% band PASSED. Report: data/research/agent_reports/theorist/2026-08-06-nonlocal-floor.md] [FABLE]
Filip 2026-08-06 "do crazy stuff" push. Drops the self-imposed 5 nm fab floor — the ×4–15 lever [est]. Where does the s^-2.2 growth actually die? Hydrodynamic/nonlocal reflection coefficients, 5nm→1nm. Must reproduce the ±8–9% reflection-plane band at 5nm or one of the two is wrong.
Prompt: Implement N3 — read §N3 of data/research/agent_reports/theorist/2026-08-05-new-physics.md first. Add hydrodynamic-corrected (nonlocal, specular-reflection-model / d-parameter) reflection coefficients to the Lifshitz stack (scripts/lifshitz_ref.py, lifshitz_multilayer.py). Compute |E_flat,Au(s)| for s∈{5,4,3,2,1.5,1} nm; find where the s^-2.2 growth saturates. Validation gate: reproduce the ±8–9% rigid-shift band from scripts/t1_reflection_plane_systematic.py at 5 nm. Save report to data/research/agent_reports/theorist/2026-08-06-nonlocal-floor.md. Commit. CPU-only, no Docker.

### Task Q-5 — N2: periodic-stack volumetric optimum [STATUS: DONE 2026-08-06 — u*=1.912e4 J/m³ @ s=5nm, t*=2.7nm; report: data/research/agent_reports/theorist/2026-08-06-volumetric-stack.md]
Q-1's recommended successor. u = |E_flat(s)|/(s+t) over periodic Au/vacuum stacks via lifshitz_nlayer_E_per_A; find t* at s∈{5,10,25,50}nm or monotone verdict; volumetric number of record (J/m³ + kg/m³).

### Task Q-6 — Ir promotion audit [STATUS: DONE 2026-08-06 — audit-grade, Ir enters palette; report: data/research/agent_reports/literature_miner/2026-08-06-ir-promotion-audit.md]
Q-2 follow-up: Task-A-style promotion of Ir (first palette material beating corrected Au: ×1.044@5nm, ×1.094@25nm) — second independent spine, closed-form fit, source-systematic band, f-sum closure; decide whether Ir enters the palette envelope.

### Task Q-7 — N3b: tunneling floor — pin the TRUE physics floor [STATUS: DONE 2026-08-06 — VERDICT: growth dies at s\*≈0.4–0.7 nm (model bracket); honest max realizable gain ×30 at s≈0.7 nm (maximin, inside the ×21–32 [est] window); below ~0.25 nm = adhesion crossover, unusable. Report: data/research/agent_reports/theorist/2026-08-06-tunneling-floor.md]
Q-4 follow-up: add electron-tunneling gap-shorting to the SRM nonlocal model; find where growth dies in [0.3,1.5]nm; max realizable gain vs 5nm ceiling (expect ×21–32 [est] window).


### Task Q-8 — N6: driven-cavity coherence budget [STATUS: DONE 2026-08-06 — hold-time law found, F3 CLEAN] [FABLE]
Report: `data/research/agent_reports/theorist/2026-08-06-coherence-budget.md`. Engine: N6 block in `scripts/t1_driven_redistribution.py` (closed-form damped Floquet evolution: exponential decay of the coherent dip + geometric-series bath term, no accumulation) + 18 fast tests (`surrogate/tests/test_n6_coherence_budget.py`) + `data/artifacts/n6/`. **Law: rho_bar(t) = rho_ss + (rho_F − rho_ss)e^(−κt), so t_hold = ln(1+r)/κ, n_hold = ln(1+r)·Q_d/(2π), with r = |rho_F|/rho_ss.** Verified over four decades of Q (Q₁ = 1.6e3…2e7): every row within 1 drive period; single-exponential residual ≤0.1% of |rho_F|; all physicality + E≥0 gates green. **At N5's geometry r = 0.0107 → the dip survives 1.07% of the coherence time, n_hold = 5.20e-4·Q₁ — N5's "hold ≈ Q cycles" was ~94× optimistic.** Crossover: Q₁ = 1921·n to survive n periods (Q₁=1600 ⇒ n_hold=1, which is exactly why N5 saw "any loss buries it"). r is EXACTLY δ₀-independent (both O(δ₀²) — coherence cannot be bought with drive power), weakly ω_d-dependent, and strongly geometry/bandwidth-dependent: ±20% on Ω_c moves r by ×25, so the LAW is the deliverable and r is a per-device number (measured range 0.0016–1.22; nothing exceeded the naive coherence time, which needs r > e−1). Loss model irrelevant (ohmic κ_n∝ω_n moves r 0.4%); a bath equilibrated with the DRESSED vacuum leaves the dip invariant (residual 1.4e-10) — the heating is entirely "which vacuum the bath is in". F3 CLEAN: applicable gates (physicality, ∫ρdx≥0, N5 Theorem T2 = bath can only RAISE the density) all pass; the Minkowski-form Flanagan crossings are cross-background (the static Casimir baseline itself crosses at σ=1/π). **Caught one F3-class bug**: naive map iteration / `solve_discrete_lyapunov` returns a NEGATIVE, κ→0-divergent drive-heated floor below κT_d~1e-5 (reads as "high-Q cavities hold sub-baseline density forever") — a cancellation artifact (‖Q‖~1.3e3 vs ρ~1e-3, resonant denominators amplify the 2e-10 symplectic residual by 1/(κT_d)); fixed by unit-circle regularization of the Floquet multipliers. Also corrects N5 §5: the Minkowski crossing is at σ≈1 (near-skirt), not σ≈15 (far field) — both reproduced.
Follow-up from Q-3/N5 open questions (§8): crossover Q at which the coherent dip survives contact with the bath for n drive periods — time-resolved damped run from the Floquet vacuum; quantifies the coherence budget (hold time ~ Q cycles). Cheap, ~1 session. Use scripts/t1_driven_redistribution.py + QuTiP (Lindblad/Markovian bath), DOP853/rtol 1e-12 discipline, E>=0 invariant gate, F3 gate.
Prompt: Run the N6 coherence-budget follow-up per open questions §8 of data/research/agent_reports/theorist/2026-08-06-driven-redistribution.md — time-resolved damped Floquet-vacuum runs (Lindblad bath) to map the crossover Q where the coherent dip survives n drive periods. Keep DOP853/rtol 1e-12, E>=0 invariant, F3 worldline-QI gate. Report to data/research/agent_reports/theorist/2026-08-06-coherence-budget.md. Commit. CPU-only, no Docker.

### Task Q-9 — Ir palette entry [STATUS: PENDING] [FABLE]
Q-6 verdict + Filip-approved palette expansion: add Ir ε(iξ) to the palette (data/materials/ir + MATERIAL_BLOCKS in the Lifshitz stack) so it's first-class like Au/Si/SiO2. Audit-grade data in data/research/agent_reports/literature_miner/2026-08-06-ir-promotion-audit.md.
Prompt: Add Ir to MATERIAL_BLOCKS per the audit — read data/research/agent_reports/literature_miner/2026-08-06-ir-promotion-audit.md, land the Ir ε(iξ) table as data/materials/ir (Task-A format, matching scripts/t1_au_eps_ixi.py + t1_kk_core.py conventions), register it in MATERIAL_BLOCKS of the Lifshitz stack, pin with tests, run fast suite, commit. CPU-only, no Docker.

### Task Q-10 — Wire t1_nonlocal_floor.py --check into standing CI [STATUS: PENDING]
Q-4/Q-7 follow-up: the --check gate exists and is validated but not wired; make the standing CI run it so nonlocal/tunneling regressions can't silently break.
Prompt: Wire t1_nonlocal_floor.py --check into the standing CI per data/research/agent_reports/theorist/2026-08-06-tunneling-floor.md §5.4. Find the CI entry point (docs/CI or the fast-suite gate), add the gate, verify it passes, commit. CPU-only, no Docker.

### Task Q-11 — N8: volumetric number of record at the TRUE physics floor [STATUS: PENDING] [FABLE]
Stack the levers: N2 volumetric machinery (u = |E|/(s+t), lifshitz_nlayer_E_per_A) × N3b tunneling floor (s≈0.7nm) × Ir (Q-2/Q-6, ×1.044–1.095 vs corrected Au). What is u* at s=0.7nm with Ir? Expected: floor ×30 × material ~1.05 on top of the 5nm record 1.912e4 J/m³. Report the absolute ceiling (6.2e-3–2.7e-2 J/m² per N3b §5.3) in volumetric terms.
Prompt: Run N8 — read data/research/agent_reports/theorist/2026-08-06-volumetric-stack.md (N2), 2026-08-06-tunneling-floor.md (N3b), and literature_miner/2026-08-06-materials-screen.md (Ir). Compute u(s,t) = |E|/(s+t) for Ir/vacuum periodic stacks at s∈{0.7, 1, 2.5, 5} nm with the SRM+tunneling correction at sub-nm gaps; find t*; deliver the volumetric number of record (J/m³ + kg/m³) with honest systematics. Save report to data/research/agent_reports/theorist/2026-08-06-floor-volumetric.md. Commit. CPU-only, no Docker.

### Task T1-14 — L1a CMA-ES run-001 [STATUS: DONE — completed its max_evals=60 budget ~2026-07-28 02:xxZ]
Final: 118 raw rows / 79 unique configs (config_hash dedup), 14 failed (10 timeouts/errors + geometry rejects), 7 cache re-logs. Champion n=60, η=76.564 (hod=1.7942/f=0.4073/alpha=88.73°/r=5.372nm), config_hash db34a8f080b2850f. See T1-14b for the verify result.

### Task T1-15 — L1b Fourier design [STATUS: DONE — verdict: SKIP the search]
docs/t1-l1b-design.md. Verdict: K≤5 Fourier ceiling η_pfa∈[202,207] vs trapezoid 697 — dominated. FROZEN P1: c-law → η≈150 [129,174] ≈ 2.5× champion IF ×130 extrapolation holds. GRADED FREE by run-001's deep evals.

### Task T1-16 — Design L1a run-002 (f:[0.28,0.8]) [STATUS: DONE]
Analyze run-001 results to design run-002 with reduced `f` bounds [0.28,0.8] per Filip brief instructions. Read data/t1_cmaes/run-001/cma_analysis.md, evals.jsonl, and produce a pre-registered design.
Prompt: Read data/t1_cmaes/run-001/cma_analysis.md and evals.jsonl. Design L1a run-002 with f:[0.28,0.8] bounds per Filip's brief. Write docs/t1-run-002-design.md with frozen predictions. CPU-only.

### Task T1-17 — Grade P1 c-law from run-001 deep evals [STATUS: DONE]
T1-15's frozen P1 prediction (c-law → η≈150 at trapezoid ceiling) should be graded against run-001's deep evals at η_pfa>50. Read evals.jsonl and cma_analysis.md. If data supports, update the prediction.
Verdict: C+ — η scales as η_pfa^0.62, not 1.0. Best-fit extrapolation η≈125 at η_pfa=697 (16.5% below forecast, just outside its CI). Prediction revised: η≈125 [110,145]. docs/p1-c-law-grade.md.
Prompt: Read data/t1_cmaes/run-001/evals.jsonl and cma_analysis.md. Grade the T1-15 frozen P1 prediction (c-law → η≈150) against run-001's deep evals at η_pfa>50. Write results to docs/p1-c-law-grade.md. CPU-only.

### Task T1-18 — L2 two-plate track design [STATUS: DONE]
Design the L2 two-plate track (Wang 2021 anchor). Read docs/s2-xu-chan-2021.md for the Wang 2021 paper notes. Design a sweep protocol for two structured plates.
Prompt: Read docs/s2-xu-chan-2021.md and docs/t1-levelset-design.md §L2. Design a sweep protocol for the two-plate track. Write docs/t1-l2-design.md with pre-registered predictions. CPU-only.

### Task T1-19 — Clean up nullbreak-literature and nullbreak-physics sessions [STATUS: DONE]
Two idle tmux sessions exist from the 2026-07-23 autonomous agent runs: nullbreak-literature (104k context, idle) and nullbreak-physics (161k context, idle). Both are >24h old. Kill them to free resources.
Prompt: Kill the stale nullbreak-literature and nullbreak-physics tmux sessions. Both are >24h old with stale context. Use: tmux kill-session -t nullbreak-literature && tmux kill-session -t nullbreak-physics. CPU-only.

### Task T1-20 — Verify research synthesis [STATUS: DONE]
Read docs/research-synthesis-july23.md and cross-check against the actual theorist and literature-miner reports. Report any discrepancies.
Prompt: Read docs/research-synthesis-july23.md, data/research/agent_reports/theorist/2026-07-23_report.md, and data/research/agent_reports/literature_miner/2026-07-23_report.md. Cross-check the synthesis for factual accuracy. Report discrepancies if any. CPU-only.

### Task T1-22 — Refresh trajectory analysis + design T1-14b stability gate [STATUS: DONE]
Docker busy with run-001 (background, non-Docker CMA-ES driver, but each eval still shells to Docker). CPU-only refresh of T1-21's trajectory analysis with 5 new unique evals (n=46→54, 67→72 unique configs); champion unchanged (n=46, η=72.628) but now 7 unique evals stale (was 3 at T1-21) — cooling signal, not yet a confirmed stall. c-law fit updated to η=1.816·η_pfa^0.661 (R²=0.959, 19 deep points). Designed a concrete T1-14b readiness gate: N=15 unique completed evals without a new champion (justified from historical jump gaps + eval/verify cost economics), implemented in `scripts/check-champion-stable.py` (exit 0=stable, 1=still improving). docs/t1-run-001-trajectory-analysis.md §6 has full justification. T1-14b entry below updated to reference the gate.

### Task T1-14b — --verify-winner on CMA-ES champion [STATUS: DONE — FAIL, 2026-07-28]
Ran (ny16+epr4 combined tier) against the run-001 champion (n=60, config_hash db34a8f080b2850f). **Result: eta_ny8=76.564, eta_ny16=84.541, dev=10.42% > G8_TOL=10% → FAIL.** Direction consistent with the sweep-004 precedent (ny8 undermeshing underestimates η, doesn't overestimate it) — the "true" η is likely ≥84.5, but the champion is NOT a verified result by project convention until a dev<10% ladder passes. data/t1_cmaes/run-001/winner_g8.json + verify_winner.log.
Note: this ran as a direct manual dispatch of the queued command (before CMA-ES's own process had exited, per its log timestamp), not via `t1_autopilot.sh`'s stage-4 trigger. Champion was unchanged through the run's remaining evals (n=61-63, only 2/15 unique evals stale as of this write-up), so the result is not stale.
**Gap found:** the T1-22 stability gate (`check-champion-stable.py`, N=15) is documented in this queue as a manual pre-check but was never wired into `scripts/t1_autopilot.sh` stage 4 (`winner G8 verify`), which fires purely on `summary.json` existing + no `winner_g8.json` — no stability check. Not a problem this time (run-001 had already exhausted its max_evals budget, so "still improving" didn't apply), but if a future run is force-stopped early, the autopilot could auto-dispatch verify-winner on a premature champion. Flagged for a future task, not fixed here (out of scope for this write-up).
**RULED 2026-07-31 (T1-23, Claude-decided per Filip's directive):** does NOT block downstream use. η=84.541 (ny16) is now the number of record, provisional/not-certified (both numbers still need an ny32 confirm before citing as "verified"). Full reasoning: `decisions/2026-07-31-t1-23-g8-fail-ruling.md`.

### Task T1-09 — Sweep-008 [STATUS: DONE — autopilot-dispatched, 2026-07-28 03:00-05:22Z; QC audit closed 2026-07-31]
Autopilot (`t1_autopilot.sh` stage 2, cron-driven) detected CMA-ES run-001's process had exited and the `SWEEP-008 COMPLETE` marker was still missing, and auto-launched `scripts/launch_sweep8.sh` without human dispatch. 7/7 rows ok (`data/t1_surrogate/sweep-008.jsonl` + `.log`): Si-10nm hod0/1 (eta=1.8433), Au-50nm-ny16 hod0, Au-10nm-ny16 hod0/1 (eta=1.6080), SiO2-25nm-ny16 hod0/1.6 (eta=10.1245).
**QC audit (T1-23, 2026-07-31): `docs/t1-sweep-008.md`.** All 7 rows pass A1/A2/A4/A5. SiO2 hod1.6 row: no ny8 G8 companion exists anywhere for this exact geometry (structurally different from the original no-trust-zone finding, which was about ny8 measurements disagreeing, not being absent) — ruled **provisional trust**: same slope regime as the mesh-ladder-verified Au/Si 50nm corner, material-independence of the mesh-shift bias already confirmed (sweep-005, 1.02% error), v3.1 prereg gate C passes (18.97% < 20% thr). Citable with the "no direct G8 pairing, true value plausibly ~6-9% higher" caveat. Non-blocking follow-up: cheap ny8 companion run recommended, not urgent.

### Task T1-24 — ny32 confirm ladder on champion η=84.541 [STATUS: DONE 2026-08-01 — INFEASIBLE, ruling unchanged]
Ran 2026-07-31/08-01. flat32 baseline (Au 50nm lod1 ny32) measured cleanly: E=-0.3723235, 48min. The champion row (ny32, epr4, config_hash db34a8f080b2850f) is **INFEASIBLE on current infra**, not just slow: two attempts (12h timeout w/ no preserved diagnostics, then a persistent-workdir retry aborted after 2h at 0/8 xi points, 262 "panel integration irregularities" warnings, stuck assembling the FIRST BEM matrix block of the FIRST of 8 xi values) — a mesh-quality pathology at this geometry's very sharp corner (alpha=88.7°, r=5.37nm fillet) × ny32 resolution, since ny16/epr4 (same champion) ran clean. **Ruling unchanged**: η=84.541 (ny16) remains the number of record, still provisional/not-certified — the T1-23 "does not block downstream use" ruling stands. Not re-queued as-is; needs a methods change (corner-mesh regularization, or a coarser corner tier for the ny32 leg) before another attempt, not just a longer timeout. Detail: `data/t1_cmaes/run-001/winner_g8_ny32.json`, addendum in `decisions/2026-07-31-t1-23-g8-fail-ruling.md`.

### Task T1-25 — Launch L1a run-002 (f:[0.28,0.8]) [STATUS: RUNNING, launched 2026-08-01 05:06Z]
Both flagged pre-launch items applied before launch: (1) `PARAM_BOUNDS["f"]` was already `(0.28, 0.8)` on disk (commit 0602b45, 2026-07-25) — verified, no action needed. (2) es-checkpoint bug FIXED (commit b12d1e5): `run_search` now pickles the actual `cma.CMAEvolutionStrategy` object to `es_state.pkl` after every `tell()` and resumes from it directly, instead of re-deriving progress by replaying the deterministic ask sequence from x0 — the old scheme could fork the trajectory silently if a replayed eval's outcome differed from its first attempt (exactly the bug that produced run-001's 7 duplicate cache-hit rows). Added a launch-param mismatch guard (refuses a resume whose seed/popsize/sigma0/max_evals/bounds don't match the checkpoint) and rebased summary.json's counts on the full eval cache instead of the in-process record list, since a resumed process may no longer replay every historical eval. 2 new/updated tests in `foundry/tests/test_t1_freeform_runners.py` (interrupt-mid-run resume + mismatch-refusal); full fast suite green (195 passed).
Launched: `setsid python scripts/t1_cmaes.py --go --seed 2 --out data/t1_cmaes/run-002 --max-evals 60` (PID 2193811, own session, log `data/t1_cmaes/run-002.log`, pidfile `data/t1_surrogate/t1-cmaes.pid`). meta line in `data/t1_cmaes/run-002/evals.jsonl` confirms seed=2/popsize=8/sigma0=0.3/max_evals=60/f-bound=[0.28,0.8]. First SCUFF-EM container up within 15s of launch. Est ~4.7-5.0 days per the design doc. ONE-CONTAINER RULE: no other Docker work until run-002 finishes (gate: `summary.json` exists in `data/t1_cmaes/run-002/`).

### Task T1-ML — Multilayer coated-stack batch [STATUS: CPU fix DONE; Docker retry BLOCKED — behind run-002 (one-container rule); flip to PENDING once data/t1_cmaes/run-002/summary.json exists (est. 2026-08-05/06)]
Dispatch after T1-25 (2026-07-31). Autopilot auto-advanced here right after T1-09 (stage 5, same cron run, no human dispatch) since sweep-008's completion marker now exists. **All 8 rows in `data/t1_surrogate/multilayer-batch.log` failed** with an identical-shaped `CalledProcessError` (docker exit 1) — zero rows reached `multilayer-batch.jsonl` (file doesn't exist/is empty). This is the first-ever run of this new multi-region SCUFF-EM geometry (`scripts/run_multilayer_batch.py`), so a systematic bug across the whole 4-material grid is plausible (vs. a one-off row issue).
**Root-cause NOT identified**: `run_one_layered()` (`scripts/run_multilayer_batch.py:139-182`) re-raises the subprocess exception (to trigger its cidfile-kill handler) *before* it reads `log_txt` from the container's working dir (line 183) — and the `tempfile.TemporaryDirectory()` context manager deletes that dir on the way out regardless. So the actual scuff-cas3D/gmsh stderr that would explain the failure was never captured anywhere; only the generic "exit status 1" survives. **Fix the diagnostic-swallowing bug first** (log the file contents in the except block, or set `delete=False` and log the path), then retry the batch.
Note 2026-07-31: dispatch order changed — T1-23 (G8 ruling, Filip-mandated Claude decision) went first; T1-24 (ny32 certify) and T1-25 (run-002 launch) inserted ahead of T1-ML per Mike 2026-07-31 (physics push first: certify the record, then the 5-day run-002 lever); T1-ML fix+retry is queued behind them.
Prompt: Fix the diagnostic-swallowing bug in scripts/run_multilayer_batch.py run_one_layered() (capture the container's log_txt/stderr in the except block before the TemporaryDirectory is cleaned up — set delete=False and log the path), then retry the 8-row multilayer batch. CPU fix first; run the Docker retry only when the container window is open (after data/t1_cmaes/run-002/summary.json exists — one-container rule).
Resolved 2026-08-02 (CPU half, no Docker): `run_one_layered()` now copies the container log out of the `TemporaryDirectory` into `data/t1_surrogate/multilayer-batch-failures/<run_id>-<ts>.log` inside the `except` block, before cleanup, on both `CalledProcessError`/`TimeoutExpired` (wrapped into a `RuntimeError` whose message includes the log tail) and `KeyboardInterrupt` (log saved, then re-raised unwrapped so Ctrl+C still stops the batch). Also fixed the inner container script: gmsh's three calls previously redirected to `/dev/null 2>&1`, so if gmsh itself failed (plausible root cause for the 8/8 failure — same-shaped error across the whole grid), its stderr was never in `log` even before the tempdir was deleted; now all three gmsh calls plus scuff-cas3D append into the same `log` file. 6 new tests in `foundry/tests/test_multilayer.py` cover the failure/timeout/no-log/interrupt/default-run_id paths via a mocked `subprocess.run` (no Docker invoked). Full fast suite: 218 passed, 1 skipped, 2 pre-existing failures in `ignition/tests/test_s1_vdb.py` (T2 track, untouched by this change, confirmed via `git log`/`git status`). Docker retry of the 8-row batch still queued behind run-002 (one-container rule) — root cause of the original failure is not yet known since no live run has happened with the fixed diagnostics.

### Task T1-26 — PEC-limit rerun of the champion [STATUS: PRE-REGISTERED 2026-08-02, BLOCKED — behind run-002 (one-container rule); flip to PENDING once data/t1_cmaes/run-002/summary.json exists (est. 2026-08-05/06)]
Decomposes the beyond-PFA factor `g = eta/eta_pfa = 0.311` into its two bundled mechanisms. `Profile.eta_pfa()` uses PEC `d³/(d−z)³` scaling while eta is normalised to a REAL-MATERIAL flat baseline, so `g` multiplies dispersion and diffraction together. The material-aware PFA factors it exactly: champion = dispersion 0.183 × diffraction **1.700**, i.e. the champion is **+70% ABOVE** PFA, not 69% below — inverting the 2026-07-23 report §4 attribution (19/22 canonical sinusoid rows have a diffraction factor > 1, median 1.55, largest for the deep grooves that report called most screened). Running the same profile in the PEC limit sets the dispersion factor to exactly 1, so measured `g_PEC` IS the diffraction factor.
**Pre-registration FROZEN: `docs/t1-pec-limit-prereg.md`.** Runner `scripts/t1_pec_limit.py` (dry-run verified, NOT executed; self-gates on the container being free AND run-002's summary.json existing). Champion geometry verbatim (config_hash db34a8f080b2850f), verify tier ny16/epr4, material the ONLY changed variable. Two rows, flat FIRST so a QC failure aborts cheaply. Predictions: **P2 (load-bearing, a SIGN prediction) `g_PEC > 1`**; P1 `g_PEC = 1.70 [1.3, 2.2]`; P3 `eta_PEC = 462 [354, 598]`; P4 QC `E_flat,PEC/E_flat,Au = 2.813 ±10%`. Falsifier named: the competing diffractive-screening reading predicts ~0.3–0.5, ~5× apart, so the run cannot come back ambiguous. Either outcome settles the calibration of the G-PFA gate (`profile_mesh.g_pfa_check`), which is systematically mis-calibrated for every dielectric row if P2 holds. Est 2–4 h (PEC halves the unknown count vs the dielectric run). Risks: PEC path on a `profile_mesh` mesh is untested (P4 is the detector); T1-24's ny32 corner pathology is not expected at ny16 but `scuff_warnings` should be checked.
Prompt: Verify the gate (`python scripts/t1_pec_limit.py --dry-run`), then dispatch `setsid python scripts/t1_pec_limit.py --go > data/t1_cmaes/run-001/pec_limit.log 2>&1 &`. Do NOT edit the frozen predictions in docs/t1-pec-limit-prereg.md. Grade P1–P4 against the result and report whether the G-PFA gate should switch to `eta_pfa_material`.

### Task T1-27 — Re-fit the P1 c-law against the material-aware PFA [STATUS: DONE 2026-08-02, CPU-only, no Docker]
**Result: the sub-linear c-law is mostly a material artifact.** Re-fit on the COMPLETED run-001 (79 unique evals, 22 deep at eta_pfa_PEC>50; §1-4 of the doc used an 11-point snapshot). Exponent moves **0.673 → 0.949** (95% CI [0.913, 0.985]) and R² **0.969 → 0.993** when the reference changes from `Profile.eta_pfa()` (PEC-scaled) to `eta_pfa_material()`. Against the correct PFA, eta is very nearly PROPORTIONAL to the local-additive prediction; ~85% of the gap between 0.673 and 1 was the material factor, and a genuine ~5% sub-linearity survives (CI excludes 1.0).
**Constant-c is resurrected with the right reference**: `g_MAT = 1.579 ± 0.051` (cv **3.3%**) vs `g_PEC` cv 16.7% — 5× less scatter. This does NOT contradict the feasibility-batch "constant-c dead" finding in STATE; that used the PEC reference. `eta ≈ 1.58·eta_pfa_material` is worth testing as a surrogate feature.
**Extrapolation to the bound corner is now FORBIDDEN, not merely optimistic.** Corner geometry recovered by scan: hod=1.8000/f=0.7818/alpha=89.50/r=5.000, eta_pfa_PEC=698.7 (reproduces the documented ≈697), eta_pfa_material=120.09. The MAT-fit extrapolates to 175.7 and constant-g_MAT to 189.6 — both **exceed the proven G-CA ceiling of 168.20**. Mechanism: PFA fill (`eta_pfa_material/eta_max`) is 0.18–0.42 across every deep eval (headroom 2.4–5.4× for a beyond-PFA factor, so the bound never binds) but **0.714 at the corner**, permitting only `g_MAT ≤ 1.401` < the measured 1.579. Magnitude and non-additivity trade — answers the 2026-07-23 design rule 4 question in the negative for the high-duty corner, and confirms quantitatively STATE's worry that no eval sits near f≈0.775 (all deep evals f∈[0.29,0.53]).
**Grade verdict:** the frozen T1-15 P1 (eta≈150 [129,174]) had a partly IMPOSSIBLE CI — its upper bound 174 exceeds 168.20. T1-17's revision (125 [110,145]) is entirely feasible and stands; the PEC-fit extrapolates plausibly **for the wrong reason** (its spuriously low exponent mimics the bending-over the ceiling requires). **The extrapolation exercise is largely superseded**: the family maximum at Au/50nm with a 5nm floor is known exactly and fit-free — **eta ≤ 168.20**. Quote the bound; use the c-law only for interpolation inside the measured range.
Deliverables: `scripts/t1_claw_refit.py` (reproduces everything) + ADDENDUM section in `docs/p1-c-law-grade.md` (§1-5 preserved per supersede-don't-delete). Also fixed a perf bug in `scripts/t1_closest_approach_bound.py`: `E_flat` looped in Python over ~4k dense-polyline points per profile; now vectorised (values bit-identical, eta_pfa_material 49.7221 unchanged). **Flagged for T1-26**: on `g_MAT` the deep evals sit at 1.42–1.65, so every deep row would trip the G-PFA gate's "suspect above 1.3×" threshold — that gate needs re-calibrating against `eta_pfa_material` (or against the G-CA ceiling, the principled choice) once the PEC-limit run measures the diffraction factor directly.

### Task T1-27 (original spec) — Re-fit the P1 c-law against the material-aware PFA
`docs/p1-c-law-grade.md`'s fit `eta = 1.816·eta_pfa^0.661` (R²=0.959, 19 deep points) is regressed against the **PEC-scaled** `eta_pfa`, which the 2026-08-02 theorist report showed is materially confounded — and which at the champion (271.92) **exceeds the proven closest-approach ceiling of 158.35**, so it is not a valid reference at depth. The sub-linear exponent 0.661 is therefore at least partly the material-dispersion factor rather than a diffraction law. Re-fit using `eta_pfa_material()` (already implemented in `scripts/t1_closest_approach_bound.py`) and report whether the c-law survives, changes exponent, or dissolves. Consequential: the frozen T1-15 P1 prediction (eta≈125 [110,145] at the trapezoid ceiling) rests on this fit, as does the extrapolation logic in the run-002 design.
Prompt: Read docs/p1-c-law-grade.md and data/research/agent_reports/theorist/2026-08-02_report.md §3.1. Re-fit the c-law against eta_pfa_material (scripts/t1_closest_approach_bound.py) using the same deep evals, compare to the eta_pfa fit, and update docs/p1-c-law-grade.md with both. Note that eta_max (G-CA) is a hard ceiling any extrapolation must respect. CPU-only.

### Task T1-28 — N-layer flat-stack TMM extension [STATUS: DONE 2026-08-03]
Verdict: `lifshitz_nlayer_E_per_A` (arbitrary N), pinned against the 1-layer and bare-substrate limits. The vertical Au/SiO2 question is CLOSED and the answer is stronger than "loses to bulk Au": the supremum over all layer schedules IS bulk Au, approached monotonically from below as the top Au layer thickens (0.873 -> 0.984 -> 1.00002 at t=2/10/100 nm, 5 nm gap). No SCUFF-EM row needed. Write-up in docs/t1-material-levers-plan.md §3.
Month-1 CPU mop-up from docs/t1-material-levers-plan.md: extend `scripts/lifshitz_multilayer.py` to an arbitrary N-layer flat-stack TMM recursion (plan: "the recursion is a few lines") so the vertical-multilayer Au/SiO2 Casimir question is closed analytically without SCUFF-EM rows. Keep existing behavior intact, add tests for the N-layer path, run the fast suite, commit. CPU-only, no Docker (one-container rule; run-002 owns the container).
Prompt: Read docs/t1-material-levers-plan.md Month-1 CPU list, then extend scripts/lifshitz_multilayer.py to an arbitrary N-layer flat-stack TMM recursion so the vertical-multilayer Au/SiO2 Casimir question is closed analytically without SCUFF-EM rows. Keep existing behavior intact, add tests, run the fast suite, commit. CPU-only, no Docker.

### Task T1-29 — Reflection-plane sensitivity band [STATUS: DONE]
Month-1 CPU mop-up from docs/t1-material-levers-plan.md §5: recompute `E_flat,Au(s)` for s∈{3,5,10,25,50} nm with the surface reflection plane shifted ±0.1/±0.3 nm; report the induced spread as a systematic on the G-CA ceiling table (2.07e-4 J/m² @ Au/5nm). Small script, commits directly. CPU-only, no Docker.
Prompt: Per docs/t1-material-levers-plan.md §5: write a small script recomputing E_flat,Au(s) for s∈{3,5,10,25,50} nm with the surface reflection plane shifted ±0.1/±0.3 nm, report the induced spread as a systematic on the ceiling table, commit. CPU-only, no Docker.

### Task T1-30 — Source a primary Si ε(iξ) reference [STATUS: DONE]
Month-1 CPU mop-up from docs/t1-material-levers-plan.md §6b caveat 1: current `SiliconSlabs` example model doesn't tend to 1 as ξ→∞; find and validate a primary reference (Ordal-class handbook or validated Palik/Green–Keevers fit) for Si ε(iξ) at ξ_c≈3e16 so the Si lever (×1.13 measured-analytic, ×1.275 cap) can be trusted. Document the source + validation in the repo. CPU-only, no Docker.
Prompt: Per docs/t1-material-levers-plan.md §6b caveat 1: find and validate a primary Si ε(iξ) reference (Ordal-class handbook or validated Palik/Green–Keevers fit) that tends to 1 as ξ→∞, for use at ξ_c≈3e16. Document source + validation in the repo. CPU-only, no Docker.

## STAGE-1 PROGRAM (ADR-004, Filip 2026-07-18): two-curve attack
Container discipline: T1 chain keeps priority; S1 Octave runs start at the first
container-free window after the chain. CPU/design/literature work runs NOW in parallel.
(Restored 2026-07-26 — this section was dropped from a prior uncommitted TASK_QUEUE.md
edit; S1-C3 in particular is still genuinely PENDING, not stale. See STATE.md/
SHARED_MEMORY.md 2026-07-19 through 2026-07-23 entries for the fuller history.)

### Task S1-A — Violation-free boundary harness [STATUS: BUILT 2026-07-18, campaign PENDING window]
scripts/t2_boundary_map.py + ignition/tests/test_boundary_map.py (39 tests; full fast
suite 172 green, independently re-verified). Continuation over any family.bounds lever
(Mshell_t/Gamma_p/lambda_an/...), small CMA-ES per lever point, JSONL resume per
(lever_value, seed), --analyze fits floor-vs-lever with CI-primary verdict (nested
exponential a+b·exp(-c·x): a>0 bounded / a~0 consistent-with-zero / INCONCLUSIVE on
degenerate fit — deliberate deviation from pure AICc, documented in _floor_verdict).
F3 guard: zero/positive NEC min ⇒ VERIFY-REQUIRED flag, never auto-celebrated. Mutual
one-container rule: arms data/t1_surrogate/t2-boundary-map.pid so T1 guards see it;
refuses --go while any t1 pidfile is live. Zero-transport evals excluded from floors.
FIRST CAMPAIGN (at first Octave window, after T1 chain): warp_shell_poly lever Gamma_p
+ warp_shell_tov lever Mshell_t, 8-pt ladders × 2 seeds × 20 budget (~160 evals each);
sequencing vs ML batch decided at dispatch.

### Task S1-B — Demand-curve design: VdB family + total-negE objective
[STATUS: IMPL DONE 2026-07-19 (49cacfa) — container anchors PENDING first Octave window]
Implemented per the design doc under Filip's 2026-07-19 "just work" mandate — the
doc's two [DECISION] markers resolved by adopting its own recommendations
(v1 infeasible handling = Octave error() -> CMA PENALTY; Ns=33 reference).
Delivered: _S1_TEMPLATE in driver.py (proper-volume integrals, contravariant
payload, face gates F2, neck/wall support counts) + evaluate_custom_metric_s1
(extra_out hook for test diagnostics); vdb_pocket family (template="s1",
covariant -B²vf shift, nesting/face guards); `demand` objective in search.py
(graded 50/decade volume barrier, F6 27-cell floor, V_min threaded via
reference + --v-min CLI). Tests: 14 fast green (suite 186); 4 slow container
anchors written & QUEUED for the first free window (amp=0 bit-identity,
v=0 B-sector closed form Ns=41, lambda-scaling, proper-volume plumbing) —
these are F1 of the falsifier ladder and MUST pass before the P1 pilot
(V_min=100, v=0.1 CMA + paired amp=0 baseline).
[STATUS previously: DESIGN DONE 2026-07-18 — docs/s1-vdb-design.md, 530 lines, implementation-grade]
Family vdb_pocket (5 params, amp=0 bit-identical Alcubierre anchor + v=0 conformal
closed form + exact λ-scaling as free anchors). Key traps caught in design: WF covariant
shift ⇒ beta{1}=−B²vf (naive −vf = silently wrong spacetime); objective MUST use proper
volume √γ·dV (coordinate volume undercounts neck by B³ = optimizer exploit); payload
measured from grid (≥27 cells + ≥V_min proper) not parameterized. Grid verdict honest:
uniform grid caps pocket ratio at ~5–12 (≈1 order, not 30); P2 split-shell protocol
(disjoint shells + flat buffers + λ-scaling, F7 consistency gate) is the route to large
ratios. Biggest risk: neck aliasing as optimizer exploit (under-resolved B-transition
undercounts exactly where the cost lives) — per-shell resolution gates mandatory.
Pre-registered: P1 collapse-to-amp=0 expected at metre necks; slope break V^{2/3}→flat
is the VdB signature; E∝V^{1/3} scale-closure = non-result. Literature: NO published
VdB-parameterized minimization or supply-vs-demand chart exists — the chart is novel.
[DECISION] markers in doc need Filip sign-off → then S1-B-IMPL (families.py + tests,
CPU; campaigns at container-free windows after S1-A).

### Task S1-C — Modified-gravity exotic-matter sweep [STATUS: DONE 2026-07-18]
docs/s1-modified-gravity.md (590 lines, 51 citations, house verdict-first style).
**VERDICT: well-supported NEGATIVE** — no observationally-viable theory eliminates the
NEC-violation requirement; every claim is (a) dead theory, (b) relabeling (f(R)
curvature-fluid, braneworld bulk-routing, negligible graviton mass), or (c) swaps in an
equally-forbidding resource (Einstein-Cartan macroscopic aligned spin; EiBI κ bounded).
Consistent with T1-WEYL's materials verdict. Follow-ups spawned:

### Task S1-C1 — Einstein-Cartan spin-threshold check [STATUS: DONE 2026-07-19, pending review/commit]
docs/s1-ec-spin-threshold.md. VERDICT: well-supported NEGATIVE. Required spin density
for our v=0.1 configs s_min ~1e33–6e33 kg/(m·s) (2e67–1e68 ħ/2 per m³, strict lower
bounds — DI all-observer condition needs ~4x more) vs best lab (saturated Fe) ~1e-5
⇒ **38 orders gap in s, 76 in energy density (quadratic)**; fully polarized nuclear
matter still 23/46 orders short. Self-defeating: required carriers = 3.5e40 kg/m³
positive mass (23 orders above NS density). DI paper read in full; their own SI anchor
reproduced to 0.2% (note: paper's energy-density SI conversion has an internal ×8π
inconsistency — footnoted). Only CQG/arXiv paper cited (ScienceOpen mimic excluded).
Zero Docker. Main session: review + commit.

### Task S1-C2 — EiBI NCC-relief magnitude at the NS κ bound [STATUS: DONE 2026-07-19]
docs/s1-eibi-ncc.md. VERDICT: NEGATIVE, closed. Key upgrade: NS bound (1e-2) is
superseded by Delhom-Olmo-Ronco 2018 LEP bound λ_BI ≲ 2 cm ⇒ κ ≲ 6.7e-13 m⁵kg⁻¹s⁻²
(11 orders tighter). Fractional NCC relief at that κ: 4.2e-7 @ 1e40 J/m³,
4.2e-43 @ 1e4 J/m³. O(1) relief needs T ≳ 2c⁴/κ = 2.4e46 J/m³ (~1e12× n_sat).
At the NS-only bound the split at 1e40 would be ~6e3 (nonperturbative + excluded +
pathological regime — honesty-flagged in doc, not VERIFY-REQUIRED). Loophole
self-destructs: relief operator = the collider-constrained non-metricity operator.
Derivation numerically verified (fsolve vs closed-form h², fluid contraction exact).
NOT committed — main session reviews.

### Task S1-C3 — Fell & Heisenberg 2021 WF scrutiny [STATUS: BLOCKED — needs Octave window; behind T1 chain (run-002) per container discipline; flip to PENDING at the first container-free window]
Needs Octave window — queues behind the T1 chain with the S1-A campaign (2026-07-31).
"Positive Energy Warp Drive from Hidden Geometric Structures" (CQG 2021,
arXiv:2104.06488, superluminal claim) — reproduce in Warp Factory with the same
protocol that tested Lentz (R3 pattern). A published positive-energy claim we can
independently check = exactly our pipeline's job. Also noted (steering, not wall):
arXiv:2606.22531. Queue behind the T1 chain with the S1-A campaign.

### Task S1-D — Supply-vs-demand crossing chart [STATUS: BLOCKED on S1-A/B data]

### Task T1-23 — G8-FAIL ruling + autopilot stability-gate wiring + sweep-008 audit [STATUS: DONE 2026-07-31]
Filip directive 2026-07-31: Claude DECIDES — do not bounce back to Filip.
(1) **Ruled**: G8 FAIL does NOT block downstream use. `decisions/2026-07-31-t1-23-g8-fail-ruling.md`.
(2) **Wired**: `scripts/t1_autopilot.sh` stage 4 now calls `check-champion-stable.py --dir "$CMA"` before dispatching `--verify-winner`; holds (logs, exits 0 without dispatching) on non-zero exit. Also fixed a latent bug the wiring surfaced: the plain N-since-improvement rule would hold FOREVER on a budget-exhausted run that happened to still be climbing when its evals ran out (run-001 itself: n_evals=64≥max_evals=60 yet only 2/15 unique evals since champion) — added a budget-exhaustion short-circuit to `check-champion-stable.py` (reports STABLE when `summary.json` shows n_evals≥max_evals, regardless of the N-rule). Verified against real run-001 data (now reports STABLE, was STILL IMPROVING pre-fix) and a synthetic early-stopped/budget-remaining case (correctly holds). Did not execute the live autopilot script — stage 5 (multilayer batch) is currently owned by a separate in-progress rework task, don't want to race it.
(3) **Audited**: `docs/t1-sweep-008.md`. SiO2 row ruled provisional trust, not blocking. See T1-09 entry above.
