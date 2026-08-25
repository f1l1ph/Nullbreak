---
tags: [coordinator, literature, p3, t1, t2, qi, ir]
type: agent-report
date: 2026-08-25
task: Q-25 — P3 standing literature watch, first scan (protocol:
      docs/lit-watch-protocol.md; spec: theorist/2026-08-26-lever-roadmap.md §9 P3)
method: 4 parallel researcher subagents (web search + arXiv/OpenAlex/Unpaywall
        APIs), CPU-only, no Docker, no solver runs, no frozen doc edited
window: publications 2024–2026 (through 2026-08-25)
prior_scan: none (first execution); next due 2026-09-25
status: delivered
---

# Literature watch — scan 001 (2026-08-25)

## §0 Verdict table

| area | outcome | falsifier status |
|---|---|---|
| 1. Ir optics (bulk ε₂ 10–25 eV; Feibelman d for 5d metals) | **ALL CLEAR** — both gaps still open; frozen verdicts reconfirmed | ε(iξ)≫Ir falsifier NOT fired |
| 2. Thin-film / sub-5 nm Casimir | **ALL CLEAR** — 2 measurement inputs, both in the already-assumed one-sided-down direction | no floor change |
| 3. QEI / QNEC | **ALL CLEAR** — τ⁻⁴ stands unchallenged; field active but orthogonal | τ⁻⁴ falsifier NOT fired |
| 4. Warp / soliton | **ALL CLEAR** — Lentz now triply refuted; best new reduction is 1.6–3.4 orders AND FTL | ~12-order falsifier NOT fired |

**Zero REOPENS-LEVER hits. No number of record changes** (floor stays
1.456e7 J/m³ = 12.64 orders; Ir band stays ×1.045 [×0.994, ×1.231]).
Five flags filed in §6 — all pointers to verdict owners, no escalations.

Raw per-area scan files with full search logs are committed alongside this
report in `litwatch-001/`; everything decision-relevant is restated here.
Caveat: subagent web scan — arXiv IDs quoted as retrieved, not independently
re-fetched by the coordinator; scan 4's citation-graph crawl of Lentz 2021 /
Helmerich 2024 used search proxies, not exhaustive API pulls.

## §1 Ir optical data (scan 1)

**Negative result of record, reconfirmed:** as of 2026-08-25 there is still
**no modern bulk-density Ir ε₂ measurement over 10–25 eV** (the
Windt-1988-vs-Hass-1967 band that sets the [×0.994, ×1.231] audit band), and
**no Feibelman d-parameter calculation or measurement for Ir or any 5d
transition metal** (arXiv `abs:Feibelman` full listing: 7 papers 2024–2026,
all noble-metal/methodological; OpenAlex 2024+ filtered queries empty).
Both the ir-promotion-audit (2026-08-06) and P2 feibelman-ir (2026-08-25)
verdicts stand. The only 2024–2026 Feibelman activity is formalism (Xue &
Liu arXiv:2608.18856; Zolla arXiv:2605.15716; Liu arXiv:2506.22838; Liu,
Yang & An arXiv:2411.02990) — no material-specific data.

**Pointer (pre-2024, out of window):** a REELS study of Ir, 2–200 eV
(*Appl. Surf. Sci.*, DOI stem S016943321831643X, ~2018) is an independent
third technique spanning the disputed band. Worth the audit owner checking
whether it is already folded into spine A/B — if not, it could in principle
adjudicate Windt-vs-Hass. Flag F-1 in §6.

## §2 Thin-film / sub-5 nm Casimir (scan 2)

Nothing reopens a verdict; N8/N3b tunneling-and-adhesion floor treatment
unchallenged. Two measurement inputs, both pushing the direction the floor
already assumes (film-ε systematic is one-sided DOWN):

