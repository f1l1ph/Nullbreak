---
tags: [t1, t2, literature, protocol, p3, tooling]
type: protocol
status: active
date: 2026-08-29
source: lever-roadmap §9 P3 (PURSUE, cheap) · TASK_QUEUE Q-73 · companion to the FROZEN docs/lit-watch-protocol.md (Q-25)
---

# P3 literature watch — scripted query companion

## 0. What this document is, and is not

`docs/lit-watch-protocol.md` (Q-25, frozen 2026-08-25) is the **protocol of
record**: it owns the four scan areas, the CLOSED / REOPENS LEVER /
MEASUREMENT INPUT classification rubric, the rules of evidence and the report
skeleton. **Nothing here supersedes it and nothing here edits it.**

This memo owns exactly one step of that protocol: the **deterministic search**
— which queries are run, against which sources, with which green controls, and
what a normal month's hit count looks like. It exists so the monthly scan
(Q-25M) starts from a reproducible count-diff instead of an ad-hoc search, and
so that a run that *looks* empty can be told apart from a run whose pipe is
broken.

Division of labour, one line: **this memo finds the candidates; the frozen
protocol decides what they mean.**

## 1. Artifacts

| Thing | Path |
|---|---|
| Query matrix (single source of truth) | `scripts/p3_watch_queries.json` |
| Shared plumbing (validation, bands, diff) | `scripts/p3_watch_common.py` |
| arXiv lane (primary) | `scripts/p3_watch_arxiv.py` |
| OpenAlex lane (secondary) | `scripts/p3_watch_openalex.py` |
| Semantic Scholar lane (fallback for OpenAlex) | `scripts/p3_watch_scholar.py` |
| Calibration baselines + monthly run JSON | `data/artifacts/q73/` |

Stdlib only. CPU-only, no Docker, no new dependencies, no API key.

## 2. How the monthly scan runs

```bash
source .venv/bin/activate
# 1. primary lane, diffed against the frozen baseline (~11 min, 71 requests)
python scripts/p3_watch_arxiv.py --outdir data/artifacts/q73 \
    --baseline data/artifacts/q73/p3-arxiv-20260829T221001Z-cal.json
# 2. journal lane; on HTTP 429 it aborts with exit 3 -> go to 3.
python scripts/p3_watch_openalex.py --outdir data/artifacts/q73
# 3. fallback lane (has its own green controls; a switched run is still valid)
python scripts/p3_watch_scholar.py --outdir data/artifacts/q73 \
    --baseline data/artifacts/q73/p3-scholar-20260829T220338Z-cal.json
```

Then apply the **frozen** rubric to whatever `NEW`/`OVER-BAND` lines the diff
printed, and write the report where `docs/lit-watch-protocol.md` says it goes.
Re-run with `--rate` once every ~6 months to refresh the expected bands.

