---
tags: [diary, q111, film-eps, ir, verify-briefs, ruling]
date: 2026-09-02
---

# 2026-09-02 — Q-111 thin-film Ir ε at 0.7 nm: the third time this axis was dispatched

Brief asked for a 0.5–0.7 nm Ir film ε(iξ), a ratio to "bulk ε_audit = 76.0 at ξ_c = 141 eV", and a
CLOSED/OPEN call at a 90 % gate. Checked against STATE, the Q-36 ladder, the 09-12 ultrathin audit and
today's Q-109 watch before doing anything.

What was wrong with the brief: 141 eV is the seventh recurrence of the c/2s artefact (band median 7.58 eV);
ε_Ir(i·141 eV) is 1.078, not 76.0 (76.0 is the 1.23 eV value); and because ε → 1 at 141 eV the
"≥ 90 % of bulk" gate is satisfied by any film at all, even one with 90 % of its susceptibility gone.
The "10 % weaker → 0.2 orders" claim is −0.034 on the record. Materials Project has no metal dielectrics.
The N8 cell has no SiO₂/Si substrate, and Ir-on-Ir at 0.7 nm is just bulk.

What is true: no 0.5–0.7 nm Ir ε exists, experiment or DFT (Q-109 today, plus a web pass; nearest DFT
analogue is Al(111) QSE, JPCM 2014). Every measured Ir film ≤ 4 nm is far below 90 % bulk, and every
such rung's floor impact is already on disk, one-sided down (−0.034 … −0.587 orders), dominated by
Q-31's percolation bracket. The DFT follow-up the brief would open is RIG-P2, already open since Q-105.

Delivered: theorist report at the brief's path, `scripts/t1_q111_brief_check.py --check` (7/7 PASS,
writes `data/artifacts/q111/brief_check.json`), both record scripts re-pinned (5/5, 6/6). Ruling:
Q-111 retired as a duplicate; nothing moves; 12.6356 / ±0.1411 / 15.24 / u* untouched; F1–F4 clean.

Lesson, again: grep STATE.md and theorist/_index.md before dispatching a "NEW HYPOTHESIS".
