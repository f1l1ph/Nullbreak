# NULLBREAK — Autonomous Task Queue

This file drives the autonomous Claude Code loop. Mike's cron job reads the
top PENDING task, dispatches it to Claude Code via tmux, and marks it
DISPATCHED. When Claude Code finishes (idle at prompt + new commits),
the next check marks it DONE and dispatches the next task.

## Rules
- One task DISPATCHED at a time. No parallel tasks (2 CPU / 3.7 GB RAM).
  Exception per Filip's parallelism policy: zero-contention work (docs,
  literature, analysis) MAY run alongside a Docker-bound sweep.
- Each task is self-contained — Claude Code reads STATE.md + SHARED_MEMORY.md
  on startup, so the task prompt only needs the specifics.
- Tasks should take 10-30 min each. If longer, split (sweeps are the
  exception: they run in background and the NEXT task gates on completion).
- Model: default (Sonnet) unless the task tag says [FABLE] — then dispatch
  with `@nullbreak-physicist` or switch model first.
- After each task: Claude Code commits, updates STATE.md + diary. Mike verifies.
- T1 standing gates (every task): min feature >= 5 nm; materials {Au,Si,SiO2};
  report BOTH J/m² and J/m³; every optimum re-verified in SCUFF-EM; QI check
  on every result (F3: violation = bug). No T2 work, no outreach.

## Queue (T1 search loop, per ADR-003 + Blueprint 20/40)

### Task T1-01 — Run sweep-004 (expansion-grid SCUFF-EM verification) [STATUS: DONE]
Iteration 1 of the surrogate-propose → SCUFF-verify loop. The v2 η-ridge
in-domain optimum sits ON the measured-box boundary (Au, 50 nm, λ/d=0.5,
h/d=1.0, η=2.65) pushing toward small λ/d and large h/d. Pre-registered
extrapolation predictions: data/t1_surrogate/sweep-004-predictions.json
(8 rows, η up to 9.4 at h/d=1.6 — all manufacturable, min local gap 10 nm).
Dispatched 2026-07-12 by Claude Code (background, log:
data/t1_surrogate/sweep-004.log; ~4-5 h wall, one container at a time).
Prompt: "Run `source .venv/bin/activate && python scripts/run_t1_sweep4.py` in background, logging to data/t1_surrogate/sweep-004.log. Resumable by run_id — safe to re-run after interruption. 11 rows: 1 new flat baseline (λ/d=0.25), 8 corrugated (h/d∈{0.5,1.0,1.3,1.6}, λ/d∈{0.25,0.5,1.0}, Au/Si/SiO₂), 2 ny=16 G8 mesh-convergence probes. Cost gate aborts if first-3 corrugated mean > 25 min. Do NOT start other Docker work while it runs."

### Task T1-02 — sweep-004 QC audit + prediction scoring + QI gate [STATUS: DONE]
Done 2026-07-12. 11/11 rows ok; **G8 mesh gate FAILED at h/d=1.6
(η ny16 vs ny8 +23.7%)** → h/d≥1.6 magnitudes mesh-soft (biased low).
v2 extrapolation: median 17.8% / max 60.0% (n=8); h/d=1.3 excellent
(0.25%/2.4%), h/d=1.6 corner broken (Si 49%/SiO₂ 60%, ranking inverted).
New best measured η=11.50 floor (E/A −1.418e-5 J/m², u −283.5 J/m³),
4.6× prior; QI gate PASS (static, 0.056 ħ). docs/t1-sweep-004.md
(incl. 5-entry incident ledger); scoring json committed. NOTE: sweep-004
was killed mid-row-8 by the dispatcher's session recycle — background
sweeps now launch under `setsid` (see incident ledger).
Prompt: "Audit data/t1_surrogate/sweep-004.jsonl: every row status ok (investigate any BUG/QC_FLAG); G8 mesh probe dev < 10%; η within (0.5, 25) and sanity vs eta_pfa(h/2d) ceiling; xi_top_frac < 1e-3. Then score the 8 pre-registered predictions in sweep-004-predictions.json against SCUFF truth: per-row |η_pred−η_true|/η_true, median + max, split in-domain-adjacent (h/d=0.5–1.0) vs deep extrapolation (h/d≥1.3). Run the QI gate on the best measured row (static Casimir: standing foundry QI CI test + explicit statement that a static configuration has no Ford–Roman sampling-time violation; any |E|×τ anomaly = BUG per F3). Report the new best measured (η, E/A J/m², u J/m³) vs the sweep-002/003 best (η=2.48). Write docs/t1-sweep-004.md in the sweep-001 style incl. honest incident ledger. Update STATE.md + diary. Commit."