1. **Altunin et al., *Molecules* 30, 4794 (2025), OA** — ultrathin Pt
   (Ir's 5d sibling): films are discontinuous islands below the ~1.0 nm
   (~5 ML) percolation threshold, only fully continuous by ~2–3 nm. The N8
   floor's 0.52 nm / 2.35-ML Ir film sits **below** that threshold —
   class-level (Pt→Ir) evidence the film may not be a coherent continuum at
   all, sharpening N8 §7.5's "bulk ε is an upper bound" from a permittivity
   argument to an existence argument. Flag F-2.
2. **Akolzina et al., *Adv. Photonics Res.* (2024), OA** — Au ellipsometry
   3–50 nm: Drude relaxation time collapses 14 fs → 2 fs at 3 nm (~15 ML);
   ω_p roughly constant. Confirms thinner = lossier; doesn't reach 2–4 ML.

Methodological lead: Fedorov & Teplinskaia, *J. Chem. Phys.* 162, 214103
(2025) + 164, 094106 (2026) (paywalled, abstracts only) — fast quantum-well
ε(h,ω) for Au/Ag/Cu nanofilms at any thickness. Exactly the machinery the
2–4 ML systematic needs, but real-frequency, free-electron metals only —
nobody has done Ir (consistent with RIG-P2). Candidate port target if the
film systematic is ever attacked head-on.

Zhang & Ding PRL 134, 146901 (2025) citation check: 1 citation (an
atom–fiber Casimir–Polder paper) — the Feibelman↔Casimir line has no
follow-up work yet. One insufficient-info item: Xu et al. arXiv:2504.10579
(superconducting-transition Casimir sensing, µPa resolution) — gap scale not
extractable this pass; re-check next scan.

## §3 QEI / QNEC (scan 3)

**Honest headline: the Ford–Roman τ⁻⁴ scaling stands unchallenged as of
2026-08** for the project's actual object (massless minimally-coupled field,
timelike worldline, smooth compactly-supported sampling, flat spacetime).
~18 relevant 2024–2026 papers reviewed; every one either bounds a
*different* observable or *strengthens* a previously-unbounded sector:

- **Palessandro, arXiv:2608.11817 (Aug 2026)** — new thermodynamic/
  entanglement derivation route to a Ford–Roman-flavored bound, but on
  detector heat ⟨Q⟩, not smeared T₀₀; explicitly hedged. Posted days before
  this scan — re-check next scan for a peer-reviewed version. Flag F-5.
- **Fliss, Freivogel, Kontou, Pardo Santos, arXiv:2412.10618** — for
  interacting large-N CFTs, smeared null energy is bounded ∝ C_T even in
  the conformally-coupled sector where free theories are unbounded. Closes
  an escape hatch ("go interacting") rather than opening one; the
  conformal-coupling loophole never applied to our minimally-coupled EM
  setup anyway.
- **DSNEC family** (Kontou arXiv:2405.05963 review; Fragoso & Guo
  arXiv:2405.10228 fermionic) — the closest structural analog to a
  worldtube QEI (double-null-smeared T_{++}), but a different observable
  with its own scaling; not a drop-in for the demand-side worldtube
  sampling question. Background input to P1-class work, no verdict change.
- **QNEC line** (Hollands & Longo arXiv:2503.04651 new proof; QNEIs
  arXiv:2510.26247) — null-family bounds, methodological or strengthening;
  Grosse & Much arXiv:2503.24068 (non-commutative QFT QEI) not applicable.
- **No sustained sub-QI-bound construction found anywhere in the window.**

## §4 Warp / soliton (scan 4)

The pre-registered falsifier (a family within ~12 orders of the N8 floor at
its own τ) did **not** fire; nothing approaches it.

- **Lentz is now triply refuted:** Helmerich et al. CQG 2024, the project's
  own Warp Factory run (R3), and now **Celmaster & Rubin, arXiv:2511.18251**
  (Nov 2025) — finds derivation errors in Lentz 2021 and shows WEC violation
  persists in corrected geometries. No published Lentz reply to the
  2024/2025 refutations exists.
- **Best published violation reduction: Rodal, arXiv:2512.18008**, *GRG* 58,
  1 (2026), peer-reviewed — irrotational shift, global Hawking–Ellis Type I,
  38–2,600× (≈1.6–3.4 orders) peak-deficit reduction vs Alcubierre/Natário,
  still NEC/WEC-violating, and **superluminal → auto-reject** (ground
  truth). Even ignoring the FTL rejection it is 65–73 orders short of the
  project's measured 68–75-order QI gap.
