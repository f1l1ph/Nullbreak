# run-001 trajectory analysis (CPU-only prep for T1-14b)

**Date:** 2026-07-25
**Source:** `data/t1_cmaes/run-001/evals.jsonl`, snapshot at 103 lines (74 `status:ok`, 27 `error`, 2 meta headers) — most recent completed eval is n=50.
**Purpose:** convergence read, updated c-law fit, param-driver check, extrapolation, and a verify-winner recommendation for T1-14b. CPU-only — no SCUFF-EM invoked; `eta_pfa` values used below are the analytic PFA figures already logged by `profile_mesh`, or (for the bound-corner ceiling) recomputed the same way.

---

## 0. Data-integrity note (dedup)

`n` is **not a reliable unique key** — the known CMA-ES resume/checkpoint bug (flagged in `cma_analysis.md` §0 and STATE.md) causes some generation indices to repeat after a restart:

- **7 configs** are exact re-logs of an already-recorded eval (identical `config_hash`, second copy has `t_wall_s=0.0` — a cache replay, not a re-run; no double-counted compute).
- **22 more** rows share an `n` label with a *different* `config_hash`/genome (e.g. two distinct evals both logged as `n=9`, `n=11`, `n=19`, ...) — the internal counter reset on resume and reused old labels for new genomes.

**74 `ok` rows → 67 unique evaluated configs.** All analysis below dedups by `config_hash` and orders by file line (append order), which is the only reliable chronological proxy once `n` resets. This does not change which config is champion — dedup and raw both agree the top point is `config_hash dfdad018...` — but it does change the shape of the convergence curve, so don't trust an `n`-indexed plot at face value.

**Error breakdown (27):** 18 are free geometry rejects (`corner radius does not fit`, 0s cost, C1 constraint working as intended), 9 are Docker timeouts (real cost: ~129,606s / ~36h total, ~14,400s avg each). Total wall time spent so far: **595,080s ≈ 6.89 days** across the run.

---

## 1. Convergence analysis

![convergence](figures/t1-run-001-convergence.png)

Running best (chronological, deduped, 67 unique evals):

| unique idx | n label | η | Δ vs prior champ | config_hash |
|---:|---:|---:|---:|---|
| 0 | 0 | 36.72 | — (first) | d456f754... |
| 37 | 9 | 41.56 | +13.2% | d36272e2... |
| 54 | 31 | 60.03 | +44.5% | 9febb7e3... |
| 60 | 39 | 69.34 | +15.5% | 11927d12... |
| 64 | 46 | **72.63** | +4.7% | dfdad018... |

**Verdict: still climbing, not plateaued.** The last champion update (idx 64) is only **3 unique evals from the current end of the data** (idx 67 = last completed) — the run has not gone stale since its last improvement. However, the *size* of each improvement is shrinking geometrically (~0.3× the previous jump each time: 44.5%→15.5%→4.7%), which is the expected CMA-ES signature of a search homing in on a local optimum, not necessarily a sign it's about to stop. Net read: more improvement is likely with continued evals, but probably incremental (single-digit %), not another 40%+ jump like idx 37→54.

---

## 2. η vs η_pfa scaling — updated c-law fit

Champion (n=46) has `eta_pfa_profile = 240.04` (its own `η_pfa`, logged directly — no recomputation needed).

Re-running T1-17's regression (`docs/p1-c-law-grade.md`) on the now-larger deep-eval set (`η_pfa > 50`, deduped): **16 points** vs the prior 11.

