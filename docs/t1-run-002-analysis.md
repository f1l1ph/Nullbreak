---
tags: [t1, cmaes, analysis, m02]
type: analysis
date: 2026-08-25
---

# T1 L1a CMA-ES run-002 — analysis (M-02 closure)

**Milestone:** M-02 (`data/milestones.md`, due 2026-08-31): "champion
re-verified, trajectory report committed, gates green."
**Inputs:** `data/t1_cmaes/run-002/{evals.jsonl, summary.json,
es_state_meta.json}` · `docs/t1-run-002-design.md` (frozen prereg) ·
`data/t1_cmaes/run-001/{summary.json, winner_g8.json, winner_g8_ny32.json}` ·
`data/research/agent_reports/simulationist/2026-08-22-run002-midpoint.md` ·
`decisions/2026-07-31-t1-23-g8-fail-ruling.md`.
**Session:** 2026-08-25, CPU-only, NO Docker (container owned elsewhere at
write time — one-container rule honored).

## 0. Verdict

- **Run-002 does NOT dethrone the run-001 champion.** Best of run
  η = 62.2497 (n=47, `3a3a16a4ca07bd98`) vs run-001's η = 76.5640
  (`db34a8f080b2850f`), both at the same ny8/epr2 search tier: **−18.7%**.
  The number of record is unchanged: **η_ny16 = 84.541** for
  `db34a8f080b2850f`, provisional/non-certified per the T1-23 ruling.
- **Convergence signal: strong positive replication.** From an independent
  seed (seed 2, fresh CMA-ES state, no resume), the search migrated to the
  same basin as run-001 — hod → 1.7997 (pinned at the 1.8 bound),
  α → 89.40° (cap 89.5°), f ≈ 0.36, r ≈ 5–7 nm. The near-vertical
  deep-trapezoid corner is the family optimum, not a seed-1 fluke.
- **Champion re-verification: already satisfied — no fresh run warranted**
  (§3). Run-002's best needs no G8 verify (dominated at the same tier).
- **Gates: green**, with one standing, already-adjudicated exception — the
  champion's own G8 ladder FAILED by 0.42 points (dev 10.42% vs 10% tol)
  and its ny32 confirm is INFEASIBLE (T1-24); the T1-23 ruling holds:
  non-blocking, number of record stays provisional. Full ledger in §4.

## 1. Trajectory

Eval accounting (line 1 of `evals.jsonl` is a meta header; 64 eval rows):

| | count | share of attempts |
|---|---|---|
| ok | 53 | 82.8% |
| geometry error (instant, ~0 s) | 4 | 6.25% |
| timeout (6 h retry ceiling each) | 7 | 10.9% |
| cached / resume replays | 0 | — |
| **total** | **64** (budget 60) | |

Best-η history (every champion update, from `evals.jsonl`):

| n | η | hod | f | α (deg) | r (nm) |
|---|---|---|---|---|---|
| 0 | 1.868 | 0.800 | 0.531 | 68.60 | 5.40 |
| 3 | 2.649 | 1.020 | 0.366 | 84.90 | 5.68 |
| 10 | 3.196 | 1.004 | 0.566 | 84.06 | 8.61 |
| 20 | 4.583 | 1.113 | 0.597 | 89.41 | 8.97 |
| 21 | 20.530 | 1.597 | 0.505 | 89.50 | 10.97 |
| 33 | 20.696 | 1.672 | 0.298 | 88.29 | 6.01 |
| 35 | 52.044 | 1.771 | 0.516 | 81.79 | 5.46 |
| **47** | **62.250** | **1.800** | **0.355** | **89.40** | **6.92** |

After n=47: 15 more ok evals, zero improvement. The T1-22 stability gate
(`check-champion-stable.py --dir data/t1_cmaes/run-002`, re-run this
session) reports **STABLE** — 15/15 unique evals since last improvement
AND budget exhausted (64/60).