Exit codes: `0` valid · `2` **INVALID** (a green control returned 0 — the pipe
is broken, the run's zeros mean nothing, fix and re-run) · `3` source blocked.

## 3. Query matrix

41 queries: 4 areas × (7–8 primary + 2–4 green controls). Full text lives in
`scripts/p3_watch_queries.json`; the areas and their intent:

| Area | Key | Primary queries | Green controls |
|---|---|---|---|
| (a) Ir optical data — bulk-density ε₂ over 10–25 eV; Feibelman d-parameters for 5d metals | `a_ir_optics` | A-1…A-7 (Ir × {optical constants, dielectric function, ellipsometry, EUV}, platinum-group closure query, Feibelman d-parameters, quantum surface response) | `all:iridium`, `all:ellipsometry`, `all:"optical constants"`, `gold AND "dielectric function"` (Q-68 anchor) |
| (b) Thin-film / small-gap Casimir — ε(iξ) of 2–4 ML films, sub-5-nm Casimir | `b_thinfilm` | B-1…B-8 (Casimir × thin film × ε, ultrathin ε, sub-nanometer Casimir, monolayer metal ε, EELS film ε, percolation optics, Lifshitz multilayer, Casimir adhesion) | `all:Casimir`, `all:"thin film"`, `all:"dielectric function"` |
| (c) QEI — anything touching the Ford–Roman τ⁻⁴ scaling | `c_qei` | C-1…C-8 (QEI sing./plur., QNEC, quantum interest, ANEC, Fewster line, "Ford-Roman", sampling function × negative energy) | `all:"energy conditions"`, `all:"negative energy density"` |
| (d) Warp / soliton | `d_soliton` | **D-1…D-9 = the frozen Q-45 §5.3 set, reused verbatim** (see `data/research/agent_reports/literature_miner/2026-08-27-soliton-landscape-baseline.md`) | D-1 `"warp drive"` and D-3 `alcubierre` double as controls |

Design rules inherited from Q-45/Q-68/Q-70 and enforced in code:

- **arXiv counts are all-time**; the monthly delta is the signal. OpenAlex and
  Semantic Scholar are windowed from 2015 (century-deep corpora).
- **Every zero must be paired with a control sharing its conjuncts.** A-2/A-3
  return 0 *and* `all:iridium`=318 and `all:ellipsometry`=561 return non-zero
  ⇒ the AND operator works and the zero is real.
- **OpenAlex: `filter=title_and_abstract.search:` only** (plain `search=` is
  relevance-fuzzy, its counts are meaningless), **≤ 3 conjuncts** (the boolean
  parser silently degrades to the empty set above ~4).
- **arXiv: HTTPS only** (`http://` 301s to a 0-byte body that mimics "no
  results"), `max_results ≥ 1` (0 → HTTP 500, and retrying that earns a 429
  IP block), **≥ 8 s spacing, strictly sequential**, and **never** an ad-hoc
  arXiv query while the battery is in flight.
- **ADS is excluded**: `api.adsabs.harvard.edu` returns HTTP 401 without a
  token and no token is provisioned (confirmed twice). Provisioning one is a
  free upgrade for a future cycle, not a blocker.
- Crossref is excluded as a *discovery* tool (no boolean mode; returns a
  relevance slice of a six-figure candidate set — P3a §1.3). It stays a
  DOI-resolution tool.

## 4. Green controls — the INVALID rule

Each area carries 2–4 broad queries marked `control: true`. They are asserted
non-zero **at runtime**. If any returns 0 or an error:

> the run is marked `valid: false` in its JSON, the script exits non-zero, and
> **the run is INVALID — not "no hits"**. Its zeros carry no information about
> the literature. Fix the pipe and re-run before writing any report.

This is the single most important line in this memo. Every previous scan on
this box that reported an empty area did so with a control receipt; the
scripts now make that structural instead of optional.

## 5. Calibration run — 2026-08-29 (the expected hit ranges)

Live run, this box, CPU-only. Wall-clock ≈ **13 min** for all three lanes
(arXiv 71 requests / 10.5 min; Scholar 41 requests / 2.6 min; OpenAlex 1 s to
blocked) — comfortably inside the roadmap's 1 h/month P3 budget.

| Lane | Run file | Verdict |
|---|---|---|
| arXiv | `data/artifacts/q73/p3-arxiv-20260829T221001Z-cal.json` | **VALID** (4/4 + 3/3 + 2/2 + 2/2 controls non-zero) |
| Semantic Scholar | `data/artifacts/q73/p3-scholar-20260829T220338Z-cal.json` | **VALID** (all 8 controls non-zero) |
| OpenAlex | `data/artifacts/q73/p3-openalex-20260829T220345Z-cal.json` | **BLOCKED** — HTTP 429 on the first request, exit 3 |

### 5.1 Green-control anchors (arXiv, all-time, 2026-08-29)

| Control | Count | Cross-check |
|---|---|---|
| `all:iridium` | **318** | Q-68 recorded 304 for a 2015–2026 window; P3a recorded `abs:iridium` = 293 all-time. Consistent, not a discrepancy — different field prefix / window. |
| `all:ellipsometry` | **561** | **exact match** to P3a §1.1 CTRL2 (same day, all-time). |
| `all:"optical constants"` | 302 | — |
| `gold AND "dielectric function"` | **42** | Q-68 recorded 34 windowed 2015–2026. |
| `all:Casimir` | **5975** | Q-68 recorded 3797 windowed 2015–2026. |
| `all:"thin film"` | 15113 | — |
| `all:"dielectric function"` | 1339 | — |
| `all:"energy conditions"` | 3514 | — |
| `all:"negative energy density"` | 262 | — |
| `all:"warp drive"` (D-1) | 120 | — |
| `all:alcubierre` (D-3) | 153 | — |

### 5.2 Per-query baseline and expected monthly band

`count` = all-time arXiv total on 2026-08-29. `r12` = hits in the trailing 12
months. `λ` = r12/12 = measured monthly arrival rate. `band` = the "this is a
normal month" upper edge, ⌈λ + 2√λ + 2⌉ — a crude Poisson tail, a **review
trigger**, never a result.

| id | query (arXiv) | count | r12 | band | newest at baseline |
|---|---|---|---|---|---|
| A-1 | `iridium AND "optical constants"` | 1 | 0 | 0–2 | 2210.05369 (2022-10-11) |
| A-2 | `iridium AND "dielectric function"` | **0** | 0 | 0–2 | — |
| A-3 | `iridium AND ellipsometry` | **0** | 0 | 0–2 | — |
| A-4 | `iridium AND "extreme ultraviolet"` | **0** | 0 | 0–2 | — |
| A-5 | `"optical constants" AND "platinum group"` | **0** | 0 | 0–2 | — |
| A-6 | `Feibelman AND parameters` | 22 | 3 | 0–4 | 2608.18856 (2026-08-19) |
| A-7 | `abs:"quantum surface response"` | 4 | 0 | 0–2 | 2409.16616 (2024-09-25) |
| B-1 | `Casimir AND "thin film" AND "dielectric function"` | 4 | 0 | 0–2 | 2309.08240 (2023-09-15) |
| B-2 | `abs:ultrathin AND abs:"dielectric function"` | 11 | 1 | 0–3 | 2512.03710 (2025-12-03) |
| B-3 | `Casimir AND "sub-nanometer"` | **0** | 0 | 0–2 | — |
| B-4 | `monolayer AND "dielectric function" AND metal` | 31 | 4 | 0–4 | 2607.05371 (2026-07-06) |
| B-5 | `"electron energy loss" AND film AND "dielectric function"` | 7 | 0 | 0–2 | 2405.19966 (2024-05-30) |
| B-6 | `"thin metal film" AND percolation AND optical` | 1 | 0 | 0–2 | 0808.2739 (2008-08-20) |
| B-7 | `Lifshitz AND "thin film" AND Casimir` | 8 | 0 | 0–2 | 2309.08240 (2023-09-15) |
| B-8 | `Casimir AND adhesion` | 12 | 0 | 0–2 | 2303.02292 (2023-03-04) |
| C-1 | `"quantum energy inequality"` | 50 | 3 | 0–4 | 2604.04173 (2026-04-05) |
| C-2 | `"quantum energy inequalities"` | 50 | 3 | 0–4 | 2604.04173 (2026-04-05) |
| C-3 | `abs:"quantum null energy condition"` | 56 | 5 | 0–4 | 2607.07799 (2026-07-08) |
| C-4 | `abs:"quantum interest"` | 14 | 0 | 0–2 | 2005.09182 (2020-05-18) |
| C-5 | `abs:"averaged null energy condition"` | 114 | 9 | 0–5 | 2607.28738 (2026-07-30) |
| C-6 | `Fewster AND inequality` | 45 | 0 | 0–2 | 2503.24068 (2025-03-31) |
| C-7 | `"Ford-Roman"` | 8 | 2 | 0–3 | 2608.11817 (2026-08-12) |
| C-8 | `abs:"sampling function" AND abs:"negative energy"` | 3 | 0 | 0–2 | 1806.01269 (2018-06-03) |
| D-1 | `"warp drive"` | 120 | 5 | 0–4 | 2608.10800 (2026-08-11) |
| D-2 | `"warp metric"` | 69 | 5 | 0–4 | 2607.01777 (2026-07-02, ML noise) |
| D-3 | `alcubierre` | 153 | — | ctrl | 2608.08213 (2026-08-08) |
| D-4 | `abs:soliton AND abs:"negative energy"` | 31 | 1 | 0–3 | 2602.12210 (2026-02-12) |
| D-5 | `abs:"warp bubble"` | 29 | 4 | 0–4 | 2608.08213 (2026-08-08) |
| D-6 | `abs:"energy conditions" AND abs:warp` | 77 | 8 | 0–5 | 2606.22531 (2026-06-21) |
| D-7 | `"warp shell"` | 2 | 1 | 0–3 | 2605.25417 (2026-05-25) |
| D-8 | `abs:"positive energy" AND abs:warp` | 10 | 2 | 0–3 | 2606.22531 (2026-06-21) |
| D-9 | `abs:"exotic matter" AND abs:soliton` | 2 | 0 | 0–2 | 2505.20331 (2025-05-24) |

Per-area totals (arXiv, primary queries only; the per-area band double-counts
papers that hit several queries, so treat it as an upper edge):

| Area | Σ count | Σ r12 | λ/month | area band |
|---|---|---|---|---|
| (a) Ir optics | 27 | 3 | 0.25 | 0–4 |
| (b) thin film | 74 | 5 | 0.42 | 0–4 |
| (c) QEI | 340 | 22 | 1.83 | 0–7 |
| (d) soliton | 220 | 21 | 1.75 | 0–7 |

Semantic Scholar totals (2015–, primary queries only), for the fallback lane's
own baseline: (a) 99 · (b) 275 · (c) 272 · (d) 190.

**Reading the ranges honestly.** These are *arrival rates*, not relevance
rates. Area (a)'s λ = 0.25/month is the whole point: the Ir-optics literature
is a few papers a year, so a single new hit is worth reading in full. Area
(c)'s λ = 1.83/month is mostly QNEC/ANEC traffic that has never touched the
τ⁻⁴ worldline bound; volume there is background, not signal.

### 5.3 Baseline reproduction — the protocol's own validation

The scripted area-(d) lane reproduced the **frozen Q-45 §5.3 newest-hit table
9/9 exactly** (D-1 2608.10800 · D-2 ML noise · D-3 2608.08213 · D-4
2602.12210 · D-5 2608.08213 · D-6 2606.22531 · D-7 2605.25417 · D-8
2606.22531 · D-9 2505.20331). Area (a) reproduced P3a §1.1 exactly as well
(A-1 = 1 = 2210.05369; A-2/A-3 = 0 against live controls; `all:ellipsometry`
= 561 to the unit). **The scripts reproduce two independently hand-run frozen
baselines with zero drift** — that is what licenses using their diffs as the
monthly signal.

### 5.4 Surprises worth recording

1. **OpenAlex was already blocked** before this session ran a single OpenAlex
   query — the Q-70 429 has not cleared. The fallback path is therefore not
   hypothetical: it is the *default* on this box until further notice. The
   Semantic Scholar lane returned all 41 rows with all controls green.
2. **Semantic Scholar has real recall where arXiv has none.** `Casimir AND
   "sub-nanometer"` is 0 on arXiv but 2 on S2; `iridium AND "dielectric
   function"` is 0 on arXiv but 3 on S2. Areas (a) and (b) are
   **journal-dominated**; running only the arXiv lane would systematically
   under-see exactly the two areas where our error bars live.
3. **Publication dates from S2/OpenAlex can be in the future** (journal issue
   dating: hits dated 2026-11 appeared on 2026-08-29). arXiv `submittedDate`
   cannot. Do not read a future date as an error.
4. **B-6 (`"thin metal film" AND percolation AND optical`) newest hit is from
   2008.** The percolation-optics channel that carries the Q-31 ALD bracket
   (−0.33…−0.52 orders) has essentially no preprint traffic. Verified
   absence, not a broken query (controls green, S2 gives 23).
5. **The calibration surfaced 8 arXiv items in areas (b)/(c) that are not on
   the repo record** (below). They are **not classified here** — classification
   is the frozen protocol's job and requires reading them. They are handed to
   scan 002 as a pre-loaded review list.

### 5.5 Carry-forward review list for scan 002 (UNCLASSIFIED)

| id | area | title | on record? |
|---|---|---|---|
| 2607.07799 | c | No off-diagonal quantum focusing for Rényi divergences | no |
| 2605.15272 | c | A general proof of integer Rényi QNEC | no |
| 2601.18860 | c | Towards a Proof of the Improved Quantum Null Energy Condition | no |
| 2510.13961 | c | Tests of restricted Quantum Focusing and a new CFT bound | no |
| 2607.28738 | c | Obstructions to Traversable Wormholes in Einstein-Dirac Theory | no |
| 2605.18965 | c | Affine ANEC selects the closed FRW branch for geodesically complete cosmology | no |
| 2512.22928 | c | Area Monotonicity of Wormhole Throats and a Geometric Bound on Information Transfer | no |
| 2512.03710 | b | Tailoring the morphology of ultrathin bismuth films around percolation | no |

Triage note (a statement about titles, **not** a verdict): every (c) item is a
QNEC / quantum-focusing / ANEC result, i.e. bounds on **null**-smeared energy.
`litwatch-001` already established that this family is a different observable
from the sharp-time **timelike-worldline** T₀₀ bound whose τ⁻⁴ scaling is our
falsifier. None can trip §7's C-trigger on its title alone. Scan 002 reads
them and rules.

## 6. Escalation thresholds

Escalation means **file a task**. It never means editing a frozen doc, and it
never means changing a number of record (12.64 / 15.24) in place.

### 6.1 Universal gates (all areas)

| Gate | Condition | Action |
|---|---|---|
| G-INVALID | any green control = 0 / error | run is INVALID; fix pipe, re-run; do **not** report zeros |
| G-BAND | a query's monthly count delta exceeds its band (§5.2) | read the new hits in full before writing the report; the band is a reading trigger, not a finding |
| G-TRUNC | count delta > `--newest` window | re-run that query with a larger `--newest`; the new-id list is a floor, not the truth |
| G-F3 | a hit claims a QI violation / free energy / reactionless thrust | classify skeptically (F1–F4); a QI-violating "result" is a bug, not a discovery |

### 6.2 Per-area triggers, tied to the three roadmap §9 falsifiers

**(a) Ir optical data** → falsifier *"a material with ε(iξ) ≫ Ir above
100 eV"*.
- **REOPENS LEVER** if a hit reports **measured** optical constants of any
  material whose ε(iξ) exceeds Ir's above 100 eV. File a task to re-price the
  N8 floor; do not touch 12.6356 in place.
- **MEASUREMENT INPUT** if a hit reports a modern **bulk-density** Ir ε₂
  measurement anywhere in 10–25 eV (the one missing measurement), or
  Feibelman d-parameters for Ir or another 5d metal. Either tightens the P2
  band (currently ±0.1411 orders) — file a task against the band, not the
  central value.
- Reference threshold for "material": the Ir floor already sits 1.85 orders
  below the perfect-mirror theorem ceiling, which needs 24× Ir electron
  density. A candidate that cannot plausibly clear that arithmetic is
  CLOSED on sight.

**(b) Thin film / small gap** → the Q-36 one-sided-down film systematic.
- **MEASUREMENT INPUT** for any measured ε(ω) or ε(iξ) of a metal film
  ≤ 2.5 nm, *especially* one extending above 6.6 eV — every dataset on record
  stops at ≤ 6.6 eV and ≥ 1.6 nm, and the floor samples far higher.
- **Escalate (file a task)** if such a dataset would move the film systematic
  by **> 0.3 orders** — the threshold Q-36 already pre-registered.
- Also escalate a sub-5-nm Casimir **measurement** (not calculation) at metal
  surfaces: it is a direct test of the supply floor's regime.

**(c) QEI** → falsifier *"a QEI result changing the τ⁻⁴ scaling"*.
- **REOPENS LEVER** — and escalate to Filip the same day — only if a hit
  states a lower bound on the **T₀₀ of a quantized field smeared against a
  smooth sampling function on a timelike worldline in 4D** with a τ-power
  **< 4** (or proves no such bound exists). That would re-open the entire
  dynamic/driven class the roadmap priced at ≤ 0.4 orders.
- **CLOSED, with a note** for the near-misses that dominate the traffic:
  null-smeared bounds (QNEC/ANEC/quantum focusing), detector-heat bounds,
  non-minimal-coupling loopholes, large-N CFT C_T-scaling results. Record
  them; they are not the falsifier. (`litwatch-001` precedent: Palessandro
  2608.11817 bounds detector heat, not the standard smeared energy.)
- **MEASUREMENT INPUT** for worldtube / spacetime-volume QEIs — those feed the
  demand-side analysis directly.

**(d) Warp / soliton** → falsifier *"a T2 family within ~12 orders of the N8
supply floor at its own τ"*. Use the frozen Q-45 §2.3 arms verbatim:
- Grade every candidate on the ladder of record, log₁₀(ρ_req / 1.4559e7 J/m³).
  If the paper quotes only geometrized/code units, grade `n/a` — do not invent
  a conversion.
- **Arm B < 20 orders → escalate; < 15 orders → escalate to Filip same day.**
  **Arm C** (an S1-A boundary constraint shown loose) → escalate.
- **Frame check first**: an energy-condition verification done only in the
  Eulerian frame is directional, not a result (arXiv:2602.18023 found ~72 % of
  WEC violations invisible to that check). A "positive-energy" headline that
  has not been checked for boosted observers does not enter the demand table.
- Superluminal claims: record, do not price (F4-adjacent). Claimed QI
  violation: bug (F3).

## 7. Maintenance

- The query matrix is **versioned** (`config_version`). Adding a query is
  fine; **changing or deleting one breaks its baseline** — bump the version,
  say so in the next report, and re-calibrate that query with `--rate`.
- Re-run `--rate` every ~6 months, or immediately after any matrix change, so
  the bands track reality.
- If OpenAlex ever unblocks, run its lane once with `--rate` to give it a
  proper baseline of its own; until then the Semantic Scholar baseline is the
  journal-side baseline of record.
- An ADS token would add a genuine fourth lane for the journal-dominated
  areas (a) and (b). Free; not provisioned; noted for the owner.

## 8. F1–F4

No energy-extraction, reactionless-thrust or QI-violating claim is made or
adopted anywhere in this protocol; §6.2(c) treats a τ-power < 4 report as a
*claim to be read skeptically and escalated*, never as a result. No date is
attached to any capability (F4). This memo creates **no new number of
record**; 12.6356 and 15.24 are untouched.

### 7.1 `--newest` default raised to 12 (Q-89, 2026-08-31)

`scripts/p3_watch_arxiv.py` now records the newest **12** entries per query
(was 5). Reason: the two deepest area-(c) queries (C-1/C-2) hid ranks 6–12,
which is where Fewster–Thompson 2301.01698 sat (Q-87 §7.1). The area-(c)
arXiv baseline was re-taken at 12 with `--rate`
(`data/artifacts/q73/p3-arxiv-20260831T044356Z-q89-base12c.json`, pointer key
`arxiv_c_qei_newest12`); its 12-month rates match §5.2 exactly, so the bands
stand. Areas (a)/(b)/(d) are still on the 08-29 `--newest 5` baseline —
re-take them at 12 on the next Q-25M run. Never diff a 12-window run against
a 5-window baseline (ranks 6–12 print as spurious NEW). Rank-6–12 rulings for
(c): `coordinator/2026-08-31-p3-watch-baseline-upgrade.md`.
