---
tags: [literature_miner, literature, t2, warp, soliton, s1, q-45, baseline]
type: agent-report (literature scan — window-opening baseline)
date: 2026-08-27
task: Q-45 positive-energy soliton landscape audit — WINDOW-OPENING BASELINE
      (window 2026-08-27 → 2026-09-12; the retrospective sweep of the full
      window runs 2026-09-12 as a separate task)
inputs: coordinator/2026-08-25-literature-watch.md §4 (warp / soliton),
        coordinator/2026-08-26-literature-watch.md (day-2 scan),
        coordinator/2026-08-27-soliton-landscape.md (Q-40 report, commit accc40d),
        diary/2026-08-27-q40-soliton-landscape.md,
        .claude/TASK_QUEUE.md Q-40 (DONE block) and Q-45 (dispatch)
sources: arXiv API (export.arxiv.org, HTTPS), arXiv listing page
        arxiv.org/list/gr-qc/recent, INSPIRE-HEP literature API,
        einstein-online.info (reachability/suitability check)
compute: CPU-only, no Docker, no solver runs. No number of record computed or
         moved; every anchor below is quoted from a frozen repo record.
status: delivered — NEGATIVE RESULT at window opening; no frozen doc edited
---

# Q-45 baseline — soliton landscape at the opening of the 2026-08-27 → 09-12 window

## §0 One-line verdict

**(c) NEGATIVE RESULT. No new soliton solution, no new positive-energy warp
family, and no proof of an S1-A failure mode exists in arXiv or INSPIRE as of
the 2026-08-27 announcement.** The newest warp/soliton item of any kind in
either index is arXiv:2608.10800 (submitted 2026-08-11), already on the Q-40
record. No falsifier fires; no number of record moves; S1 priority unchanged.

---

## §1 Path correction (verify-briefs)

The Q-45 dispatch (`.claude/TASK_QUEUE.md`, Task Q-45) cites
`data/research/agent_reports/literature_miner/2026-08-25-literature-watch.md`.
**That file does not exist.** The literature watches live under `coordinator/`:

| cited (wrong) | actual |
|---|---|
| `literature_miner/2026-08-25-literature-watch.md` | `coordinator/2026-08-25-literature-watch.md` (§4 "Warp / soliton" = the relevant section) |
| — | `coordinator/2026-08-26-literature-watch.md` (day-2 scan; §1 is the warp category) |
| — | `coordinator/2026-08-27-soliton-landscape.md` (the Q-40 report itself; §0 falsifier check, §2 demand table) |

Both watch files were read for this baseline. Recorded here so the 09-12
recount does not repeat the dead-path lookup.

---

## §2 Verified anchors (quoted from the frozen record, not recomputed)

### 2.1 Q-40 figures — the brief's claim is CONFIRMED as written

The dispatch's claim ("soliton landscape best-known demand ≈ 28.72 orders,
8.7 orders clear of the <20-order re-audit trigger") **matches the Q-40 record
exactly.** Sources agree three ways: the Q-40 queue DONE block
(`.claude/TASK_QUEUE.md` L468), the Q-40 report §0/§2
(`coordinator/2026-08-27-soliton-landscape.md`), and the Q-40 diary
(`diary/2026-08-27-q40-soliton-landscape.md`).

