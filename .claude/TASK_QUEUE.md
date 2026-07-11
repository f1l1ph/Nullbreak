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

### Task W — Pressure-anisotropy shell design [STATUS: DONE] [FABLE]
The EOS result (floor moves 38-42% at Gamma~1.7) identified anisotropy as the
next lever: polytropes are isotropic (P_r = P_t); the BM program's remaining
mechanism headroom plausibly lives in anisotropic stress. CRITICAL constraint
the design MUST enforce: the SOURCE fluid itself must remain a physical,
EC-satisfying matter distribution (check NEC/WEC/DEC on the shell fluid,
not just the total spacetime) — otherwise anisotropy just smuggles exotic
matter into the shell and the result is circular. Anchor: the isotropy limit
must reproduce warp_shell_poly numerically.
Prompt: "Design a pressure-anisotropic generalization of metricGet_PolyWarpShell (e.g. Bowers-Liang-style anisotropy parameter, P_t = P_r*(1 + a*f(r)) or a standard anisotropic-TOV ansatz — verify literature). Requirements: (1) anisotropic TOV solved self-consistently; (2) SOURCE-fluid energy conditions checked and reported at every design point — the shell matter must itself be physical; (3) anchor: a=0 reproduces warp_shell_poly at the Gamma=1.7/rsf=0.8 headline point; (4) the headline experiment: anisotropy sweep at fixed (M, R1, R2, Gamma=1.7) — does the floor move further?; (5) boundary + causality + horizon checks as standing protocol; (6) <=4 CMA-ES params. Container-validate; NO repo edits; orchestrator integrates."

### Task X — warp_shell_poly first search + headline robustness [STATUS: DONE]
Result: intensity best 73.72 (NEC −2.96e40, Γ=1.84 interior optimum,
box-45-clean peak); Ns=41 verdict: 38–42% claim HOLDS (38.2/42.0/38.3%).
Diary: 2026-07-11-task-x-poly-search-ns41.md.
The new 4-param EOS family has never been searched, and the 38-42% headline
rests on Ns=21/25 — add the third resolution before the preprint quotes it.
Prompt: "Run ignition.search on warp_shell_poly (--objective intensity, 40 evals, seed 1) — intensity makes mass/EOS mechanisms visible. Separately: re-evaluate the Gamma=1.7 rsf=0.8 optimum and its const-density reference at Ns=41 (third-resolution insurance on the 38-42% claim). Record results + leaderboard regen. Commit."

### Task Y — sweep-002 completion QC audit [STATUS: PENDING]
When sweep-002 finishes (~35 rows): full gate audit before the data is used.
Prompt: "Audit data/t1_surrogate/sweep-002.jsonl: all 7 QC gates per row (any BUG/QC_FLAG rows -> investigate + document); eta-vs-PFA physics review across the grid (eta must be sub-PFA, >1, PFA-approaching at lambda/d=4); width-probe (G6) convergence check; commit data + docs/t1-sweep-002.md summary in the sweep-001 style (incl. honest incident ledger if any gates fired)."

### Task Z — T1 surrogate retrain on real geometry data [STATUS: PENDING]
Gated script exists (scripts/retrain_surrogate.py, refuses <20 clean corrugated
rows). The deliverable is the HOLDOUT number — the project's first honest
generalization measurement (material-transfer split per blueprint 40).
Prompt: "After Task Y: run scripts/retrain_surrogate.py. Report train vs HOLDOUT (Si+SiO2 corrugated) median relative error separately — the holdout number is the one that matters and gets recorded even if it is bad. Update blueprints/40_surrogate.md status + STATE. Commit."

