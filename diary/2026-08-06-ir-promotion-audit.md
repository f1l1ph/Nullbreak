---
tags: [diary, t1, materials, iridium, audit]
date: 2026-08-06
---

# 2026-08-06 (late) — Ir promoted to audit-grade

Ran the Task-A-style promotion audit on the Q-2 iridium lead:
independent second spine (Hass-40C vs Windt across the critical
10–25 eV band), closed-form Drude+4-oscillator fit (0.48% max err),
19-gate battery all green, fast tests committed.

The claim sharpened rather than survived intact — which is what audits
are for. Source-robust half: **Ir beats corrected Au at every gap
≥ 10 nm on both spines** (up to ×1.095 central, ×1.07 conservative).
Floor half: at 5 nm the two spines straddle the line — ×1.045 central,
×0.994 on spine B, ×1.231 on the sum-rule-closure upper bracket. The
5 nm verdict is "parity or better", pinned on which 10–25 eV dataset
(Windt 1988 vs Hass 1967) is closer to bulk-density truth; no modern
measurement exists there. Physics of the win: Ir's partially-filled 5d
shell — interband absorption starts at 0.7 eV instead of Au's 2.4 eV.

Envelope: Ir dominates over 0.56–14.5 eV, so it strictly enlarges the
palette envelope ({Au,Ir} = ×1.068 over corrected Au at 5 nm). The
surprise side-finding: on corrected Au, Si and SiO₂ never dominate the
envelope anywhere — the celebrated Si lever (×1.14) and the ×1.304 cap
were artifacts of the stale Drude-Au model. Flagged the §6b Si batch
premise as stale; cleanup deferred until Task-A commits its Au model.

Concurrency: three sessions landed STATE entries today (N3, N2, this);
left TASK_QUEUE.md and t1_nonlocal_floor.py untouched (other sessions'
uncommitted edits present). Committed only audit deliverables + STATE +
this diary.
