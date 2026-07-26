# run-001 trajectory analysis (CPU-only prep for T1-14b)

**Date:** 2026-07-25 (T1-21), refreshed 2026-07-26 (T1-22)
**Source:** `data/t1_cmaes/run-001/evals.jsonl`, snapshot at 109 lines (79 `status:ok`, 28 `error`, 2 meta headers) — most recent completed eval is n=54. (The T1-22 brief quoted 107/79 lines; the file had already grown to 109 by the time this refresh ran — CMA-ES is a live background process. 79-completed count matched, so the brief's other figures were treated as trustworthy and verified below rather than re-derived from scratch.)
**Purpose:** convergence read, updated c-law fit, param-driver check, extrapolation, and a verify-winner recommendation for T1-14b. CPU-only — no SCUFF-EM invoked; `eta_pfa` values used below are the analytic PFA figures already logged by `profile_mesh`, or (for the bound-corner ceiling) recomputed the same way.

---

## 0. Data-integrity note (dedup)

`n` is **not a reliable unique key** — the known CMA-ES resume/checkpoint bug (flagged in `cma_analysis.md` §0 and STATE.md) causes some generation indices to repeat after a restart:

- **7 configs** are exact re-logs of an already-recorded eval (identical `config_hash`, second copy has `t_wall_s=0.0` — a cache replay, not a re-run; no double-counted compute) — unchanged since T1-21.
- **24 `n` labels now cover more than one distinct `config_hash`** (up from 22) — the internal counter reset on resume and reused old labels for new genomes.

**79 `ok` rows → 72 unique evaluated configs** (up from 74/67 at T1-21 — 5 new unique evals landed: n=49, 50, 51, 53, 54; n=52 errored, see §1). All analysis below dedups by `config_hash` and orders by file line (append order), which is the only reliable chronological proxy once `n` resets. This does not change which config is champion — dedup and raw both agree the top point is still `config_hash dfdad018...` — but it does change the shape of the convergence curve, so don't trust an `n`-indexed plot at face value.

**Error breakdown (28, up from 27):** 19 are free geometry rejects (`corner radius does not fit`, 0s cost, C1 constraint working as intended), 9 are Docker timeouts (unchanged — no new timeouts since T1-21; real cost: ~129,606s / ~36h total, ~14,400s avg each). Total wall time spent so far: **656,228s ≈ 7.60 days** across the run (up from 6.89 days).

---

## 1. Convergence analysis

![convergence](figures/t1-run-001-convergence.png)

Running best (chronological, deduped, 72 unique evals):

| unique idx | n label | η | Δ vs prior champ | config_hash |
|---:|---:|---:|---:|---|
| 0 | 0 | 36.72 | — (first) | d456f754... |
| 37 | 9 | 41.56 | +13.2% | d36272e2... |
| 54 | 31 | 60.03 | +44.5% | 9febb7e3... |
| 60 | 39 | 69.34 | +15.5% | 11927d12... |
| 64 | 46 | **72.63** | +4.7% | dfdad018... |

No new champion since T1-21 (idx 64). Notable non-champion points since then (best-of-batch, still short of 72.63): n=54 η=55.95 (idx 71, the new run end), n=50 η=48.66, n=49 η=42.36. **The champion is now 7 unique evals old** (idx 65–71 all fell short) — longer than the 4-eval gap that preceded it, but still inside the range of real historical gaps (37, 17, 6, 4 — see below), so this alone is not yet strong evidence of a stall.

**Verdict: cooling, no longer clearly climbing, not yet confirmed stalled.** At T1-21 the champion was only 3 evals old; it's now 7 evals old with no update, which is the first time in this run's history the "evals since last champion" count has *grown* past the immediately preceding gap (4) without a new champion arriving in between — a genuinely different signal than T1-21 saw. Champion-jump sizes were already shrinking geometrically (44.5%→15.5%→4.7%), consistent with either late-stage fine convergence *or* an approaching plateau — this data alone can't distinguish the two yet. This is exactly the ambiguity Part B's stability gate is built to resolve mechanically rather than by eyeballing it each time.

---

## 2. η vs η_pfa scaling — updated c-law fit

Champion (n=46) has `eta_pfa_profile = 240.04` (its own `η_pfa`, logged directly — no recomputation needed).

Re-running the regression on the now-larger deep-eval set (`η_pfa > 50`, deduped): **19 points** vs T1-21's 16 / T1-17's original 11. Three new points, all below the champion in both η and η_pfa:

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
| **49** | **42.36** | **105.35** | **0.402** | 1.700 | 0.493 | 89.46 | 8.466 |
| 0 | 36.72 | 105.82 | 0.347 | 1.769 | 0.390 | 84.05 | 5.075 |
| 29 | 39.18 | 108.44 | 0.361 | 1.759 | 0.443 | 83.12 | 5.420 |
| 9 | 41.56 | 117.39 | 0.354 | 1.768 | 0.357 | 86.77 | 6.251 |
| 41 | 42.68 | 121.28 | 0.352 | 1.744 | 0.343 | 89.50 | 5.793 |
| **50** | **48.66** | **143.88** | **0.338** | 1.774 | 0.382 | 87.15 | 6.689 |
| 34 | 46.28 | 150.93 | 0.307 | 1.783 | 0.403 | 84.99 | 5.326 |
| **54** | **55.95** | **156.15** | **0.358** | 1.741 | 0.513 | 86.75 | 6.502 |
| 31 | 60.03 | 195.85 | 0.307 | 1.780 | 0.367 | 88.81 | 5.371 |
| **46** | **72.63** | **240.04** | **0.303** | 1.779 | 0.426 | 89.47 | 6.080 |
| 39 | 69.34 | 274.90 | 0.252 | 1.800 | 0.365 | 89.30 | 5.015 |

**New fit: η = 1.816 · η_pfa^0.661** (R² = 0.959 in log-log), vs T1-21's `a=1.888, b=0.650` and T1-17's original `a=2.103, b=0.624` — the exponent keeps drifting up slightly (0.624→0.650→0.661) each time more high-η_pfa points get added, while R² has eased down a touch (0.966→0.959) as the new points (n=49/50/54) sit a bit off the T1-21 line. **Power law still holds**, drift is modest and in a consistent direction rather than noisy.

n=54 (η=55.95, f=0.513, ratio=0.358) is a genuinely interesting new point: it's the highest-f deep eval in the "hot" hod>1.6 region that also lands a competitive η — the two next-highest-f points in that region (n=22 f=0.528, n=32 f=0.506) both score much lower (η=26.1, 28.5). Read with caution (n=1 in the higher-f zone at this quality level), but worth flagging as a lead for run-002 or a future f-focused sweep rather than assuming f's negative correlation (§3) is a flat wall.

The champion (n=46) still sits **above** the fit: predicted η at its η_pfa=240.04 is now 67.8 (was 66.5 at T1-21), actual is 72.6 (+7.1%, down slightly from +9% as the fit line drifts closer to it).

Extrapolations from the new fit:

| η_pfa | η (fit) |
|------:|--------:|
| 300 | 78.6 |
| 400 | 95.0 |
| 500 | 110.1 |
| 600 | 124.2 |
| **697 (bound-corner ceiling, see §4)** | **137.1** |
| 800 | 150.2 |

---

## 3. Parameter correlation — what drives η

Pearson correlation across all 72 unique evals (raw η and log η) — essentially unchanged from T1-21's 67-eval snapshot:

| param | r(param, η) | r(param, log η) | champion value | frac. of bound range |
|---|---:|---:|---:|---:|
| **hod** | **0.787** | **0.955** | 1.779 | **98.7%** (bound: 0.2–1.8) |
| alpha_deg | 0.362 | 0.479 | 89.47° | **99.9%** (bound: 60–89.5°) |
| f | −0.143 | −0.205 | 0.426 | 37.6% (bound: 0.2–0.8) |
| r_nm | 0.064 | 0.112 | 6.080 | 10.8% (bound: 5–15) |

The new evals (n=49/50/54) all sit at high hod (1.70–1.78) and produce competitive-but-not-champion η, reinforcing rather than shifting the picture. Note n=54's f=0.513 is the highest-f point yet paired with a strong η in the hot hod-region (see §2) — worth watching in case `f`'s weak negative correlation is being pulled down by the earlier low-hod exploration points rather than reflecting the local trend near the champion.

**hod is the dominant driver by a wide margin**, and both `hod` and `alpha_deg` are **pinned against their upper bounds** across essentially every top performer (top-10 by η all sit at hod > 1.66, alpha > 83°, most > 88°). This is not a search artifact to "fix" by loosening bounds — both bounds are physically derived (`scripts/t1_cmaes.py` comments: hod's 1.8 ceiling comes from the C1 min-local-gap-≥5nm fab constraint at fixed 50nm gap; alpha's outer envelope of 89.5° is likewise fab/wall-fit limited). **The champion is sitting at the physical edge of the buildable trapezoid family, not at an arbitrary search-box edge.** `f` and `r_nm` are not pinned and still have real headroom the search hasn't fully exploited.

---

## 4. Trajectory model / extrapolation

Two distinct extrapolations, which should not be conflated. Both are essentially unchanged from T1-21 since 8 evals of new data (5 unique) didn't move the champion:

**(a) Near-term (30 more evals, current search regime).** Champion-jump sizes decayed ~0.3× each step through T1-21 (44.5%→15.5%→4.7%); T1-22's data adds a 7-eval stretch with *zero* jumps rather than a smaller one, which is also consistent with the decay model (a ~1-2% next jump could easily take several more evals to land by chance) but is starting to look more like the front edge of a plateau. **Realistic ceiling from continuing the run as-is is still roughly η≈75–85**, but confidence in "still climbing" is lower now than at T1-21 — see §5's stability gate for how to resolve this mechanically rather than re-eyeballing it each refresh.

**(b) Theoretical/bound-corner ceiling.** Unchanged from T1-21: the CPU-only PFA grid scan (`profile_mesh.trapezoid(...).eta_pfa()`, no SCUFF-EM) over the full bound box found **max achievable η_pfa ≈ 692–697** at `hod=1.8, f≈0.775, alpha=89.5°, r=5.0nm`, matching the previously-referenced "trapezoid ceiling η_pfa=697." Feeding 697 into the §2 fit now gives **η≈137.1** (was 132.9).

**These two don't agree, and (b) should be treated as optimistic, not a target.** Every deep eval we actually have — even the new ones — sits at `f` in [0.29, 0.53]; n=54's f=0.513 is the closest anyone's gotten to the PFA-optimal corner `f≈0.775` and it's still 0.26 short. The whole reason the c-law fit exists (η/η_pfa ratio decaying with η_pfa) is that PFA overpredicts real performance increasingly badly as geometry gets more aggressive. Treat η≈135 as an upper bound on the upper bound, not a forecast; η≈75–85 is still the better working estimate for "30 more evals," with the caveat above that this run may be closer to a plateau than T1-21 suggested.

---

## 5. T1-14b verify-winner prep

**Current champion:** n=46, `config_hash dfdad018d3baf180`, η=72.628, η_pfa=240.04, `hod=1.7792, f=0.4255, alpha_deg=89.4725, r_nm=6.0800`. Unchanged since T1-21.

**Recommendation: still hold, but the gate is now close — check mechanically, don't eyeball.** At T1-21 the champion was 3 evals old and clearly still climbing; it's now 7 evals old with no update, which is a real change in signal even though it's not yet conclusive (§1). Rather than re-judging this by eye each refresh, T1-22 built a concrete, scriptable gate — see §6.

**Also note (independent of champion freshness):** T1-14b's queue entry (`.claude/TASK_QUEUE.md`) already explicitly gates on *the run finishing*, not just champion stability — Docker is single-owner and run-001's evals are still consuming it. §6's script answers "would freezing the champion be premature," which is necessary but not sufficient; the container also has to actually be free.

---

## 6. T1-14b verify-winner gate criteria (T1-22 Part B)

### What N, and why

**N = 15 unique completed evals without a new champion.**

Justification, from the run's own history rather than a round-number guess:

- **Historical champion-jump gaps** (unique-eval-index deltas between successive champions, §1): 37, 17, 6, 4, and now an open-ended run of 7+ with no jump yet. The three most recent *real* gaps (17, 6, 4) bracket a plausible "still converging" range; 15 sits just inside the top of that range (below the 17-eval gap that still produced a genuine improvement) so it won't trigger a false stall during a normal converging phase, but it's comfortably past the two shortest recent gaps (6, 4) so it won't wait forever either.
- **Eval cost**: average completed eval costs ~6,666s (~1.85h) wall time (79 ok evals, 656,228s total run time incl. errors). 15 evals ≈ 25–28h (~1.1–1.2 days) of additional wait if the run is in fact stalled — a modest tax against wasting the far more expensive verify-winner ladder.
- **Docker verify-winner cost**: `verify_winner()` (`scripts/t1_cmaes.py`) runs at minimum one ny16 re-evaluation of the champion geometry (higher mesh resolution than the ny8 search loop) plus, if no ny16 flat baseline exists yet, one additional ny16 flat-plate run — both meaningfully more expensive per-eval than the ny8 search (resolution roughly doubles in each transverse direction). This is a few-hour, not multi-day, one-time cost, but it's exactly the kind of run you don't want to spend twice because the champion moved.
- **Error rate**: 28/109 attempts so far are errors (19 free geometry rejects, 9 costly ~4h Docker timeouts) — roughly a quarter of attempts don't produce a usable eval, so "N unique completed evals" will in practice take somewhat longer in wall-clock terms than N × mean-eval-time; the N=15 threshold is defined on *completed* evals specifically so this doesn't need separate handling.

### Exact trigger

Champion is **stable** (ready to verify) when: the number of unique `status:ok` evals (deduped by `config_hash`, in file order) since the current best-η eval is **≥ 15**. Otherwise **still improving** (hold).

### Gate script

`scripts/check-champion-stable.py` — dedups by `config_hash` per §0, finds the max-η row, counts unique evals since it, and exit-codes on the N=15 threshold (overridable via `--n`):

```
$ python scripts/check-champion-stable.py
STILL IMPROVING: champion n=46 eta=72.628 config_hash=dfdad018d3baf180 -- 7/15 unique evals since last improvement (72 unique evals total)
$ echo $?
1
```

Exit 0 (stable) / exit 1 (still improving) / exit 2 (no data) — suitable for a shell gate in a dispatch script (`scripts/dispatch_iter5.sh`-style), e.g. `check-champion-stable.py || exit 0  # not ready, defer T1-14b`.

---

## Dashboard

| Metric | Value |
|---|---|
| Total lines / ok / error / meta | 109 / 79 / 28 / 2 |
| Unique evaluated configs (deduped) | 72 |
| Current champion | n=46, η=72.628, η_pfa=240.04 |
| Champion age (unique evals since found) | 7 |
| Total champion updates | 5 |
| Last 3 champion jump sizes | +44.5%, +15.5%, +4.7% (then 0 for 7 evals) |
| Updated c-law fit | η = 1.816·η_pfa^0.661 (R²=0.959, n=19) |
| Bound-corner PFA ceiling | η_pfa≈697 (confirms prior figure) |
| Fit-implied η at that ceiling | ≈137 (optimistic — untested f-regime) |
| Realistic 30-eval extrapolation | η≈75–85 (lower confidence than T1-21) |
| Dominant param driver | hod (r=0.79 raw / 0.96 log), pinned at physical fab bound |
| Total wall time so far | 656,228s ≈ 7.60 days |
| T1-14b stability gate | N=15 unique evals w/o new champion (`scripts/check-champion-stable.py`) |
| T1-14b verdict (as of this refresh) | hold — 7/15, not yet stable |
