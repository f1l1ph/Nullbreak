---
tags: [vc, t2, s1b, vdb, schedule, prereg, m-04]
type: vc-deliverable
date: 2026-08-31
due: 2026-09-05
task: Q-96
command: data/vc/commands/2026-08-30T13:51Z.md
sources: STATE.md (Q-29, Q-27, Q-77, Q-85, Q-86, next-lever-plan header) ·
         docs/s1-vdb-design.md ·
         docs/s1-b-p2-split-shell-contingency.md ·
         data/research/agent_reports/coordinator/2026-08-29-s1b-success-thresholds.md ·
         .claude/TASK_QUEUE.md (Task S1-B, Q-29 frozen schedule) ·
         decisions/2026-08-30-next-lever-plan.md · data/milestones.md
status: delivered early (2026-08-31); synthesis only — no computation, no container touched
---

# S1-B metric search — families, budget, win condition, and what happens if it says no

**Read this first.** S1-B is no longer carried as a lever. On 2026-08-30 it was
formally **demoted from lever to last-input measurement** [STATE.md, next-lever-plan
header]. It runs to completion because a bound with a hole in it is not a bound —
not because anyone expects it to move the arithmetic. Its own pre-registration puts
the probability of a mission-relevant result at **about zero**. Nothing below should
be read as a pitch.

## 1. The three metric families

All three are variants of the same 1999 Van Den Broeck idea: hide a large payload
bay behind a tiny exterior surface, so the warp wall only has to wrap the small
outside, not the big inside. The bay is bought with a "neck" — a thin transition
shell — and the whole question is whether the neck costs less than the wall it saves.

1. **`vdb_pocket`** — the searched family, implemented and in the repo since
   2026-07-19. One grid, five knobs: bubble radius, wall sharpness, pocket
   amplitude (up to 9), pocket radius as a fraction of the bubble, and neck
   sharpness. Setting the pocket amplitude to zero collapses it exactly onto plain
   Alcubierre, which is what makes it checkable. This is the family that phases
   B1–B3 search.
2. **`vdb_neck_shell`** — neck only, no wall, on its own small grid, with the pocket
   amplitude allowed up to 200 instead of 9. Pre-registered but **not yet written**;
   it exists only if the split-shell contingency triggers.
3. **`vdb_wall_shell`** — wall only, no pocket: plain Alcubierre on its own grid.
   Same status as (2).

Families 2 and 3 are the halves of the **split-shell protocol**. The Van Den Broeck
geometry is two curved shells separated by exactly flat space, so in the continuum
the total energy is exactly the sum of the two shells — each can be measured on its
own grid at its own size, then combined by an exact scaling law. That is the only
route on this hardware to large size separations; a single uniform grid caps the
demonstrable pocket at roughly one order of magnitude, against Van Den Broeck's
paper claim of about thirty. The split-shell pilot fires **only** if the main search
measures a pocket benefit of 0.1 orders or less, and it is pre-registered for
dispatch no earlier than 2026-09-06.

## 2. Budget and wall-clock — re-baselined, and where the plan is thin

Frozen Q-29 schedule (committed 2026-08-26), phases and hours as booked:

| Phase | Window | Work | Container hours |
|---|---|---|---|
| B1 | 08-28 | 4 slow anchors (correctness) | 0.5–2 |
| B2 | 08-28 | pilot: 60-eval search + 60-eval paired baseline | 4–7 |
| B3 | 08-29→09-01 | main curve, about 420 evaluations | 14–24 |
| B4 | 09-02→09-05 | falsifier ladders, split-shell runs, consistency check | 9–15 |
| **Total** | 08-28→09-05 | ~545 search evaluations + gate runs | **28–48** |

Daily slices capped at 9 hours, one container at a time, resumable per phase. Zero
incremental cash — owned hardware.

**Verification against the brief.** The brief's "28–48 container-h" is **correct** and
is the frozen number of record. The brief's "2.0–3.5 min/eval wall **from Q-27
actuals**" is **half right**: 2.0–3.5 minutes per evaluation is the frozen planning
number, but it is a Q-29 planning figure, not a Q-27 actual. Q-27's actual is a
single number, about **146 seconds per evaluation including timeouts**; the earlier
campaign measured about 90 seconds. Attributing a range to "Q-27 actuals" overstates
how measured it is.

**One discrepancy inside the frozen record, flagged rather than smoothed over.** The
frozen basis line derives 2.0–3.5 min/eval as "measured 1.5–2.5 min × about 2.3 for
the heavier S1 template". That multiplication does not produce 2.0–3.5; it produces
roughly 3.5–5.8. The booked phase hours use the lower band. If the 2.3 template
factor is taken at face value, B1–B4 is closer to **48–83 container-hours than
28–48**. Precedent points the same way: Q-27 estimated 2.5–3 hours and ran 8.1,
because evaluations near a physical boundary time out. **28–48 hours stands as the
number of record; treat it as the optimistic end.** No frozen number was edited.

**Schedule reality, stated plainly.** S1-B was committed for 2026-08-28 → 09-05. As
of 2026-08-30 it **had not started** — container idle, no live run, and the output
directory still does not exist on disk (re-verified today, 2026-08-31). Four days of
a nine-day window are gone with zero hours burned. At 9-hour slices, the low budget
end still fits before 09-05; the high end does not. The only thing currently holding
the frozen allocation is that the other container job, M-03, is barred from starting
before 09-06. Buffer is 09-09 and a two-times overrun lands about 09-16 — but
**2026-09-12 does not move**: it is reported on data in hand and labelled "not run"
if the container is incomplete, which is a labelled result, not a slip.

