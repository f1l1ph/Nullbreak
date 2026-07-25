---
tags: [diary, t1, cmaes]
type: diary
date: 2026-07-25
---

# 2026-07-25 — run-001 trajectory analysis (CPU-only, Docker busy)

Relayed brief (T1-21-style): analyze run-001's trajectory while Docker
cooks n=47+. Verified the brief's headline numbers against
`evals.jsonl` before trusting them — 103 lines, 74 `ok`, best η=72.63
at n=46 all checked out directly against the file.

Found a data-integrity wrinkle worth flagging: `n` is not a reliable
unique key post-resume (known bug, `cma_analysis.md` §0). 74 `ok` rows
dedupe to **67 unique evaluated configs** — 7 are exact cache re-logs
(`t_wall_s=0.0`, harmless), 22 more share an `n` label with a
*different* genome (the resume counter reset and reused old labels).
Deduped by `config_hash` + file order for everything downstream; both
raw and deduped agree on the champion, but the shape of the
convergence curve differs, so don't trust a naive `n`-indexed plot.

Full analysis in `docs/t1-run-001-trajectory-analysis.md` +
`docs/figures/t1-run-001-convergence.png`. Headline results:
- **Still climbing, not plateaued** — last champion update (n=46) is
  only 3 unique evals from the current end of the data. Improvement
  sizes are decaying geometrically (~0.3× each jump: 44.5%→15.5%→4.7%).
- **c-law fit updated**: η=1.888·η_pfa^0.650 (R²=0.966, 16 deep points
  vs T1-17's 11) — close to T1-17's `a=2.103,b=0.624`, power law holds.
  Champion runs ~9% above the fit (n=39 remains the highest-η_pfa,
  lowest-ratio point).
- **hod is the dominant driver** (r=0.78 raw / 0.95 log), and both hod
  and alpha_deg are pinned at their physical fab-constraint bounds
  (98.7%/99.9% of range) across all top performers — this is the
  buildable trapezoid family's physical edge, not a search-box
  artifact. f and r_nm aren't pinned and still have headroom.
- **Extrapolation, two numbers that shouldn't be conflated**: realistic
  30-more-eval ceiling ≈75-85 (continuing the observed decay); a
  coarse CPU-only PFA grid scan (`profile_mesh.trapezoid(...).eta_pfa()`,
  no SCUFF-EM) confirms the bound-corner ceiling η_pfa≈697 referenced
  in earlier docs, which the fit maps to η≈133 — but every deep eval we
  have sits at f∈[0.29,0.53], nowhere near the PFA-optimal corner
  f≈0.775, so that number is optimistic upper-bound-on-upper-bound, not
  a forecast (same caution T1-17 gave its own prediction).
- **T1-14b recommendation: hold.** Champion is only 3 evals old with a
  live, still-improving trajectory — freezing verify-winner now risks
  burning an expensive Docker ladder on a soon-to-be-superseded config.
  Suggested gate: N consecutive unique evals with no new champion (not
  yet observed), or nominal eval budget reached.
- Error breakdown: 18 free geometry rejects (C1 constraint working as
  intended, 0s cost), 9 costly Docker timeouts (~36h total). Total wall
  time so far: 6.89 days.

Committed `docs/t1-run-001-trajectory-analysis.md` +
`docs/figures/t1-run-001-convergence.png` (`3abf88e`). Left the other
pre-existing uncommitted files (`TASK_QUEUE.md`, `p1-c-law-grade.md`,
`t1-l2-design.md`, `t1_compute_l2_prereg.py`, `evals.jsonl` itself)
untouched — they belong to other in-progress work. CPU-only throughout,
no Docker touched.
