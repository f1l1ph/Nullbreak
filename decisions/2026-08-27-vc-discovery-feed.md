---
date: 2026-08-27
type: decision
status: active
supersedes: null
---

# 2026-08-27 — VC loop is deadlines-only; discovery feed decoupled

## Context
Filip (2026-08-27): the team only "moves by the VC's deadlines" — the
pipeline produces verification/accountability/one-pager work, not new
physics. Root cause found in the dispatch loop:

1. `nullbreak_queue_refill.sh` skipped LLM task-generation whenever
   `PENDING >= 2` (and no new VC commands). The VC feed (vc_press →
   data/vc/commands → refiller) kept PENDING >= 2 with deadline tasks,
   so the physics-generation step **never fired**. Queue = 100% VC work.
2. `nullbreak_autopilot.sh` prepended `[VC PRESSURE]` + `[DEADLINE BOARD]`
   to EVERY dispatch, including FABLE physics bets — framing every
   science task as investor pressure.

## Decision
1. **Physics-bet floor** (refiller): count FABLE-tagged tasks in flight
   (PENDING|DISPATCHED). Refill whenever that floor is < 2, regardless
   of how many VC-command tasks are pending. VC can never crowd out
   discovery again.
2. **Generation mandate** (refiller prompt): every run MUST include at
   least one (b)-type NEW hypothesis (drop-one-assumption + falsifier).
   If only one task can be added, it is a hypothesis, not a VC conversion.
3. **Clean physics dispatches** (autopilot): FABLE tasks get the bare
   scientific prompt — no VC-pressure / deadline-board preamble. Pressure
   remains on non-FABLE accountability/document tasks, where it belongs.
   Task-internal deadlines (e.g. M-03 09-15) still ship inside the Prompt.
4. VC persona (`agents/vc/CLAUDE.md`) updated to match: briefs prepend
   to accountability dispatches only; VC holds the team to its OWN
   deliverables, does not steer physics.

## Rationale
VC = deadlines, never physics (standing firewall). Deadlines are how the
team is held accountable for the bets it already chose — they are not the
source of bets. Discovery needs a continuous, VC-independent feedstock,
which is the refiller's (b)-type generation with a hard floor.

## Verification
- `bash -n` both scripts: OK.
- Gate simulation: `no_fable_no_cmd` → REFILL (was SKIP = the bug);
  `fable_1_no_cmd` → REFILL; `fable_2_no_cmd` → SKIP; `vc_cmd+full`
  → REFILL. All four intended.
- `q_has_tag` against real queue: Q-39 (physics) → true → clean path.

## Consequences
- Queue will now always carry >= 2 physics bets even under VC load.
- FABLE dispatches no longer carry pressure framing; accountability
  tasks unchanged.
- Refiller model remains `haiku` (cost). Hypothesis QUALITY is the next
  bottleneck — upgrade to a stronger model (or a dedicated theorist
  cron) is an open option, not done here.