## 3. What counts as a win — and the ceiling on it

The falsifiable quantity is the **paired pocket lever**: the negative energy the
pocket design needs divided by what plain Alcubierre needs at the identical transport
spec, same grid, same seed budget, expressed in orders of magnitude. Pre-registered
thresholds:

- **Method win** — lever at or below 0.25 (a factor of four or better) at one or
  more payload volumes; pre-registered as unlikely, because the neck is priced at
  2.3–2.6 orders *worse* than the wall it replaces at metre scale.
- **Secondary method wins** — a demand-curve slope break of at least 0.15 with a
  confidence interval excluding zero; and the split-shell sum reproducing the single
  grid total within 10 percent.
- **Mission-relevant win** — the demand-to-supply ratio dropping below **15.00
  orders**. Pre-registered probability **about zero**.

**Grading is gated, not free.** A curve point is only a measurement if it passes
**F2** (re-run on a 1.5× larger box at matched cell size, integrated energy within
10 percent — the domain-clipping guard), **F3** (resolution ladder, sixteen more
cells per side, within 10 percent separately on the neck and on the wall, so a global
pass cannot hide neck aliasing cancelling wall drift), and **F6** (payload-collapse
guard: the payload volume is measured on the grid, never from a formula, so an
under-resolved pocket fails the volume constraint instead of silently "winning").
Fewer than three of eight points surviving means the campaign yields a method note,
not a demand curve. A separate confound guard applies: the expected
pocket-collapses-to-nothing outcome only counts as physics if reproduced at the
higher grid resolution, which costs more container time than is booked.

**The ceiling, pre-registered.** Demand sits **31.28 to 31.69 orders above the
certified supply floor** across the payload-volume ladder (admissible envelope 30.62
to 31.72), flat to about a fifth of an order. The single-grid mechanism can
demonstrate about one order. The split-shell arithmetic caps the lever at roughly 0.5
orders at the searched pocket amplitude and about 1.15 orders at the extended one.
And the family's exact scaling law works against the mission: one order saved on
total energy costs two orders on density, which is the quantity that actually binds.

**Honest summary: this is a measurement that closes a hole in the bound, not an
expected win.** Success cases 1–3 are publishable method results that do not move the
roadmap. Only the mission-relevant case would, and it is pre-registered as
expected-not-to-fire.

**Firewall.** Every macroscopic warp configuration violates the Ford–Roman quantum
inequality by roughly seventy orders; that is expected, it is reported as such, and
it is not a result. The stop conditions are the other direction: **if any run reports
quantum-inequality *compliance* at metre scale, or a demand-to-supply ratio below
15.00, work stops immediately, no result is claimed or relayed, and it is escalated
to Filip within 24 hours as a suspected bug** — with four independent clearances
required before it counts as anything. Nothing here extracts vacuum energy, produces
thrust, or asserts a violated inequality as a discovery, and no capability date is
stated or implied.

## 4. If 2026-09-12 lands "no lever found"

Nothing new is invented; the branch is already committed.

- **2026-09-06 → 09-15** — M-03, the three-dimensional solver certification of the
  supply floor (backstop 09-16). This checks numerics, not physics; it cannot produce
  headroom.
- **2026-09-12** — S1-B report plus the supply-versus-demand crossing chart, on data
  in hand, labelled. This is the yes-or-no date and it does not move.
- **2026-09-30** — M-04, the **written lever verdict**: a signed document stating
  whether a new physics lever exists, with the bound, the error bar, and the
  falsifiers. Owner: Filip.
- **Then Filip picks one of three**, on the expected "wall holds" branch: **(i)**
  fund the measurement programme toward the 2027 demonstrator spec, which requires
  external cash and hiring; **(ii)** run the metric-search track as a standing
  programme at zero incremental cash; **(iii)** publish the certified ceiling as a
  negative result and wind down active search.
- **Hard stop 2026-10-07** — if the inputs slip, the call is taken there on whatever
  is in hand.

The pre-registered fallback if the search yields nothing is explicitly **the bound
itself**: a two-sided, quantitative closure — supply capped, demand measured about 31
orders above it, and the first supply-versus-demand crossing chart of its kind. That
is a real deliverable, and it is what the project owes if the physics says no.

---

*Provenance / corrections.* Path correction: the pre-registration and falsifier
ladder cited in the tasking as `coordinator/2026-08-29-s1b-success-thresholds.md`
resolves only under its full path,
`data/research/agent_reports/coordinator/2026-08-29-s1b-success-thresholds.md`.
Two further corrections are recorded in §2 (per-evaluation figure mis-attributed to
Q-27; the frozen 1.5–2.5 × 2.3 derivation does not reproduce the booked band) and one
in §1 (of the "three metric families", one is implemented and searched, two are
pre-registered conditional halves of a contingency protocol that has not been
written). The tasking's firewall clause, read literally, would make every S1-B run a
bug; per the frozen record the trip condition is a *compliance* report, restated in
§3. Synthesis only — no solver run, no new number; every figure traces to a cited
frozen file. Frozen values 12.6356 / ±0.1411 / 15.24 / the certified supply density
are untouched.