| anchor | value | source |
|---|---|---|
| Supply floor of record (N8) | u\*(0.7 nm) = **1.4559e7 J/m³** = 12.64 orders above 1 J/m³-class units | Q-40 §2; N8 / STATE.md |
| Best (lowest) demand derivable from any 2024–2026 publication | **7.70e35 J/m³ = 28.72 orders** above the N8 floor — Clough, Dietrich & Khan, **arXiv:2406.02466**, Alcubierre NR collapse at R = 1 km, v = 0.1, `[calc]` from the paper's own parameters | Q-40 §0, §2 |
| Q-40 re-audit trigger | any family **< 20 orders** above the N8 floor, i.e. demand **< 1.456e27 J/m³** → escalate to Filip | Q-40 §0; Q-40 queue prompt |
| Clearance of the record from the trigger | **8.7 orders** (28.72 − 20) | Q-40 §0 |
| Everything else in the landscape | **33 ± 0.4 orders** | Q-40 §0 |
| Fuchs et al. constant-velocity physical warp shell (CQG 41, 095013) | arXiv:**2405.02709**, ρ = **1.3763e40 J/m³** = **32.98 orders**, Δ = 10 m, δt = 7.6 ns | Q-40 §2 |
| S1-A PolyWarpShell floor (repo) | **1.3638e40 J/m³ = 32.97 orders** (Q-27, best-of-seeds; agrees with Fuchs to **0.9 %**) | Q-40 §3.1 / Q-27 |
| `lentz_smoothed` champion (repo) | 2.2105e40 J/m³ = **33.18 orders** | `docs/qi-analysis.md` via Q-40 §2 |
| "Grow the bubble" escape | closed: reaching the 20-order trigger at v = 0.1 needs R ≈ **2.30e7 m** with a 2.88e6 m wall, τ = 0.096 s, which pushes the QI violation from 68–75 to **84.5 orders** — trades supply orders for QI orders worse than 1:1 | Q-40 §0 |
| Family census 2024–2026 | **no new positive-energy family.** Landscape = Lentz 2021 (triply refuted), Bobrick–Martire 2021, Fell–Heisenberg 2021 (arXiv:2104.06488 = S1-C3), + one descendant, Fuchs et al. 2024 | Q-40 §1 |
| Gaps | portal **~30 orders**, ship **~15 orders** — **unchanged** by Q-40 | Q-40 §0 |