### Task AA — Preprint v9: EOS result + qi addendum integration [STATUS: PENDING] [FABLE]
The paper predates the two-gap-attack results. Fold in: the EOS floor-mobility
result (38-42%, reframing D3's saturation as the acausal idealization's
property — this strengthens the C4/BM-mechanism section), the qi addendum
(attempted -> withdrawn -> exploit #4, extends the falsifiability inventory),
and a Gamma-curve panel on fig3. Also update the Bobrick outreach draft with
one "since the draft" sentence on the EOS result.
Prompt: "Update docs/preprint/paper.md to v9: integrate the EOS floor-mobility result into the BM-mechanism section (source: diary/2026-07-11-eos-floor.md — use its numbers verbatim, keep all caveats incl. Gamma<1.5 FD-limit and the not-a-global-equilibrium note), fold docs/preprint/addendum-qi.md into the paper as the qi subsection + falsifiability entry, add the NEC-vs-Gamma panel to fig3 (data: physicist tables in the diary), and add one factual sentence to docs/outreach/email-bobrick.md. NO new claims beyond the diary numbers. Orchestrator reviews + commits."

### Task AB — Gamma x compactness 2D map [STATUS: PENDING]
The optimum Gamma tracks compactness (physicist observation, 2 points). Map
the ridge properly — it characterizes the EOS-optimal shell and feeds both
the paper and the anisotropy design.
Prompt: "Sweep warp_shell_poly on a Gamma x rsf grid (Gamma in {1.6,1.7,1.9,2.2,3}, rsf in {0.35,0.5,0.65,0.8,0.88} at fixed R1=6, Rthick=5): ~25 evals at Ns=21 (~30 min). Record NEC_min + neg_E per point; identify the optimal-Gamma ridge vs compactness; check 2-3 ridge points at Ns=25 for stability. Write data + a short analysis to docs/. Commit."


### Task S — T1 corrugated sweep-002 [STATUS: DONE]
35-row SCUFF-EM sweep over (λ/d ∈ [0.25,4], h/d ∈ [0.1,1.0]), resumable from row 3
(2 rows done before kill). Running in background shell alongside EOS design.

### Task T — EOS polytrope design [STATUS: DONE] [FABLE]
D3: constant-density TOV saturates at −6.2e40. Does polytropic EOS
(P = K ρ^γ) move that floor? **YES: 38-42% below constant density at Γ=1.7.**
Both peak and total negative energy improve together — no trade-off.

### Task U — qi-winner re-derivation → paper addendum [STATUS: DONE]
D2 winners were proxy-based. Re-derive actual Ford-Roman QI numbers
for the qi-optimized geometries. **Done (withdrawal: the "~4 orders" was a grid-floor artifact).
Documented as objective-exploit #4 in docs/preprint/addendum-qi.md.**

### Task V — D4 synthesis [STATUS: DONE]
Compile ADR-003 three-gap attack results (D1, D2, D3, EOS, QI) into
docs/adr-003-synthesis.md. **Done — living document. Route (i) produced a bound (D3), route (ii) produced a documented failure mode (D2), route (iii) found the floor moves (EOS).**

### Task O — Full preprint under option (b) framing [STATUS: DONE] [FABLE]
Write the full NULLBREAK preprint (methods + mechanism + QI as the core claims,
S3 as a cautionary case study). Build on the v8 downgrade. Produce a real,
submission-ready preprint for arXiv (or as close as possible).
Prompt: "@nullbreak-physicist Write the full NULLBREAK preprint under option (b) framing: C1 (pipeline), C2 (measure dependence), C4 (Bobrick-Martire mechanism), C5 (QI Ford-Roman bound) as the core citable claims. C3 (S3) told as a candidate trend and cautionary case study — five verification gates passed while magnitude was still wrong, domain falsifier caught it. Build on docs/niac-draft.md and docs/qi-analysis.md. Use arXiv-style. Write to docs/preprint/paper.md. Generate figure scripts for each result. Commit."

### Task P — Warp Factory upstream PRs [STATUS: DONE]
Clean up the metricGet_ModifiedTime bug documentation (3 bugs in family comments)
into proper upstream issues/PRs for the WF repository.
Prompt: "Review ignition/metrics/families.py for the 3 bugs documented in metricGet_ModifiedTime comments. Write clear, minimal bug reports as docs/upstream/wf-bugs.md with reproduction steps, expected vs actual output, and proposed fixes. Do NOT push to WF repo — just the docs. Commit."

### Task Q — Paper figures [STATUS: DONE]
Generate the visualization figures for the preprint.
Prompt: "Generate 5 paper figures to match the C1-C5 structure. Write Python scripts under docs/preprint/figures/ that read from data/t2_search/ and produce publication-quality SVGs. 1: Pipeline diagram (state machine), 2: Continuum extrapolation with CIs, 3: QI bound vs actual violation (log-scale), 4: Family leaderboard heatmap, 5: BM mechanism illustration. Each script self-contained, outputs SVG. Commit."

### Task R — Co-author outreach prep [STATUS: DONE] [FABLE]
Draft tailored outreach emails for potential co-authors.
Prompt: "@nullbreak-physicist Based on the preprint in docs/preprint/paper.md, draft outreach emails for potential co-authors: (1) Bobrick at LSI — mechanism paper synergy, (2) Lentz — potential Lentz family follow-up, (3) Helmerich — Warp Factory collaboration. Each email ~300 words, professional, include the preprint abstract, explain why collaboration is mutually beneficial. Write to docs/outreach/email-bobrick.md, docs/outreach/email-lentz.md, docs/outreach/email-helmerich.md. Do NOT send. Commit."

---

## Completed (previous tasks)

### Task A — lentz_smoothed budget increase [STATUS: DONE]
### Task B — smooth.m shim → native TOV WarpShell [STATUS: DONE]
### Task C — Dual-objective leaderboard regen [STATUS: DONE]
### Task D — T1 surrogate data collection [STATUS: DONE]
### Task E — Ns=41 third resolution S3 [STATUS: DONE]
### Task F — Bobrick-Martire subluminal family [STATUS: DONE]
### Task G — Natário warp family [STATUS: DONE]
### Task H — Ford-Roman QI check on S3 winners [STATUS: DONE] [FABLE]
### Task I — Grid-offset-averaged continuum sweep [STATUS: DONE]
### Task J — JAX surrogate scaffolding [STATUS: DONE]
### Task K — 150-eval deep run on lentz_smoothed champion [STATUS: DONE]
### Task L — Braneworld-inspired metric family [STATUS: DONE] [FABLE]
### Task M — NIAC/LSI application draft [STATUS: DONE] [FABLE]
### Task N — Box-45 program (re-search + offset continuum) [STATUS: DONE]

---

## Strategic Direction

When the active queue runs empty, generate the next batch from this ladder:

**Phase 5 (current): Paper + grants**
- [x] Full preprint under option (b): C1/C2/C4/C5 core, C3 as case study
- [x] Warp Factory upstream bug reports
- [x] Paper figures (5 publication-quality SVGs)
- [x] Co-author outreach (Bobrick, Lentz, Helmerich)
- [x] NIAC/LSI application (refreshed from preprint)

**Phase 6: Post-paper — two-gap attack (ADR-003)**
- [x] D1 — QI-violation-factor objective
- [x] D2 — QI-weighted searches (withdrawn: grid-floor artifact; documented as exploit #4)
- [x] D3 — TOV compactness mapping (saturation found)
- [x] D4 — synthesis + paper addendum

**Phase 8 (next): anisotropy + generalization**
- [ ] Task W anisotropic shell -> if floor moves again: joint EOS+anisotropy+shift search
- [ ] Surrogate holdout verdict -> sweep-003 (sphere-plate) if material transfer fails
- [ ] Paper v9 -> updated outreach -> Filip fires ADR-002 sequence

**Phase 7: S2 push + engineering**
- [x] T1 SCUFF-EM corrugated/patterned geometry sweep (sweep-002: 6/35 rows done, resumable)
- [ ] T1 JAX surrogate training on real SCUFF-EM data
- [x] EOS parameterization in Warp Factory (polytropic TOV: floor moves 38-42%)
- [x] WF Octave compat layer upstream PR
- [x] D1-D3 paper addendum append to preprint