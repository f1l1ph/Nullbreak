## Queue (T1 search loop, per ADR-003 + Blueprint 20/40)

### Task T1-10 — Run sweep-007 (the hybrid v3 confirmation gate) [STATUS: DONE]
Complete 2026-07-18 (~6.1 h wall). 12/12 rows ok, zero QC flags. Container is FREE.

### Task T1-10a — Sweep-007 audit + prereg scoring + v3 confirmation [STATUS: DONE]
Done 2026-07-18. scripts/score_sweep007.py → sweep-007-scoring.json; report docs/t1-sweep-007.md.
- QC: A1-A5 + G8 + cost gate ALL GREEN (12/12 ok; G8 pair 7.7%; ny8 corr mean 13.2 min).
- Scoring (n=5 thresholded): median 6.59% / max 13.57%.
- **v3 gate: T1 FAIL** — Si-25 corner err 13.57% > 7% (per frozen rule: R3 material-transfer
  leg demoted to T2, v3 stays PROVISIONAL, prereg to re-derive). SiO₂ T1 passed 6.6%;
  T2 rows 4.65% / 0.42%; aggregate median 5.62% ≤ 6% but the per-row T1 test decides.
- **NEW CHAMPION: Au-10nm λ/d=1 h/d=1 ny8 — E/A −7.346e-5 J/m² (1.141×, 59.6× S2),
  u −7346 J/m³ (2.85×).** #2: Si-25 corner η=13.13, E/A −6.968e-5 (also beats old champion).
- Discriminators: g>0 → gap-form LIN wins (1.8%); h/d=1.8 → η=40.80 in [27.9,89.3],
  floor-side; PFA fraction collapses to 0.457 at the min-gap floor. No E/A record from it.