**Rider carried from Q-42 (2026-08-27):** the S1-A floor 1.3638e40 J/m³ is now
labelled a **boundary-transition cost** (the energy-condition price of the
shell's outer surface R2), not a bulk negative-energy density filling the wall.
Magnitude unchanged. Any new paper claiming a "bulk" demand number must be
compared to S1-A on that understanding.

### 2.2 Scope inherited from the 08-25 / 08-26 literature watches

- **Lentz is triply refuted**: Helmerich et al. CQG 2024; the project's own
  Warp Factory run (R3); Celmaster & Rubin **arXiv:2511.18251** (derivation
  errors + WEC violation persists in the corrected geometries). No published
  Lentz reply exists.
- **Best published violation *reduction*: Rodal arXiv:2512.18008**, *GRG* 58, 1
  (2026), peer-reviewed — 38–2,600× (**1.6–3.4 orders**) peak-deficit reduction
  vs Alcubierre/Natário, **still NEC/WEC-violating and superluminal → FTL
  auto-reject** (ground truth). Even ignoring the FTL rejection it is 65–73
  orders short of the measured 68–75-order QI gap.
- **The ~12-order falsifier (a family within ~12 orders of the N8 floor at its
  own τ) did NOT fire** in either watch; nothing approaches it.
- **SSV quantified, not overturned.** SSV = Santiago–Schuster–Visser,
  arXiv:2105.03079 (PRD 105, 064038 (2022)), "generic warp drives violate the
  NEC". An T. Le, **arXiv:2602.18023** (`warpax`, JAX EC toolkit) derives a
  closed −C·v_s² null-deficit scaling law across families and shows
  **Eulerian-frame-only checks miss ~72 % of the WEC violations** a boosted
  observer sees (measured on the Rodal drive). **Grading rule for this window:
  a "positive-energy" or "reduced-demand" claim verified only in the Eulerian
  frame is DIRECTIONAL, not a result** — our own Warp Factory T⁰⁰ pipeline is
  under the same caution (flag F-4). Single-author preprints; treat as
  preliminary.
- Day-2 (08-26) scan: **zero qualifying hits in all four categories**; one
  adjacent note, arXiv:2608.24108 (f(T,τ) traversable wormhole, 2026-08-25) —
  the "effective vs physical source" NEC-relief pattern already closed by S1-C2
  (EiBI). Flag F-6, no action.

### 2.3 Q-45 trigger thresholds — stated, and made well-posed

The Q-45 dispatch names three levels. Two of them are ambiguous as written; the
ambiguity is resolved here on the **Q-26 precedent** (make an ill-posed order
threshold well-posed by anchoring it to the N8 supply floor of record) and
frozen for the 09-12 recount.

**Convention of record: "N orders" means log₁₀(demand / 1.4559e7 J/m³),** i.e.
orders above the N8 supply floor — the same ladder Q-40 and Q-18 use.

| trigger | as dispatched | floor-relative reading (PRIMARY) | literal-density reading (recorded) |
|---|---|---|---|
| portal class | "\|T00_wall\| ≥ 1e30 J/m³ (30 orders)" | 30 orders ⇒ **≥ 1.4559e37 J/m³** | 1e30 J/m³ ⇒ **22.84 orders** |
| Q-40 re-audit | "< 20 orders" | **< 1.4559e27 J/m³** | — |
| contradicts S1-A BOUNDED / ship class | "< 15 orders" | **< 1.4559e22 J/m³** | — |

**Well-posedness finding (flagged, not silently fixed):** the two readings of
the portal trigger differ by 7.16 orders, and *under either reading the trigger
is already satisfied by every family on the Q-40 table* (Fuchs 1.3763e40,
S1-A 1.3638e40, lentz_smoothed 2.2105e40 are all ≥ 1e30 **and** ≥ 1.4559e37).
So the ≥-1e30 arm is **not discriminating as a change-detector** — it fires on
the existing landscape. Its only useful function is **classification of a
genuinely NEW family** (one absent from the Q-40 §2 table) as portal-class.

**Therefore the recount grades on two arms, and the alarming direction is the
LOW one:**

- **Arm A (classification, non-escalating):** a new family (not in Q-40 §2)
  with a quotable \|T00_wall\| ≥ 1.4559e37 J/m³ (≥ 30 orders) → log it in the
  demand table as portal-class; no escalation; the ~30-order portal gap is
  *confirmed*, not challenged.
- **Arm B (escalating):** a new family with demand **< 20 orders**
  (< 1.4559e27 J/m³) → escalate per Q-40. **< 15 orders** (< 1.4559e22 J/m³)
  → contradicts S1-A's BOUNDED verdict and the ~15-order ship gap → escalate
  to Filip **immediately**, same day.
- **Arm C (structural):** any proof that S1-A's boundary-violation constraint
  is **loose** — e.g. a construction that removes the R2 boundary-transition
  cost, or a theorem that the Q-42 surface violation is a coordinate/grid
  artefact rather than distributional physics → escalate; this is the one
  result that would move S1 strategy without any density number at all.

**Firewall grading, restated for anything found in the window:** superluminal
constructions are auto-rejected (ground truth); a claimed QI violation is a bug
(F3); no vacuum-energy-extraction (F1) or reactionless-thrust (F2) claim is
adopted; no timeline is stated or implied (F4).

---

## §3 Window-opening scan — results

**Coverage achieved:** every arXiv gr-qc and hep-th record announced through
the **2026-08-27** announcement, i.e. **all submissions up to
2026-08-26T17:57:48Z**, plus a revision sweep and an INSPIRE-HEP cross-check.
Papers submitted on 2026-08-27 after that cut are announced on 2026-08-28 and
are the first item of the 09-12 recount (this is the same mirror-lag caveat the
08-26 watch recorded, resolved here by using the *listing page*, which carries
the 08-27 batch while the API mirror still ended at 08-26).

Evidence of coverage (raw counts from this run):

- `cat:gr-qc`, 150 newest by submission date: span **2026-08-20T03:33 →
  2026-08-26T17:57**, per-day 30/24/9/10/31/29/17.
- `arxiv.org/list/gr-qc/recent`: header **"Thu, 27 Aug 2026 (showing 25 of 25
  entries)"** — the full 08-27 batch; its 25 records span submissions
  2026-08-25T15:03 → 2026-08-26T17:57. **Zero** titles matching
  warp / Alcubierre / soliton.
- `cat:hep-th`, 120 newest: 08-21 → 08-26; **zero** keyword hits at or after
  2026-08-25.
- Regex screen over **title + full abstract** (not titles alone) of the gr-qc
  pull for `soliton|alcubierre|warp|negative energy|exotic matter|energy
  condition|natário|wormhole|traversab`: 12 hits, all black-hole / wormhole /
  lensing / AdS-soliton items, **none a transport metric**.

### (a) New published soliton solutions with full demand specifications

**NONE.** Empty set for the window.

The newest warp/soliton record in either index, by submission *or* revision:

