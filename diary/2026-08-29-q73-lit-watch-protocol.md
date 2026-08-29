---
tags: [diary, literature, protocol, p3, q-73, tooling]
date: 2026-08-29
---

# 2026-08-29 — Q-73: the monthly literature watch becomes a script

The P3 watch has existed since 2026-08-25 as a frozen protocol
(`docs/lit-watch-protocol.md`) plus four researcher subagents running
whatever searches they thought of that day. That is fine for a first scan and
useless as a *watch*: you cannot diff a hand search against last month's hand
search. Q-73 replaces the search step — and only the search step — with
something deterministic.

CPU-only, no Docker, one session, ~13 min of live API time.

## What I did not touch

`docs/lit-watch-protocol.md` is frozen and stays frozen. It owns the four scan
areas, the CLOSED / REOPENS LEVER / MEASUREMENT INPUT rubric, the rules of
evidence and the report skeleton. My memo says so in its first paragraph,
because the failure mode here is obvious: two protocol documents drifting
apart until nobody knows which one is the record. The division is one line —
**the scripts find candidates, the frozen protocol decides what they mean.**

## Shape of the thing

One config (`scripts/p3_watch_queries.json`, v1.0, 41 queries), one shared
module (`p3_watch_common.py`), three lanes. Adding a query is cheap; changing
one breaks its baseline, so the config is versioned and the memo says to bump
and re-calibrate.

The design decision I care about most is the **green-control assert**. Every
area carries 2–4 broad queries that must return non-zero. If one returns zero,
the run's JSON gets `valid: false`, the script exits 2, and the memo says in
so many words that the run's zeros carry no information. Every prior scan on
this box did pair its zeros with controls — the scripts make that structural
rather than a habit that a tired agent can skip. An "empty area" and a broken
API look identical in a report; they must not look identical in the pipeline.

Second decision: **the newest-N window plus the count delta, together.** The
new-ids list is exact but only sees the newest five; the count delta catches
the month where six things arrived. The diff flags that case explicitly
(`WINDOW-TRUNCATED: raise --newest`) instead of quietly under-reporting.

## The calibration run

arXiv: 71 requests at the mandated 8 s spacing, 10.5 min, all 11 controls
green. Semantic Scholar: 41 requests, 2.6 min, all controls green. OpenAlex:
**HTTP 429 on the first request**. The Q-70 block has not cleared in a day, so
the fallback lane is not a contingency on this box — it is the default. The
lane aborts immediately and prints the fallback command rather than burning
20 minutes in staged cooldowns that Q-70 already proved don't work.

The number that made the run worth doing is not a count, it is a reproduction:
the area-(d) lane returned the frozen Q-45 §5.3 newest-hit table **9/9
exactly**, including the query that Q-45 kept only because a brief named it
and which has never produced a physics hit (it returned an ML paper about RF
maps, exactly as documented). Area (a) reproduced P3a §1.1 exactly too, down
to `all:ellipsometry` = 561 on the unit. Two independently hand-run frozen
baselines, zero drift. That is what licenses treating next month's diff as
signal rather than noise.

## Expected hit ranges, honestly

The brief asked for expected hit ranges, and the only honest way to get them
is to measure the arrival rate, so each non-control query also got a
trailing-12-month count. λ per month: Ir optics 0.25, thin film 0.42, QEI
1.83, soliton 1.75. The band is ⌈λ + 2√λ + 2⌉ — a crude Poisson tail, and the
memo says out loud that it is a reading trigger, never a finding.

The rates are more informative than the counts. Area (a) gets one paper every
four months, which is why a single hit there is worth reading end to end. Area
(c) gets ~2/month of QNEC and ANEC traffic that has never once touched the
τ⁻⁴ worldline bound — volume that is background, not signal, and the
escalation threshold is written narrowly enough to say so.

## Three things I did not expect

**Semantic Scholar out-recalls arXiv where it matters.** `Casimir AND
"sub-nanometer"` is 0 on arXiv and 2 on S2; `iridium AND "dielectric
function"` is 0 on arXiv and 3 on S2. Areas (a) and (b) are journal-dominated.
An arXiv-only watch would have been systematically blind in exactly the two
areas that carry our error bars — and, given OpenAlex is blocked, S2 is the
only journal lane we have. That upgrades the fallback from nice-to-have to
load-bearing.

**The percolation-optics channel is a graveyard.** `"thin metal film" AND
percolation AND optical` has its newest arXiv hit in **2008**. That channel
carries the Q-31 ALD density bracket, −0.33…−0.52 orders, one of the larger
one-sided systematics on the floor. Controls green, so this is a verified
absence: nobody is going to hand us that measurement, we would have to buy it.

**The scripted matrix out-recalled the hand scan.** Eight arXiv items in areas
(b)/(c) came back that are nowhere in the repo — four of them QNEC/quantum-
focusing papers from inside the window the 08-25 scan covered. I did not
classify them. Classifying means reading them under the frozen rubric, and
inventing verdicts from titles is precisely the sloppiness the rubric exists
to prevent. They go to scan 002 as a pre-loaded review list, with one triage
note: they are all null-smeared bounds, and our falsifier is a timelike-
worldline T₀₀ bound. That is a statement about which observable a title names,
not a verdict about what the papers prove.

## F1–F4

Nothing here claims anything. The one place the firewall does work is
escalation threshold (c): a report of τ-power < 4 is written as *a claim to
read skeptically and escalate*, never as a result — and the near-miss family
that dominates the traffic is pre-classified CLOSED-with-a-note so a future
scan doesn't mistake a QNEC paper for the end of the Ford–Roman wall. 12.6356
and 15.24 are untouched; this task created no number of record.
