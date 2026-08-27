---
tags: [diary, t1, ir, film-eps, casimir, n8, rig, systematics]
date: 2026-08-27
---

# 2026-08-27 — Ir ultrathin-film ε audit: bulk ε(iξ) does not reach 0.52 nm

**Task.** Audit whether bulk Ir ε(iξ) extrapolates correctly to the N8
floor's t\* = 0.5201 nm film. Cross-reference Q-36 and Schmitt 2023; sweep
2024–26 for STEM-EELS/XAS on <2 nm sputtered or evaporated Ir; price any
>10 % ε₂ divergence; file the gap if empty. Deliverable
`data/research/agent_reports/literature_miner/2026-09-12-ir-ultrathin-film-audit.md`
(filename specified by the brief; real work date is today).

**Method.** Read Q-31, Q-36, N8 §7.5 and the frozen m03 spectral weights
first. Then went to primary sources rather than the repo's transcriptions:
found both Jena/Fraunhofer papers green-OA on arXiv (2210.05369 =
Schmitt 2023 Coatings 13, 787; 2212.08435 = Paul 2023 ACS AMI), pulled the
PDFs and read the full text. Built `scripts/t1_ir_film_eps_audit.py` on top
of Q-36's sensitivity module — same record path `u_of(0.7, t, tun="worst",
srm=True)`, record reproduced to 1.9e-7 — and re-ran the density ladder with
corrected anchors. 6 pins PASS; artifact
`data/artifacts/ir_film_eps_audit/audit.json`.

**Findings.**
- **Verdict: NO, and one-sided DOWN.** The ">10 % ε₂ divergence" branch fires
  hard — measured ALD Ir at 1.6–2.0 nm is 18–38 % of bulk density with n,k
  suppressed 50–80 %. Not a ±10–20 % error bar; a change of material class.
- **Correction of a logged input.** Q-36 (and the comment block in
  `t1_film_eps_floor_sensitivity.py`) records Schmitt's 2.0 nm density as
  62 ± 9 % of bulk. Primary Table 1 says 4.1 ± 2.0 g/cm³ = **18 ± 9 %**.
  Corrected ALD-analogue bracket **12.97–13.23** central (was 12.80–12.96);
  12.89–13.49 on ±1σ. Top edge pokes +0.07 past Q-31's process-of-record
  13.16, so "wholly dominated by Q-31" becomes marginal — but +0.27 on a band
  edge is under the 0.5 escalation bar. **Central 12.64 stands.** The Table
  is also non-monotonic (ρ falls 8.5 → 4.1 as t rises 1.6 → 2.0 nm), which
  is a slab-model degeneracy flag, not physics — pinned as gate A4 so it
  can't be smoothed over again.
- **Real sub-1 nm physics, measured.** Paul 2023 XPS: 0.9 nm ALD Ir is 68 %
  metallic / 32 % oxidic, 1–2 ML consumed per interface; at 0.1 nm it is
  entirely Al–O–Ir–O–Al. Metallic Ir "starting from about 1 nm". At 2.346 ML
  the two interfacial shells meet — zero metallic core. Scoped honestly:
  that oxidation is ALD-with-O₂-on-Al₂O₃ chemistry, not the floor cell. What
  transfers process-independently is the counting argument — at 2.35 ML no Ir
  atom is bulk-coordinated, and Ir's ε(iξ) over 1–35 eV is 5d-interband, a
  bulk-band quantity.
- **EMA fails on Ir, per the Ir papers themselves.** Both report MG/BG
  breaking down; Paul's best-fit Ir volume fraction sits *below* the true
  one — same one-sided-down sign as everything else.
- **Counter-evidence recorded.** Paul's XRR/HRTEM/STM show layer-by-layer
  growth and 97 % coverage at 4 ALD cycles, so sub-nm geometric continuity is
  achievable. It doesn't help: the same paper's XPS says those continuous
  layers are O–Ir–O. Continuous ≠ metallic.
- **Literature 2024–26: empty.** arXiv full text `iridium AND "electron
  energy loss"` → zero records. No STEM-EELS, valence-EELS, thickness-
  resolved XAS or ellipsometry for PVD Ir below 2 nm at any energy. ≥40.7 %
  of the floor's energy sits above 10 eV where no thickness-resolved data
  exists for any metal.
- **RIG-Q31-B filed, STEM-EELS upgraded to primary.** Q-36 gated EELS on
  "density < 70 %"; the literature already pre-satisfies that gate at 18–38 %,
  so another XRR confirms a known deficit while the ε it implies spans 0.6
  orders. Pre-registered escalation: a *measured* PVD-Ir ε(iξ) beyond 13.14
  goes to Filip; the literature ladder alone does not.

**Bookkeeping.** STATE.md updated (was clean). `_index.md` for
literature_miner updated. `SHARED_MEMORY.md` and `.claude/TASK_QUEUE.md`
were dirty from concurrent sessions — not touched (T1-26 precedent);
`diary/_index.md` likewise dirty/owned elsewhere, not indexed. F1–F4 clean:
static T = 0 Casimir throughout, every recomputed |u| smaller than the
record (F3 exercised as pins A5/A6), CPU-only, no Docker, no solver runs, no
timelines to capability.