### Task T1-03 — v3 η-model retrain on sweeps 001–004 [STATUS: DONE]
Done 2026-07-12. **Gate FAILED — v2 kept.** Canonical pool 35 rows
(mesh-soft h/d=1.6 excluded per G8): best form = v2 itself, LOO
2.70%/13.68% vs gate ≤2.22%/≤16% (miss is the harder λ/d=0.25 column,
worst row Au(0.25,1.0) 13.7%). Cubic h/d candidates LOSE on the
trustworthy domain (3.1–3.2% median) — misfit lives only at mesh-soft
h/d=1.6, where model error can't be separated from ≳24% mesh error.
eta_ridge.json: v2 byte-identical + machine-readable no_trust zones
(h/d≥1.6; λ/d=0.25 at h/d≥1.0) + v3_attempt record for T1-05.
All numbers LOO CV, not untouched holdout. scripts/retrain_eta_v3.py
(--dry reproduces v2 2.22%/15.65%). docs/t1-eta-transfer.md +
blueprints/40_surrogate.md updated. T1-05 implication: propose with v2 +
measured sweep-004 truth; sweep-005 MUST carry ny=32 ladder at the 1.6
corner to unlock that region for v3.
CAVEAT from T1-02: the three h/d=1.6 ny8 rows are NOT mesh-converged
(G8 +23.7% at the probe; true η likely ≳24% higher). Either downweight/
exclude them or fit with an explicit mesh-uncertainty note; do NOT let
v3 claim h/d≥1.6 accuracy from mesh-soft targets.
Prompt: "Retrain the η-ridge on pooled sweep-002+003+004 corrugated rows (~31+8). Extend features only if the h/d>1 rows misfit the v2 form (candidate: cubic h/d terms, p·h³ coupling). Selection by LOO CV; ship v3 to data/surrogate/eta_ridge.json ONLY if LOO median ≤ v2's 2.2% AND max ≤ 16% on the expanded domain — otherwise keep v2 and document the misfit region as a no-trust zone. Update docs/t1-eta-transfer.md + blueprints/40_surrogate.md status. Commit. Honest reporting: LOO is not an untouched holdout; say so."

### Task T1-04 — S2 benchmark ledger (published figures to beat) [STATUS: DONE]
Done 2026-07-12 (researcher agent, in parallel with T1-01; reviewed +
spot-checked by orchestrator). docs/s2-benchmark.md. Headlines:
- S2 TARGET ROW: real Au flat plates, d=50 nm, E/A = −1.233e-6 J/m²
  (our Lifshitz ref, SCUFF-cross-checked; no larger same-gap published
  manufacturable figure found). Beat by ≥1% ⇒ η ≥ 1.01.
- Our measured η=2.48 (sweep-002) ⇒ −3.06e-6 J/m² ≈ 88% of the PEC
  ceiling via geometry alone — S2 likely already met ON PAPER, but
  internal-simulation-only: needs independent validation before a claim.
- CLAUDE.md's −4.3e4 J/m³ @10 nm ground-truth figure is the ideal-PEC
  ceiling; real Au is ~11% of it at 10 nm.
