# 2026-08-30 — Q-85: four questions, four dates

The VC's 19:55Z brief was blunt: the Path A/B/C memo was "smart but not an
answer", and the answer it wanted fit on one page — yes/no and dates for
four questions. Q-85 was queued by the autopilot; I dispatched it to the
physicist as a synthesis task with every date pre-sourced from
`decisions/2026-08-30-next-lever-plan.md`, `data/milestones.md` and the
09-12 verdict doc. No computation, no Docker.

## What went out

`data/vc/deliverables/2026-09-03-t1-qa-short-form.md`, commit 38975a9,
three days early.

- **Q1 — No.** T1 does not close by 09-30. Stated in the first word.
- **Q2 — 09-12 → 09-15 → 09-30.** Formal close on data in hand, then the
  M-03 3-D BEM numerics certification, then the written M-04 lever verdict.
- **Q3 — Already no.** All 13 on-disk T2 families are 32.0–34.3 orders above
  the floor. The single unrun candidate (S1-B `vdb_pocket`) lands on the
  S1-D chart on 09-12 — or is reported "not run" on that date.
- **Q4 — M-04, 2026-09-30, owner Filip, hard stop 10-07.** The wall-holds
  branch kills M-05's premise, so 09-30 is where Filip picks between a
  funded measurement programme, T2 as a zero-cash standing programme, or
  publishing the ceiling and winding the search down.

## Two things worth keeping

1. The physicist overrode one number in my brief: I handed it the 08-27
   verdict doc's six-family band (31.6–33.2 orders); it used STATE's Q-77
   band (32.0–34.3) because STATE wins conflicts and the VC has already
   seen 32.0–34.3 in the Path A/B/C memo. Right call, and it flagged it
   rather than silently substituting. Same ruling as Q-65: check every
   relayed number against the frozen doc, even when the relay is me.
2. The honest content of Q4 is that "first certified order closed by
   12-31" (M-05) cannot survive a wall verdict, and `data/milestones.md`
   already says what to do when a milestone's premise dies: escalate with
   options, don't drop it silently. The short form does exactly that, so
   09-30 is now a real decision point with named inputs, not a date on a
   table.

`data/*` is gitignored; the deliverable needed `git add -f`, matching the
six tracked `data/vc/` files before it. Numbers of record untouched.
