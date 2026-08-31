---
tags: [diary, p3, literature-watch, qei, q89]
date: 2026-08-31
---

# 2026-08-31 — Q-89: the P3 arXiv lane learns to look past rank 5

CPU-only, no Docker, ~6 min wall, almost all of it the 8 s arXiv spacing.

**Why.** Q-87 found the only paper in three years that touches the τ⁻⁴
object (Fewster–Thompson 2301.01698) by accident: it sat at rank 11 of
C-1/C-2 and the calibration baseline only recorded the top 5. Q-87 §8
asked for the baseline to be re-taken at 12. That is all this was.

**What happened.** `--newest` default → 12. Area-(c) baseline re-taken
with `--rate`; the 12-month rates came back identical to 08-29 on all
eight queries, so the expected bands did not move. Diffing against Q-87's
own 12-window scan-002c run gave exactly one new id, in a green control,
a classical f(R) wormhole reconstruction. Then I read the 17 ids that had
been sitting at ranks 6–12 (or in the controls) without a ruling. Sixteen
close: null-side QNEC/ANEC applications, modified-gravity wormholes,
cosmology no-gos, one speculative v8 preprint. One is a demand-side
MEASUREMENT INPUT — Kontou's 2024 review carries a new DSNEC constraint
on the MMP long wormhole, which is the framing the project already uses.
Q-87's flagged-unread 2303.06788 is an area-theorem application; closed.

**Lesson.** A 12-window run diffed against a 5-window baseline prints
ranks 6–12 as NEW; the docstring and the pointer file now both say so.
Areas (a)/(b)/(d) are still at 5 — the 09-25 run should re-take them.

**Not done, deliberately.** Q-87's recs 2–3 (add C-9 / C-10 queries) change
the matrix and need a full `--rate` pass; left for the Q-25M owner.