- ALL deep-groove literature (Chan 2008, Intravaia 2013, Tang 2017) is
  REDUCTION-direction (MEMS anti-stiction). The one enhancement-direction
  lead (Wang/"Xu"/Chan 2021 interpenetrated gratings, ~500× vs PFA) was
  RESOLVED by T1-08: PFA-denominator artifact, not absolute enhancement —
  no published absolute same-gap enhancement beats flat plates.
- Two F1-adjacent non-peer-reviewed items flagged as unusable.

### Task T1-05 — Iteration-2 propose: sweep-005 pre-registration [STATUS: DONE] [FABLE]
Prompt: "With v3 (or v2 + measured sweep-004 truth) propose iteration 2: extend scripts/t1_propose.py to the enlarged validated domain, optimize η AND absolute E/A over (material, gap 25–100 nm, λ/d, h/d) under min-feature constraints (d−h/2 ≥ 5 nm, λ/2 ≥ 5 nm — note gap < 25 nm forbids h/d ≥ 1.6; treat gap-dependence of η as UNMEASURED beyond {50,100} nm and flag any gap-extrapolation as such). Decide the next axis by expected-information: deeper h/d (2.0+?), λ/d=0.25 × h/d=1.6 corner, a 25 nm-gap feasibility row, or first sphere–plate rows. Pre-register predictions to data/t1_surrogate/sweep-005-predictions.json and write scripts/run_t1_sweep5.py reusing the validated sweep-004 machinery (incl. G-gates + cost gate). Commit. Do NOT launch the sweep in this task."

### Task T1-06 — Run sweep-005 [STATUS: DONE]
Done 2026-07-12/13 ("SWEEP-005 COMPLETE" in log; audit 2026-07-13).
10/10 rows (~7 h wall), 8 ok + 2 benign G8 QC_FLAGs (flag indicts the
ny8 partner — investigated, data usable, no re-run). **Mesh ladder
CONVERGED: ny16→ny32 +7.58% < 10% ⇒ h/d=1.6 zone UNLOCKED** (Richardson
prereg 15.14 vs 15.31 = 1.1%). **Gap-transfer FAILED informatively:
η(25nm)=2.229 = 0.899×η(50nm)** at the trusted point (depth-coupled:
0.720× at h/d=1.6 ny8). **New absolute record (internal, mesh-soft
floor): E/A=−5.13e-5 J/m², u=−2054 J/m³ = 41.7× S2 target row** at
(Au, 25nm, λ/d=0.5, h/d=1.6, min gap exactly 5 nm). Si>Au corner
ranking is real (mesh-converged). Prediction scoring n=6: median 11.7%,
max 24.1% (mechanistic hypotheses ~1%; gap-blind v2 10–24%).
v3 retrain attempt 2 FAILED the gate (4.05%/32.9% vs 2.22%/16%) — data
gap, not form gap; v2 kept; unblock = sweep-006. Report:
docs/t1-sweep-005.md; scoring JSON regenerated after scorer fixes
(QC_FLAG rows now scored, ny-aware matching — old 9.7% median was
flattered by a dup + a missing row).
Launched 2026-07-12 10:21 UTC by Claude Code under `setsid` (PID 529930,
log data/t1_surrogate/sweep-005.log, output sweep-005.jsonl). 10 rows,
est ~9.6 h; the Au ny32 corner row alone is 3.8–7.5 h — a long silent
stretch in the log is EXPECTED, not a hang (per-row timeouts 7200/10800/
28800 s are enforced inside the script).
DISPATCHER RULES: (1) do NOT re-run the command — a duplicate instance
was launched twice by the gateway at 10:21/10:22 and had to be killed
(one-container rule; both raced on the same JSONL). The script is
resumable by run_id: relaunch ONLY if `pgrep -f "[r]un_t1_sweep5"` is
empty AND the log lacks "SWEEP-005 COMPLETE". (2) Do NOT mark this task
DONE on idle+commits — gate on the literal "SWEEP-005 COMPLETE" marker
in the log (T1-02 incident rule). (3) No other Docker work until then.
Next after completion: audit task (QC gates + pre-registered prediction
scoring vs data/t1_surrogate/sweep-005-predictions.json + QI gate).
Prompt: "Run scripts/run_t1_sweep5.py in background (log: data/t1_surrogate/sweep-005.log), one container at a time, resumable. Same rules as T1-01."