Top 5 of run (deduped; all 64 configs are unique — no resume artifacts,
`n_cached = 0`, the run-001 checkpoint-fork bug never fired):

| n | η | hod | f | α (deg) | r (nm) | g_pfa_ratio | config_hash |
|---|---|---|---|---|---|---|---|
| 47 | 62.250 | 1.7997 | 0.3555 | 89.40 | 6.92 | 0.276 | 3a3a16a4ca07bd98 |
| 35 | 52.044 | 1.7706 | 0.5161 | 81.79 | 5.46 | 0.356 | 41364164e0d77181 |
| 42 | 40.775 | 1.7001 | 0.5628 | 83.04 | 5.37 | 0.423 | ce253d9af7f18f34 |
| 41 | 37.840 | 1.7089 | 0.4458 | 88.91 | 8.28 | 0.392 | 10bfa5765913d776 |
| 57 | 33.677 | 1.7035 | 0.3529 | 89.13 | 5.68 | 0.416 | 0555a721d2be3feb |

Best row absolutes: E/A = −7.672e−05 J/m², u = −1534.4 J/m³ (ny8 tier;
carry the standing caveat that ny8 undermeasures η by ~10% per the G8
precedent, direction low).

Wall time: 125.3 h summed over rows = **5.22 days** (launched 2026-08-01,
finished 2026-08-06). Successful invocations averaged 1.57 h (n=53); the 7
timeouts each burned the full 6 h retry ceiling (42 h = 34% of wall time).

## 2. Convergence vs run-001

| | run-001 (seed 1) | run-002 (seed 2) |
|---|---|---|
| best η (ny8) | 76.564 | 62.250 |
| best hod | 1.7942 | 1.7997 |
| best f | 0.4073 | 0.3555 |
| best α | 88.73° | 89.40° |
| best r | 5.37 nm | 6.92 nm |
| champion updates | 5–6 (last at n=60, final eval) | 8 (last at n=47/64) |
| geometry errors | 14/87 = 16.1% | 4/64 = 6.25% |
| timeouts | 8/87 ≈ 9.2% | 7/64 = 10.9% |
| resume/cache artifacts | 7 duplicate rows | 0 |

Run-001 was still improving when its budget ran out (champion found on the
final eval); run-002 stalled 15 unique evals before exhaustion. Independent
seeds, same basin, run-002 −19% and stalled → **the trapezoid-L1a family
is converged at ny8 resolution; further CMA-ES restarts are unlikely to
pay** (concurs with the midpoint report's recommendation — next spend
belongs to the ny-resolution question (T1-24) or a new geometry family).
Note η = 62.25 is 37% of the G-CA family ceiling 168.20; the gap to the
ceiling is mostly the material dispersion factor, not unexplored shape
(see T1-27 §STATE — shape headroom ≤ ~2×).

## 3. G8-verify status — is a fresh champion re-verification needed? NO

**Run-001 champion `db34a8f080b2850f` — ladder already run and
adjudicated (T1-14b precedent: ny8/ny16, dev < 10% gate):**
- `winner_g8.json` (2026-07-28): η_ny8 = 76.5640, η_ny16 = 84.5408,
  dev = 10.42% > 10% tol → **G8 FAIL** (just over; direction matches the
  sweep-004 precedent — ny8 undermeshing biases η LOW).
- T1-23 ruling (2026-07-31, `decisions/2026-07-31-t1-23-g8-fail-ruling.md`):
  FAIL does **not block downstream use**; η_ny16 = 84.541 is the number of
  record, flagged provisional pending an ny32 confirm.
- `winner_g8_ny32.json` (T1-24): the ny32 confirm is **INFEASIBLE** on
  current infrastructure — mesh-quality pathology (FIPPI fallback storm on
  the near-vertical corner at ny32/epr4; one BEM block unassembled in 12 h,
  then 2 h of a 24 h cap). Not a ladder failure; an infeasibility finding.
- Midpoint report (2026-08-19) re-derived the dev CPU-side from raw logs:
  0.104185 == logged. Nothing has changed since.

