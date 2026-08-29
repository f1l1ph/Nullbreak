---
tags: [diary, t1, m-03, scuff, quadrature, q-67, q-72]
date: 2026-08-30
---

# 2026-08-30 — Q-72: fixing the ξ rule that cost M-03 five hours

Q-67 diagnosed the M-03 SCUFF miss (flat-Ir ratio 0.6185) as a runner-side
quadrature bug: GL-10 on [0, 6c/s], inherited from the PEC validation, whose
lowest node at 0.7 nm sits at 22.07 eV while 82.9 % of iridium's ξ-weight
lives below it. This session implemented the fix for the 2026-09-06 window.
CPU-only, no Docker, no solver run.

## What I built

Three things, all in `scripts/t1_xi_rule.py` plus wiring in
`scripts/t1_m03_scuff.py`:

1. **Material-weighted node placement.** Change variables from ξ to
   u = W(ξ)/W(∞), the target material's own cumulative ξ-weight taken from
   the planar Lifshitz reference for *that row's* material, gap, film
   thickness and reference state; apply GL-n in u. The transformed integrand
   is (what SCUFF returns)/(what the planar model says) — the BZ+mesh ratio,
   which is slowly varying. Nodes for Ir at 0.7 nm now run 0.146 → 81.6 eV
   instead of 22.1 → 1669 eV.
2. **A pre-flight guard**, ~0.5 s per row, no Docker: weight below the lowest
   node (>10 % refuses, Q-67's own threshold), weight above the highest,
   quadrature factor against a dense planar reference (>2 % refuses), and the
   lowest node in scuff units (low-frequency BEM caution).
3. **The two-gap film observable** kept from v3, but made safe under the new
   rule: the far row is pinned to the near row's grid so the slab
   self-energies still cancel exactly.

## What I got wrong first, and the number that caught it

My first `--check` run reproduced *none* of Q-67's numbers (83 % came out as
62 %, the 0.6292 factor as 0.9309). Cause: I built the legacy grid from
`gap_um = 0.0014`, which is the **period**, not the gap. The runner uses
`xi_max = 6.0/gap_um` with gap_um = 0.0007. Exactly the factor-2 that would
have been invisible if I had only checked "does the code run". The reason it
was caught in one minute is that the pins were written to reproduce numbers
from a *previous, independent* report rather than to assert self-consistency.
Worth repeating as practice: pin new machinery against someone else's
published digits before pinning it against itself.

## The result I did not expect

The obvious fix — raise n — is not the fix. The frozen v3 amendment's GL-32
still leaves 19.3 % of the Ir weight below its lowest node and integrates the
CC-9 Ir integrand to 0.9785. The material-weighted rule reaches 0.9988 **at
n = 10**, and its accuracy is flat in n (0.998 already at n = 8). So the
corrected set is *more* accurate at *0.31×* the container cost of the plan it
replaces.

Better: it exposed a second instance of Q-67's own lesson 2. v3's headline
prediction 1.0163 looked close to unity because a −2.1 % ξ error was
partly cancelling a +4.6 % CC-9 BZ factor. With the ξ channel nulled the
honest prediction is **1.0374**, and the residual is entirely the
Brillouin-zone order — which the CC-11/CC-13 trend rows drive to 1.0011.
Two errors that cancel really are worse than one that does not, and the fix
for the first one is where you find out.

## PEC bit-exactness, on purpose

The brief required the new placement to reproduce the recorded GL-10 PEC row
with no numerical change. Rather than special-casing PEC, I made the rule
`auto`: test the legacy grid against the guard first and keep it if it
passes. PEC passes (8.61 % below the lowest node, factor 0.99992), so the PEC
control keeps the legacy arithmetic byte for byte — nodes, weights and the
literal `xi.dat` text. That turns the v4 PEC row into a free regression check
and, more importantly, means the fix cannot silently move a number of record.
Stated honestly in the report: PEC clears the 10 % threshold with 1.4 points
of margin, so this property is a design choice, and it is pinned twice.

## Firewall

The corrected Ir prediction overshoots 1.0 by 3.7 %. The brief says treat a
significant overshoot as a bug — so I decomposed it instead of accepting it:
ξ −0.02 %, CC-9 BZ +4.6 %, mesh −0.7 %; the PEC control at the same cell and
mesh overshoots identically with an exact ξ rule; the BZ trend converges to
1.0011. Not a bug, not a discovery, and not an energy-density claim in either
direction: the corrected result says SCUFF agrees with the Lifshitz reference
the floor already uses. 12.6356 and 15.24 are untouched. Static, T = 0, no
sampling time, no QI claim (F1–F4 clean).

## Status

M-03 remains **OPEN on substance** — 3-D BEM verification of the floor cell
still owes a container run. What exists now is a protocol that will not fail
the same way twice, pre-registered as row set `v4` with its own prediction
artifact, and a guard that costs one CPU second against five hours.

Report: `data/research/agent_reports/theorist/2026-08-30-q67-m03-protocol-fix.md`.
Tests: `foundry/tests/test_xi_rule.py` (12, 4.3 s); foundry fast suite 121
passed; repo fast suite 178 passed.

Note for whoever runs the window: `--set v3 --go` is now *blocked* by the
guard (all six rows refuse) and needs `--force`. That is intentional — v3
would fail again, as Q-67 forecast. Run `--set v4`.
