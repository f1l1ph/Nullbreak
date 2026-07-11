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

### Task S — T1 corrugated sweep-002 [STATUS: DISPATCHED]
35-row SCUFF-EM sweep over (λ/d ∈ [0.25,4], h/d ∈ [0.1,1.0]), resumable from row 3
(2 rows done before kill). Running in background shell alongside EOS design.

### Task T — EOS polytrope design [STATUS: DISPATCHED] [FABLE]
D3: constant-density TOV saturates at −6.2e40. Does polytropic EOS
(P = K ρ^γ) move that floor? @nullbreak-physicist (Fable 5) dispatched.

### Task U — qi-winner re-derivation → paper addendum [STATUS: PENDING]
D2 winners were proxy-based. Re-derive actual Ford-Roman QI numbers
for the qi-optimized geometries. Addendum for preprint.

### Task V — D4 synthesis [STATUS: PENDING]
Compile ADR-003 two-gap attack results (D1, D2, D3, EOS, QI) into
docs/adr-003-synthesis.md.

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
- [ ] Full preprint under option (b): C1/C2/C4/C5 core, C3 as case study
- [ ] Warp Factory upstream bug reports
- [ ] Paper figures (5 publication-quality SVGs)
- [ ] Co-author outreach (Bobrick, Lentz, Helmerich)
- [ ] NIAC/LSI application (refreshed from preprint)

**Phase 6: Post-paper — two-gap attack (ADR-003)**
- [x] D1 — QI-violation-factor objective
- [ ] D2 — QI-weighted searches
- [x] D3 — TOV compactness mapping (saturation found)
- [ ] D4 — synthesis + paper addendum

**Phase 7: S2 push + engineering**
- [ ] T1 SCUFF-EM corrugated/patterned geometry sweep
- [ ] T1 JAX surrogate training on real SCUFF-EM data
- [ ] EOS parameterization in Warp Factory (polytropic TOV)
- [ ] WF Octave compat layer upstream PR
- [ ] D1-D3 paper addendum append to preprint