A fresh container run of the same ladder would re-measure already-logged
numbers (ny8/ny16 both on file) and the only informative extension (ny32)
is infeasible per T1-24. **Re-verification is SATISFIED by the existing
record; a new container slot for it is NOT requested.**

**Run-002 best `3a3a16a4ca07bd98` — never G8-verified**
(`summary.json: g8_verified = null`) **and does not need to be**: it is
dominated by the champion at the same ny8 tier (62.25 < 76.56), so no
verification outcome could change the number of record. If anyone ever
wants it anyway (e.g. a second G8-dev data point for the ny8→ny16 bias),
that is a `--verify-winner` container job (~3–4 h est.) and is **gated by
the one-container rule** — at write time the container is occupied
(`ecstatic_hodgkin`, scuffem image, owned by another session). Explicitly
NOT run in this task (CPU-only). Not recommended as spend.

## 4. Gates ledger

| gate | status | evidence |
|---|---|---|
| G-CA ceiling (η ≤ η_max) | **GREEN** — re-run this session, now covering run-002: 200 rows, 0 above ceiling; worst = run-002:`b2376838b7a368b3` at 83.4% | `t1_closest_approach_bound.py --check`, 2026-08-25 |
| Champion stability (T1-22) | **GREEN** — STABLE (budget exhausted, 15/15 stale) | `check-champion-stable.py`, 2026-08-25 |
| Resume/checkpoint integrity | **GREEN** — 0 cached rows, 64 unique hashes, es_state.pkl checkpoint never exercised by an interruption | `evals.jsonl` |
| best-row consistency evals↔summary | **GREEN** (both runs) | midpoint report §checks, re-confirmed |
| G8 (run-002 best) | **N/A by dominance** — never run, not needed (§3) | `summary.json` |
| G8 (run-001 champion) | **RED by its own criterion, adjudicated non-blocking** — dev 10.42% vs 10%; ny32 confirm infeasible (T1-24); number of record stays provisional η_ny16 = 84.541 per T1-23 ruling | `winner_g8.json`, `winner_g8_ny32.json` |

**Summary: gates green** — every gate that this milestone can act on
passes; the single red item is the champion's own G8 deviation, which
predates run-002, was ruled on 2026-07-31 (non-blocking, provisional
status), and has no feasible remediation path (ny32 infeasible). M-02 is
closable with that flag attached; the provisional tag on η = 84.541 must
travel with any external quote of the number.

## 5. Pre-registered predictions (design doc, frozen 2026-07-24) — graded

| # | prediction | actual | grade |
|---|---|---|---|
| P1 | geometry-error rate drops 16.1% → **2–5%** | **6.25%** (4/64) | direction confirmed (2.6× reduction), band missed high by 1.25 pts. Residual mechanism as predicted: all 4 failures have f ∈ [0.28, 0.72] (not f-floor-driven) — all are r_nm = 5.0 tangency failures |
| P2 | timeout rate holds **~9–10%** | **10.9%** (7/64) | holds (within noise of the band); mechanism confirmed — all 7 at mid-range f 0.48–0.77, the near-resonant BZI regime |
| P3 | best η **35–70** | **62.25** | PASS |
| P4 | wall time **4.7–5.0 days** | **5.22 days** | 4% over the band top — the 7 timeouts ran the 6 h retry ceiling (design assumed 3.75 h avg) |

Fail criteria: none tripped. Geometry-error rate visibly reduced by eval
15–20 ✓; mean real-invocation time 1.57 h < 2.5 h ✓; best η = 20.5 > 20 at
half budget (barely — cleared at n=21) ✓; no interruption/resume event ✓.

## 6. M-02 disposition

Deliverable exists (this doc, committed), champion re-verification
satisfied on the record (§3), gates green with the pre-existing
adjudicated G8 flag (§4). **M-02 → DONE** on `data/milestones.md`, flag
carried in the row. Q-22 → DONE.
