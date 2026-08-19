---
tags: [diary, t1, ci, q-10, nonlocal-floor]
date: 2026-08-19
---

# 2026-08-19 — Q-10: nonlocal-floor --check wired into standing CI

Closed the Q-4/Q-7 follow-up: the validated-but-unwired
`scripts/t1_nonlocal_floor.py --check` gate now runs on every fast-suite
invocation. CPU-only, no Docker, ~10 min.

**Brief verification first (standing practice).** The dispatch cites
tunneling-floor report §5.4, but that item is the *`--tunneling`
internal asserts* — which the report itself notes are already pinned by
the fast tests. The `--check` gate is the N3 nonlocal-floor
deliverable, flagged "standing-CI candidate" in STATE.md. Intent
consistent (make the standing CI run the gate); executed on that
reading.

**CI entry point.** No `docs/CI`, no `.github/workflows`, no Makefile.
The standing CI in this repo IS the pytest fast suite
(`pytest foundry/tests/ surrogate/tests/ ignition/tests/ -m "not slow"`,
per `/test-all` + SHARED_MEMORY). Same place the envelope-review F5
recommendation pointed ("flagged for whoever next touches the foundry
test config").

**The wiring.** `test_check_gate_exits_zero` appended to
`foundry/tests/test_nonlocal_lifshitz.py`: runs the real CLI
(`sys.executable scripts/t1_nonlocal_floor.py --check`) via subprocess
and asserts exit 0, printing stdout/stderr on failure. Subprocess, not
in-process import, deliberately — it exercises the exact command the
reports document, including the exit-code plumbing, so a regression in
the committed ±0.1 nm systematic JSON, the SRM closed form, or the gate
logic itself fails CI the same way it would fail a human running it.

**Cost.** The gate measures 1.4 s here (STATE's "~30 s" was
conservative), so it stays unmarked (fast), not `slow`.

**Verified.** Gate run standalone: all self-checks + validation gate
PASS (band [0.9211, 1.0891] matches committed JSON; SRM shift
+0.0643 nm/surface inside [0, 0.1]). File: 8 passed. Full fast suite:
**259 passed, 21 deselected**. Commit `e55f01d` (test file only).

**Concurrent-session hygiene.** Q-9's session left
STATE.md/TASK_QUEUE.md/diary/_index.md/AGENTS.md and its Ir code edits
uncommitted in the working tree — inspected the diffs (all additive,
status-only on the shared files), edited my own lines (Q-10 → DONE,
STATE header note, index line), and committed ONLY files I solely own
(this diary + the test file). The shared-file edits ride along
uncommitted for whichever session/Mike does the next housekeeping
commit, to avoid racing an in-flight session.