| item | arXiv | submitted | last revised | status |
|---|---|---|---|---|
| Radiative Signatures from Warp Drives Traveling Through the Earth's Atmosphere (Fell & Loeb) | 2608.10800 | 2026-08-11 | 2026-08-11 | pre-window; already on the Q-40 §2 table (observational, no ρ_req quoted) |
| Exploring Particle Geodesics in a Warp Drive Spacetime | 2608.08213 | 2026-08-08 | 2026-08-12 | pre-window; already logged by the 08-26 watch via INSPIRE |
| Shift vector sign reversal in the Alcubierre warp drive spacetime | 2510.11836 | 2025-10-13 | 2026-08-10 | pre-window revision |

**No warp/soliton paper has been submitted OR revised on arXiv since
2026-08-12.** INSPIRE-HEP independently agrees: its most recent record matching
`t warp drive OR t alcubierre OR (t soliton AND t "negative energy")` is
**2608.08213, earliest_date 2026-08-08** (88 records total in the query).

Because the set is empty, no cross-check against Q-40 was required; the Q-40
demand table stands unamended.

### (b) Proof of an S1-A failure mode

**NONE.** No paper in the window addresses source-consistent warp-shell
boundary costs, TOV/compactness limits on shell mass, or the Q-42
boundary-vs-bulk localization question. The standing external corroborations
are unchanged and both are *supporting*, not falsifying:

- Fuchs et al. arXiv:2405.02709 §5.2 states the horizon constraint
  (R_shell > 2GM_shell/c²) that Q-27 hit from the other side as `findK: no
  bracket` TOV failures — S1-A's compactness wall is the published family's own
  stated limit.
- An T. Le arXiv:2605.25417 (boundary cost of source-consistent warp shells;
  8 shells tested, none passes all criteria, violations concentrate at the shell
  boundary, persist at v₀ = 0) is the literature basis for the Q-42 relabel, not
  a refutation of it.

### (c) Negative result — statement of record

> **No new positive-energy soliton solutions, and no proof of an S1-A failure
> mode, were found at the opening of the Q-45 window (arXiv + INSPIRE, complete
> through the 2026-08-27 announcement / submissions to 2026-08-26T17:57 UTC).
> The soliton landscape is exactly as Q-40 left it: best-known demand
> 7.70e35 J/m³ = 28.72 orders above the N8 supply floor, 8.7 orders clear of
> the 20-order re-audit trigger; everything else 33 ± 0.4 orders; portal ~30 /
> ship ~15 order gaps unchanged; S1 priority unchanged.**

### (d) Adjacent item flagged (does NOT trip any arm)

**arXiv:2608.24577** — N. M. Shirokov, *"The Bondi Dipole in Full Numerical
Relativity: a Self-Accelerating Positive-Negative Mass Binary"*, submitted
**2026-08-25T14:04Z** (pre-window; announced 2026-08-26), gr-qc + astro-ph.HE,
13 pp., 34 evolutions.

- **What it is:** two complex scalars with identical Klein–Gordon dynamics; the
  phantom one enters Einstein's equations with a minus sign (inertial and
  passive mass positive, **active mass negative**). The mass-matched pair
  released at rest self-accelerates as a unit (0.056c by t = 400, a ∝ d^−2.03,
  a ∝ M^0.97, signed momentum conserved to ≲1 %), and the author states it is
  "to our knowledge, the first asymptotically flat body of negative ADM mass
  evolved in numerical relativity."
- **Why it does not fire any arm:** it is not a soliton *transport* metric and
  quotes **no** stress-energy density in SI units (geometrized code units
  throughout) — there is no \|T00_wall\| to grade. More importantly it sits on
  the **wrong side of the ledger**: it *assumes* the exotic source (a ghost
  scalar with wrong-sign gravitational coupling) that NULLBREAK's supply side
  has to produce, and says nothing about how to source it or at what density.
  It lowers no demand floor.
- **Firewall grading:** the self-acceleration is the textbook Bondi (1957)
  runaway, which **requires** negative active mass — it is *not* a
  reactionless-thrust claim in the F2 sense (no thrust without exotic matter is
  asserted, and the paper reports signed momentum conserved). No QI claim is
  made or implied: a *classical* ghost field is a model input, not a
  demonstrated substance, and the Ford–Roman bounds the project enforces apply
  to quantum fields, not to a postulated wrong-sign classical source. Nothing
  here is evidence that negative energy is easier to obtain. **Do not relay as
  propulsion.**
- **Action:** watch item for the 09-12 recount only — check for follow-ups,
  citations, or any attempt to source the phantom sector from a real field.