- **SSV quantified, not overturned:** An T. Le, arXiv:2602.18023 (`warpax`,
  a JAX energy-condition toolkit) derives a closed −C·v_s² null-deficit
  scaling law across warp families and shows **Eulerian-frame-only checks
  miss ~72% of WEC violations** seen by boosted observers (measured on the
  Rodal drive). Housekeeping caution for our own Eulerian-T⁰⁰ WF pipeline
  (utility-S3 already treats Eulerian results as directional); also a
  possible JAX-native T2 tooling lead. Flag F-4. (Single-author preprints,
  not yet peer-reviewed — treat as preliminary.)
- **WarpShell tension flagged:** our TOV WarpShell search found "still
  violates NEC/WEC" while Fuchs, Helmerich, Bobrick et al. arXiv:2405.02709
  ("Constant Velocity Physical Warp Drive Solution", same group as Warp
  Factory) claims "satisfies all energy conditions" on the same builder.
  An T. Le's boundary-cost paper (arXiv:2605.25417: 8 source-prescribed
  shells tested, none passes all criteria, violations concentrate at the
  shell boundary; off-axis null *line integrals* positive even where
  pointwise violations persist) suggests a reconciliation: the claim
  depends on where and how you sample. Not resolvable without a WF
  container run — flag F-3 for the S1 owner.
- Closed/out-of-scope: Barzegar, Buchert & Vigneron arXiv:2602.16495
  (classification/critique, reinforces skeptical posture); An T. Le
  arXiv:2606.22531 (steering an already-positive-energy shell — filed for
  a hypothetical future S1 vehicle); Garattini & Zatrimaylov
  arXiv:2502.13153 (de Sitter-tied velocity, not free propulsion); Rodal
  arXiv:2507.09724 (metamaterial-G warp refuted — cautionary precedent for
  claims adjacent to T1, different mechanism than ours).

## §5 Negative results (consolidated)

- No 2024–2026 bulk-density Ir ε₂ in 10–25 eV (12+ search strings + arXiv
  API + OpenAlex, all logged in scan file 1).
- No Feibelman d-parameters for Ir or any 5d metal (Pt/W/Re/Os/Ta checked).
- No Ir ε(ω) or ε(iξ) measurement/calculation of any kind in the window.
- No new metal–metal jump-to-contact / gap-shorting data at sub-1 nm
  (N3b/N8 tunneling floor unchallenged).
- No QEI construction changing τ⁻⁴ for the project's object; no sustained
  sub-QI-bound construction.
- No new positive-energy warp family beating Bobrick–Martire / Fuchs 2024;
  no Lentz rebuttal of the refutations.

## §6 Actions triggered (flags only — no frozen doc edited, no escalation)

| # | flag | owner | content |
|---|---|---|---|
| F-1 | pointer | ir-promotion-audit owner | check whether the ~2018 REELS Ir dataset (2–200 eV, *Appl. Surf. Sci.*) is folded into spine A/B; independent third method on the Windt-vs-Hass band |
| F-2 | measurement input | floor-table owner (N8) | Altunin 2025: Pt films discontinuous below ~1 nm — class-level evidence the 2.35-ML Ir film is sub-percolation; strengthens the one-sided-down film systematic (no number change) |
| F-3 | follow-up (needs container) | S1 positive-energy branch owner | WarpShell "violates" vs Fuchs arXiv:2405.02709 "satisfies": re-check whether our family bounds contain the Fuchs parameter point; read arXiv:2605.25417 first (boundary-localized violations) |
| F-4 | housekeeping | T2 pipeline | Eulerian-frame-only EC checks miss ~72% of boosted-observer violations (arXiv:2602.18023); keep treating Eulerian results as directional; `warpax` (JAX) is a possible tooling lead |
| F-5 | re-check next scan | scan 002 (2026-09-25) | Palessandro arXiv:2608.11817 (peer review status); Xu arXiv:2504.10579 (does it reach sub-5 nm gaps?); Zhang & Ding citation count |

## §7 F1–F4 statement

No vacuum-energy extraction considered (F1); no reactionless thrust (F2);
no QI-violating result adopted — the two "reduced-violation" and
"positive-energy" warp claims found were classified skeptically and neither
trips a falsifier, and the one FTL construction was auto-rejected (F3/ground
truth); no timeline claims made or relayed (F4).
