---
tags: [vc, t1, t2, m-03, m-04, s1b, dates]
type: vc-deliverable
date: 2026-08-30
due: 2026-09-03
command: data/vc/2026-08-30T19:55Z.md
sources: STATE.md (Q-71, Q-76, Q-77, Q-78, Q-81, Q-82) ·
         data/vc/2026-09-02-path-abc-decision.md ·
         data/vc/2026-09-12-t1-verdict.md ·
         data/vc/2026-08-26-roadmap.md (§ the eight levers) ·
         decisions/2026-08-30-next-lever-plan.md · data/milestones.md
status: delivered early (2026-08-30); synthesis only — no new computation
---

# T1 short form — four questions, four dates

## Q1 — Do you expect T1 to close by end of September? **No.**

**No.** T1 will not close the gap by **2026-09-30**, and nothing currently in flight can
change that. The numbers of record are unchanged: **15.24 orders** below the 700 kg/m³
ship anchor for the buildable 5 nm Ir stack, **12.6356 ± 0.1411 orders** at the 0.7 nm
physics floor (u\* = 1.4559e7 J/m³) — untouched through Q-82 [STATE.md Q-82]. Every
supply lever is closed with a number: the largest positive result anywhere in the project
is **+0.0063 orders** against a 0.5-order bar [STATE.md Q-71]; shape is closed for any
topology by lemma [Q-78]; flat 1-D structuring is closed by a bound with supremum
**+0.00014 orders** [Q-82]; the lanthanide/actinide palette is closed [Q-81]. The two
items still running cannot produce headroom: the **M-03** 3-D SCUFF re-run (09-06 → 09-15)
checks numerics, not physics [decisions/2026-08-30-next-lever-plan.md], and **S1-B**'s own
pre-registration caps success at L ≤ 0.25 orders. There is no axis to name.

## Q2 — When does Path B's proof (the static-wall verdict) close? **2026-09-12 → 2026-09-30.**

The verdict is already substantively on file — Q-71, Q-78 and Q-82 are the lemmas, and
`data/vc/2026-09-12-t1-verdict.md` already states the cap with its pre-registered
falsifiers, none fired. Two items remain, both scheduled and both zero cash. **2026-09-12:**
formal close on data in hand, labelled (S1-B report + S1-D crossing chart); the date does
not move [decisions/2026-08-30-next-lever-plan.md]. **2026-09-15:** M-03 3-D BEM numerics
certification lands (backstop **2026-09-16**); the floor is not called "certified in 3-D
BEM" until it does [data/milestones.md M-03]. **2026-09-30:** M-04 branch two — the written
LEVER VERDICT, the explicit "the static wall holds" proof document with the bound, the
error bar and the falsifiers — signed [data/milestones.md M-04]. Everything else in Path B
is done; what is left is one numerics check and one write-up.

## Q3 — When do T2 metrics yield a yes/no on any family below 12.6 orders? **Already no; last input 2026-09-12.**

**Already answered, and the answer is no for every family on disk.** Q-77 put demand
triples (ρ_req, Δ, τ) on 13 T2 configurations: they sit **32.0–34.3 orders above the
supply floor** and **70.4–75.8 orders above their own Ford–Roman ceiling at their own τ**;
the nearest family anywhere — the positive-energy soliton branch, in its first measured
number — is **32.07 orders** above the floor, not zero [STATE.md Q-77;
data/vc/2026-09-02-path-abc-decision.md]. The pre-registered reopen falsifier, "a family
within ~12 orders of the floor", **did not fire**. Exactly one candidate has never run:
S1-B `vdb_pocket` (`data/t2_search/demand/` does not exist on disk as of 2026-08-30). Its
result lands on the **S1-D crossing chart, 2026-09-12** — that is the date you are asking
for — honored on data in hand even if the container is incomplete (backstop **2026-09-16**),
in which case it is reported as **"not run"**, not as a slip. Its own pre-registration puts
the probability of a below-12.6 result at **≈ 0**.

## Q4 — Go/no-go for the next calendar quarter: **M-04, 2026-09-30. Owner: Filip. Hard stop 2026-10-07.**

The Q4-2026 go/no-go is the **M-04 LEVER VERDICT on 2026-09-30**, decided by **Filip**, on
three inputs: S1-B/S1-D (09-12), M-03 (09-15), and the M-04 verdict document itself. If
M-04 comes back "wall holds" — the expected branch — then **M-05** (2026-12-31, "first
certified order closed") loses its premise, because under a wall verdict one more order
below the floor is not achievable by search; `data/milestones.md` rules that a milestone
whose premise dies is escalated to Filip with options, so 09-30 is where Filip picks one
of: **(i)** fund the Path A measurement programme toward M-06 (2027-06-30 demonstrator spec),
which requires external hiring and cash [data/vc/2026-09-02-path-abc-decision.md];
**(ii)** continue T2 as the standing programme at zero incremental cash; **(iii)** publish
the certified ceiling and wind down active search. If M-04's inputs slip, the fallback hard
stop is **2026-10-07** — one week past the gate, matching the 09-16 backstop pattern — and
the decision is taken there on whatever is in hand. **No portal timeline is stated or
implied**; nothing here extracts vacuum energy, produces thrust, or asserts a
quantum-inequality violation.