**Coverage lesson this exposed (carried into §4):** the 08-26 watch screened
its gr-qc pull *by title* against four category keywords, and 2608.24577's
title contains none of them — a negative-ADM-mass NR paper passed through a
scan whose category (ii) is "metric engineering / spacetime modification +
negative energy". The recount protocol below therefore mandates an
**abstract-level** regex screen, which is what caught it here.

---

## §4 Einstein-online verdict — NOT usable; use these instead

**The "Einstein-online literature registry" named in the Q-45 brief does not
exist as a usable resource.** Checked directly this run:

- `https://www.einstein-online.info/` and `/en/` are **reachable** (HTTP 200,
  ~57–65 kB). The site is real: it is the Max Planck Institute for
  Gravitational Physics (AEI) **public-outreach** site — *Elementary Einstein*,
  *Spotlights on Relativity*, a ~400-entry glossary, and a links page.
- Its only "literature" feature is `/nuetzliches/literatur/` — a German-language
  **popular-science book recommendation list** (Thorne 1994, Born 2001/2003,
  Pössel 2005, Fischer 2005). Most recent item visible: **2005**.
- There is **no searchable paper registry, no preprint feed, no bibliographic
  database, and no systematic indexing of new research publications** anywhere
  on the site.

**Plainly: einstein-online.info cannot detect a new soliton paper and must not
be listed as a monitoring source.** The 09-12 recount uses, in this order:

1. **arXiv listing pages** — `https://arxiv.org/list/gr-qc/recent` (and
   `/list/gr-qc/2026-08`, `/2026-09` for a date-complete sweep). *This is the
   authoritative daily source*: it carries the current announcement batch hours
   before the export API mirror does (demonstrated this run — the listing page
   had the 08-27 batch while the API ended at 08-26T17:57).
2. **arXiv API** — `https://export.arxiv.org/api/query?...` for bulk pulls,
   abstract text, and revision (`lastUpdatedDate`) sweeps. **Use HTTPS**:
   `http://export.arxiv.org` returns 301 and a bare `curl` without `-L` writes a
   0-byte file that looks like "no results" (burned 1 attempt this run).
3. **INSPIRE-HEP API** — `https://inspirehep.net/api/literature?q=...` for
   independent confirmation and for published-venue / peer-review status.
4. **NASA ADS** — only if a borderline candidate needs venue or citation
   confirmation; it lags arXiv by days-to-weeks for preprints and adds no window
   coverage.

---

## §5 Recount protocol for 2026-09-12

Frozen here so the recount is a re-run, not a redesign.

**Window:** submissions/revisions **2026-08-27T00:00Z → 2026-09-12** (this
baseline closes coverage at 2026-08-26T17:57:48Z; the recount picks up the
2026-08-28 announcement batch and runs forward). CPU-only, no Docker.

**Output file:**
`data/research/agent_reports/literature_miner/2026-09-12-soliton-landscape-recount.md`
(as dispatched), in the same (a)/(b)/(c) format as §3 above, plus the (d)
adjacent-items slot.

### 5.1 Step 1 — date-complete listing sweep (authoritative)

```
https://arxiv.org/list/gr-qc/2026-08     # skip=0,50,... to the end of the month
https://arxiv.org/list/gr-qc/2026-09
https://arxiv.org/list/gr-qc/recent      # to catch the final batch on the day
```
Read every entry title; the monthly pages make the window date-complete
independent of API mirror lag. Record the per-batch header counts as the
coverage receipt (e.g. "Thu, 27 Aug 2026 (showing 25 of 25 entries)").

### 5.2 Step 2 — bulk API pull + abstract-level regex screen (MANDATORY)

```
https://export.arxiv.org/api/query?search_query=cat:gr-qc&start=0&max_results=200&sortBy=submittedDate&sortOrder=descending
https://export.arxiv.org/api/query?search_query=cat:hep-th&start=0&max_results=200&sortBy=submittedDate&sortOrder=descending
```
(page with `start=` until `published < 2026-08-27`). Screen **title + summary**,
not title alone (§3(d) lesson), with:

```
soliton|alcubierre|warp|negative energy|exotic matter|energy condition|
natário|natario|wormhole|traversab|phantom|ghost|negative mass|ADM mass
```

### 5.3 Step 3 — targeted queries (reuse verbatim)

