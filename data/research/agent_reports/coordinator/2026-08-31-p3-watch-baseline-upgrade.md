---
tags: [t2, t1, literature, qei, p3, scan-002b, baseline, q89]
type: agent-report
date: 2026-08-31
cycle: P3 area (c) QEI — baseline upgrade to `--newest 12` (Q-89)
prior-scan: data/research/agent_reports/theorist/2026-09-10-p3-qei-watch.md (Q-87, scan 002, 2026-08-30) · coordinator/litwatch-001/litwatch-3-qei.md (scan 001, 2026-08-25)
protocol: docs/lit-watch-protocol.md (Q-25, FROZEN rubric) · docs/p3-literature-watch-protocol.md (Q-73, search step)
---

# P3 area (c) — `--newest 12` baseline upgrade, brief update

**Verdict: 0 REOPENS LEVER. The τ⁻⁴ falsifier still does not fire; nothing
below the old `--newest 5` horizon changes a verdict.** CPU-only, no Docker,
~6 min wall (arXiv rate rule), 2 API sessions (10+8 scripted requests, 1
`id_list` request), no ad-hoc queries in flight.

## What changed

1. `scripts/p3_watch_arxiv.py`: `--newest` default **5 → 12** (Q-87 §8 rec. 1).
   Docstring warns that a 12-window run diffed against a 5-window baseline
   prints window-expansion artifacts as NEW.
2. New area-(c) arXiv baseline at `--newest 12`, taken with `--rate`:
   `data/artifacts/q73/p3-arxiv-20260831T044356Z-q89-base12c.json` (**VALID**,
   controls 3515 / 262, exit 0; log `q89-arxiv-base12c.log`). Registered in
   `data/artifacts/q73/baseline_pointer.json` as `arxiv_c_qei_newest12`. The
   12-month rates reproduce the 2026-08-29 calibration to the count on all 8
   queries (C-1 3, C-2 3, C-3 5, C-4 0, C-5 9, C-6 0, C-7 2, C-8 0) → bands
   unchanged. Areas (a)/(b)/(d) baselines are still the 08-29 `--newest 5`
   files; re-take them at 12 on the 09-25 Q-25M run (one `--rate` pass, ~15 min).
3. Diff vs Q-87's scan-002c run (itself at 12): **1 new id, control-only**
   (C-CTRL-1 3514 → 3515: 2608.27485). All 8 primary queries: Δ = 0, 0 over band.
4. Abstracts fetched for the **17** ids sitting at ranks 6–12 (and the
   unclassified control hits) that no prior scan had classified:
   `data/artifacts/q73/q89-idlist-abstracts.json`.

## One-liner rulings (frozen rubric; smearing → observable → verdict)

Ranks 6–12 of C-1/C-2 (the "papers Q-87 missed" slot — 5 of the 7 were in
fact already classified by Q-87, listed for completeness):