| n | η | η_pfa | η/η_pfa | hod | f | α° | r_nm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 22 | 26.06 | 53.80 | 0.484 | 1.644 | 0.528 | 84.33 | 7.577 |
| 32 | 28.47 | 61.32 | 0.464 | 1.627 | 0.506 | 87.90 | 5.854 |
| 47 | 31.20 | 70.29 | 0.444 | 1.678 | 0.380 | 89.49 | 6.200 |
| 43 | 27.75 | 71.93 | 0.386 | 1.719 | 0.289 | 88.93 | 5.269 |
| 12 | 28.11 | 74.73 | 0.376 | 1.734 | 0.293 | 87.82 | 5.092 |
| 23 | 32.05 | 76.54 | 0.419 | 1.711 | 0.349 | 88.80 | 6.719 |
| 40 | 35.66 | 79.45 | 0.449 | 1.662 | 0.450 | 89.49 | 5.135 |
| 36 | 39.35 | 100.64 | 0.391 | 1.731 | 0.392 | 87.73 | 6.642 |
| 0 | 36.72 | 105.82 | 0.347 | 1.769 | 0.390 | 84.05 | 5.075 |
| 29 | 39.18 | 108.44 | 0.361 | 1.759 | 0.443 | 83.12 | 5.420 |
| 9 | 41.56 | 117.39 | 0.354 | 1.768 | 0.357 | 86.77 | 6.251 |
| 41 | 42.68 | 121.28 | 0.352 | 1.744 | 0.343 | 89.50 | 5.793 |
| 34 | 46.28 | 150.93 | 0.307 | 1.783 | 0.403 | 84.99 | 5.326 |
| 31 | 60.03 | 195.85 | 0.307 | 1.780 | 0.367 | 88.81 | 5.371 |
| **46** | **72.63** | **240.04** | **0.303** | 1.779 | 0.426 | 89.47 | 6.080 |
| 39 | 69.34 | 274.90 | 0.252 | 1.800 | 0.365 | 89.30 | 5.015 |

**New fit: η = 1.888 · η_pfa^0.650** (R² = 0.966 in log-log), vs T1-17's `a=2.103, b=0.624` — close, slightly steeper exponent and lower prefactor. **Power law still holds.**

The champion (n=46) sits **above** the fit: predicted η at its η_pfa=240.04 is 66.5, actual is 72.6 (+9%) — an efficient point, similar to n=39's earlier above-trend behavior (n=39 is still the highest-η_pfa point at 274.9 and the *lowest* ratio, 0.252 — the ratio-decay trend and the "some points run hot" scatter are both real and coexist).

Extrapolations from the new fit:

| η_pfa | η (fit) |
|------:|--------:|
| 300 | 76.9 |
| 400 | 92.7 |
| 500 | 107.1 |
| 600 | 120.6 |
| **697 (bound-corner ceiling, see §4)** | **132.9** |
| 800 | 145.4 |

---

## 3. Parameter correlation — what drives η

Pearson correlation across all 67 unique evals (raw η and log η):

| param | r(param, η) | r(param, log η) | champion value | frac. of bound range |
|---|---:|---:|---:|---:|
| **hod** | **0.775** | **0.954** | 1.779 | **98.7%** (bound: 0.2–1.8) |
| alpha_deg | 0.363 | 0.485 | 89.47° | **99.9%** (bound: 60–89.5°) |
| f | −0.202 | −0.270 | 0.426 | 37.6% (bound: 0.2–0.8) |
| r_nm | −0.063 | 0.001 | 6.080 | 10.8% (bound: 5–15) |

**hod is the dominant driver by a wide margin**, and both `hod` and `alpha_deg` are **pinned against their upper bounds** across essentially every top performer (top-10 by η all sit at hod > 1.66, alpha > 83°, most > 88°). This is not a search artifact to "fix" by loosening bounds — both bounds are physically derived (`scripts/t1_cmaes.py` comments: hod's 1.8 ceiling comes from the C1 min-local-gap-≥5nm fab constraint at fixed 50nm gap; alpha's outer envelope of 89.5° is likewise fab/wall-fit limited). **The champion is sitting at the physical edge of the buildable trapezoid family, not at an arbitrary search-box edge.** `f` and `r_nm` are not pinned and still have real headroom the search hasn't fully exploited.

---

## 4. Trajectory model / extrapolation

Two distinct extrapolations, which should not be conflated:

