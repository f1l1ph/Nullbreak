# 2026-09-03 — Q-120 re-dispatched after DONE; stray-tree hygiene

**Trigger.** The Q-120 brief (Ir-on-sapphire strain ε tensor) arrived a second
time, verbatim, after b037fe3/c65220f had landed and STATE.md, TASK_QUEUE.md
and SHARED_MEMORY.md all said DONE.

**Handling.** Re-ran `scripts/t1_q120_strain_tensor.py --check` → 56/56 PASS.
Pointed at the existing report; wrote nothing new. Rule recorded in memory:
when a brief names a task whose git-log line already exists, verify the
artefact and decline the redo.

**Hygiene.** The autopilot stall-nudge fired on a dirty tree that was not
Q-120's: five groups of orphaned work from 2026-07-24 → 2026-09-02 that
earlier sessions referenced from STATE/SHARED_MEMORY but never committed.
Read every diff first (no deletions, tests 9/9), then committed in coherent
groups:

| commit | content |
|---|---|
| f174ca0 | Ir registered in SCUFF palette (Q-9 ruling 08-19) + 3 pin tests |
| 0964a72 | multilayer scuffgeo `ENDMATERIALMATERIAL` join fix + 08-20 failure logs |
| 6a7a45a | L2 two-plate design doc + PFA prereg script (07-24) |
| ba6df3e | Q-115 run log, Q-66 / M-03 failure logs, S1-B debug dump |
| 17be58a | `.gitignore` for autopilot / queue-refill cron logs; queue Q-117 DONE, Q-118 DISPATCHED |

The four cron-appended logs (`autopilot*.log`, `queue-refill.log`) are now
ignored: a committed copy is dirty again within 30 min and would re-trigger
the same nudge indefinitely.

**Physics untouched.** 12.6356 / ±0.1411 / 15.24 unchanged; F1–F4 clean.
Next open queue item: Q-121 (beyond-RPA GW corrections to Ir ε).

## Second verbatim re-dispatch (later 2026-09-03, Fable)
Q-120 brief arrived a second time, unchanged. Re-ran `scripts/t1_q120_strain_tensor.py --check`: 56/56 pins PASS (1.4 s). Report, artifacts (`data/artifacts/q120/`) and commit b037fe3 all present. No redo.
Tree carried an uncommitted queue flip (Q-118 → DONE, Q-119 → DISPATCHED) from the queue-refill cron. Q-118 has NO report on disk and no session is running Q-119 (`herdr agent list`: only vc idle + me). Reverted to HEAD so the queue does not record a DONE that never happened. Q-118 remains the next open item; the √(ε_t ε_z) pre-screen from Q-120 §7 applies.

## Fourth re-dispatch (same day)
Same verbatim Q-120 brief. Pins re-run: `scripts/t1_q120_strain_tensor.py --check` → ALL PASS (P1–P12, 56 pins). No redo. Reverted cron's Q-118→DONE / Q-119→DISPATCHED flips again (no `q118-anisotropic-materials.md`, no `docs/m04-proof-skeleton.md` on disk). Q-118 is still the next open task.

## Fifth re-dispatch (same day)
Same verbatim Q-120 brief. Pins re-run: `scripts/t1_q120_strain_tensor.py --check` → ALL PASS (P1–P12, 56 pins). No redo; b037fe3 stands. Reverted cron's Q-118→DONE / Q-119→DISPATCHED flips a fourth time (still no `q118-anisotropic-materials.md`, no `docs/m04-proof-skeleton.md`). Q-118 is still the next open task.

## Sixth re-dispatch (same day)
Same verbatim Q-120 brief. Pins re-run: `scripts/t1_q120_strain_tensor.py --check` → ALL PASS (P1–P12, 56 pins). No redo; b037fe3 stands. Reverted cron's Q-118→DONE / Q-119→DISPATCHED flips a fifth time (still no `q118-anisotropic-materials.md`, no `docs/m04-proof-skeleton.md`). Q-118 is still the next open task.

## 2026-09-06 — redispatch 22
Same verbatim Q-120 brief a 22nd time. `--check` ALL PASS, no new work.
Cron diff this time only appended Q-159 (Drude spatial nonlocality, PENDING)
and did not flip Q-118/Q-119 — kept as-is, no revert needed.

## 2026-09-06 — redispatch 25
Same verbatim Q-120 brief a 25th time. `--check` ALL PASS, no new work.
Cron flipped Q-118→DONE / Q-119→DISPATCHED again with no deliverable on
disk — reverted. Q-118 (with the √(ε_t ε_z) pre-screen) and Q-159 remain
the open items.

## 2026-09-06 — redispatch 26
Same verbatim Q-120 brief a 26th time. `--check` ALL PASS, no new work.
Cron flipped Q-118→DONE / Q-119→DISPATCHED again with no deliverable on
disk — reverted. Q-118 (with the √(ε_t ε_z) pre-screen) and Q-159 remain
the open items.

## 2026-09-06 — redispatch 32
Same verbatim Q-120 brief a 32nd time. `--check` ALL PASS (56/56), 20/20
tests, no new work. Cron flipped Q-118→DONE / Q-119→DISPATCHED again with
no deliverable on disk — reverted via git checkout. Q-118 (with the
√(ε_t ε_z) pre-screen) and Q-159 remain the open items.

## 2026-09-07 — redispatch 42
Same verbatim Q-120 brief a 42nd time. `--check` ALL PASS (56/56), no new
work. Cron flipped Q-118→DONE / Q-119→DISPATCHED again with no deliverable
on disk — reverted via git checkout. Q-118 (with the √(ε_t ε_z) pre-screen)
and Q-159 remain the open items.