### Task T1-13 — v3.1 prereg re-derivation [STATUS: DONE] / iteration-5 grid [PENDING]
Re-derivation done 2026-07-18 (CPU-only, parallel to the feasibility batch):
- **HybridV31** (surrogate/src/surrogate/hybrid_v3.py) — policy hooks over the frozen v3
  cascade: R3 tier SPLIT (same-material T1 / cross-material T2 — the uniform 7% T1
  threshold was wrong for cross-material legs, Filip's point); R1b hod-matched mesh lift
  (shifts group by hod not lod: 1.02/1.08/1.19-1.30 at hod 1.0/1.3/1.6); R4 g>0 lin-only,
  support g≤+0.301 AND hod≤1.6 (fraction collapse at 1.8); forms auto-refit on pool 2-7
  (lin_A 0.1852, quad (0.0880, 0.0985), 10 points). v3 untouched — sweep-006 3.03%/9.76%
  benchmark still reproduces (--dry green); 11 hybrid tests (5 new), fast suite 126 green.
- **Frozen gate: data/t1_surrogate/sweep-008-hybrid-prereg.json** (per-leg thresholds
  7%/12%/15%/20% banded from observed 006-007 errors). 3 gate rows, frozen pre-measurement:
  Au-10 ny16 pred 1.5796 (champion G8 ladder + first R1b test, thr 15%);
  Si-10 ny8 pred 1.5639 (demoted leg at max transfer; E/A −7.65e-5 = 1.041× champion if
  it lands, u −7646); SiO2-25 corner ny16 pred 8.510 (thr 20%, ordering hypothesis:
  ≥ Si-like 9.129 — falsifiable, not just a mean). eta_ridge.json 'v3_1' block added;
  production pointer → v3.1 (provisional).
GRID ASSEMBLED + DISPATCH READY (2026-07-18, CPU-only):
- scripts/run_t1_sweep8.py — frozen 7-row grid: 3 gate rows (each annotated with its
  frozen v3.1 prediction) + 3 flats + the Au-50 lod1 ny16 flat that seeds the CMA
  --verify-winner (find_flat picks it up from sweep-008.jsonl). ~3.1 h. Dry-run green;
  cross-runner guard + pidfile + resume + PFA-anchored G1 + G8 (Au-10 ny8 seed 1.548)
  + cost gate. Launch wrapper: scripts/launch_sweep8.sh.
- scripts/dispatch_iter5.sh — the hand-off sequencer: requires feasibility-decision.json
  + free container → dry-run gate → dispatches sweep-008 → waits for "SWEEP-008 COMPLETE"
  → if LAUNCH_L1a and --with-cmaes: starts the L1a CMA-ES (epr=2 search tier, ~2 d);
  default WITHOUT the flag prints the command — the 2-day spend stays explicit.
- t1_cmaes.py now encodes option (b): EPR_SEARCH=2 (in config hash + meta),
  --verify-winner runs ny16 AND epr4. Dry-run: ~3.5 ks/eval → 60 evals ≈ 2.1 d calibrated.
TO RUN (after the batch decision lands): bash scripts/dispatch_iter5.sh [--with-cmaes]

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

### Task T1-12b — Feasibility batch [STATUS: DONE — LAUNCH_L1a] + audit DONE (docs/t1-feasibility-batch.md)
Launched 12:37Z by Mike via scripts/run_feasibility_recommended.py (PID 1020923; pidfile
feasibility-batch.pid armed post-hoc so container_busy() guards see it). Option (b): F1-F5 at
epr=2 + F2 repeat at epr=4; decision uses the epr=4 F2. F1 LANDED 12:58Z: G-sin dev 0.008%
(eta 2.21782 = sweep-002 anchor exactly) — GENERATOR REGRESSION GREEN. ETA ~17:20Z.
Gate: "FEASIBILITY BATCH (RECOMMENDED) COMPLETE" in tmux/console; decision →
feasibility-decision.json. ONE-CONTAINER RULE until then. Note: wrapper only WARNs on
epr-ladder dev ≥5% (does not auto-escalate F3-F5 to epr4) — check at audit.
INCIDENT 14:33Z: F4 OOM-killed (kernel log: scuff-cas3D at 2.44 GB anon-RSS; box 3.7G,
no swap). Mike added 4G swap + restarted; pidfile re-armed (new PID 1027151). ROOT CAUSE
(revises the T1-12 budget model): RAM is dominated by scuff's periodic-GF interpolation
tables which scale with the FINEST mesh element, not panel count — epr2 corners (2.5 nm
elements) ≈ 2.3-2.5 GB peak vs ~25 MB of BEM matrix. Sweep ny16 (3.125 nm) never tripped
this. RISK AHEAD: phase-2 F2@epr4 (1.25 nm elements) may need 2-4× → could OOM/thrash
even with swap. If it dies: the epr2 decision stands provisionally, ladder deferred.
GOOD NEWS: CMA at epr2 is RAM-bounded by the r=5nm case ≈ the measured 2.3-2.5 GB tier
→ safe with swap. peak-RSS now instrumented in run_one_profile (time -v) for all future
rows; memory sampler logging to feasibility-batch-mem.log; monitor armed.
INTERIM RESULTS: F1 G-sin 0.008% | F2 η=3.139 → F2/F1 = 1.415 (+41.5% — shape lever
looks REAL, pending F4 + epr-ladder) | F3 η=2.270 (ratio to its η_pfa 1.107 — groove-
heavy row EXCEEDS its PFA integral; diffraction-enhanced, inside the 1.3 suspect band).

### Task T1-12a — Physicist review of free-form cost revision [STATUS: DONE — option (b) chosen]
Advisory written 2026-07-18: **docs/t1-cost-review-advisory.md** (costs re-calibrated ×0.89
against measured sweep-007 ny16 walls). Options on the table:
- (a) accept: batch ~5.9 h (epr=4 everywhere; +F5m mirror ~7.0 h); 60-eval CMA ~3.8 d.
- (b) RECOMMENDED: elems_per_r=2 for trapezoid/sawtooth rows + one F2 repeat at epr=4
  (an epr-ladder that MEASURES corner-mesh error) → batch ~4.6 h; CMA ~2.0 d;
  winner G8-verified at ny16 AND epr=4. Fallback: 40 evals ≈ 31 h.
- (c) trim to F1/F2/F4 at epr=4 → ~3.3 h; loses F3 duty-gradient + F5/G9 check.
η_pfa prereg is resolution-independent — stays frozen and valid under every option.
Mechanics ready: run_one_profile(..., elems_per_r=...) threaded; sweep-007 done, container
FREE. On Filip's pick + go: python scripts/run_feasibility_batch.py --go [--with-g9].
Decision output → feasibility-decision.json (LAUNCH_L1a / PROBE_L2 / INCONCLUSIVE).

## SPRINT TRACKS (Filip mandate 2026-07-18: full engineering sprint, Casimir amplification)

### Task T1-ML — Multilayer coated-stack batch [STATUS: READY, queued behind L1a chain]
Built + dry-run green 2026-07-18. scripts/run_multilayer_batch.py: 4 stacks × (flat + corr)
= 8 rows ~4.7 h at (Au upper, 50nm, λ/d=1, h/d=1, ny8). Multi-region scuffgeo (4 regions,
3 surfaces), mean-plane convention, differential η per stack. Analytic anchor:
scripts/lifshitz_multilayer.py (coated Lifshitz; limits pinned by tests — flat 10nm-Au-on-Si
= 0.948× bulk Au, so flat stacks CANNOT beat bulk). PRE-REGISTERED hypothesis
(multilayer-batch-prereg.json, frozen): etched coating ⇒ lateral ridge/groove material
contrast ⇒ η escaping the [η(sub), η(coat)] no-contrast interval. G2-ML plumbing gate
before any corrugated row is trusted. Autopilot dispatches it after the L1a chain.

### Task T1-NEQ — Non-equilibrium Casimir bring-up [STATUS: SCAFFOLD, stage-gated]
scripts/run_neq_probe.py. Staging: --check-binary (2 s container; run at next container-free
window) → R-NEQ-1 equilibrium-limit validation → first probe row. HONESTY CONSTRAINTS
baked into the module: scuff-neq = thermal non-equilibrium (stationary) ONLY — no dynamic
Casimir/time modulation/gain in SCUFF; neq force ≠ negative-energy density without
stress-tensor accounting; F1/F3 firewalls restated. --validate/--probe REFUSE until the
binary check records positive (the protocol depends on the installed version's CLI).

### Task T1-WEYL — Topological/Weyl material literature search [STATUS: DONE — well-supported NEGATIVE]
Report: docs/t1-weyl-casimir-literature.md (committed 9e07b26, 2026-07-18, fully cited).
VERDICT: no reciprocal scalar-ε material in the literature beats Au's Casimir energy density
at 10-50 nm. Weyl/Chern/TI repulsion mechanisms (Wilson 2015; Grushin & Cortijo 2011;
Rodríguez-López & Grushin 2014) are gyrotropic/θ-term — structurally outside SCUFF physics;
their scalar residue UNDERPERFORMS Au. Graphene "4-orders" claims are vs plain dielectrics,
not Au. Gain-media amplification claims conflict with passivity → F1 reject.
SHORTLIST (if Filip wants closure rows): (1) bare Al — real ωp advantage (15.8 vs 9.0 eV)
but ~5 nm native oxide at our gaps; NOTE: Al is outside the standing materials constraint
{Au, Si, SiO₂} — needs Filip's amendment + a Drude block; (2) graphene-slab and (3) bulk
TaAs scalar-ε negative-confirmation rows (cheap, close the hype question in-house).
RECOMMENDATION (adopted): magnitude leverage stays with geometry/topology optimization —
container time follows the CMA/shape track, not exotic materials. No prereg frozen; no rows
queued unless Filip picks shortlist items.

### Task T1-AUTO — 24/7 pipeline autopilot [STATUS: LIVE]
scripts/t1_autopilot.sh + crontab (*/30). Idempotent stage-advancer: batch → sweep-008 →
L1a CMA (auto-launch authorized by the sprint mandate) → G8 verify → multilayer batch.
NEVER kills a live runner (2026-07-12 lesson); refuses to touch untracked containers;
crash-loop guard (3 fails → ALERT + requires touch data/t1_surrogate/autopilot.clear).
Logs: data/t1_surrogate/autopilot.log.


## STAGE-1 PROGRAM (ADR-004, Filip 2026-07-18): two-curve attack
Container discipline: T1 chain keeps priority; S1 Octave runs start at the first
container-free window after the chain. CPU/design/literature work runs NOW in parallel.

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

### Task T1-14 — L1a CMA-ES run-001 [STATUS: RUNNING — resumed 2026-07-21 14:40Z]
Original run (2026-07-18 20:08Z, Mike) died after ~36 distinct live evals (mean 4.8 ks/eval
— deep-hod meshes heavier than the 3.5 ks est; 6 evals lost to the old 10.8 ks timeout
floor, 10 infeasible-geometry penalties = normal). Mike raised the timeout floor to
21.6 ks (committed 2006ea1) and RESUMED 2026-07-21 14:40Z — cache replays the 36
measured configs instantly, timeout casualties re-run at the new floor. INTERIM BEST:
**η=36.72 at (hod 1.77, f 0.39, α 84.1°, r 5.07 nm)** — the optimizer ran straight to
the depth boundary as PFA predicts (cf. sweep-007's η=40.8 at the hod-1.8 sinusoid);
E/A ≈ −4.5e-5 J/m² at this coordinate (below the Au-10nm champion — the depth axis is
doing the work, shape refines it). ETA ~1-1.5 d more. AFTER completion: --verify-winner
(ny16+epr4, covers the deferred corner ladder). Monitor re-armed crash-proof
(2026-07-21; the old one died on a formatting edge). Autopilot chains sweep-008 next.
CPU-only queue while it runs: (A) batch audit DONE; (B) L1b Fourier design — waits for
L1a evals to accumulate; (C) synthesis doc ✅ DONE 2026-07-18 (docs/t1-synthesis.md +
data/t1_surrogate/canonical-rows.json via scripts/build_canonical_rows.py — true count
65 corrugated rows, not 52; 55 canonical, champions verified, aggregates = gap ratios /
mesh shifts / PFA fractions / material pairs).

### Task T1-15 — L1b Fourier design [STATUS: DONE — verdict: SKIP the search]
Done 2026-07-21: docs/t1-l1b-design.md + scripts/l1b_pfa_analysis.py + frozen
l1b-prereg.json. VERDICT: K≤5 Fourier is DOMINATED by the trapezoid family at every
coordinate — constrained ceiling η_pfa ∈ [202, 207] (K=2 certificate at slope bound;
bandwidth-only 206.7) vs trapezoid 696.9 at (hod 1.8, f 0.78, α 89.5, r 5) — which IS
buildable (CORRECTION of the start-of-task hypothesis: near-vertical walls make ridge-heavy
deep fillets fit; the earlier infeasibility claim was an α≈85° intuition). Scale-free in λ
⇒ no coordinate rescues it. Also: strict 5nm curvature floor would forbid already-measured
sinusoids → C2 stays spectral+slope (design-doc reading confirmed).
FROZEN PREDICTIONS: P1 — c-law (c=1.210·η_pfa^-0.264, 2σ ×/÷1.16) at the trapezoid ceiling
→ η≈150 [129,174] ≈ 2.5× champion E/A IF the ×130 extrapolation holds; GRADED FREE by
run-001's deep evals (survives if within ×/÷1.5 at η_pfa>50). P2 — K=2 Fourier optimum
η=60.2 [51.9,69.9] if ever run. RECOMMENDATION: redirect L1b budget → P1 grading + L2
two-plate track next. Filip can override (single K=2 row ~3.4ks would grade P2).
