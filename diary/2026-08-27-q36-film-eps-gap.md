---
tags: [diary, q36, film-eps, ir, casimir, systematics]
date: 2026-08-27
---

# 2026-08-27 — Q-36: film-ε gap documented, systematic priced

**Task.** Dispatched survey (lever-roadmap P3): published optical data on
Ir/Au/Cu/Pt films at 0.5–2.5 nm; δu floor impact; measurement scoping.
Deliverable `data/research/agent_reports/coordinator/2026-08-27-film-eps-gap.md`.

**Method.** Verify-briefs first: the dispatch's "quantify the ε shift at
ξ_c = 140.9 eV" contradicts the frozen m03-floor-forensics spectral result
(floor median 7.6 eV, 90 % < 31.2 eV, ξ_c band 0.77 %) — carried as a
correction; everything priced over the real source band via the full record
path instead. Two parallel researcher subagents (Ir/Pt; Au/Cu + metrology
scoping, OA discipline enforced); meanwhile built
`scripts/t1_film_eps_floor_sensitivity.py` — the Q-31 record path
`u_of(0.7, t, tun="worst", srm=True)` (record reproduced 1.9e-7) with the
film ε weakened along three channels (full-χ scale, Drude-ω_p² deficit,
Fuchs–Sondheimer γ + v_F/t = 8.9× bulk), t\* re-optimized (moves ≤0.03 nm,
recovers nothing). 5 pins PASS; artifact
`data/artifacts/film_eps_gap/sensitivity.json`.

**Findings.**
- Data status: PARTIAL. One genuinely new dataset (litwatch-2 missed it on
  date-window): **Schmitt 2023, Coatings 13, 787** — ALD Ir 1.6–24.7 nm,
  XRR density **38 ± 9 % bulk at 1.6 nm / 62 ± 9 % at 2.0 nm**, n,k
  suppressed 50–80 % but only over 0.56–6.53 eV. No thickness-resolved data
  above 6.6 eV for any metal; thinnest measured film (any metal) is 3–6×
  the floor's t\* = 0.52 nm; Pt has zero sub-2.5 nm optical data; Cu
  unusable (oxide core–shell); Au class anchor: γ ×3–7 at 3–4 nm, ω_p flat
  (continuity-engineered) vs −28 % (island films).
- Transfer function is SHALLOW: χ×0.9 (the falsifier's ">10 % weaker"
  branch) → **−0.034 orders**; measured-Au-supported channels −0.01…−0.03;
  ALD density analogue χ×0.62/0.38 → −0.156/−0.322. One-sided down
  (F3-clean, pinned P4). The deep rungs are the same physical systematic
  (film discontinuity) that Q-31's ALD percolation bracket already prices
  at −0.33…−0.52 — dominated, NOT additive. **Central 12.64 unchanged; no
  escalation** (P2/Q-31 precedent). N8 §7.5 re-priced from qualitative
  caveat to quantified band.
- Metrology: fold into RIG-Q31 as one PVD-Ir package — XRR density
  (€300–400/sample, 2 wk, table-top; density is the forensics-identified
  dominant edge) + 4-pt R(t) + AFM; STEM-EELS ($2–8k, 4–8 wk) is the only
  single-shot 1–35 eV ε route, contingent on density <70 %; synchrotron
  VUV ellipsometry 6–12 mo background track. Sub-percolation "film ε" is
  model-ill-defined (Hövel 2010, measured) — continuity gate first.
- Q-32/M-03 context flag (owed): SCUFF uses the same bulk-Ir block as the
  TMM reference, so M-03 verifies floor-cell *numerics*, not the bulk-ε
  assumption; this band rides on top of any M-03 verdict.

**Bookkeeping.** Queue Q-36 → DONE (TASK_QUEUE.md edit left uncommitted —
the file carries other sessions' Q-35/Q-37 edits, T1-26 precedent). STATE
updated. `diary/_index.md` dirty/owned elsewhere, not indexed. F1–F4 clean:
static T = 0 Casimir; every recomputed |E| smaller than record; CPU-only,
no Docker, no solver runs.