| rank | arXiv | one-liner | verdict |
|---|---|---|---|
| 6 | 2405.05963 Kontou, *Wormhole restrictions from QEIs* (gr-qc 2024, review) | Review of QEI → wormhole restrictions; **new result: DSNEC constraint on the Maldacena–Milekhin–Popov long wormhole**. Null-smeared, demand-side. | **MEASUREMENT INPUT** (demand side, ungraded — hand to S1-B/Q-37 owner as a candidate row next to Q-87 MI-1; touches no supply number) |
| 7 | 2312.14960 Mandrysch | timelike, 2D sinh-Gordon, optimal numerical bounds hold | CLOSED (Q-87 #4, carried) |
| 8 | 2308.15218 Sanders | field bounded above by energy; inequality runs the other way | CLOSED (Q-87 #6, carried) |
| 9 | 2303.06788 Kontou & Sacchi, *Generalization of the Hawking area theorem* (GRG 56, 2024) | Q-87's one "not read" id, now read: averaged-NEC proof of the area theorem + horizon-shrink bound from a QEI-inspired condition. Application; no bound on ⟨T₀₀⟩. | **CLOSED** — Q-87 carry-forward list for (c) now empty |
| 10 | 2302.00063 Bostelmann–Cadamuro–Mandrysch | timelike, 2D integrable, state-independent QEI | CLOSED (Q-87 #3, carried) |
| 11 | 2301.01698 Fewster & Thompson | λ⁻⁴ leading on every stationary worldline; λ⁻², λ⁰ terms ∝ curvature invariants | CLOSED-with-note (Q-87 #1, the cycle's paper; unchanged) |
| 12 | 2212.07377 Fröb & Cadamuro | timelike worldline, Sine-Gordon, absolute bound | CLOSED (Q-87 #2, carried) |

Ranks 6–12 of the other primary queries, previously unclassified:

| query/rank | arXiv | one-liner | verdict |
|---|---|---|---|
| C-3 #10 | 2412.13256 Kibe–Mukhopadhyay–Roy (JHEP 04 (2025) 096) | QNEC used to bound irreversible entropy production in holographic 2D CFT quenches; null-side, entropic | CLOSED |
| C-3 #12 | 2404.16946 Banerjee & Roy | TT̄-deformed holographic CFT entanglement bounds; QNEC checked in its validity regime | CLOSED |
| C-5 #2 | 2605.25417 Le, *Boundary cost of source-consistent warp shells* (v2 2026-06-20) | Positive-energy warp shells: EC failures live at the source–vacuum boundary; 0/600 admissible configs; classical | CLOSED for (c) — **area (d)** item, already in the Q-45/Q-46 warp lane record (10 repo mentions) |
| C-5 #6 | 2512.14389 Upadhyay et al. (JHAP 6(2) 2026) | Swampland ↔ holography essay; ANEC as a consistency input | CLOSED |
| C-5 #7 | 2511.09815 Khairunnisa et al. (PRD 113, 126002) | GJW traversable wormhole in AdS₅ via double-trace ANEC violation, shear/sound channels; holographic | CLOSED |
| C-5 #8 | 2510.13971 Burwig & Easson, *Open case for a closed universe* | Classical no-go: flat/open complete FRW must violate ANEC (sibling of Q-87 #19) | CLOSED |
| C-5 #9 | 2509.18273 Gielen & Ried (PRD 113, 026030) | Unimodular-gravity nonsingular BH; metric violates achronal ANEC → beyond semiclassical; no QFT bound | CLOSED |
| C-5 #10 | 2508.17139 Valach (thesis) | Thermal CFT correlators, ANEC saturation as a causality constraint | CLOSED |
| C-5 #11 | 2507.09327 Manna–Das–Debnath | F(Q,L_m,T) teleparallel wormholes; NEC/ANEC violated at throat, "exotic matter remains essential" | CLOSED |
| C-5 #12 | 2505.09720 Dumitru & Noronha (hep-ph) | Proton EMT may be Hawking–Ellis type IV in the core; ANEC constraints on gravitational form factors | CLOSED |
| C-4 #1 | 2005.09182**v8** AlMasri (v8 2025-08-08 — why a 2020 id tops C-4) | Speculative "anti-state at quantum-gravity scale" mechanism *assuming* QIs + quantum interest; derives no bound | CLOSED (G-F3 flavour: extraordinary framing, no calculation to check) |

C-4 #2–12, C-6 #4–12, C-7 #3–8, C-8 #1–3 are all **pre-window (≤ 2021)** and
belong to the frozen baseline (Fewster singularity-theorem line, quantum
interest 1999–2010, 1806.01269 squeezed-light QI meta-analysis); not
re-classified.

Control-query hits (not area-(c) signal; read because they looked on-topic):

| arXiv | one-liner | verdict |
|---|---|---|
| 2608.27485 Türkoğlu (physics.gen-ph) — the 1 NEW id | Numerical f(R) Morris–Thorne reconstruction with positive pointwise EC margins on a finite grid; phenomenological closure | CLOSED (classical modified gravity) |
| 2608.24108 Banerjee et al. | f(T,τ) wormholes: physical matter non-exotic while the *effective* source violates NEC — the usual modified-gravity bookkeeping | CLOSED |
| 2606.02611 Herr–Fournier–Hamilton, *Spacetime triple wormhole* | Classical 3-neck exact solution; negative ρ present, some geodesics see only positive ρ. Topological censorship (FSW 1993) intact — ANEC still fails somewhere | CLOSED |
| 2512.22361 Guilabert et al., *Traversable ghost wormholes* | Casimir-*like* equation of state used classically; no quantum bound | CLOSED |

## Bottom line for the record

- **REOPENS LEVER: 0.** **MEASUREMENT INPUT: 1** (2405.05963, demand side,
  ungraded). **CLOSED: 20** (16 read here + 4 carried). Q-87's carry-forward
  (2303.06788) is discharged; the area-(c) UNCLASSIFIED list is empty.
- Frozen numbers untouched: u\* = 1.4559003e7 J/m³ / 12.6356 / ±0.1411 /
  15.24; A = 3.717796e-62 J·s⁴/m³. No frozen doc edited.
- F1–F4 clean: no vacuum-extraction, thrust, or QI-beating claim relayed;
  2005.09182 flagged, not adopted. No paywall encountered (all arXiv).
- Q-87 §8 recs 2–3 (add C-9 stationary-worldline and C-10 dynamical-Casimir
  queries, bump `config_version`) are **still open** — not done here because
  they change the matrix, which the 09-25 Q-25M owner should do with a full
  `--rate` calibration.
