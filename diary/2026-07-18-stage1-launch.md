---
tags: [diary, stage1, adr-004, t2, ignition, foundry]
type: diary
date: 2026-07-18
---

# Stage-1 launched: three agents, three deliverables, one day

Filip approved the Stage-1 "two-curve" program (ADR-004) from today's
strategy discussion: instead of only raising the negative-energy supply
(T1), also map the demand side — and hunt the violation-free boundary
our own TOV/EOS data keeps pointing at. Three agents ran in parallel
while the L1a CMA held the container; all three landed same-day.

**S1-C (researcher): modified gravity — clean NO.** 590 lines, 51
citations. No observationally-viable theory eliminates the exotic-
matter requirement: dead theory, relabeled violation, or an equally-
impossible resource, every time. Door 3 closed cheaply, before compute
was spent on it. Spawned: two closure calculations (S1-C1 spin
threshold, S1-C2 EiBI magnitude — the latter unclosed in the
literature) and one gem: Fell & Heisenberg 2021 (CQG, positive-energy
superluminal claim) has never been independently scrutinized — queued
for the Lentz treatment (S1-C3).

**S1-B (physicist): VdB demand-curve design.** Implementation-grade,
530 lines. Caught three optimizer exploits at design time (covariant-
shift trap beta{1}=−B²vf; proper-volume vs coordinate-volume
undercount; neck aliasing). Honest grid verdict: ~1 order of pocket
ratio on a uniform grid — the split-shell protocol (P2) is the
legitimate route to large ratios. Literature check: nobody has
published a VdB-parameterized minimization OR a supply-vs-demand
chart. [DECISION] markers await Filip.

**S1-A (worker): boundary-map harness.** scripts/t2_boundary_map.py,
39 new tests, fast suite 172 green (re-verified by me, plus dry-run
smoke). One statistical design call worth remembering: the verdict
uses the nested exponential model's asymptote CI as the sole decision
variable rather than AICc selection between disjoint models — on
synthetic ground truth, AICc-first produced spurious INCONCLUSIVEs
when the correct model was overwhelmingly favored but its asymptote
was tightly zero. Nested-model CI is the right test for "bounded vs
consistent-with-zero". F3 guard baked in: any zero-violation point is
flagged VERIFY-REQUIRED, never celebrated.

**Meanwhile:** the L1a CMA spent the evening on its first eval
(expensive corner config; ~100+ min vs 58 min calibrated — ETA drifts
toward ~3 d if the cadence holds; resumable, autopilot watching).
Earlier today the same CPU lane also shipped the 65-row canonical
dataset + synthesis (see 2026-07-18-t1-synthesis.md).

Program state: Door 3 closed, Doors 1–2 built and queued compute-ready
behind the T1 chain. First boundary campaign dispatches at the first
container-free window.