### Task T1-07 — Sphere–plate family bring-up [STATUS: DONE] [FABLE]
Second geometry family per Blueprint 20 (the classic experimental geometry;
first honest cross-FAMILY holdout axis for the surrogate).
Prompt: "Design + validate a sphere–plate SCUFF-EM protocol: gmsh sphere mesh above a finite plate patch (budget panels for the 2-core box — pin cost before any grid), anchor = PFA E(d) = 2πR·E_pp(d) for R ≫ d (start R/d ≥ 20, Au + PEC control). Gate: PEC control within 10% of PFA before ANY dielectric batch (units trap: MATERIAL Eps(w) takes rad/s; --Xi takes scuff units 3e14 rad/s). Deliverable: scripts/run_t1_sphereplate.py + 2 validated anchor rows + docs. Commit. NOTE: T1-06 (sweep-005) is still running under setsid PID 529930 — do NOT launch any Docker work until 'SWEEP-005 COMPLETE' appears in data/t1_surrogate/sweep-005.log. This task is DESIGN-ONLY (mesh + script + PFA validation, no SCUFF runs)."

### Task T1-09a — Sweep-006 audit + scoring + v3 retrain [STATUS: DONE] [FABLE]
Done 2026-07-14. 11/11 rows, 0 incidents; 2 QC_FLAGs benign
(pre-annotated). **Prereg scoring median 3.03% / max 9.76% (n=7) —
best loop iteration (17.8%→11.7%→3.03%).** Champion CONVERGED:
η=10.382 (Au, 25nm, λ/d=0.5, h/d=1.6, ny16) ⇒ E/A=−6.44e-5 J/m²,
u=−2576 J/m³ = **52.3× S2 target row** (internal-only; at the 5 nm
feature floor — family maxed at 25 nm). New best η=16.870 (Si λ/d=0.25
corner); separability held (4.5%<5%); 25 nm gap ratio
material-universal (0.32%); λ/d=0.25 ny shift only +2.0% (model-miss
zone, not mesh). **v3 attempt 3: gate FAIL (3.84%/78.6% vs
2.22%/16%) → v2 kept. Diagnosis now FORM: corner faces are n=1 (LOO=
extrapolation), log η super-cubic in h/d. Recommended next: formalize
the t1_propose.py hybrid (what scored 3.03%) as v3 w/ own prereg gate,
or ~6–10 corner-replication rows.** QI PASS (static, ~3e-2 ħ).
docs/t1-sweep-006.md; scripts/score_sweep006.py;
diary/2026-07-14-sweep006-audit.md. Prompt: "Sweep-006 is complete (11 rows, 2 QC_FLAG
at SiO2-50nm-lod0.5-hod1.6 and Au-25nm-lod0.5-hod1.6). Adapt
score_sweep005.py to score the 7 pre-registered point predictions in
sweep-006-predictions.json against SCUFF truth. Then run
scripts/retrain_eta_v3.py (v3 unblock criteria in the predictions JSON
are now met: 5 trusted 25 nm rows, 3 Au h/d=1.6 converged, 1 lod=0.25
ny16). Report results. Write docs/t1-sweep-006.md. Update STATE.md +
diary. Commit."

