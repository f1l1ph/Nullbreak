---
date: 2026-08-28
task: Q-49
verdict: early dispatch declined, rescheduled 2026-09-06→09-12
---

# Q-49 early dispatch declined (Q-46 precedent)

Q-49 (P1-demand component alignment, T2-vs-Casimir pressure deficit) was
dispatched to the main session on 2026-08-28 — 8 days before its one new
input exists. The prompt itself says "After S1-B container results land
(expected 2026-09-05)"; S1-B runs 08-28→09-05 per the Q-29 frozen schedule,
and `data/t2_search/demand/vdb_pocket/` does not exist (verified: no live
pidfiles, no running containers as of this session).

Everything in the brief that is runnable today is already on the frozen
record in Q-18 (`theorist/2026-08-27-t2-demand-side.md`): the supply-side
ρ̄/p_z/p_∥ tables at 0.7/1.0/2.5/5.0 nm for the flat Ir pair and the N8
stack (η = 2.05–2.48), and the component-alignment verdict for every
on-disk T2 family — best-aligned accounting (ρ+p_z vs each family's own
NEC demand) WIDENS the gap ~0.5 orders (33.2 → 33.7; nearest family 31.6).
Running Q-49 now would re-derive Q-18 minus vdb_pocket and produce a report
dated 2026-09-12 falsely claiming to close a window that has not occurred —
the exact failure mode the Q-46 ruling (commit 2a23659) declined.

Queue entry updated to SCHEDULED with five prompt-drift corrections for the
dispatcher (non-existent "roadmap §8.3–4" → §8(a) L467–523; reuse Q-18's
gap ladder; 31.6–33.2 of record; Q-38's finite-T-U rule at µm pocket gaps;
Q-42 boundary-localization + the Q-47 logger-fix dependency for B3 fields).

Commit note: TASK_QUEUE.md carried an uncommitted additive block from
concurrent sessions (Q-48 PENDING→DONE flip — accurate, matches committed
audit cc49bcc — plus the new Q-49/Q-50/Q-51 entries). Diff reviewed line by
line, purely additive, no silent deletions; committed together with this
ruling rather than left dangling.

No physics computed, no files under data/ touched. F1–F4 clean (scheduling
only).