All against `https://export.arxiv.org/api/query?search_query=<Q>&start=0&max_results=40&sortBy=submittedDate&sortOrder=descending`:

| # | `<Q>` (URL-encoded) | this run's newest hit |
|---|---|---|
| 1 | `all:%22warp%20drive%22` | 2608.10800 (2026-08-11) |
| 2 | `all:%22warp%20metric%22` | no physics hits (ML/Ricci-soliton noise only) |
| 3 | `all:alcubierre` | 2608.08213 (2026-08-08) |
| 4 | `abs:soliton+AND+abs:%22negative+energy%22` | 2602.12210 (2026-02-12) |
| 5 | `abs:%22warp+bubble%22` | 2608.08213 (2026-08-08) |
| 6 | `abs:%22energy+conditions%22+AND+abs:warp` | 2606.22531 (2026-06-21) |
| 7 | `all:%22warp%20shell%22` | 2605.25417 (2026-05-25) |
| 8 | `abs:%22positive+energy%22+AND+abs:warp` | 2606.22531 (2026-06-21) |
| 9 | `abs:%22exotic+matter%22+AND+abs:soliton` | 2505.20331 (2025-05-24) |

Query 2 is retained only because the brief names "warp metric"; it returns
machine-learning and Ricci-soliton noise and has never produced a physics hit —
keep it, expect nothing.

**Revision sweep** (a v2 can carry a new claim):
`...search_query=all:%22warp%20drive%22&max_results=15&sortBy=lastUpdatedDate&sortOrder=descending`
— baseline: nothing revised since **2026-08-12**.

### 5.4 Step 4 — INSPIRE cross-check

```
https://inspirehep.net/api/literature?q=t%20warp%20drive%20or%20t%20alcubierre%20or%20(t%20soliton%20and%20t%20%22negative%20energy%22)&sort=mostrecent&size=25&fields=titles,arxiv_eprints,earliest_date,authors
```
Baseline: 88 records total, newest `earliest_date` **2026-08-08** (2608.08213).
A newer record here that arXiv missed = investigate (likely a journal-first
publication).

### 5.5 Step 5 — grading

For every candidate, extract: **date, arXiv ID, author, claimed \|T00\| (with
its frame and units), τ, wall thickness Δ, and relation to the S1 families**
(Lentz / Bobrick–Martire / Fell–Heisenberg / Fuchs / PolyWarpShell). Then:

1. Convert to orders on the ladder of record: **log₁₀(ρ_req / 1.4559e7 J/m³)**.
   If the paper quotes only geometrized/code units, say so and grade `n/a`
   rather than inventing a conversion (Q-40 §2 precedent: `[paper]` vs `[calc]`
   tagging is mandatory).
2. Apply **Arm A / Arm B / Arm C** of §2.3. Arm B < 20 orders → escalate;
   < 15 orders → escalate to Filip same day. Arm C (S1-A boundary constraint
   shown loose) → escalate.
3. **Frame check first (§2.2):** if the energy-condition verification is
   Eulerian-frame-only, the claim is directional — arXiv:2602.18023 measured
   ~72 % of WEC violations invisible to that check. A "positive-energy" headline
   that has not been checked for boosted observers does not enter the demand
   table as a result.
4. **Firewall:** superluminal → auto-reject (record it, do not price it);
   claimed QI violation → bug (F3); no F1/F2 claim adopted; no timeline (F4).
5. If the set is empty, write **(c)** as an explicit statement of record with
   the coverage receipts — an empty window is a complete, valid deliverable
   (08-26 watch precedent).

### 5.6 Step 6 — bookkeeping

Commit the recount report + a `_index.md` line. Do **not** edit STATE.md,
`.claude/TASK_QUEUE.md` or `diary/` from the agent thread — those are
concurrently written by the main session (this baseline followed the same rule).
Do not use einstein-online.info (§4).

---

## §6 F1–F4 statement

No vacuum-energy extraction considered (F1). No reactionless thrust adopted —
the one self-acceleration item found (§3(d)) is the Bondi runaway, which
*requires* negative active mass and is explicitly graded as not-a-propulsion
claim (F2). No QI-violating result found or adopted; τ⁻⁴ Ford–Roman unchallenged
in the window (F3). No timeline stated or implied (F4). Nothing found; no number
of record moved; no frozen document edited.