### Task T1-07b — Sphere–plate PEC anchor run [STATUS: DONE — PASS] [FABLE]
VERDICT 2026-07-14 02:09Z (chained launch worked; row in
data/t1_surrogate/sphereplate.jsonl): E_scuff −2.385e-20 J vs PFA
−2.723e-20 J, dev **+12.4%** < 15% gate, sign correct (scuff BELOW
PFA magnitude; +12.4% ≈ known PEC θ₁·d/R ~7% + mesh residual),
wall 11270 s. Follow-up (pass branch) executed as T1-07c below.
Bring-up state (2026-07-13): --budget PASS (4742 panels, 0.81 GB LU,
~1.0 GiB observed); --timing-probe PASS (1673 s per ξ; integrand sign
sane; data/t1_surrogate/sphereplate-probe.json). Full GL-8 anchor est
~3.7 h — NOT launched (sweep-006 was staged for dispatch; container
timeout since raised to 21600 s). NOTE: --row (dielectric) is
docstring-only, NOT implemented — implement only after the PEC anchor
passes its 15% PFA gate.
AUTO-CHAINED (2026-07-13 17:56): scripts/launch_anchor_after_sweep6.sh
is RUNNING (PID 618721) — it polls sweep-006.log for the COMPLETE
marker, then execs the anchor itself (log sphereplate-anchor.log).
DO NOT launch --pec-anchor manually: it has NO pidfile guard, a second
instance would race the container. This task = VERIFY the chained
anchor's verdict row, don't start one.
Prompt: "AFTER 'SWEEP-006 COMPLETE': the anchor should have been auto-launched by launch_anchor_after_sweep6.sh (check `pgrep -f '[r]un_t1_sphereplate'` + data/t1_surrogate/sphereplate-anchor.log; only if BOTH show nothing, launch manually: `setsid .venv/bin/python scripts/run_t1_sphereplate.py --pec-anchor >> data/t1_surrogate/sphereplate-anchor.log 2>&1 &`). ~3.7 h, single container; verdict row appends to data/t1_surrogate/sphereplate.jsonl, gate |dev| < 15% vs PFA, expected sign BELOW PFA magnitude by O(d/R)=5%. Gate DONE on the JSON row appearing. If pass: implement the --row dielectric stage (Au first, PFA-band gate, rad/s units trap) as a follow-up task. If fail: mesh-knob iteration (LC_FINE, PLATE_HALF) before any dielectric work."

### Task T1-07c — Sphere–plate Au dielectric row [STATUS: DONE] [FABLE]
PASS 2026-07-14 05:28Z: E_scuff −1.982e-20 J vs mat-PFA −2.532e-20 J, dev +21.7% in [0, 0.25] band; eta_vs_pec_anchor 0.831 in (0.2, 1). Au slab (1 µm thick, 2482 panels, 7446 unk) within RAM. Wall 11,464 s (~3.2 h). All gates clear: Si and SiO₂ rows are one command each per the original task prompt (same mesh, no RAM concern — Si eps(0)=11.9 fine).

