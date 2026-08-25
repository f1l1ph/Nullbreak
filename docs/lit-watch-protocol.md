---
tags: [t1, t2, literature, protocol, p3]
type: protocol
status: active
date: 2026-08-25
source: theorist/2026-08-26-lever-roadmap.md §9 P3 (PURSUE, cheap) · TASK_QUEUE Q-25
---

# Literature-watch protocol (P3) — monthly episodic scan

Standing ~1 h/month scan for the four external signals that could change a
frozen project verdict. First executed 2026-08-25; reports land in
`data/research/agent_reports/coordinator/YYYY-MM-DD-literature-watch.md`.

## Cadence and dispatch

- **Monthly**, on or near the 25th. Next due: **2026-09-25**.
- Recurrence lives in `.claude/TASK_QUEUE.md` (Q-25M, `[STATUS: SCHEDULED]`);
  Mike flips it to PENDING on the due date (Claude Code cron is session-only
  and cannot hold a monthly schedule).
- CPU-only, no Docker. Run the four scans as parallel researcher subagents
  (Sonnet) per the parallelism policy; coordinator synthesizes.

## The four scan areas (from roadmap §9 P3)

1. **Ir optical data** — modern bulk-density Ir ε₂ over 10–25 eV (the one
   missing measurement; the ×1.045 [×0.994, ×1.231] Ir-vs-Au band at 5 nm
   hinges on Windt-vs-Hass there). Also: Feibelman d-parameters for Ir or any
   5d metal (none existed as of the P2 audit, 2026-08-25 — RIG-P2).
2. **Thin-film / small-gap Casimir** — ε(iξ) of 2–4 ML metal films (biggest
   un-modelled one-sided systematic at the 0.7 nm floor); sub-5-nm Casimir
   experiments/theory; tunneling, adhesion, granularity results that could
   move the floor.
3. **QEI results** — any proof/construction changing the Ford–Roman τ⁻⁴
   scaling (roadmap falsifier: would re-open the entire dynamic class);
   worldtube/spacetime-volume QEIs (input to the demand-side analysis);
   quantum-interest refinements.
4. **Warp / soliton literature** — Lentz-2021 reproducibility, new
   positive-energy proposals, Warp Factory follow-ups, energy-requirement
   theorems (roadmap falsifier: a family whose demand triple lands within
   ~12 orders of the N8 supply floor at its own τ).

## Classification rubric (every hit gets exactly one)

- **CLOSED** — consistent with the frozen record; no verdict changes.
- **REOPENS LEVER** — contradicts a CLOSE verdict or trips a roadmap §9
  falsifier. Escalate: name the affected verdict, do not edit frozen docs;
  file a follow-up task for the verdict's owner.
- **MEASUREMENT INPUT** — tightens or shifts an error band (say which
  direction and which number of record it touches).

Rules of evidence: check OA status (arXiv/Unpaywall/OpenAlex) before calling
anything paywalled; give arXiv IDs/DOIs; empty searches are reported
explicitly in a "negative results" section (a verified absence — e.g. "still
no bulk-density Ir ε₂ in 10–25 eV" — is itself a result of record). F1–F4
apply: extraordinary claims (QI-beating constructions, FTL) are classified
skeptically, never relayed as findings.

## Report skeleton

Frontmatter (tags, type: agent-report, date, prior-scan link) · §0 verdict
table (area × outcome) · §1–§4 per-area hits with citations and
classification · §5 negative results · §6 actions triggered (tasks filed,
none if all CLOSED) · F1–F4 statement.