**(a) Near-term (30 more evals, current search regime).** Champion-jump sizes have decayed ~0.3× each step (44.5%→15.5%→4.7%). If that decay continues, the next jump is ~1.4% (η≈73.6), then ~0.4% (η≈74.0) — i.e., **realistic ceiling from continuing the run as-is is roughly η≈75–85**, mostly incremental gains, not a large jump.

**(b) Theoretical/bound-corner ceiling.** Ran a coarse CPU-only PFA grid scan (`profile_mesh.trapezoid(...).eta_pfa()`, no SCUFF-EM) over the full bound box and found **max achievable η_pfa ≈ 692–697** at `hod=1.8, f≈0.775, alpha=89.5°, r=5.0nm` — this matches the previously-referenced "trapezoid ceiling η_pfa=697" from earlier docs, confirming that number. Feeding 697 into the updated fit (§2) gives **η≈132.9**.

**These two don't agree, and (b) should be treated as optimistic, not a target.** Every deep eval we actually have sits at `f` in [0.29, 0.53] — none near the PFA-optimal corner `f≈0.775`. The whole reason the c-law fit exists (η/η_pfa ratio decaying with η_pfa, per T1-17/`p1-c-law-grade.md`) is that PFA overpredicts real performance increasingly badly as geometry gets more aggressive (diffraction/waveguide screening at deep grooves). It's entirely plausible the ratio decays *faster* out at `f≈0.775` than the fit (calibrated only up to η_pfa=275) predicts — the same caution T1-17's grade gave itself (graded its own prediction "C+, optimistic, off by ~17%"). Treat η≈130 as an upper bound on the upper bound, not a forecast; η≈75–85 is the better working estimate for "30 more evals."

---

## 5. T1-14b verify-winner prep

**Current champion:** n=46, `config_hash dfdad018d3baf180`, η=72.628, η_pfa=240.04, `hod=1.7792, f=0.4255, alpha_deg=89.4725, r_nm=6.0800`.

**Recommendation: do not freeze this as the verify-winner target yet.** Reasons:
1. This champion is only 3 unique evals old relative to the current end of the data (§1) — the run has not gone a meaningful stretch without an improvement.
2. §1's diminishing-but-nonzero improvement cadence means a better config is plausible within the run's remaining budget (nominal `max_evals=60` in the run's meta; currently 67 unique evals consumed due to the resume-duplication in §0, so the effective remaining budget is already ambiguous — worth a sanity check against the actual CMA-ES state before assuming it's near done).
3. Locking T1-14b now risks spending a full Docker `--verify-winner` ladder (ny16+epr4, expensive) on a config that gets superseded a few evals later.

**Suggested gate:** hold T1-14b until either (a) the run hits its nominal eval budget, or (b) a stall criterion is met — e.g., N consecutive unique evals (say 10–15) with no new champion, which §1's data does not yet show. Re-run this analysis (or just re-check the champion + last-improvement-index) once the run is closer to done or stalls.

---

## Dashboard

| Metric | Value |
|---|---|
| Total lines / ok / error / meta | 103 / 74 / 27 / 2 |
| Unique evaluated configs (deduped) | 67 |
| Current champion | n=46, η=72.628, η_pfa=240.04 |
| Champion age (unique evals since found) | 3 |
| Total champion updates | 5 |
| Last 3 champion jump sizes | +44.5%, +15.5%, +4.7% |
| Updated c-law fit | η = 1.888·η_pfa^0.650 (R²=0.966, n=16) |
| Bound-corner PFA ceiling | η_pfa≈697 (confirms prior figure) |
| Fit-implied η at that ceiling | ≈133 (optimistic — untested f-regime) |
| Realistic 30-eval extrapolation | η≈75–85 |
| Dominant param driver | hod (r=0.78 raw / 0.95 log), pinned at physical fab bound |
| Total wall time so far | 595,080s ≈ 6.89 days |
| T1-14b verdict | hold — champion still improving, don't freeze yet |