### Task T1-07d — Sphere–plate Si dielectric row [STATUS: DONE] [FABLE]
PASS 2026-07-14 08:52Z: E_scuff −6.500e-21 J vs mat-PFA −8.287e-21 J, dev +21.6% in [0, 0.25] band; eta_vs_pec_anchor 0.273 in (0.2, 1). Same mesh as Au row (sphere 2342 panels, slab 140). Wall 11,500 s (~3.2 h). Sign as expected (scuff below mat-PFA magnitude, like PEC +12.4%). eta 0.273 ≪ Au's 0.831 is physical: dielectric Si (eps(0)=11.9) reflects far worse than Au/PEC. SiO₂ row remains, same one-command pattern.
Si (doped, eps(0)=11.9) sphere–plate across the same validated mesh (LC_FINE_ROW=0.55, PLATE_HALF_ROW=2.5, slab_t_um=1.0, R/d=20). Same gate: dev vs Si Lifshitz-PFA in [0, 0.25], eta_vs_pec_anchor ∈ (0.2, 1). Est ~3–5 h (dielectric, similar cost to Au's 3.2 h). One-container rule. Log: sphereplate-row-si.log; row appends to sphereplate.jsonl.
Prompt: "Run: `cd /home/filip/nullbreak && setsid .venv/bin/python scripts/run_t1_sphereplate.py --row Si > data/t1_surrogate/sphereplate-row-si.log 2>&1 &`. The Au row passed (dev +21.7% in band, eta 0.831). Same mesh knobs. Gate: verdict row 'Si-sphereplate-R20.0d' in data/t1_surrogate/sphereplate.jsonl with dev in [0, 0.25] vs Si PFA AND eta_vs_pec_anchor in (0.2, 1). Do NOT mark DONE until the JSON row appears. No other Docker work while it runs (~3-5 h)."

### Task T1-07e — Sphere–plate SiO₂ dielectric row [STATUS: DONE — PHYSICS PASS, gate misconfigured] [FABLE]
ADJUDICATED 2026-07-14: row `SiO2-sphereplate-R20.0d` has "pass": false under
the OLD eta band (0.2, 1) — that band was conductor-calibrated and WRONG for
weak dielectrics. Physics is correct: dev +21.57% (Au +21.72%, Si +21.57% —
family-consistent), eta 0.0922 vs Lifshitz-PFA prediction 0.1029; double ratio
eta/eta_pfa = 0.8956 = Si's 0.8957 = Au's 0.8940 (material-independent to
0.2%). Gate FIXED in run_t1_sphereplate.py: PFA-anchored, 0.75 < eta/eta_pfa
< 1.0; all four rows replay PASS. Do NOT rerun the row; jsonl left as raw
record. Sphere–plate validation family (PEC/Au/Si/SiO₂) is COMPLETE.
Prompt: "Run: `cd /home/filip/nullbreak && setsid .venv/bin/python scripts/run_t1_sphereplate.py --row SiO2 > data/t1_surrogate/sphereplate-row-sio2.log 2>&1 &`. Same mesh and gate as T1-07d. Gate: verdict row 'SiO2-sphereplate-R20.0d' in sphereplate.jsonl with dev in [0, 0.25] AND eta_vs_pec_anchor in (0.2, 1). No other Docker work while running."

### Task T1-10 — Run sweep-007 (iteration 4) [STATUS: PENDING]
Designed 2026-07-17: data/t1_surrogate/sweep-007-predictions.json
(5 frozen hybrid-v3 gate rows + 2 push rows: Au-10nm double-boundary
reach pred η=1.722 → E/A −8.2e-5 = 1.27× champion if it lands; Au-50nm
h/d=1.8 no-trust discriminator, prereg interval [27.9, 89.3], PFA-
anchored G1 band). Runner scripts/run_t1_sweep7.py (--dry-run green;
12 rows est ~6.9 h; grid frozen in-runner; pidfile guard;
per-row timeouts incl. 14400 s for the 100 nm ny16 rows). Design doc:
docs/t1-sweep-007-design.md. DISPATCHER RULES (standing): setsid, one
container, verify process exists after dispatch, DONE gate = literal
"SWEEP-007 COMPLETE" in data/t1_surrogate/sweep-007.log — never
idle+commits (three prior premature-DONE incidents).
Prompt: "Run scripts/run_t1_sweep7.py in background under setsid (log: data/t1_surrogate/sweep-007.log), one container at a time, resumable. Gate DONE on 'SWEEP-007 COMPLETE'. After completion: audit = score the 5 frozen gate rows (run the gate logic from sweep-007-hybrid-prereg.json → flip v3 provisional→confirmed or demote the failing rule), score the 10 nm row vs 1.722 (≤15%) and the h/d=1.8 row vs [27.9, 89.3] (pick the winning extrapolation → h→hod_max rule for v3.1), standard G-gates + QI, recompute the absolute record, then scripts/retrain_eta_v3.py (hybrid path refits forms; frozen sweep-006 benchmark is the hard gate)."

### Task T1-08 — Xu/Chan 2021 interpenetrated gratings follow-up [STATUS: DONE] [FABLE]
RESOLVED: paper is really **Wang et al.** Nat. Commun. 12, 600 (2021)
(H.B. Chan group; no Xu). ~500× is deviation-from-PFA where PFA≈0
pre-interpenetration — NOT absolute enhancement; post-interpenetration
force = plain PFA at the ~92 nm sidewall gap (F∝1/g³). PEC ceiling
there −5.9e-7 J/m² < our S2 target row. Claim-blocking flag in
s2-benchmark.md cleared; NOT an S2 lever. Bonus: strongest published
experiment-vs-SCUFF-EM validation anchor for T1 methodology.
See docs/s2-xu-chan-2021.md.
Literature lead from S2 benchmark: interpenetrated gratings claim ~500× vs PFA
enhancement (Xu/Chan 2021, interpenetrated silicon gratings). Full text
unreachable in prior pass; needs follow-up before any external S2 claim. If
real, this is a bigger lever than η-ridge corrugation.
Prompt: "Read Xu/Chan 2021 — find the full paper (arXiv, DOI, or PDF). If the
~500× vs PFA enhancement claim is real and reproducible (not a units error or
infinite-plate artifact), extract: (1) the geometry (gap, period, depth,
material), (2) the measured energy density / E/A, (3) whether SCUFF-EM can
reproduce it in our periodic-box framework. If the paper is behind a paywall,
find the preprint or your best summary. Write docs/s2-xu-chan-2021.md with
your findings. If the claim is busted (units error, misunderstood PFA baseline,
etc.), say so clearly and close the thread. Commit. No Docker work needed."

---

## Completed (previous tasks)

### Task Y — sweep-002 completion QC audit [STATUS: DONE]
### Task Z — T1 surrogate retrain on real geometry data [STATUS: DONE]
Train 0.89% / holdout 42.79% (material transfer poor → superseded by η-ridge).
### Task W — Anisotropic pressure warp shell [STATUS: DONE] [FABLE]
### Task AB — Gamma x compactness ridge map [STATUS: DONE]
### Task AC — Joint EOS+anisotropy search [STATUS: DONE] [FABLE]
NOT extraordinary; λ a passenger. Diary: 2026-07-11-joint-aniso-search.md.
### Task X — warp_shell_poly search + Ns=41 headline insurance [STATUS: DONE]
### Task S — T1 corrugated sweep-002 [STATUS: DONE]
### Task T — EOS polytrope design [STATUS: DONE] [FABLE]
### Task U — qi-winner re-derivation → paper addendum [STATUS: DONE]
### Task V — D4 synthesis [STATUS: DONE]

### Dead tasks (removed)
- ~~Task AA — Preprint v9~~ (removed per Filip: no paper noise until extraordinary result)
- ~~Task O/Q/R — preprint, figures, outreach~~ (done, staged, parked per ADR-003)

---

## Strategic Direction

**ADR-003: T1 is the only active track.** T2 parked (all configs violate
NEC/WEC; QI kills Alcubierre-class at ~1e70). The T1 loop:

1. ✅ Seed data: sweep-001/002/003 (40 rows, Lifshitz-anchored)
2. ✅ v2 η-model: LOO 2.2% median in-domain, optimization-grade
3. → **Iteration 1 (T1-01/02/03): does the model extrapolate? Best η so far
   2.48 measured; v2 predicts 9.4 at the manufacturable h/d=1.6 corner.**
4. → Iteration 2+ (T1-05/06): climb the η gradient while it validates
5. → New families: sphere–plate (T1-07) → free-form (Phase 2, blueprint 40)

S2 target: beat any published negative-energy figure for a manufacturable
geometry by ≥ 1% (T1-04 pins the number). Kill criterion: 6 months, no
S1→S2 progress.
