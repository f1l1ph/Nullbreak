## Queue (T1 search loop, per ADR-003 + Blueprint 20/40)

### Task T1-14 — L1a CMA-ES run-001 [STATUS: RUNNING — resumed 2026-07-21 14:40Z]
~68 ok + 24 error evals as of n=39. Best η=69.34 (n=39 — hod=1.80, f=0.365, α=89.3°, r=5.02nm). Docker container `ecstatic_satoshi` active (eval n=40+). AFTER completion: --verify-winner (ny16+epr4, covers the deferred corner ladder).
ETA: container eval finishing ~12:00Z Jul 24, then ~1-2 more evals at ~4h each.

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

### Task T1-14b — --verify-winner on CMA-ES champion [STATUS: PENDING] [DOCKER — gated after T1-14 RUNNING completes]
After run-001 finishes: run --verify-winner (ny16+epr4 ladder). Check evals.jsonl for the champion, then: python scripts/t1_cmaes.py --verify-winner --out data/t1_cmaes/run-001 --seed 1. DOCKER. DO NOT dispatch while any Docker container is running.
**Additional gate (T1-22):** before dispatching, run `python scripts/check-champion-stable.py` (exit 0 = champion stable, safe to verify; exit 1 = still improving, hold). Stability threshold N=15 unique completed evals without a new champion, justified in `docs/t1-run-001-trajectory-analysis.md` §6. As of 2026-07-26: 7/15, NOT stable yet — hold regardless of container availability.
Prompt: After run-001 finishes AND `scripts/check-champion-stable.py` exits 0: run --verify-winner (ny16+epr4 ladder). Check evals.jsonl for the champion, then: python scripts/t1_cmaes.py --verify-winner --out data/t1_cmaes/run-001 --seed 1. DOCKER. DO NOT dispatch while any Docker container is running.

### Task T1-09 — Sweep-008 [STATUS: PENDING] [DOCKER — gated after T1-14b]
After --verify-winner: run sweep-008 (3 gate rows + flats, ~3.1h). bash scripts/dispatch_iter5.sh. DOCKER. DO NOT dispatch while any Docker container is running.

### Task T1-ML — Multilayer coated-stack batch [STATUS: PENDING] [DOCKER — gated after T1-09]
After sweep-008: run multilayer batch (8 rows, ~4.7h). DOCKER. DO NOT dispatch while any Docker container is running.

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

### Task S1-C3 — Fell & Heisenberg 2021 WF scrutiny [STATUS: PENDING, needs Octave window]
"Positive Energy Warp Drive from Hidden Geometric Structures" (CQG 2021,
arXiv:2104.06488, superluminal claim) — reproduce in Warp Factory with the same
protocol that tested Lentz (R3 pattern). A published positive-energy claim we can
independently check = exactly our pipeline's job. Also noted (steering, not wall):
arXiv:2606.22531. Queue behind the T1 chain with the S1-A campaign.

### Task S1-D — Supply-vs-demand crossing chart [STATUS: BLOCKED on S1-A/B data]
