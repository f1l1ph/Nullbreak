# 2026-07-14 cron: Queue fix + status report

The autopilot script reported "ALL TASKS COMPLETE — queue empty" but that
was incorrect. Three issues found and fixed:

1. **T1-07c (Au sphere–plate row)** marked `[STATUS: DONE]` prematurely.
   Process still running (scuff-cas3D Xi 3/8 as of ~05:00Z, ~3 h wall,
   est 2–3 h remaining). Corrected to `[STATUS: DISPATCHED]` with note.

2. **T1-09 (sweep-006 audit)** had non-standard status key
   `[STATUS: RUN-DONE, AUDIT PENDING]` that the autopilot's regex didn't
   match (`[STATUS: PENDING]` or `[STATUS: DISPATCHED]` only). Replaced
   with clean `T1-09a` task at `[STATUS: PENDING]` — pure Python, no
   Docker contention with T1-07c.

3. **STATE.md** date tag yaml was misformatted (leading pipe chars from
   a prior edit). Fixed.

**Live process:** scuff-cas3D on `naughty_lamport` (Au sphere–plate at
d=1 µm, R/d=20, 2482 panels, 7446 unknowns). Scuff-cas3D.log shows
Xi point 3/8 (ω=1.423 rad/s ?scuff) assembling T1 BEM matrix block.
Mem usage 1212 MB, CPU 179%. Normal progression.

**Next cron run** should dispatch T1-09a to Claude Code for scoring.