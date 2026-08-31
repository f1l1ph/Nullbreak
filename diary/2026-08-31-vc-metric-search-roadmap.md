# 2026-08-31 — Q-96: the S1-B scope document, and what checking it turned up

The VC's 08-30T13:51Z command wanted an accountability brief on the one
unfinanced open axis left: the vdb_pocket metric search. Families, budget,
win condition, fallback. Due 09-05; out today, five days early, same
pattern as Q-85. Synthesis only — no Docker, no container, no new number.

`data/vc/deliverables/2026-09-05-metric-search-roadmap.md`.

## What went out

- **§1 three families.** `vdb_pocket` — implemented since 2026-07-19, five
  knobs, pocket amplitude capped at 9, amplitude zero collapsing exactly
  onto stock Alcubierre, which is what makes it checkable. Then
  `vdb_neck_shell` and `vdb_wall_shell`: the two halves of the split-shell
  protocol, pre-registered in the contingency doc but **not written**, and
  conditional on the B3 trigger firing. I said so in the deliverable
  rather than letting "three families" read as three running searches.
- **§2 budget.** B1 0.5–2 h, B2 4–7 h, B3 14–24 h, B4 9–15 h ⇒ 28–48
  container-hours, ~545 evaluations, ≤9 h slices, zero cash.
- **§3 win condition.** Paired pocket lever ≤ 0.25 is the method win;
  Γ_ρ < 15.00 is the only mission-relevant one and it is pre-registered at
  probability ≈ 0. Grading only on F2/F3/F6-passing points. Ceiling:
  demand sits 31.28–31.69 orders above the certified supply floor, the
  single-grid mechanism can show about one order, and the split-shell
  arithmetic caps the lever at 0.5 orders at the amplitude actually
  searched.
- **§4 next steps.** Nothing invented: M-03 09-06→09-15, S1-D 09-12, M-04
  09-30, Filip's three-way pick, hard stop 10-07.

## Four corrections, and one of them is inside our own frozen record

1. The prereg path in the brief only resolves under the full
   `data/research/agent_reports/coordinator/…` prefix. Trivial, recorded.
2. "2.0–3.5 min/eval wall **from Q-27 actuals**" — the number is right,
   the attribution is not. That band is the Q-29 planning figure. Q-27's
   actual is one number, ~146 s/eval including timeouts; campaign-1 was
   ~90 s. A planning band dressed as a measurement is exactly the drift
   the verify-briefs rule exists to catch.
3. The one that matters. The frozen basis line derives 2.0–3.5 min/eval as
   "measured 1.5–2.5 min × ~2.3 S1-template cost". That product is 3.5–5.8,
   not 2.0–3.5. The booked phase hours use the low band throughout, and
   they are internally consistent with it (420 × 2–3.5 min = 14–24.5 h ≈
   the booked 14–24 h) — so the schedule is self-consistent but its stated
   derivation is not. Taken at face value the ×2.3 factor puts B1–B4 at
   48–83 container-hours. I kept 28–48 as the number of record (frozen
   docs are not edited from a VC deliverable) and told the VC plainly it is
   the optimistic end, with the Q-27 precedent — 2.5–3 h estimated, 8.1 h
   run — as the reason to believe that.
4. The dispatch's F3 clause, read literally ("any worldline-QI violation
   found in the runs = immediate stop"), would make **every** S1-B run a
   bug: every macroscopic warp configuration violates Ford–Roman by ~70
   orders and the design doc requires that violation to be reported as
   expected. The real trip conditions are the other direction — a
   metre-scale QI *compliance* report, or Γ_ρ below 15.00 — and both mean
   freeze, no number leaves the repo, 24 h escalation to Filip, four
   independent clearances. Restated that way in §3.

## The uncomfortable paragraph

S1-B was committed 08-28→09-05. It had not started as of 08-30 (Q-86 flagged
the idle container), and `data/t2_search/demand/` still does not exist on
disk today. Four of nine days gone, zero hours burned. At 9-hour slices the
low budget end still fits before 09-05; the high end does not. The only
thing holding the frozen allocation is that M-03 is barred from the
container until 09-06.

I put that in the deliverable rather than the footnotes. The VC is funding
a decision date, and the honest statement is that 09-12 does not move —
if the container is incomplete the result is reported as "not run",
labelled, which is a measurement about our own execution and not a slip.

S1-B stays demoted: last-input measurement, not a lever. Nothing in this
deliverable implies otherwise, and no frozen number was touched.
