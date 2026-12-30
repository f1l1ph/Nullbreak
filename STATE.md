---
tags: [state]
type: state-mirror
|status: active
|date: 2026-07-14
|---

# STATE — NULLBREAK

**2026-12-31 · Flight proposal.** [Separate flight milestones](decisions/2026-12-31-flight-baseline.md) await review. The timestamp model passed Lean 4.19.0. No hardware was tested.

**2026-12-31 · Q-76 interpretation.** The assigned binding energy per gap volume and the local electromagnetic energy density differ in sign for flat Ir at 0.7 nm in the local-response calculation. Use [the review](docs/local-stress-review.md) before interpreting historical NEC or stress-shape rows. This update preserves the archived runs.

**Q-120 STRAINED-Ir ε TENSOR ON SAPPHIRE (2026-09-03, CPU-only, no Docker, Fable + Opus physicist, ~21 min) — GATE DOES NOT FIRE, FALSIFIER DOES NOT FIRE; TENSOR COROLLARY OF Q-75, NOT A NEW AXIS; STRAIN AXIS STAYS CLOSED.** `data/research/agent_reports/theorist/2026-09-03-q120-strain-ir-tensor.md` (520 lines), `scripts/t1_q120_strain_tensor.py --check` (56/56 pins PASS, 1.4 s; `--all` 25 s) → `data/artifacts/q120/{strain_tensor.json,q120_full_run.log}`, tests `foundry/tests/test_q120_strain_tensor.py` (20 fast, 1.1 s; Q-75's 12 still pass), commit b037fe3. **Epitaxy:** Ir(111)[1̄10] ∥ Al₂O₃(0001)[1̄100] on the basal O mesh (a/√3 = 2.7476 Å vs Ir a/√2 = 2.7146 Å) ⇒ misfit **+1.2145 %, TENSION** (not the brief's "2–3 %"); h_c = 1.65 nm (Matthews–Blakeslee pure-edge) / 5.66 nm (MB 60°) / 66.5 nm (People–Bean) — the 0.5203 nm film is below all three, BUT Vo-Van et al. APL 98, 181903 (2011) measure Ir/sapphire **fully relaxed** with a misfit-dislocation network ⇒ real residual strain is thermal only, −0.160…+0.264 %. **Tensor model:** uniaxial ε_t/ε_z from a dipole-weighted fcc(111) bond model (zero new parameters, trace-locked to K_bi/3, 2ρ_t+ρ_z = 3 exact), TRK f-sum enforced per diagonal component, anisotropic Lifshitz κ_s/κ_p (Rosa–Dalvit–Milonni 2008), no Voigt averaging; zero strain and isotropic limit reproduce Q-75's `eps_strained` bit-for-bit, flat-plate 0.7 nm baseline 2.777518e-2 J/m² reproduced bitwise. **ε_aniso at ξ_c = 7.58 eV: 0.0308** at the coherent misfit, 0.050/0.052 at ±2 %, 0.122/0.136 at ±5 %; the 0.10 falsifier needs **+4.06 % / −3.74 %** — no metal film sustains that. **Δ on the record floor path:** −0.00148 orders at the coherent misfit (adverse), −0.00006…−0.00032 at the measured thermal residual; realistic stack sapphire|Ir 0.5203 nm|vac 0.7 nm: ε gain +0.00007 vs sapphire template cost **−0.0567** (−0.105 by the Q-70 periodic-cell bound) — the template costs ×810 more than the ε channel returns. **Corner sup over the f-sum-consistent tensor box: +0.00893 (misfit bracket) / +0.01489 (2 %) / +0.03911 (5 %)** — under the +0.05 P5 gate and inside the ±0.1411 band. F3 arm: dropping TRK gives +0.0853 by asserting 35.8 % excess electrons — bug-class, reported as `FREE*`, not a result. **Why anisotropy cannot rescue the axis:** the 0.7 nm gap is 99.71 % TM and non-retarded, where r_TM sees the tensor only through √(ε_t ε_z) (measured component weights 1.091:1), so anisotropy inflates the Q-75 scalar sup by only ×1.08. **Correction to Q-75's narrative, not its verdict:** the f-sum near-cancellation (γ crossing 1.730 vs Harrison 5/3) is specific to isotropic dilation; under (111) biaxial strain the crossing moves to γ ≈ 2.33, so the nominal response is 5–8× larger and of opposite sign (compression helps) — still ~1e-3 orders. **REUSABLE:** flat-plate→floor transfer factor measured, T = 1.1066 (amp/dil channels agree to 6.8e-4); the √(ε_t ε_z) rule pre-screens **Q-118** (anisotropic materials) in one line. Not verified: arXiv API unreachable from this box (literature = WebSearch + Q-75 audit); Grüneisen exponents remain CONSTRUCTED, bracket [2/3, 3]; no measured piezo-optical coefficient exists for any elemental 5d metal. **12.6356 / ±0.1411 / 15.24 UNTOUCHED; F1–F4 clean.** Sixth adjacent-screen negative on the P5 ledger (Q-62, Q-64, Q-68, Q-69, Q-70, Q-75, now Q-120); largest positive number in the set is still +0.0063.

**Q-116 T1-FLOOR MEASUREMENT PROTOCOL (2026-09-02, CPU-only, no Docker, Fable + Opus physicist, ~19 min) — FEASIBILITY LOW FOR THE BRIEF'S TARGET (10 % ABSOLUTE AT 0.7 nm), MEDIUM FOR TWO RELAXED TARGETS; TWO BLOCKERS, NEITHER IS MONEY OR ENVIRONMENT; TORSION BALANCE DEAD; F3 18/18 PASS.** `data/research/agent_reports/coordinator/2026-09-15-q116-measurement-protocol.md` (938 lines), `scripts/t1_q116_f3_check.py --check --aux` (18/18 PASS, <1 s) → `data/artifacts/q116/f3_check.json`. **Blocker 1 — absolute gap zero:** |E| ∝ d^−2.0487 (frozen η) ⇒ 2.93 % per 10 pm; 10 % needs Δd ≤ 34 pm, no metal–metal d = 0 definition (jellium edge / ion core / tunnelling zero / G₀ contact) is better than ~50 pm ⇒ gap term alone 14.6 %. **Blocker 2 — prediction not specified to 10 %:** the frozen ±0.1411-order band is +38.4 %/−27.7 %; a 10 % measurement would beat the theory, not test it. **Not blockers:** every vacuum/thermal/vibration/drift spec is met by commercial 2026 4 K LT-UHV STM/AFM; dilution fridge and magnet useless (Q-88 ≤ 0.0017 orders; Ir non-magnetic; strike €1.3–2.6 M); qPlus SNR 3.5e6 in 1 s; patch potentials 1000× less important than at 100 nm; gap stable against jump-to-contact for k = 1800 N/m up to R = 1 µm (gradient 51.08 N/m at R = 100 nm); chemical/Pauli forces dead at 0.7 nm (overlap 5.6e-5) but 'Casimir' vs tunnelling-mediated dispersion not operationally separable — the experiment measures the total dispersion interaction. |F/A| = 81.29 MPa at 0.7 nm (η exact, no bracket); a 1 cm² torsion pair would carry 8129 N and need 0.034 nm flatness ⇒ **cryo-torsion balance ruled out** (POC §7 ≳ 0.6 µm limit confirmed). MEMS/soft cantilevers snap. **Budget (quadrature):** S-A 0.7 nm best practice 16.34 % FAIL · S-B optimistic 30 pm zero 9.78 % marginal · S-C 2 nm 8.74 % PASS · S-D 3 nm 7.86 % PASS; nonlocal/spill-out channel (Procopio–Villarreal–Mochán J. Phys. A 39 (2006)) UNQUANTIFIED for Ir, kept out of quadrature. **Relaxed targets (MEDIUM):** RT-1 shape test — sweep 0.5–3 nm on one Ir(111) terrace, one characterised Ir tip, fit frozen Lifshitz curve with d₀ free, test η = 2.0487; RT-2 10 % absolute at 2–3 nm. Both are **certification** instruments like M-03: collapse the ±0.1411 band, cannot move 12.6356. **€ / timeline:** A collaboration on existing LT-STM €0.42–0.76 M, 18–24 mo (recommended) · B new instrument €1.96–3.64 M, 30–42 mo · C greenfield €2.46–5.64 M, 42–54 mo. **€3 M falsifier fires conditionally** (spec half no; cost half only top-B/C) and is **not binding** — €5 M still cannot define d = 0 to 34 pm. **Literature:** POC §11 anchors reused; sub-nm added (Ternes Science 319 (2008), Kröger NJP 11 (2009), Néel PRL 98, Berndt PCCP 12, Giessibl MRS Bull. 2023 — Crossref-verified); 2024–2026 pass: **no Casimir measurement below ~20 nm exists** (Ederth 2000 record; Xu et al. arXiv:2504.10579 (2025) STM-read SC nanomechanical platform at ~190 nm); 15 items UNVERIFIED; 'Hauptmann/Berndt' unpinnable, do-not-cite. **F3:** u* 1.4559e7 at τ = s/c = 2.3349e-18 s vs |ρ_QI| 1.2508e9 ⇒ ratio 1.164e-2 (86× margin); Δ = TF 0.0588 nm / N8 period / gap all WITHIN; ideal PEC exceeds naive Minkowski bound by exactly 32π⁴/2160 = 1.4431 gap-independent (convention, difference inequality — G18); Δ = c/ω_p = 22 nm row exceeds 1.13e4 and is kept as a labelled misapplied-τ bug demo (G14). **Verify-briefs (5):** (1) u*/F–R formula lives in `docs/qi-analysis.md` §1.2 (A = 3.717796e-62), not STATE L10/Q-108; (2) coordinator brief's 'Feibelman d⊥ ~ 0.05–0.1 nm' is Q-39's palette-wide worst case — Ir frozen δ_eq = +0.003385 nm = 3.4 pm (Q-24 pin P12), 26× overstated, blocker argued from the experimental zero instead; (3) 'Q-68 / 08-31 finite-T' are two items (Q-68 = ε channel, 08-31 = Q-88 bracket owner); (4) Q-31's +0.33…+0.52 is a FILM-thickness systematic — a bulk Ir(111) pair does not test it; (5) 'Schmitt 2023' UNVERIFIED, frozen citation is Schmitt 2021 Coatings 11, 173. Both E_flat anchors quoted correctly by the queue. P3 area-B 'sub-5-nm Casimir' now has a defined protocol (RT-1/RT-2) to watch for. Diary `2026-09-02-q116-measurement-protocol`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no solver run, no new floor number; F1–F4 clean, no F3.** Prior header follows:

**Q-114 M-04 PROOF SKELETON (2026-09-02, CPU-only, no Docker, Fable + Opus physicist, ~9 min) — BACKBONE DELIVERED, COMMIT 4c94190; PROSE IS FILIP'S.** `data/research/agent_reports/physicist/2026-09-15-m04-proof-skeleton.md` (981 lines, synthesis only, no computation, no new number, every figure traced to a frozen file). **Part A (T1 supply):** six lemmas A1 Lifshitz floor/N8 → A2 ±0.1411 one-signed band → A3 finite-T (Q-88 = `theorist/2026-08-31-finite-t-floor.md`, ≤0.0017 orders) → A4 Q-97 Au structural zero + Q-107 ∂demand/∂ε ≡ 0 → A5 P1–P8 axis table → A6 M-03 certifies/cannot raise, S1-B lever cap ≤ 0.25; Conclusion A headroom < 0.5 vs 12.6356; falsifiers FA-1…FA-6. **Part B (T2 demand):** B1 QI machinery → B2 τ convention (Δ/c shifts every margin by exactly 4.00) → B3 Q-108 12-row table verbatim → B4 robustness floor 3.6560e38 / Γ_ρ 31.40 → B5 S1-B labelled null → B6 Q-76 shape obstruction; Conclusion B; falsifiers FB-1…FB-6. **§C joint hinge = staticity / τ⁻⁴ scaling**, the only assumption in both halves (P8 door 2 −34.7 orders supply-side, every A/τ⁴ margin demand-side); 13-row falsifier register with owner/date (09-11 S1-B re-check · 09-12 S1-D · 09-15/16 M-03 · 09-25 P3 · 09-30 M-04 · 10-07 hard stop). §D 15-row new-physics assumption table (lemma · plausible orders · pre-registered y/n). §F.1 11 values a referee will ask for that are NOT on the frozen record (κ_Ir(4/77 K) primary data, Ir Feibelman d-parameters, RIG-P2 cost, film ε(iξ) at 0.5–0.7 nm, named P8 fifth door, Chern-layer θ(iξ)/2×2 kernel — the one un-priced sliver, S1-B Γ_ρ, S1-C3 container artifact, Pfenning–Ford error, Path A € band, P2b fab schedule) — none invented. **Verify-briefs (8):** (1) brief's `2026-09-10-p1-test2-demand-ceiling.md` is Q-77 (six rows), Q-108 is `2026-09-10-q108-demand-ceiling-all.md` (12 rows) — cited separately; (2) "Q-88" exists only in TASK_QUEUE L708, not in any STATE header; (3) Q-97 0.0000/0.0000 is structural independence, not small sensitivity; (4) "cos 0.90" is N8-vs-idealised (0.8964) — realistic family 0.4157, residual 90.9 % — quote both; (5) Feibelman-for-Ir refused ×2, ±0.1411 is already post-Feibelman; (6) ~70-order margin EXPECTED (Q-96); (7) 4.129e-4 = 5 nm per-area, 141 eV recurrence #7; (8) S1-B is a labelled null. u* renderings 1.4559003e7 / 1.456e7 / 1.455974e7 reconciled as the finite-T bracket. Diary `2026-09-02-q114-m04-proof-skeleton`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no frozen doc edited; F1–F4 clean, no F3, no portal date, no %-of-the-way.** Prior header follows:

**Q-113 S1-D CROSSING DASHBOARD (2026-09-02, CPU-only, no Docker, Fable in-session, ~40 min) — DELIVERED TEN DAYS EARLY AND FROZEN FOR THE 09-12 VC REVIEW; CROSSING ZONE EMPTY; NEITHER FALSIFIER FIRES.** `data/research/agent_reports/coordinator/2026-09-12-s1d-crossing-chart.md` (PNG embedded), `scripts/t2_s1d_dashboard.py --check` (15/15 PASS, ~6 s) → `data/artifacts/s1d/s1d_dashboard.{json,png}`. Three panels on one log₁₀ J/m³ axis: (1) T1 supply ladder — u* 1.456e7 (certified) / 3.615e4 (buildable) vs PEC volumetric ceilings 1.04e9 / 3.47e5 (headroom 1.85 / 0.98 orders) and Ford–Roman at τ = s/c (×1.44 of PEC); ship above u* 12.6356, above buildable 15.24. (2) T2 demand — Q-108's 12 families, ρ_req vs own τ against A/τ⁴: Δ above own ceiling 70.4–77.1, Γ_ρ 28.67–36.30; **P1 demand test (Γ_ρ < 15 or below A/τ⁴ ⇒ FREEZE) does NOT fire.** (3) S1 search space — S1-A BOUNDED (42 points from data/t2_search/boundary/: global floor 1.36e40 = 33.0 above u*, campaign-1 levers 0.28 / 0.32 orders, mass axis RISES to the compactness wall); S1-B `vdb_pocket` PLACEHOLDER (prereg band Γ_ρ 31.3–31.7 + pocket penalty, **S-1 lever cap L ≤ 0.25 UNTESTED, no number entered**); S1-C3 Fell–Heisenberg FALSIFIED on CPU, no container artifact. **Crossing detection: zone Γ_ρ ≤ 12.6356 EMPTY over 15 rows; nearest Helmerich 2024 Alcubierre exotic control at 28.67 (16.0 orders short).** Verify-briefs: S1-A data live in `data/t2_search/boundary/`, not `data/t1_surrogate/`; per-area 2.7775e-2 / 4.129e-4 J/m² are not u*; S-1 cap is a ratio (×4 = 0.60 orders), not "0.25 orders". Script auto-ingests `data/t2_search/demand/**/summary.json` — if Q-112's 09-11 23:59Z re-check finds S1-B, re-run with no code edit; otherwise the file stands. Q-37 and S1-D closed via Q-113. Diary `2026-09-02-q113-s1d-dashboard`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no frozen doc edited; F1–F4 clean.** Prior header follows:

**Q-112 S1-B COMPLETION CHECK 1 (2026-09-02, CPU-only, no Docker, Fable in-session, ~5 min) — `data/t2_search/demand/` ABSENT, S1-B `vdb_pocket` NOT RUN → NO BRANCH, NOTHING RE-RUN.** Q-108 script and `data/artifacts/p1/demand_ceiling_all_families.{json,png}` unchanged (null S1-B row already emitted by `s1b_row()`, gate G10). One-line status frozen in `data/research/agent_reports/coordinator/2026-09-12-q112-s1b-status.md`. Final re-check 2026-09-11 23:59Z; if still absent, S1-D (09-12) carries the null row as-is. Note for the re-check owner: YES branch needs no FAMILIES-dict edit, just point `s1b_row()` at the demand JSON. Container idle since 08-30; any S1-B start after 09-06 competes with M-03 v4 for the single container. Diary `2026-09-02-q112-s1b-check1`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no frozen doc edited; F1–F4 clean.** Prior header follows:

**Q-111 THIN-FILM Ir ε(iξ) AT 0.7 nm (2026-09-02, CPU-only, no Docker, Fable in-session, ~20 min) — RULING: DUPLICATE OF Q-36 + 09-12 ULTRATHIN AUDIT; AXIS ALREADY PRICED; BRIEF GATE DEGENERATE; NOTHING MOVES.** `data/research/agent_reports/theorist/2026-09-14-q111-thin-film-ir-eps.md`, `scripts/t1_q111_brief_check.py --check` (7/7 PASS, ~1 s) → `data/artifacts/q111/brief_check.json`; both record scripts re-pinned today (`t1_film_eps_floor_sensitivity --check` 5/5, `t1_ir_film_eps_audit --check` 6/6). Verify-briefs: (1) "ξ_c = 141 eV" — SEVENTH recurrence (Q-80/81/82/90/100/103/111); frozen median 7.58 eV. (2) "bulk ε_audit = 76.0 at 141 eV" is impossible — ε_Ir(i·141 eV) = **1.078** (χ = 0.078); 76.0 is the value at **1.23 eV**. (3) The falsifier "film ε at 141 eV ≥ 90 % bulk ⇒ CLOSED" is **degenerate**: ε → 1 there, so ε_film/ε_bulk ≥ 0.935 for ANY χ-fraction ≥ 0.1 — it passes for a film that is 90 % missing. (4) "10 % weaker ε → ~0.2 orders" is **−0.034** on the record path (Q-36). (5) Materials Project dielectric tensors are non-metals only (no Ir entry); "GDFT" is not a database; the N8 cell is an Ir/vacuum periodic stack (no SiO₂/Si), and a 0.7 nm Ir film on Ir is homoepitaxy = bulk by construction; no measured Ir film < 5.7 nm reaches ρ > 20 g/cm³ (Schmitt 2023). Data status unchanged from Q-109 scan 003 (today) + a web pass: **no 0.5–0.7 nm Ir ε exists, experiment or DFT**; nearest DFT analogue is Al(111) 1–39 ML RPA (Ming–Blair–Liu, JPCM 2014: QSE weakens in-plane interband below 15 ML — direction consistent, magnitude non-transferable). Every measured Ir film ≤ 4 nm is < 90 % bulk (18–38 % density at 1.6–2.0 nm, 80 % at 4.0 nm, 89 % first at 5.7 nm) and every rung's full floor impact is ALREADY on disk, one-sided DOWN: χ×0.9 −0.034 · Schmitt 4.0 nm −0.073 · 1.6 nm −0.325 · 2.0 nm −0.587 · γ_FS(A=1) −0.021 · ω_p²×0.58 −0.031 — all the same discontinuity systematic Q-31 prices at +0.33…+0.52 (dominant, non-additive). The DFT follow-up the brief would open already exists as RIG-P2 (Q-105 open remainder). **Q-111 retired as a duplicate; P3 falsifier (ii) is the standing monitor (did not fire today).** Queue-writer lesson (4th this fortnight): grep STATE/_index before dispatching; stop quoting 141 eV. Diary `2026-09-02-q111-thin-film-ir-eps`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.**

**Q-110 VC M-04 PATHWAY COMMITMENT (2026-09-02, CPU-only, no Docker, physicist Opus + Fable review) — DELIVERED EARLY (due 09-05 23:59Z, funding pause armed 09-06 00:00Z; trigger MET). PATH B COMMITTED, T2 STANDING, PATH A CONDITIONAL.** `data/vc/deliverables/2026-09-05-m04-pathway-commitment.md`, one page, plain English, synthesis only — no computation, no container, no new number, every figure traced to a frozen file. **Committed: Path B = M-04 written static-wall proof, target 2026-09-30, Filip signs and owns the verdict, physicist drafts, zero incremental cash; T2 continues as the standing zero-cash programme on owned hardware.** **Path A (funded fabrication + measurement programme toward the 2027-06-30 M-06 demonstrator spec) is CONDITIONAL on Filip's three-way M-04 pick — no € cost band exists on the frozen record and none was invented; stated plainly to the VC.** Per-pathway owner / cash / start / pause trigger tabulated; pause triggers = any of the five pre-registered falsifiers (Path B), the 09-12 S1-D chart saying otherwise (T2), absence of an M-04 pick and external cash (Path A), plus the suspected-bug stop on all lines (metre-scale QI *compliance* or ratio < 15.00 ⇒ stop, no result relayed, 24 h escalation to Filip). Dates of record only, none created: S1-B/S1-D 09-12 (does not move; "not run" is a labelled result) · M-03 09-15 backstop 09-16 · M-04 09-30 owner Filip · hard stop 10-07 · P3 watch 09-25. Q-77 band (32.0–34.3 / 70.4–75.8, on-disk families) and Q-108 widened band (28.7–36.3 / 70.4–77.1, +literature rows) both cited and labelled as different row sets, STATE wins; ~70-order worldline-QI margin written as EXPECTED per the Q-96 correction. No frozen doc edited. Fourth VC deliverable in a row landed early (Q-92/Q-96/Q-98/Q-110). Diary `2026-09-02-q110-vc-m04-commitment`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3, no portal date, no %-of-the-way.** Prior header follows:

**Q-109 P3 STANDING LITERATURE WATCH, SCAN 003 (2026-09-02, window 2026-08-15 → 09-02, CPU-only, no Docker, Fable in-session, ~25 min) — NEW = NO ON ALL FOUR AREAS; 0 REOPENS LEVER, 0 MEASUREMENT INPUT; Q-104 CLOSURE VERIFIED; τ⁻⁴ UNCHALLENGED; OPENALEX UNBLOCKED.** `data/research/agent_reports/coordinator/2026-09-02-q109-p3-watch.md`, runs `data/artifacts/q73/p3-{arxiv,openalex,scholar}-20260902*-q109*.json` + `q109-supplementary-arxiv.json`. arXiv 41-query battery at `--newest 12 --rate` VALID (13/13 controls; one HTTP 429 on B-4, re-fetched sequentially: 31 / 2607.05371 = 08-29 exactly); all 30 primary queries Δ = 0 vs 08-29 (C-5 114→113, C-7 8→7 = withdrawals), 0 over band; area (c) Δ = 0 vs the 08-31 12-window baseline. OpenAlex: **first VALID run since Q-70** (13/13 controls), registered as baseline — it indexes Zenodo, so every area now carries preprint noise (E8 "energy teleportation", PUH Theorem series, "Unified Classification of FTL No Go Results", all CLOSED). Semantic Scholar VALID, 0 primary NEW. Supplementary windowed arXiv (brief terms outside the matrix: `"stationary worldline"`, QI × smearing/sampling, `"dynamical Casimir" AND "negative energy"`, Ir film ε, monolayer/ultrathin Au/Pt/Ir ε, Casimir × monolayer, soliton/warp × `"positive energy"`, `"warp drive"`): 12 of 13 = **0** — zero warp-drive arXiv submissions in the window; the 1 hit arXiv:2609.00423 (Ruiz Ruiz, Hawking–Horowitz energy of timelike-singular spacetimes, "AdS soliton") is classical GR, CLOSED. In-window journal hits: JJAP `10.35848/1347-4065/ae9dcd` (Ir TES cavity, 0.80 eV, already P3a #2) and PoS(CORFU2025)268 Ben-Dayan–Srivastava improved QNEC (null-smeared, no τ-power), both OA (Unpaywall hybrid / gold), both CLOSED. Negative results re-confirmed with control receipts: no bulk-density Ir ε₂ in 10–25 eV (A-2..A-5 = 0 vs `all:iridium` 319), no Feibelman d for 5d metals, no 2–4 ML Ir/Au/Pt film ε, no sub-nm Casimir (B-3 = 0), no QEI with τ-power ≠ 4. Housekeeping: `baseline_pointer.json` now carries `arxiv_all_newest12` (rate bands re-measured A-1..A-7, B-1..B-4 — reproduce 08-29 to the count; carried from 08-29 for B-5..D-9 because the probe halted at the 429, row notes say so) + `openalex` baseline + `last_scan`; **09-25 Q-25M owner: diff against `arxiv_all_newest12`, run `--rate`, decide Q-87 recs C-9/C-10** (both would have returned 0 this month). Brief artefacts: the "frozen list" path `data/research/p3_watch_queries.json` does not exist — it is `scripts/p3_watch_queries.json` (config 1.0, unchanged); "Q2 2026" = the Q3 run; Unpaywall is DOI resolution, not discovery. Frozen 12.6356 / ±0.1411 / 15.24 / u\* / A untouched; F1–F4 clean.

**Q-108 P1 TEST 2 DEMAND-CEILING AUDIT, ALL T2 FAMILIES (2026-09-02, CPU-only, no Docker, Fable + Opus physicist) — CONSOLIDATION OF Q-77 + Q-104, NOT DISCOVERY; EVERY FAMILY ON DISK OR IN THE LITERATURE SITS 70.4–77.1 ORDERS ABOVE ITS OWN FORD–ROMAN CEILING AND 28.7–36.3 ABOVE THE N8 SUPPLY FLOOR; S1-B NOT AVAILABLE.** `data/research/agent_reports/theorist/2026-09-10-q108-demand-ceiling-all.md` (freeze 2026-09-09 for S1-D), script `scripts/t2_demand_ceiling_all_families.py` (25/25 gates PASS, 2.6 s), artifact `data/artifacts/p1/demand_ceiling_all_families.json` + plot `.png` (log-log ρ_req vs τ against A/τ⁴ and u\*), commit 5800497. Twelve rows, primary convention τ = Δ/(0.1c) as Q-77, sorted by Γ_ρ = log₁₀(ρ_req/u\*) (ρ_req J/m³ · τ s · orders above ceiling · Γ_ρ): Fell–Heisenberg 2021 [lit,+E] 2.8760e43 · 3.054e-8 · 74.83 · **36.30**; Lentz 2021 @v=c [lit,+E] 4.2675e41 · 3.336e-8 · 73.15 · 34.47; warp_shell_poly eos-floor 3.0619e41 · 1.668e-7 · 75.80 · 34.32; const-density D3 1.5580e41 · 1.668e-7 · 75.51 · 34.03; lentz_smoothed champion 2.2105e40 · 1.414e-8 · 70.38 · 33.18; Fuchs 2024 warp shell [lit,+E] 1.3763e40 · 3.336e-7 · 75.66 · 32.98; Lentz 2021 @0.1c [lit,+E] 4.2675e39 · 3.336e-8 · 71.15 · 32.47; gen_alcubierre util-opt 2.4451e39 · 1.400e-7 · 73.40 · 32.23; gen_alcubierre best 2.2010e39 · 1.400e-7 · 73.36 · 32.18; warp_shell_tov best 1.4628e39 · 1.797e-7 · 73.61 · 32.00; Helmerich 2024 Lentz-inspired [lit] 1.2039e38 · 3.336e-7 · 73.60 · 30.92; Helmerich 2024 Alcubierre control [lit] 6.7751e35 · 8.895e-6 · 77.06 · **28.67**; **S1-B `vdb_pocket`: NOT AVAILABLE** (`data/t2_search/demand/` absent at runtime, no `family-*vdb*` dir, row emitted with nulls, exit 0, no number invented). All six Q-77 rows reproduced ≤ 0.05 orders, Q-77's |ρ_QI| = 9.291909e-31 to 1e-5, Q-104 Alcubierre control 73.26 at τ_R = R/c inside its 73.1–73.3, u\* to 1e-4, A exact; four positive-energy rows flagged `qi_bounded: false` (QI bounds negative energy only — reference scale, not violation). Secondary τ = Δ/c reproduces Q-104 exactly and lowers every ceiling margin by exactly 4.00 orders (66.38–73.06). Robustness floor over 119 logged `t00_min`: 3.6560e38, Γ_ρ = 31.40 (Q-77 reproduced). F3 gates armed, never fired (min ceiling margin 70.38, min Γ_ρ 28.67 ≫ 15.00). **Brief corrections (3): (1) "roadmap §2 (Ford–Roman wall)" resolves to `theorist/2026-08-26-lever-roadmap.md` line 112, not the 09-05 roadmap nor docs/; (2) Q-104's 73.1–73.3 Alcubierre band is its τ_R = R/c column (τ_Δ 73.06, τ = Δ/(0.1c) 77.06 — all three printed); (3) Q-77's "±1.9 orders per ±1 decade in τ" is the τ₀/3…3τ₀ bracket (log₁₀3⁴ = 1.908); the τ⁻⁴ law gives exactly ±4.00 per decade.** Feeds the M-04 demand-vs-supply narrative and the S1-D crossing chart (09-12): the S1-B row will be filled from `data/t2_search/demand/` if the campaign runs before 09-09, else labelled "not run". Diary `2026-09-02-q108-demand-ceiling-all`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no frozen doc edited; F1–F4 clean, no F3.** Prior header follows:

**Q-107 DEMAND-SIDE MATERIAL SCREEN (2026-09-02, CPU-only, no Docker, Fable in-session, no Opus) — HYPOTHESIS FALSIFIED; THE DEMAND SIDE HAS NO ε(iξ) ARGUMENT; FIFTH NEGATIVE ON THE Ir SUPPLY AXIS.** `data/research/agent_reports/theorist/2026-09-03-q107-demand-material-screen.md`, script `scripts/t1_q107_demand_material_screen.py` (39/39 gates PASS, ~2 s; G1–G2 reproduce 4.129250e-4 @5 nm / 2.777502e-2 @0.7 nm to 1e-5, G3–G4 the 83.00 % / 7.58 eV band forensics), artifact `data/artifacts/q107/t1_q107_demand_material_screen.json`. Verify-briefs ruling (§1): the T2 demand triple (ρ_req, τ, Δ) of qi-analysis §3 and the Ford–Roman ceiling A/τ⁴ contain no material quantity — a material enters the ledger exactly once, through the Lifshitz supply integral — so the brief's "demand-side QI compliance margin gain vs Ir" is **identically zero for every material** (checked: violation-ratio spread over 17 candidate ε(iξ) functions = 0.0 for both families; lentz_smoothed 70.38 orders / 33.18 above u\*, gen_alcubierre 73.36 / 32.18, inside Q-77's 32.0–34.3; Q-104's ρ_QI 9.291909e-31 reproduced to 5e-5). The "1–40 eV band where the soliton stresses peak" is the SUPPLY band (Q-103) mislabelled as a metric property; the metric's own scale is ħ/τ₀ = 4.65e-8 / 4.70e-9 eV. "ρ/p_∥ matching" is a gap number (η(ξ→0) = 2), not a material one; "valence ≥ 9 e⁻/atom" is the wrong criterion (Pt 10 e⁻ −0.076, Au 11 e⁻ −0.002 @0.7 nm; the lever is n_val per volume, Q-101). Supply priced anyway, local Lifshitz on the frozen quadrature, Δ orders vs Ir @0.7 nm: **W −0.0889, Pt −0.0761, Rh −0.0623** (08-06 spines; 5 nm ratios vs corrected Au reproduced ±0.001), **Au corr −0.0016**, Re like-for-like (κ = 0.748) −0.0849 / f-sum CEILING +0.0658, Os like-for-like (κ = 0.899) −0.0309 / CEILING +0.1044, Ir₀.₉W₀.₁ −0.0074, Ir₀.₉Re₀.₁ / Ir₀.₉Os₀.₁ with dopant at CEILING +0.0123 / +0.0195, Ir₀.₅Pt₀.₅ −0.0320, Ir₀.₅Au₀.₅ +0.0002, Ir/Pt/Rh ternary −0.0418, **pointwise-max ENVELOPE of all screened spines +0.0216** (bounds every VCA alloy), PEC +1.6579 (×45.49, roadmap §7.1). The CEILING rows are the undamped free-gas bound that overstates Ir itself by +0.1266 @0.7 / +0.1404 @5 nm (Q-101 §1.4, reproduced as calibration row G38–G39); calibrated, every candidate is ≤ 0. **Net benefit = 0 − penalty: max physical +0.104 (Os CEILING, bound), max measured/like-for-like +0.0002; falsifier "net ≤ 0.5 for all" HOLDS ⇒ hypothesis falsified.** Rule for future briefs: any request for a material to "improve demand matching" asks for ∂(demand)/∂ε(iξ) ≡ 0. Diary `2026-09-02-q107-demand-material-screen`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Prior header follows:

**Q-106 M-03 `--go --set v2` DISPATCH (2026-09-01) — REFUSED (verify-briefs), CLOSED WITHOUT EXECUTION, NO DOCKER, NO OPUS.** Third M-03 dispatch after Q-20 (v1 RAN 08-25, FAIL with cause) and Q-86 (bare `--go`, refused 08-30 → gated 09-06); Q-102 re-gated v4 7/7 this morning. The brief fails four ways: (1) `--set v2` (GL-32 §6 amendment) is superseded by v3 (Q-33) and v4 (Q-67/Q-72), and its own A/B REGIONS prerequisite already failed (both variants 4.4697 → §6 "fail with cause"); (2) the Q-72 pre-flight guard REFUSES all three v2 rows (19.3/20.2/20.2 % ξ-weight below the lowest node, legacy grid = the diagnosed R3 root cause) — the command exits in ~1 s, and `--force` is barred by the standing rule; (3) "R1–R5 / P1–P5 inside CI → VERIFIED" is the **v1** prereg, graded FAIL 2026-08-25 (R3 0.6185, R4 3.9971, φ 4.384); (4) v2 writes to `data/artifacts/m03/t1_m03_scuff.json`, overwriting the Q-20 v1 FAIL artifact of record (untracked until today — now committed). v4 gate re-verified: `--preflight --set v4` ALL ROWS OK, no pidfiles, `docker ps` empty, 6.1 GB disk. **Dispatch of record unchanged: `setsid python scripts/t1_m03_scuff.py --go --set v4 > data/artifacts/m03_scuff_v4/t1_m03_scuff_v4.log 2>&1 &` on/after 2026-09-06 UTC** (Q-86 packet, Q-102 gate). Packet `data/research/agent_reports/physicist/2026-09-01-q106-m03-v2-refused.md`; diary `2026-09-01-q106-m03-v2-refused`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; M-03 stays OPEN; F1–F4 clean, no F3.** Prior header follows:

**Q-105 P2 FEIBELMAN-FOR-Ir(111) THIRD DISPATCH (2026-09-01) — DISPATCH REFUSED (verify-briefs), TASK CLOSED WITHOUT EXECUTION, NO OPUS SPENT.** Same item as Q-24 (executed) and Q-80 (refused 2026-08-30). Fails four ways: (1) **no Feibelman d-parameters exist for Ir or any 5d metal** — frozen P2 2026-08-25 + Q-56 + Q-80, re-confirmed by two fresh web searches today (NULL); (2) the brief's "d_10, d_12, d_11" is LEED interlayer-spacing notation, not Feibelman d⊥/d∥ — a LEED I(V) relaxation fixes the *geometric* plane (already the definition of s), not the dynamical induced-charge centroid that shifts the *reflection* plane; (3) the premise "currently rigid ±0.1 nm ⇒ ±0.4 orders" is stale since the 2026-08-29 P2 floor integration: `t1_floor_volumetric.py --rp-mode dparam` is the DEFAULT and charges per-ξ Ir d⊥(iξ) — governing band 12.5038–12.7861, **±0.1411 vs legacy ±0.3064, ×2.17 / 54 % tighter**, so the brief's "tighten by ≥50 %" goal was met a month ago and ±0.1411 already IS the post-Feibelman band (Q-95 bounded the structural side at ≤0.002 orders); (4) the 0.7 nm Ir/vacuum E_flat with d-parameters is pinned (δ_eq(M4) = +0.003385 nm to 9 s.f., pin P12 / Q-95 gate). Open remainder unchanged: RIG-P2 (TD-DFT d⊥(iξ) for Ir, error-bar job, not a lever) — if the queue wants this axis moved the task is "fund RIG-P2", not a fourth literature lookup. Ruling `data/research/agent_reports/theorist/2026-09-03-p2-feibelman.md`; diary `2026-09-01-q105-dispatch-refused`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no computation run; F1–F4 clean.** Prior header follows:

**Q-104 P1 SOLITON DEMAND LITERATURE AUDIT (2026-09-01, CPU-only, no Docker, Fable + Opus physicist) — FALSIFIER DOES NOT FIRE; P1 STAYS SPENT; POSITIVE-ENERGY BRANCH CARRIES NO QI-BOUNDED DEMAND.** `data/research/agent_reports/theorist/2026-09-03-soliton-demand-audit.md`, script `scripts/t2_soliton_demand_audit.py` (12/12 gates PASS, <1 s), artifact `data/artifacts/p1/soliton_demand_audit.json`, commit 3e5eaf3. First ledger of the *published* positive-energy soliton numbers (Q-77 had left Lentz/BM papers off the on-disk table). Six rows, |T₀₀|max = 6.775e35 … 2.876e43 J/m³ (4.267e39 … 2.876e43 restricted to author-claimed positive-energy families): Lentz 2021 [derived from quoted E_tot ∼ 10⁻¹ M_⊙v²; R=100 m, w=1 m] 4.267e41 @v=c / 4.267e39 @0.1c; Fuchs et al. 2024 warp shell (arXiv:2405.02709) [derived Mc²/V, M=4.49e27 kg, R₁=10/R₂=20 m] 1.376e40 vs fig-read 1.5e40 (0.037 orders); Fell–Heisenberg 2021 [quoted ρ_max = 3.2e26 kg/m³] 2.876e43; Helmerich 2024 Lentz-inspired [derived, Δ=10 m] 1.204e38; Alcubierre control [derived Eq. 19, R=300 m, σ=0.015] 6.775e35. **No paper prints a peak T₀₀ number** — every value is figure-read or derived from quoted M/R/Δ/E_tot (Fell–Heisenberg is the only directly quoted density); Bobrick–Martire 2021 has no numeric Class-I example (its lone illustration is internally inconsistent by 9 orders: literal 8.54e10, self-consistent repairs 6.27e37 / 7.70e19 — reported, not dropped). Positive-energy rows have **no Ford–Roman-bounded demand** (QI constrains negative energy only) — |ρ_QI(τ)| printed as reference scale, not violation; only the Alcubierre control gets a real ratio, 73.1–73.3 orders at τ = R/c and Δ/c, inside Q-77's frozen 70.4–75.8 band (Q-77 lentz_smoothed row reproduced: |ρ_QI| = 9.291909e-31, dev 1.02e-6 ≤ the 5e-6 half-ulp of Q-77's 5 s.f.). N8 floor 1.456e7 confirmed vs diary (dev 6.9e-5). **Falsifier |T₀₀|max ≤ 1e12 J/m³: DOES NOT FIRE**; nearest miss Alcubierre control +23.83 orders, nearest positive-energy family +27.63. Two new statements: (i) the branch's honest currency is nuclear density, not the Casimir floor — matter at 10²²–10²⁶ kg/m³ is a 5.3–9.1-order equation-of-state wall (4–8 orders past a neutron-star core), replacing a ~70-order QI wall, not removing it; (ii) Fuchs et al.'s own double-precision floor (1e34 J/m³) sits 66 orders above their QI ceiling (3.0e-32 at τ=Δ/c) ⇒ no Warp Factory-class computation can certify QI compliance, only classical energy conditions; a zero-violation claim needs an analytic positivity argument. Confirmation of Q-18 / P1 Test 2 / Q-77, not discovery. Frozen 12.6356 / ±0.1411 / 15.24 untouched. F1–F4 clean.

**Q-103 P1 TEST 1 (RE-RUN) FULL CASIMIR STRESS TENSOR, 4 GAPS + FREQUENCY-RESOLVED η(ξ) (2026-09-01, CPU-only, no Docker, Fable + Opus physicist) — FALSIFIER DOES NOT FIRE; P1 STAYS SPENT; TWO NEW SPECTRAL FACTS.** `data/research/agent_reports/theorist/2026-09-03-p1-stress-tensor.md`, script `scripts/t1_q103_stress_tensor.py` (37/37 gates PASS, 7 s; re-run by orchestrator), artifact `data/artifacts/q103/t1_q103_stress_tensor.json`. Brief-drift corrected (§0): P1 Test 1 was already spent three times (Q-18, P1 08-29, Q-76) — this run adds only s = 50 nm and the spectral anisotropy; "ξ_c ≈ 141 eV transport window" is the recurring artefact (141 eV = c/2s at 0.7 nm; 0.24 % of weight; frozen median 7.58 eV, reproduced with no tuning: 7.578 / q90 31.225 / 1–35 eV 83.00 % / >141 eV 0.2405 %); "radial pressure" p_r ≡ p_∥ in planar geometry. Flat Ir pair, repo convention (ρ<0, p<0 tension): 0.7 nm ρ −3.96786e7 J/m³, p_z −8.12904e7 Pa, p_∥ +2.08059e7 Pa, η = p_z/ρ 2.0487; 1 nm η 2.0719; 5 nm η 2.2681 (all three rows = Q-76 to ≤1.9e-5); **NEW 50 nm: ρ −30.19 J/m³, p_z −78.16 Pa, p_∥ +23.99 Pa, η 2.5891, E/E_PEC 0.435** — still mid-crossover (s = 0.36 λ_p, λ_p = 138.2 nm), η → 3 from below. **Spectral (per unit ln ξ): η(ξ) is NOT bounded by 3 pointwise** — for ξ ≫ c/2s the closed form η(ξ) → 1 + ξ/ξ_c (50 nm @141 eV: predicted 72.6, measured 72.48); η(ξ→0) = 2.0000 exactly (non-retarded exponent); η(7.58 eV) = 2.02 @0.7 nm, η(141 eV) = 2.71 @0.7 nm / 8.37 @5 nm / 72.5 @50 nm; 5–95 % band minima ≥ 1.85 everywhere. The integrated value 3 is a retarded-limit property only. **Falsifier "p_z ≥ ρ in the transport band":** (A) literal repo convention — never fires (η > 1 ⇒ p_z < ρ); (B) magnitude reading |p_z| ≥ |ρ| ⇔ η ≥ 1 — fires at every gap and ξ, but also for Brown–Maclay PEC plates, so it is textbook, not a discovery; the "stress architecture differs from metric-design assumptions" conclusion was already established by P1 08-29 (traceless, opposite sign pattern to the Alcubierre wall, cos θ_max = √3/2) + Q-76. **No halt; confirmation only.** Corollary for future briefs: moving η requires shifting weight BELOW the crossover, the opposite direction from every "141 eV" intervention proposed since Q-80 — and it is not a lever, the √3/2 shape ceiling is η-independent. Diary `2026-09-01-q103-p1-stress-tensor`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Prior header follows:

**Q-102 M-03 CPU PRE-GATE (2026-09-01, CPU-only, no Docker, Fable) — 7/7 PASS, M-03 UNBLOCKED FOR 2026-09-06 DISPATCH.** `python scripts/t1_m03_scuff.py --preflight --set v4` → "pre-flight: ALL ROWS OK" in 3.1 s. Rows: flat_pec_0p7_v4 (legacy ξ-rule, 8.61 % weight below lowest node, quad 0.99992, ξ_lo = 22.067 eV) · flat_ir_0p7_v4 · film_ir_far7_n4_v4 · film_ir_0p7_n4_v4 · film_ir_0p7_n6_v4 · flat_ir_0p7_v4_cc11 · flat_ir_0p7_v4_cc13 (material rule, 1.30 % below, quad 0.9998, ξ_lo = 0.137–0.146 eV); two-gap pair (far7/0p7 n4) shares the ξ grid exactly. Identical to the Q-86 08-30 preflight — nothing has drifted. Gate summary `data/artifacts/m03_scuff_v4/q102-preflight-gate.txt` ("7/7 PASS"), full log `…/q102-preflight.log`. No new physics, no number touched; the falsifier ("any gate row fails") did not fire. **Dispatch of record stays the Q-86 packet: `setsid python scripts/t1_m03_scuff.py --go --set v4 > data/artifacts/m03_scuff_v4/t1_m03_scuff_v4.log 2>&1 &` on/after 2026-09-06 UTC with no live pidfile and `docker ps` empty; V3_NOT_BEFORE still governs `--go`.** Diary `2026-09-01-q102-m03-pregate`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Prior header follows:

**Q-101 Ir-BASED HEUSLER / HALF-HEUSLER ALLOY ENGINEERING (2026-09-01, CPU-only, no Docker, Fable + Sonnet researcher + Opus physicist) — VERDICT NEGATIVE, FALSIFIER DOES NOT FIRE, AXIS CLOSED: A HEUSLER IS A SUBSTITUTIONAL DILUTION OF IRIDIUM.** `data/research/agent_reports/theorist/2026-09-01-q101-heusler-ir.md` (+ lit file `…/researcher/2026-09-01-q101-heusler-ir-lit.md`, candidates `data/research/q101_candidates.json`), script `scripts/t1_q101_heusler_ir.py` (49 gates PASS, 2.9 s; G0 reproduces 4.129250e-4 @5 nm / 2.77750e-2 @0.7 nm to < 1e-5), artifact `data/artifacts/q101/`. **The axis is priced by one number per compound — n_val, valence electrons per volume — because ε(iξ) is capped by n_val through the f-sum rule and |E_flat| is monotone in ε(iξ). Replacing 9-e⁻ Ir atoms (14.148 Å³) by Mn/Cr/V/Ti/Al/Ga/Sb/Sn at a per-atom volume never smaller than Ir's can only lower it.** 22 candidates (crystallography from Materials Project / OQMD): **max n_val/n_val,Ir = 0.846** (over-dense quaternary envelope), **0.803 for the densest deposited structure (Ir₂MnAl, mp-864950, a = 6.030 Å)**. Like-for-like (Ir's own spectral shape, κ = 0.846): **−0.0486 orders @0.7 nm / −0.0381 @5 nm**. Class-typical causal Drude+Lorentz at Ir's own low-energy f-sum fraction (36.6 % < 4 eV): **−0.0131 @0.7 / +0.0073 @5** (gate +0.05 missed ×6.8). Honest hybrid bound over deposited structures **≤ +0.0097**. 18-VEC semiconductors (IrNbSn, IrZrSb, IrVSi, IrTiP) at physical ε(0) ≤ 25: −0.0085. Firing the gate needs ≥ 77.8 % of the f-sum dumped at 1 eV (×2.13 Ir's sub-4 eV, ×4.66 its sub-2 eV fraction) — Heuslers (50–500 μΩ·cm, narrow damped d-bands, screened ħω_p of a few eV) go the other way; or n_val ≥ 1.271× Ir's, class max 0.846. **Stated limitation, not hidden: the raw undamped-free-electron ceiling gives +0.0917 @0.7 nm for the best candidate (Ir₂CrSi-class), above the gate — but the identical ceiling overstates iridium ITSELF by +0.1266 / +0.1404, i.e. its slack is 2.5× the gate, so the raw ceiling cannot resolve a 0.05-order question in either direction (calibrated: −0.0349).** Two gate failures were real physics, kept and documented: the valence-only ceiling is not a ceiling above 35 eV (Ir core weight = 1.82× valence ⇒ core surcharge added); semicore-generous counting must recount Ir the same way. Size check: class absolute ceiling ×1.24 in |E| = 0.73 % of one order against the 12.6356 gap — a corollary of roadmap P8 (supply lever = electron count; substitutional alloying subtracts electrons), not a door. **Literature NULL (fourth on the Ir supply axis after Q-81/Q-99): 22 Ir-Heusler papers 2008–2026, ZERO report ε(ω)/σ(ω)/n,k/ω_p/ρ — all spintronics DFT (structure, moments, half-metal gaps); IrVSi/IrTiSi/IrTiP/Ir₂VAl have zero papers (OpenAlex); IrZrSb (Physica B 2026, DFT ε(ω) claimed) paywalled 403, UNVERIFIED; baseline NiMnSb/PtMnSb/Co₂MnGa optics bot-walled.** **Brief corrections (4): (1) "ω_p ≥ 9.03 eV" is Rakić-1998 GOLD (`t1_q97_au_damping.RAKIC_WP_EV`) — Ir's fitted Drude ħω_p is 8.97152 eV; (2) "ε(0) = 2.60" cannot exist for a Drude metal — ε_Ir(iξ_c) = 2.4860 at 19.73 eV, 2.60 sits at 18.73 eV; (3) IrTiSi and IrVSi are TiNiSi-type orthorhombic Pnma, not C1b; (4) both E_flat anchors quoted correctly this time — first in five dispatches.** Diary `2026-09-01-q101-heusler-ir`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3 (static T = 0 energies only).** Next in queue: Q-102 (M-03 preflight). Prior header follows:

**Q-100 CRYOGENIC PHONON SUBSTRATE / EMBEDDING MATRIX (2026-09-01, CPU-only, no Docker, Fable) — VERDICT NEGATIVE, FALSIFIER DOES NOT FIRE, AXIS CLOSED BY SYMMETRY BEFORE ANY NUMBER.** `data/research/agent_reports/theorist/2026-09-01-q100-phonon-substrate.md`, script `scripts/t1_q100_phonon_substrate.py` (46 gates PASS, 7.2 s; G0 reproduces 4.129250e-4 @5 nm / 2.77750e-2 @0.7 nm to < 1e-5), artifact `data/artifacts/q100/`, solver `scripts/lifshitz_multilayer.py` extended backward-compatibly with `eps_gap` (non-vacuum gap medium; `None` bit-identical; PEC|ε_m|PEC closed form −π²ħ(c/√ε_m)/720d³ pinned to 2.6e-5) and `DebyeSubstrate` (ε(iξ;T) = Clausius–Mossotti electronic + Debye-DOS acoustic-phonon term with effective charge Z\* and linewidth Γ(T); 5 tests added). **The phonon channel is EXACTLY ZERO for He/Ne/Ar: monatomic centrosymmetric lattices have Born effective charge Z\* = 0 by the acoustic sum rule (Pick–Cohen–Martin 1970) — one-phonon IR activity is forbidden, so "acoustic phonon dispersion" never enters ε(iξ) at first order, at any T (gate G8: Z\* = 0 substrate ≡ vacuum bit-for-bit).** Granting an unphysical Z\* = 1: +5.9e-6 orders at 0.7 nm; Z\* = 3: +5.3e-5 — independent of Θ_D over 26–120 K to 3 s.f. and of T (4 vs 300 K: 2e-8 orders, G10), because Ω_p,ion²/ω_p,e² = Z\*²m_e/M (1/7300 He … 1/73 000 Ar) and the weight sits at ħω_D = 2.2/6.5/7.9 meV, three decades below the 7.58 eV band median, entering as Ω_p²/ξ². Reaching the gate would need Ω_p,ion ≈ 7.6 eV ⇒ Z\* ≈ 180. **What does move is the matrix's ordinary electronic polarisability (CM ε_static 1.057 liquid He / 1.076 solid He / 1.248 Ne / 1.699 Ar) leaking through the translucent t\* = 0.5203 nm film (exp(−2κt\*) = 0.48 at band centre — NOT a screening result): He +0.0025–0.0044, Ne +0.0086–0.0168, Ar +0.0153–0.0337 orders vs film-on-vacuum (resonance-anchored / f-sum-anchored ε bracket), all under the 0.05 gate, capturing only Δ/Δ_baseline = 2–32 % of what an Ir substrate gives (+0.0983), and therefore −0.064…−0.096 orders BELOW the Ir|Ir comparator the frozen 2.77750e-2 already assumes.** At t = 2 / 5 nm the whole effect is ≤ +0.0044 / +0.0006 (Q-95 exp(−2κt) law). **Literal "embedded" reading (matrix fills the gap — the only way a matrix enters the N8 periodic cell) is ADVERSE: −0.0143 liquid He / −0.0189 solid He / −0.0502 Ne / −0.0942 Ar orders at 0.7 nm (E ∝ ε_m^{−1/2} in the PEC limit; Ne hits the 0.05 gate in the wrong direction).** Every row attractive and under PEC; no F3. **Brief corrections (5): (1) "4.129e-4 J/m² at 0.7 nm" is the 5 nm record — FIFTH repetition of the Q-80/Q-81/Q-90/Q-97 artefact; 0.7 nm LOCAL is 2.77750e-2. (2) Θ_D(hcp ⁴He) ≈ 26 K (Gardner–Hoffer–Phillips 1973), Ne 75 K, Ar 92 K (Kittel) — not 90–120 K; scanned anyway, irrelevant. (3) Solid He needs ≥ 25 bar; the zero-pressure 4 K matrix is liquid He (priced, 0.001 orders apart). (4) "L&L Fluid Mechanics §72" unverifiable as a Debye reference (Debye = Stat. Phys. Pt 1 §64–66; intervening-medium Lifshitz = DLP 1961). (5) "κ(T)" ambiguous — both readings implemented; κ_th has NO channel into the Lifshitz integrand, κ_opt enters only via Γ(T) at 2e-8 orders.** Reopening this axis is the P8 question (more oscillator strength than Ir in 1–35 eV), not a phonon question — even a polar (LiF/MgO-class) matrix caps at χ_ph(i·7.58 eV) ≲ 1e-3. Diary `2026-09-01-q100-phonon-substrate`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Next in queue: Q-101 (Ir Heusler), Q-102 (M-03 preflight). Prior header follows:

**Q-99 TOPOLOGICAL / DIRAC SURFACE STATES ON Ir (2026-09-01, CPU-only, no Docker, Fable + Sonnet researcher + Opus physicist) — VERDICT NEGATIVE, FALSIFIER DOES NOT FIRE, AXIS CLOSED BY A MODEL-FREE f-SUM BOUND.** `data/research/agent_reports/theorist/2026-09-01-q99-topological-ir.md` (+ lit file `…/researcher/2026-09-01-q99-topological-ir-lit.md`), script `scripts/t1_q99_topological_ir.py` (38 gates PASS, 1.9 s; G0 reproduces `lifshitz_ref` bit-for-bit), artifact `data/artifacts/q99/`. **The argument in one line: a surface state cannot add electrons — it can only redistribute the valence oscillator strength of the top Ir(111) atomic layer (9 e⁻/atom × 1.5670e19 m⁻² = 1.4103e20 e⁻/m²).** Strip that whole layer out and re-emit it as a zero-thickness undamped sheet at the pointwise-maximum spectral placement (all weight at ω→0; monotonicity pinned by gate G8) and the result is **−0.0211 orders @5 nm / −0.0106 @0.7 nm — the supremum over every cone degeneracy, E_F, m\*, γ, band width and topology is NEGATIVE**. Measured candidates sit ×450 below even that bound: the only Ir surface state with hard numbers (Varykhalov PRL 108, 066804 (2012) Ir(111) Rashba state, E_B = 0.340 eV ⇒ m\* = 0.19–0.22 mₑ, n_s = 3.12e17 m⁻² = 2.21e-3 of a layer) prices at **+0.0003 / +0.0017 orders vs the +0.05 gate (×29 short)**; sheet response depends only on E_B/πħ², independent of α_R. A single non-degenerate topological Dirac cone is exactly ¼ of graphene (+0.0177 zero-volume arm, +0.0018 with 3 eV cutoff); graphene itself closed by Q-51/Q-69. Arms that clear +0.05 (C-A/C-B double-count a layer; D4 = graphene; L/B skins need k\* = 1.226 ⇒ 22.6 % more valence electrons/volume than Ir, forbidden by Q-81/Q-70/Q-82) are not headroom. **Q-99 is a corollary of roadmap P8, not a new door: the surface lever is an electron-count problem, and topology does not change electron count.** Literature NULL (third on this axis): no ε(iξ)/ε(ω)/σ(ω) has ever been published for any Ir surface state; no Ir Weyl semimetal (only bulk IrO₂/IrTe₂ nodal lines); SrIrO₃/IrO₂ excluded (no data, not buildable on the Ir floor; IrO₂ coat already −0.22 in Q-70). One un-priced sliver flagged, NOT claimed closed: the gyrotropic θ-term channel (outside scalar Lifshitz; 2026-07-18 review bounds it O(α) per Chern layer and repulsive). Note for P8's owner: on the flat |E_flat| path ×24 electron density buys +0.797 orders, not +1.85 (different accounting, no contradiction). 12.6356 / ±0.1411 / 15.24 / u\* untouched; F1–F4 clean. Next in queue: Q-100 (phonon substrate), Q-101 (Ir Heusler), Q-102 (M-03 preflight).

**Q-98 VC T1 VIABILITY WINDOW (2026-08-31, CPU-only, no Docker, Fable) — DELIVERED EARLY (due 09-06); ANSWER NO, PROPOSAL = ARCHIVE T1 PENDING NEW PHYSICS AT THE M-04 VERDICT.** `data/vc/deliverables/2026-09-06-t1-viability-window.md`, one paragraph, synthesis only — no computation, no container, no new number; every figure traced to a frozen file. **Answer: NO — no T1 design closes the 12.6356-order gap by 2026-09-30**, grounded in roadmap §9 (combined honest headroom < 0.5 orders, most likely ~0 with negative sign risk; six of eight axes BOUNDED; largest positive measured arm +0.0063 orders; P8 theorem cap ~1.85 orders with no identified mechanism at 24× electron density) plus the two in-flight items that cannot create headroom by construction (M-03 certifies the floor, cannot raise it; S1-B prereg caps the paired lever ≤ 0.25 orders, prob(<12.6) ≈ 0). **Proposal: brief option (b) — archive T1 as an active search pending new physics, effective the M-04 lever verdict 2026-09-30** (decision gate of record, owner Filip, inputs S1-B/S1-D 09-12 + M-03 09-15, hard stop 10-07), publish the certified bound (12.6356 ± 0.1411 / 15.24 buildable) as the pre-registered negative result named in roadmap §10. **Advised AGAINST a T1→T2 full funding pivot as a gap-closer** — Q-77 grades every on-disk T2 family 32.0–34.3 orders above the supply floor and 70.4–75.8 above its own Ford–Roman ceiling, so the pivot inherits the same wall from the demand side; T2 stays the zero-cash standing programme of record unless S1-D (09-12) says otherwise. **Reopening mechanism: five pre-registered falsifiers under the standing P3 watch** (protocol §6.2 areas (a)–(d) + the P8 "fifth door": a ≥1-order supply mechanism breaking none of passivity/staticity/locality/demand-ledger), ~1 h/month, next run 09-25. This proposal feeds Filip's committed three-way pick at M-04; it does not pre-empt it. No frozen doc edited. Diary `2026-08-31-q98-vc-viability-window`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3, no portal date, no %-of-the-way.** Prior header follows:

**Q-97 Au DAMPING / INTERBAND SENSITIVITY (2026-08-31, CPU-only, no Docker, Physicist Opus) — FALSIFIER FIRES ON BOTH CLAUSES; DAMPING IS NOT THE MECHANISM, THE MISSING INTERBAND STRENGTH IS, AND IT MOVES EVERY Au-FACING COMPARATOR EXCEPT THE TWO THE HYPOTHESIS AIMED AT.** **Floor Δ = 0.0000 orders, band Δ = 0.0000 orders under every damped Au model — and both are STRUCTURAL, not numerical:** the N8 record is an Ir/vacuum stack (`t1_floor_volumetric.record()`) and the governing ±0.1411 band is driven by Ir d-parameters (`dperp_srm_ir(... eps_fn = eps_ir)`), so Au enters neither code path with non-zero weight; proved behaviourally by gate **G7** (perturb `lifshitz_ref.eps_au` by ×1e3 → both Ir anchors come back BIT-IDENTICAL). **BRIEF CORRECTIONS (2): (1) `lifshitz_ref.eps_au` DOES carry an explicit Drude γ = 5.32e13 rad/s (0.035 eV) — the brief's "ω_p only, no explicit damping poles" is wrong; what it carries NONE of is interband oscillator strength, and that distinction is the entire result (γ ≤ 0.0018 orders vs interband 0.28 orders on the Au pair). (2) A primary-source damped+interband Au ε(iξ) has existed in the repo since the Task-A audit — `t1_au_eps_ixi.eps_au_fit`, Drude + 3 oscillators, KK of Ordal 1987 + Olmon 2012 + Hagemann 1975 + Henke 1993 — and is simply NOT wired into `lifshitz_ref.EPS`; its own docstring already records "|E_flat,Au| at 5 nm rises by a factor 1.94". Q-97 prices it; it does not discover it.** An INDEPENDENT third model was built regardless: **Rakić, Djurišić, Elazar & Majewski, Appl. Opt. 37, 5271 (1998), Table 1, Au Lorentz–Drude** (damped Drude f₀ = 0.760, Γ₀ = 0.053 eV, ω_p = 9.03 eV + five damped Lorentz oscillators), continued to the imaginary axis in **closed Herglotz form** (`eps(iξ) = 1 + f₀ω_p²/(ξ(ξ+Γ₀)) + Σ f_jω_p²/(ω_j²+ξ²+Γ_jξ)`), touching no repo data file and no repo KK code; its 0.1–6 eV fit range carries only 5.85 of gold's 79 electrons so it is a **STRICT LOWER BRACKET** — every conclusion below holds on it alone. Measured bracketing (G10) at 5 nm: drude 2.0729e-4 < rakić 3.0103e-4 < kk 3.9521e-4 J/m². **DAMPING AXIS CLOSED BY MEASUREMENT: γ enters the imaginary axis only as γ/ξ, which is 6–9e-3 at the band-weighted median (4.04 eV @5 nm, 5.62 eV @0.7 nm — NOT the 141 eV brief artefact, consistent with the frozen 7.58 eV Ir median); γ = 0 (the absolute ceiling) buys +0.00176 / +0.00164 orders, the whole γ = 0 → γ×10 span is 0.0165 orders and is ONE-SIGNED DOWNWARDS. Independent cross-check: matches the frozen finite-T Ir γ = 0 ceiling (+2.2241e-3 / +1.6488e-3), different material, different script.** **WHAT DOES MOVE — four Au-facing comparators, all neutral or ADVERSE for T1: (P1) Ir-over-Au margin @5 nm 0.29929 → 0.01904 orders — Ir beats Au by 4.5 %, not ×1.99; (P2) Au-built N8 counterfactual penalty @0.7 nm 0.38652 → 0.00157 orders, a ×246 collapse (ratio proxy at fixed geometry, Q-90 convention, NOT a re-run of the nonlocal+tunneling record path); (P3) the ×1.025 {Au,SiO₂} envelope corollary TIGHTENS to ×1.000 EXACTLY — SiO₂ overtook Drude-Au only above 11.18 eV and never overtakes a gold with interband strength, so the pointwise envelope IS Au and sup|E| = |E_bulk Au| identically; (P4) the ×1.141 Si lever REVERSES to ×0.599 (−0.22291 orders) because §6b's stated premise "ε_Au(i·3e16) ≈ 1.21 while ε_Si ≈ 1.61" reads 2.60 on primary data — §6b's own Caveat 1 wrote the lesson ("a one-parameter patch is direction-unreliable") for the Si numerator and nobody applied it to the Au denominator.** **(P5) Q-95's OWN FLAG QUANTIFIED AND CONFIRMED: the ×16.7 Au-vs-Ir free-surface delta_eff contrast (0.056599 vs 0.0033935 nm) collapses to ×2.3 (kk, 0.007857 nm) / ×3.4 (rakić, 0.011565 nm) when Au is given its own interband ε_b through the SAME `dperp_srm_ir` path and the SAME geometry — 91.6 % of it was the missing ε_b, exactly as Q-95 warned.** **MECHANISM: every passive ε(iξ) = 1 + (2/π)∫ω ε₂(ω)/(ω²+ξ²)dω is a POSITIVELY WEIGHTED AVERAGE OF THE WHOLE ABSORPTION SPECTRUM, so Au's 2.4 eV 5d→6s edge, ~17 eV 5p/O-shell and ~73 eV 4f core all raise ε at the band median; one Drude pole carries exactly one electron per atom and gold has 79, so the record model retains only 40–52 % of the true ε−1 precisely where the energy lives. It survived because the band median scales as c/2s: at the 100 nm–3 µm gaps where published Casimir data lives it falls to ~1 eV, where the Drude term still does most of the work — the record Au model hits Lambrecht–Reynaud ρ_E to 2–6 % there (0.518/0.834/0.956 vs 0.55/0.85/0.97). It was validated in a regime that cannot constrain it at 5 nm. None of this reaches the floor because the repo's Ir model ALREADY carries four interband oscillators (ε_b,static = 76, 19/19 audit gates) — the physics missing from Au was never missing from Ir.** **GATE FAILURE FOUND IN A NEIGHBOURING AUDIT — REPORTED, NOT FIXED: `python scripts/t1_au_eps_ixi.py --validate` EXITS 1 today. V9's Hamaker anchor gives A_H(Au) = 5.154e-19 J = ×1.283 of Tolias 2020's 4.018e-19 against a 0.90–1.12 gate, and the 2026-08-06 Ir-promotion audit records the Au audit's own value as 4.02e-19 → this is a REGRESSION, not a mis-stated gate. Not quadrature (identical to 5 s.f. on a ξ grid extended to 1e21, 800 nodes, k to 1e13); the probe is NOT d-stationary despite the docstring's "converged by 1 nm" (5.27e-19 @0.3 nm → 5.15 @0.6 → 4.99 @1.0 → 4.59 @2.0), so the gate is ill-posed as written independently of the model; the file also disagrees with itself (docstring "3-oscillator" vs `scuff_material_block()` "4 oscillators" vs `refit(n_osc=4)` vs three committed `AU_C`/`AU_W` entries). **RECOMMEND A RE-AUDIT BEFORE `eps_au_fit` IS PROMOTED INTO `lifshitz_ref.EPS`.** The Q-97 verdict does NOT depend on it — every conclusion holds on the Rakić lower bracket, and `kk_primary`'s two other independent anchors (Lambrecht–Reynaud ρ_E at 100/500/3000 nm) pass.** **GATES 11/11 PASS (`scripts/t1_q97_au_damping.py --check`, 3.9 s): frozen 4.129250e-4 (−1.5e-8 rel), 0.7 nm LOCAL 2.77750e-2 (0.0e+00), doc Au 2.0728e-4 (+6.3e-5), envelope ×1.02487, Si lever ×1.14113, Q-95 delta_eff 0.056598622829 nm (0.0e+00), quadrature 400→600 1.1e-9, Herglotz on all 5 models at 4001 nodes, rakić bracketing. F3 CLEAN: every pin row attractive and under the PEC ceiling (ρ_PEC 0.058–0.114), no QI-violating row.** NET FOR THE MISSION: nothing here is headroom — two of the three artefacts found move ADVERSELY (envelope cap tightens, Si lever reverses) and the third removes a material margin rather than adding one. One more axis (damping) closed by measurement at ≤0.0018 orders. No frozen doc edited; the three artefact statements are flagged for annotation by their owners, not rewritten here. Script `scripts/t1_q97_au_damping.py`; artifacts `data/artifacts/q97_damping_screen/{report.md,damping_screen.json,run.log}`; diary `2026-08-31-q97-au-damping`; commits 57dbe51, 94abc80, b45987f, 0da57aa. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Prior header follows:

**Q-96 VC S1-B METRIC-SEARCH ROADMAP (2026-08-31, CPU-only, no Docker, Physicist Opus) — DELIVERED EARLY (due 09-05); FOUR BRIEF CORRECTIONS, INCLUDING ONE ARITHMETIC SLACK INSIDE THE FROZEN BUDGET.** `data/vc/deliverables/2026-09-05-metric-search-roadmap.md`, one page, four sections, plain English, no equations, synthesis only — no container touched, no new number, every figure traced to a frozen file. **§1 the three families:** `vdb_pocket` (implemented 2026-07-19, five knobs, amp ≤ 9, amp = 0 ≡ stock Alcubierre — the family B1–B3 actually searches) plus `vdb_neck_shell` / `vdb_wall_shell`, the two halves of the split-shell protocol — **pre-registered but NOT written**, conditional on the B3 trigger (lever ≤ 0.1 orders) and barred from dispatch before 09-06. **§2 budget of record re-verified against frozen Q-29/Q-27:** B1 0.5–2 h (4 anchors) / B2 4–7 h (120 evals) / B3 14–24 h (~420 evals) / B4 9–15 h (ladders + P2 + F7) = **28–48 container-h**, ~545 evals, ≤9 h slices, zero cash. **§3 win condition:** paired pocket lever ≤ 0.25 at ≥1 V_min (method, LOW), slope break ≤ −0.15 with CI excluding 0, F7 within 10 %; **mission-relevant Γ_ρ < 15.00 at prob ≈ 0**; graded ONLY on F2 (1.5×L box, ≤10 %) / F3 (Ns→Ns+16, ≤10 % separately on neck and wall) / F6 (payload-collapse, measured-not-analytic) passing points; ceiling **Γ_ρ 31.28–31.69** (envelope 30.62–31.72), single-grid mechanism ~1 order, split-shell lever cap **0.5 orders at amp ≤ 9** / 1.15 at amp ≤ 200, and the family's own 2:1 scaling moves density the wrong way. **§4 next steps = the already-committed branch only** (M-03 09-06→09-15 backstop 09-16 · S1-B/S1-D 09-12 on data in hand · M-04 written lever verdict 09-30 · Filip's three-way pick: funded Path A measurement programme / T2 standing programme at zero cash / publish the certified ceiling and wind down · **hard stop 10-07**), plus the prereg's FB-7 "the bound itself is the deliverable". **BRIEF CORRECTIONS (4): (1) PATH — the pre-registration cited as `coordinator/2026-08-29-s1b-success-thresholds.md` resolves only under `data/research/agent_reports/coordinator/…`; (2) the brief's "2.0–3.5 min/eval wall FROM Q-27 ACTUALS" is mis-attributed — 2.0–3.5 is the Q-29 PLANNING band; Q-27's actual is a single ~146 s/eval incl. timeouts, campaign-1 ~90 s; (3) the frozen basis line "measured 1.5–2.5 min × ~2.3 S1-template" yields 3.5–5.8 min/eval, NOT the booked 2.0–3.5 — taken at face value B1–B4 is 48–83 h, so 28–48 h is quoted as the number of record AND flagged as the optimistic end (Q-27 precedent: 2.5–3 h estimated, 8.1 h run); (4) the dispatch's F3 clause, read literally ("any worldline-QI violation = stop"), would make every S1-B run a bug — per the frozen record the ~70-order violation is EXPECTED and reported as such; the trip conditions are a metre-scale QI *compliance* report or Γ_ρ < 15.00 ⇒ freeze, no number leaves the repo, 24 h escalation to Filip, four clearances.** The brief's "28–48 container-h" itself CONFIRMED against frozen Q-29. **SCHEDULE REALITY STATED PLAINLY TO THE VC**: S1-B committed 08-28→09-05, had not started as of 08-30 (Q-86: container idle), and `data/t2_search/demand/` still does not exist on disk as re-checked today — four of nine days gone, zero hours burned, low budget end still fits before 09-05, high end does not; only M-03's 09-06 bar holds the allocation; **09-12 does not move** (labelled "not run" if the container is incomplete, which is a labelled result, not a slip). No frozen doc edited; S1-B stays DEMOTED to last-input measurement. Diary `2026-08-31-vc-metric-search-roadmap`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Prior header follows:

**Q-95 SUBSTRATE d-PARAMETER INTERACTION (2026-08-31, CPU-only, no Docker, Physicist Opus) — SUBSTRATE-INDEPENDENCE HOLDS; P2's SINGLE-PAIR d-MODEL IS VALID; BOTH FALSIFIERS PASS BY 3-190x.** Closes STATE's own standing gap ("a genuinely per-interface d-parameter Fresnel BC inside the Airy recursion was NOT implemented and is the obvious next tightening") — and it closes in P2's favour. Goncalves Eq. (1) generalised from vacuum|metal to two ARBITRARY media and expanded to first order in d: the correction is STILL a pure reflection-plane displacement, **delta = [eps2 k^2 d_perp + eps1 K2^2 d_par] / [k^2(eps1+eps2) + eps1 eps2 (xi/c)^2]**, which collapses onto the repo's `local_shift` term-by-term at eps1 = 1 and gives delta = d identically when d_perp = d_par (equal d's ARE a rigid geometric displacement) — that identity is what makes it safe to insert into the Airy recursion as a per-interface (xi,k)-dependent displacement without breaking tt' = 1 - r^2. **GATES 9/9 PASS (`scripts/t1_q95_substrate_dparam.py --check`, 2.7 s): empty stack reproduces the 0.7 nm LOCAL 2.77750e-2 J/m^2 at 0.00e+00, homogeneous Ir stack ≡ bulk 0.00e+00, per-interface BC ≡ `E_flat_dpar` 1.3e-16, and its equivalent rigid shift reproduces P2's frozen delta_eq(M4) = +0.003384998 nm to NINE significant figures; rigid-limit identity 1.7e-16; quadrature 400→600 8.3e-10; 20 nm stack reproduces Q-82 §5's 2e-5 residual at 2.73e-5.** **VERDICT NUMBERS (s = 0.7 nm, films t = t\* 0.5202843 / 2 / 5 nm, d_perp for BOTH Ir and Au from the SAME repo SRM inversion `dperp_srm_ir`, M4 family, no literature d's — Q-80 refusal stands): F-A |delta_eff(sub=Au) - delta_eff(sub=Ir)| = 1.25e-3 nm on the Ir-faced record path, 8.59e-3 nm worst over any film/physical buried model, 1.78e-2 nm under a deliberate Q-39-bound over-charge — vs the 0.05 nm gate, PASS by 6-40x. F-B order impact of the d-parameter interaction on the 0.7 nm LOCAL floor = 0.0019 orders (record path) / 0.0144 (physical worst) / 0.0245 (strict worst) vs the 0.1-order gate, PASS.** Buried-interface d_perp is SCANNED over five models (0, film's own curve, matched-jellium difference, +-0.08423 nm Q-39 bound), not asserted — no published value exists and all five pass with ≥2.8x margin, so the verdict is choice-independent. **(a)/(b) SPLIT KEPT SEPARATE: (a) the LOCAL substrate effect at d = 0 is −0.0587 orders for Ir|Au at t\* (Q-82/Q-90 territory, quoted not re-claimed, inside Q-82's "up to 0.082 orders at <5 nm" bracket); (b) the nonlocal/d-parameter interaction proper is the ≤0.002-order number above. Substrate reach into delta_eff falls ~2 decades per 4.5 nm of film (2.8e-4 → 2.1e-5 → 1.7e-6 nm) — exp(−2 kappa t) screening; (b) is (a) seen through ~1e-3.** **BRIEF/QUEUE CORRECTION: the falsifier as written compares Au-on-Ir with Ir-on-Ir, which is a MATERIAL comparison (different gap-facing metals) and read literally reports 0.045-0.053 nm = a FALSE FAIL; an Au|Au control was added so each film is compared on its own two substrates.** The Au-vs-Ir free-surface contrast (delta_eff 0.0566 vs 0.0034 nm, ×17) is flagged as mostly an eps-model artefact — identical Drude omega_p to 0.5 %, but Ir carries four interband oscillators (eps_b,static = 76) screening the SRM longitudinal term while the repo's Au model carries none; do NOT relay it as physics. P2 flat-pair→coated-stack transfer measured at 0.25 % (P2 pin P10 allowed 0.96 %); P10 itself (flat-pair→N8 periodic vacuum-gap stack) NOT re-run. Gradient-expansion validity measured: weighted k|d_perp| = 0.095, 5.3x inside the repo's K_MAX = 0.5, over-unity clamp weight exactly 0. **P2 stays CLOSED and ADVERSE at ±0.1411; the reflection-plane axis is now bounded from two independent directions — amplitude (Q-39's 0.08423 nm) and structure (this). No headroom, not a lever.** Script `scripts/t1_q95_substrate_dparam.py` (`--check`/`--run --json`); artifacts `data/artifacts/q95_dparams/interaction.json`, `interaction_report.md`, `run.log`; diary `2026-08-31-q95-substrate-dparam`; commits 67a7cad, 5b294c1. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Prior header follows:

**NEXT-LEVER ROADMAP SYNTHESIS (2026-08-31, CPU-only, no Docker, Physicist Opus) — SIX AXES BOUNDED, TWO OPEN; COMBINED HONEST HEADROOM < 0.5 ORDERS AGAINST A 12.6356-ORDER GAP.** Q-92 / VC 2026-08-31T05:01Z (due 09-05) delivered early: `data/research/agent_reports/theorist/2026-09-05-next-lever-roadmap.md`, one section per axis P1–P8 with BOUNDED/OPEN verdict, ceiling source, and cost/timeline/falsifier where open. Synthesis only — no solver run, no new number, every figure traced to a cited file. **Brief-drift corrected twice: P1 and P2 are SPENT, not planned** (the dispatch described both as future work), and the remaining gap is **12.6356, not 2.36**. P1 closed by Q-76 (Casimir T_μν traceless, best alignment cos = 0.90, residual 44–92 % and itself NEC-violating, wall momentum 34× peak energy density) + Q-77 (every on-disk T2 family 70.4–75.8 orders above own Ford–Roman ceiling, 32.0–34.3 above the supply floor; "within ~12 orders" falsifier did NOT fire); one open sliver, S1-B `vdb_pocket` → S1-D 09-12, prob(<12.6) ≈ 0 by its own prereg. P2 closed and ADVERSE (band ×2.17 → ±0.1411, +0.079 deeper signed, all four screened models 0.079–0.140 deeper); Q-80 Feibelman re-request re-refused (fabricated anchor citation; no d-parameters for any 5d metal; ±0.1411 already IS the post-Feibelman band); RIG-P2 priced OPEN-but-not-a-lever, sub-0.7 nm bracket +0.4 [calc] uncertified at −46 % image-force risk; M-03 (09-06→09-15) logged as certification, not headroom. P3 OPEN standing (~1 h/month, next run 09-25, Q-87 + Q-89 zero reopens, four protocol falsifiers tabulated). P4 −34.7 orders at transport τ; P5 closed twice (Q-82 Riccati lemma + Q-90 2880 evals zero positive rows; lateral Q-66 −0.146, Q-78 ≤+0.1); P6 −0.4…−2.6 % penalty; P7 zero, finite-T ≤0.0017; P8 OPEN UNFINANCED (four doors, PEC cap ~1.85 orders needing 24× solid electron density). Consistent with and subordinate to `decisions/2026-08-30-next-lever-plan.md`: the next unit of work is the bound, M-04 branch 2. No frozen doc edited. Diary `2026-08-31-next-lever-roadmap`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean.** Prior header follows:

**Q-90 ENGINEERED MULTILAYER ω_p SYNTHESIS (2026-08-31, CPU-only, no Docker, Physicist Opus) — FALSIFIER FIRED, HYPOTHESIS DROPPED: NO ENGINEERED STACK BEATS BULK Ir; SINGLE-MATERIAL OPTIMALITY HOLDS FOR FLAT GEOMETRIES (Q-82 §4 COROLLARY, NOT A NEW RESULT).** 1440 periodic 3/4/5-layer A/B stacks (Au/SiO₂, Au/Si, Ir/SiO₂, Ir/Au; Λ 2–20 nm; f_A 0.1–0.9; Ir/Au substrates; Ir upper plate + Au-upper control) × {0.7 nm LOCAL, 5 nm} = 2880 `lifshitz_nlayer_E_per_A` evaluations, **zero positive rows**; measured maximum sits under Q-82's supremum (+0.00004 / +0.00014 orders) as the admittance bound requires. Best per family (orders vs Ir|Ir, 0.7 / 5 nm): Ir/Au −6.6e-6 / −1.45e-4 (fab-legal ≥5 nm −4.0e-5 / −8.2e-4), Ir/SiO₂ −2e-5 / −3.6e-4, Au/Si −0.214 / −0.091, Au/SiO₂ −0.251 / −0.141, Au/SiO₂|Au-upper −0.387 / −0.277. The top row (18 nm Ir / 2 nm Au / 18 nm Ir) ties Ir because it IS Ir to the evanescent field — do not relay as a near-tie. **Physics: the 'synthesize a higher ω_p by mixing' premise has no imaginary-axis realisation — every passive ε(iξ) is real, ≥1, monotone decreasing (Herglotz), so admixing any lower-ε layer can only lower ε_eff(iξ) at every ξ in the 1–35 eV band; ε_eff table at 1 / 7.58 / 10 / 35 eV in report §3.** Gates 8/8 PASS (`scripts/t1_engineered_multilayer.py --check`): empty stack ≡ frozen 4.129250e-4, homogeneous-Ir stack ≡ bulk at 0.00e+00, 0.7 nm LOCAL 2.77750e-2, quadrature 64→128 2.1e-8, Q-82 headline row reproduced (−0.0096 / −0.0009), Au-beats-Ir crossing 0.6033 eV vs frozen 0.602. **Brief corrections (fourth repetition of the same artifact): '4.129e-4 J/m² at 0.7 nm' is the 5 nm record — the 0.7 nm LOCAL comparator is 2.77750e-2 J/m², and neither is u\*; Q-82 §5 'substrate irrelevant (2e-5)' holds only for stacks ≥20 nm (up to 0.082 orders at <5 nm total).** GL-substitution TMM vs `lifshitz_ref` log-grid bias +7.8e-6 measured and cancelled by same-machinery referencing. Flat-geometry structuring axis now closed twice (bound + enumeration); remaining T1 supply levers are lateral structuring (Q-66/Q-78, bounded separately) and MATERIAL. Report `data/research/agent_reports/theorist/2026-08-31-engineered-multilayer.md`; artifact `data/artifacts/engineered_multilayer/`; diary `2026-08-31-engineered-multilayer`; commit 65f3903. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no F3.** Prior header follows:

**Q-89 P3 AREA (c) BASELINE UPGRADE `--newest 12` (2026-08-31, CPU-only, no Docker, Fable) — 0 REOPENS LEVER; τ⁻⁴ FALSIFIER STILL SILENT.** `scripts/p3_watch_arxiv.py` default `--newest` 5 → 12 (Q-87 §8 rec. 1); area-(c) arXiv baseline re-taken at 12 with `--rate` → `data/artifacts/q73/p3-arxiv-20260831T044356Z-q89-base12c.json` (VALID, pointer key `arxiv_c_qei_newest12`; 12-month rates C-1 3 / C-2 3 / C-3 5 / C-4 0 / C-5 9 / C-6 0 / C-7 2 / C-8 0 reproduce the 08-29 calibration exactly, bands unchanged). Diff vs Q-87 scan-002c: **1 new id, control-only** (2608.27485, classical f(R) wormhole), all 8 primary queries Δ = 0. The 17 rank-6–12 / control ids no prior scan had classified were read at abstract level: **16 CLOSED, 1 MEASUREMENT INPUT** (2405.05963 Kontou review — new DSNEC constraint on the Maldacena–Milekhin–Popov long wormhole; demand-side, ungraded, hand to the S1-B/Q-37 owner beside Q-87 MI-1). Q-87's one "not read" id 2303.06788 discharged (CLOSED, area-theorem application); area-(c) UNCLASSIFIED list empty. Areas (a)/(b)/(d) still on the 08-29 `--newest 5` baseline — re-take at 12 on the 09-25 Q-25M run; Q-87 recs 2–3 (C-9 stationary-worldline, C-10 dynamical-Casimir queries) still open. **u\* / 12.6356 / ±0.1411 / 15.24 / A = 3.717796e-62 untouched; no frozen doc edited; F1–F4 clean.** Report `data/research/agent_reports/coordinator/2026-08-31-p3-watch-baseline-upgrade.md`. Prior header follows:

**FINITE-T Ir CASIMIR FLOOR, γ(T) FROM TRANSPORT DATA (2026-08-31, CPU-only, no Docker, Physicist Opus) — TEMPERATURE IS NEITHER A LEVER NOR A THREAT; THE N8 T = 0 NUMBER IS A REALISTIC UPPER BOUND.** Third and final pass on the temperature axis: the 2026-08-26 report priced only the Matsubara channel (ε frozen), Q-68 only the ε channel (T = 0 energies) with RRR as a free knob. Here **γ(T) is derived from published Ir transport data** — κ_Ir(300 K) = 147 W/(m·K) (CRC) → Wiedemann–Franz → γ = 8.191e13 rad/s; ρ(295 K) = 5.2 μΩ·cm (Jog & Gall, JAP 130, 115103 (2021)) → γ = 8.554e13; the two agree at **L/L₀ = 1.044**, so WF holds for Ir at 300 K to 4.4 % (gate P4). Bloch–Grüneisen ρ_ideal(T) (Θ_D = 420 K; ±20 % in Θ_D moves the answer ±3 % of a 4e-4-orders number). **KEY PHYSICS: the audit-grade optical γ = 3.39944e14 corresponds to ρ = 20.67 μΩ·cm = 3.97× bulk Ir — i.e. it is FILM-LIKE, which is the correct choice for a nm stack (Jog & Gall's own FS parameters put a 5 nm epitaxial Ir layer at 8.1 μΩ·cm, a sputtered polycrystal higher; their Δρ_gb is measured T-INDEPENDENT, 0.86 vs 0.84 μΩ·cm at 295/77 K). Matthiessen residual therefore dominates at EVERY temperature: cooling a real film 300 → 4 K drops γ by only 26 % (3.424e14 → 2.544e14).** The bulk RRR = 10/100/1000 limb is a counterfactual for a 0.52 nm plate = 2 atomic layers. **FLOOR BRACKET |F| @0.7 nm: 2.777452e-2 (film, 300 K) → 2.780095e-2 (film, 4 K) → 2.788080e-2 (RRR 1000 bulk, 4 K) → 2.788083e-2 J/m² (γ = 0, absolute ceiling); @5 nm 4.129094e-4 → 4.134231e-4 → 4.150470e-4 → 4.150483e-4. ORDERS OF LOSS 4 K → 300 K: −4.131e-4 realistic / −1.659e-3 worst-case @0.7 nm; −5.400e-4 / −2.243e-3 @5 nm. DAMPING BEATS THERMAL PHOTONS BY 344× (0.7 nm) / 31× (5 nm)** — the Matsubara channel is ≤1.20e-6 orders @0.7 nm and ≤1.76e-5 @5 nm, with λ_T/s = 1.09e4 (5 nm/300 K worst corner) to 8.18e5; n = 0 kept on the frozen Drude prescription. **Two independent reproductions, both to the digit: the audit-γ thermal ratios match 2026-08-26 (1.000002739 vs 1.0000028 @0.7 nm; 0.999988959 vs 0.9999886 @5 nm) INCLUDING the 2.5–3 nm sign flip; and the γ = 0 ceiling matches Q-68 at +1.6488e-3 / +2.2241e-3 orders (gate P6).** Mechanism re-derived at the frozen **7.58 eV** band-weighted median (NOT the 141 eV brief artifact): γ/ξ = 2.95e-2 there, but δε/ε = +6.11e-3 and δr²/r² = +5.60e-3 → the 0.38 % energy ceiling; ceiling saturates by RRR ≈ 100. Asymmetry priced: a 2× dirtier film costs −1.53e-3 orders, 10× dirtier −0.011. **u\* FINITE-T BRACKET BY PROPORTIONAL SCALING (explicitly NOT an N8 stack re-run): 1.455974e7 (300 K film) → 1.457359e7 (4 K film) → 1.461547e7 J/m³ (γ = 0 ceiling), i.e. the floor moves 12.63560 → 12.63519 → 12.63395 orders — at most 0.0017 orders, 83× under the ±0.1411 ε-source band.** Honest gap recorded: no primary κ_Ir(4/77 K) obtainable from this box (Ho–Powell–Liley JPCRD, Touloukian TPRC Vol. 1, White & Woods CJP 35/Phil. Trans. A 251 all 403) — the chain is anchored on ρ(T) with κ(T) reported as the WF *output*, legitimate because WF at fixed L is one-to-one; Lorenz ratio at 77 K (likely 0.6–0.9 L₀) flagged but does not propagate. **Cryogenics remains COST-ONLY (Q-68 verdict reconfirmed with data, not a knob).** Script `scripts/finite_t_floor.py` (9 gates P0–P8 PASS, 4.5 s; 5 nm pin 4.129250e-04 J/m² to 1.5e-8 rel); artifact `data/artifacts/finite_t/`; report `data/research/agent_reports/theorist/2026-08-31-finite-t-floor.md`; diary `2026-08-31-finite-t-floor`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; F1–F4 clean, no new F3.** Prior header follows:

**Q-87 P3 QEI WATCH / SCAN 002 AREA (c) (2026-08-30, CPU-only, no Docker, Fable physicist) — FALSIFIER DOES NOT FIRE; THE DYNAMIC/DRIVEN PATH STAYS CLOSED.** Window 2023-01-01→2026-08-30; both scripted lanes VALID (arXiv + Semantic Scholar `c_qei`, controls green; OpenAlex still 429-blocked); 32 annotated entries, **0 REOPENS-LEVER, 2 MEASUREMENT-INPUT (demand side), all 7 pre-loaded scan-001 (c) items CLOSED** — the area-(c) carry-forward list is empty. Nothing in the window states a τ-power < 4 for T₀₀ smeared on a timelike worldline in 4D, and nothing proves no such bound exists (Fewster & Roman PRD 67, 044003 (2003): null smearing has no QI, timelike smearing does). **One genuine near-miss, ruled CLOSED-with-a-note: Fewster & Thompson CQG 40, 175008 (2023), arXiv:2301.01698** — stationary non-inertial worldlines add λ⁻² and λ⁰ terms so the long-τ bound plateaus at 11ħa⁴/(480π²c⁷); that is Ford–Roman with cτ → min(cτ, c²/a), and sustaining u\* by it needs a = 6.0e25 m/s² (c²/a = 1.50 nm — the same nanometre as the static floor). Inertial worldline recovers Fewster–Eveson exactly. Paper sits at rank ~6 in C-1/C-2, below the `--newest 5` horizon of every prior scan — **recommend re-taking the C-1/C-2 baseline at `--newest 12`** (recommendation only; `p3_watch_queries.json` and frozen docs untouched). 1-ns FR bound 3.7178e-26 J/m³ quoted for self-containment. Report `data/research/agent_reports/theorist/2026-09-10-p3-qei-watch.md`; diary `2026-08-30-p3-qei-watch`. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no escalation; F1–F4 clean.** Prior header follows:

**Q-86 M-03 GATE CHECK (2026-08-30, CPU-only, no Docker, no Opus) — GATE VERIFIED, DISPATCH REFUSED TODAY, Q-86 GATED + CONSOLIDATED WITH Q-32.** `--dry-run --set v4` OK (7 rows, 2D lattice, E_ref match, container free), `--preflight --set v4` ALL ROWS OK (PEC legacy grid bit-identical, Ir rows 1.30 % below / quad 0.9998, two-gap ξ grids identical), no live pidfile, `docker ps` empty, 6.4 GB disk — but the runner's frozen `V3_NOT_BEFORE = 2026-09-06` (Q-29/Q-32) refuses `--go` today. **Brief was stale and would have re-run the failed protocol**: bare `--go` = `--set v1` (Q-20 FAIL, Q-72 guard REFUSES it at 83 % ξ-weight below the lowest node); log path pointed at data/t1_cmaes/; "grade P1–P6" names the v1 prereg already graded FAIL 08-25. Corrected packet frozen in `data/research/agent_reports/physicist/2026-08-30-q86-m03-gate-check.md`: `setsid python scripts/t1_m03_scuff.py --go --set v4 > data/artifacts/m03_scuff_v4/t1_m03_scuff_v4.log 2>&1 &` on/after 09-06 UTC with no live pid; grade v4 prereg (PEC 1.0317 / flat Ir 1.0374 / film n4 0.9836 / delta 0.9138 / phi 0.5962 / CC trend 0.9744, 0.9650) under v3 design §4–5; F3 = `scuff_warnings` 0 and rule-aware `g3_ok` (5e-3 by design under the material rule is a PASS). Result report → `physicist/2026-09-15-m03-scuff-result.md`. **Flag for Filip**: container idle today, S1-B never started — only the frozen allocation holds M-03 to 09-06+; an early-window ruling lands M-03 ~1 week before 09-15. Fifth verify-briefs refusal of 2026-08-30. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no computation run.** Diary `2026-08-30-q86-m03-gate-check`. Prior header follows:

**Q-85 VC FOUR-QUESTION T1 SHORT FORM (2026-08-30, CPU-only, no Docker, Fable physicist) — DELIVERED EARLY (due 09-03), commit 38975a9.** `data/vc/deliverables/2026-09-03-t1-qa-short-form.md`, one page, synthesis only, answering VC brief 2026-08-30T19:55Z. **Q1: NO — T1 does not close by 2026-09-30**; nothing in flight can produce headroom (M-03 checks numerics, S1-B prereg caps L ≤ 0.25). **Q2: static-wall verdict 09-12 (formal close on data in hand) → 09-15 M-03 3-D BEM certification (backstop 09-16) → 09-30 M-04 written LEVER VERDICT.** **Q3: already NO for every T2 family on disk** (Q-77: 32.0–34.3 orders above the floor, 70.4–75.8 above own-τ Ford–Roman; falsifier "family within ~12 orders" did not fire); the one unrun candidate, S1-B `vdb_pocket`, lands on the S1-D chart **09-12**, reported "not run" if the container is incomplete, prob(<12.6) ≈ 0 by its own prereg. **Q4: go/no-go = M-04 2026-09-30, owner Filip**, inputs S1-B/S1-D (09-12) + M-03 (09-15) + the verdict doc; on the expected wall-holds branch M-05's premise dies and Filip picks (i) funded Path A measurement programme toward M-06, (ii) T2 as standing programme at zero cash, (iii) publish the certified ceiling and wind down active search; **hard stop 2026-10-07**. Physicist deliberately used the STATE Q-77 band (32.0–34.3) over the older 08-27 verdict-doc band (31.6–33.2) — STATE wins. No percentages-of-the-way, no portal date (F4), no F1–F3 content. **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED; no computation run.** Diary `2026-08-30-q85-vc-short-form`. Prior header follows:

**Q-82 HYPERBOLIC / ANISOTROPIC OPTICAL ENGINEERING (2026-08-30, CPU-only, no
Docker, Physicist Opus) — VERDICT FALSIFIED, AXIS CLOSED BY A BOUND, AND THE
BOUND IS CLASS-LEVEL.** Dispatched with the falsifier RESTATED (third
repetition of the Q-80/Q-81 "ξ_c = 141 eV" brief artifact, plus the 4.129e-4
record misattributed to 0.7 nm — both pre-corrected in the queue; this work
followed the restated version). **The physics: hyperbolicity does not exist on
the imaginary axis.** Hyperbolic dispersion means Re ε_∥ and Re ε_⊥ have
opposite signs — a REAL-axis property. After the Wick rotation every passive
ε(iξ) is real, ≥ 1 and monotone decreasing (Herglotz), so the hyperbolic band,
the hyperboloid isofrequency surface and the large-k mode divergence are all
absent from the Lifshitz integrand. What survives is plain uniaxial anisotropy
entering r_TM through **Y_TM = sqrt(ε_o ε_e)/sqrt(ε_e ξ²/c² + k²)**, which is
increasing in BOTH components — so at a fixed component ceiling the admittance
is MAXIMISED when the material is isotropic. **Anisotropy is a strict loss, not
a lever.** The multilayer surface admittance then obeys a Riccati /
transmission-line recursion Y ← Y_j(Y + Y_jT)/(Y_j + YT), T = tanh(κ_j t_j),
which always returns a value BETWEEN Y_j and Y, so any stack is squeezed
between its min and max layer and **|E_stack| ≤ |E| of the pointwise-best
constituent**, retardation included. **NUMBERS: supremum over the ENTIRE design
space (any layer count / thickness / ordering / fill / substrate / orientation
of {Au, Si, SiO₂, hBN, Ir}) = +0.00014 orders at s = 5 nm, +0.00004 at
0.7 nm — gate was 0.5, missed by ×3600.** Best real candidate −0.0096 (5 nm) /
−0.0009 (0.7 nm, LOCAL), and both are degenerate "HMM that is really bulk Ir"
stacks that asymptote to bulk Ir FROM BELOW because at s ≤ 5 nm the evanescent
field cannot see past the first 5 nm layer. Best genuinely hyperbolic design
(Au/SiO₂ 15/5 nm ×8 on Ir) −0.1914 / −0.2542; hBN at a rigorous kill bound
−0.1092 / −0.1150; hBN's hyperbolic bands sit at 0.093–0.200 eV, TWO DECADES
below the band centroid, where Ir's Drude ε ≈ 2.5e3 wins ×350. Period count
saturates at N = 4–8 (N = 1→16 spans 0.014 orders); fill ratio worth 0.020
orders and points BACKWARDS; substrate irrelevant (2e−5). **COROLLARY (direct
input to Q-83/M-04, recommend citing report §4 as a named lemma): this bounds
the whole class "FLAT 1-D STRUCTURING OF THE GAP-FACING SURFACE" — periodic,
aperiodic and graded multilayers, arbitrary coatings (Q-51/Q-52/Q-70 fall out
as special cases), HMMs, any uniaxial crystal. For flat geometries the T1
supply lever is a MATERIAL problem, not a STRUCTURING problem. Only lateral
structuring (Q-66/Q-78) remains, bounded separately.** METHOD: layer-resolved
Lifshitz TMM as required (EMT invalid here by 2.30 / 3.15 orders of its own
gap ≳ 100×period criterion, Hu 2023 DOI 10.1063/5.0168064); EMT error vs exact
TMM MEASURED for the first time at −10.1 % / −11.3 % (understates |E|), because
the real stack shows the gap a slab of pure Au the near field cannot see past.
NEW TOOL, reusable: a **two-constraint kill bound** (f-sum + measured static ε,
kernel concave in u = 1/ω², Jensen ⇒ ε(iξ) ≤ 1 + ω_p²/(ξ² + ω_p²/(ε(0)−1)),
tight) — gives a rigorous ε(iξ) ceiling from density + valence count + one
measured number, no ε₂ table needed. LIT: the one on-topic paper, Hu/Wu/Liu/
Huang, Nanophotonics 13(16), 2983 (2024), DOI 10.1515/nanoph-2024-0065, gold
OA, read in FULL — its "remarkable enhancement" is in-band-vs-out-of-band
spectral density at d = 50 nm on the REAL axis with NO metal baseline, and its
repulsive lobes are spectral structure, not a repulsive total; **the 2026-08-03
frozen negative (no HMM Casimir enhancement vs a same-gap bulk-metal baseline
exists) SURVIVES and is stronger.** Hu et al., JAP 138, 213103 (2025), OA,
independently states our band weighting ("at d = 10 nm the force is dominated
by the UV while its modulation is determined by the IR"). TechRxiv
10.36227/techrxiv.176287934 re-encountered, re-rejected F1. Magnetic-
metamaterial leg closed with no computation: μ → 1 above ~THz (Landau &
Lifshitz ECM §79; Merlin PNAS 106, 1693 (2009)), our band is 4–6 decades above,
and a repulsive μ term is the wrong direction anyway. Band weighting
INDEPENDENTLY RE-DERIVED from a fresh code path and matches the frozen
Q-36/Q-80 forensics to the digit (0.7 nm: median 7.58 eV, 90 % below 31.22 eV,
1–35 eV = 83.0 %, >141 eV = 0.24 %); NEW 5 nm row: median 5.43 eV, 90 % below
19.09 eV, 86.4 % in band. Honest exception recorded: Au beats Ir below
0.602 eV (γ_Au 6.4× smaller) and that window carries 5.3 / 7.1 % of the
integral — not negligible — but both metals are already near-perfect mirrors
there (max r_env − r_Ir = 2.1e−3), which is why the bound collapses to 1e−4
orders. 141 eV footnote: Ir 1.0781 on top of every candidate — wrong yardstick,
same sign, Q-81 precedent holds a third time. **4.12925e-4 J/m² / u* =
1.4559003e7 / 12.6356 / ±0.1411 / 15.24 ALL UNTOUCHED. No escalation.** Gate
`scripts/t1_hyperbolic_screen.py --check` = **28 PASS, ~90 s** (G1 pins
Ir|Ir(5 nm) at dev −1.5e−8; G5 cross-pins the new admittance TMM against the
repo's Airy-form `lifshitz_nlayer_E_per_A` on independent quadrature, dev
−1.6e−5; G12/G13 verify the envelope dominates 9 trial stacks pointwise on a
60×60 (ξ,k) grid). Report
`data/research/agent_reports/theorist/2026-08-30-q82-hyperbolic-casimir.md`;
artifact `data/artifacts/q82/`; decision
`decisions/2026-08-30-q82-hyperbolic-axis-closed.md`. F1–F4 clean.

**Q-81 LANTHANIDE/ACTINIDE PALETTE SCREEN (2026-08-30, CPU-only, no Docker,
Fable physicist) — VERDICT NEGATIVE, AXIS CLOSED BY A BOUND.** Dispatched with
the falsifier RESTATED against the frozen band weighting (the brief's
"ξ_c ≈ 140 eV" premise was the Q-80-class fabrication; the gate that was
actually graded: full Lifshitz |E_flat(s)|/u(s) vs the Ir record, band
1–35 eV / median 7.58 eV). Eight lanthanide metals screened — Ce, Pr, Eu, Ho,
Er, Tm, Yb, Lu, every one with machine-readable primary optical data, all
in-situ unoxidized-film UHV measurements (Madrid GOLD group, 2003–2011), which
kills the oxide systematic by construction. **Central: best candidate Tm =
0.583× Ir at 5 nm (2.406e-4 vs 4.129e-4 J/m²), 0.555× the worst-tunneling Ir
record at the 0.7 nm floor; field spans 0.33–0.58×. Kill-bound envelope
(entire f-sum residual as a 1 eV delta-oscillator) still loses everywhere:
max 0.970× (Pr); rigorous worst-on-worst corner 0.887× (Yb).** Band-median
ε(i·7.58 eV) = 0.27–0.49× Ir for all eight — the low-ω_p/weak-4f-dipole prior
is now measured, not assumed. La/Gd: no machine-readable data anywhere (Palik
has ZERO lanthanide metals, catalog-enumerated); closed by row-bracketing
(measured set spans Z = 58–71 incl. both electronic extremes). U dropped with
documented reason (unoxidized-U data only 26–124 eV EUV, nothing in the
load-bearing band). Floor comparability by BOUND, not invented SRM params:
local 0.7 nm values are one-sided upper bounds vs Ir's already-charged record.
Caveats: screen-grade single-spine constructions, IR free-carrier tails
bracketed not measured — cannot change the sign (envelope covers them).
27/27 gates PASS (`scripts/t1_lanthanide_screen.py --check`, ~2 s; Ir anchors
reproduced on the same quadrature); f-sum closures 0.91–0.99; fast suite
green. **12.6356 / ±0.1411 / 15.24 / u* untouched; F1–F4 clean.** Report:
`data/research/agent_reports/theorist/2026-08-30-q81-lanthanide-palette.md`;
artifact `data/artifacts/q81/`; ε(iξ) tables `data/materials/{tm,yb,pr,ce,lu}`;
commit caf52ac.

**Q-80 P2a FEIBELMAN-FOR-IR REDUX (2026-08-30) — DISPATCH REFUSED
(verify-briefs), TASK CLOSED WITHOUT EXECUTION.** The dispatched brief anchors
on a citation that does not exist ("C.J. Feibelman, Phys. Rev. B 3, 220
(1971)" — web-checked; the d-parameter formalism is P.J. Feibelman, Prog.
Surf. Sci. 12, 287 (1982)), contradicts the frozen literature verdict (P2
2026-08-25 + Q-56: NO Feibelman d-parameters exist for Ir or any 5d metal),
re-requests computation already DONE and frozen (Q-24/Q-39/Q-56: material-
informed bands sit INSIDE the ±0.1411 P2 band; δ_eq nearly cancels in sub-nm
ratios), and rests on a "ξ_c ≈ 140 eV" premise that contradicts the frozen
band weighting (1–35 eV carries 83.00 %, median ξ = 7.58 eV). Open remainder
is unchanged: RIG-P2 (TD-DFT d⊥(iξ) for Ir, error-bar job, not a lever).
Caution filed on Q-81, which repeats the 140 eV premise. Ruling report
`data/research/agent_reports/theorist/2026-08-30-q80-feibelman.md`.
**12.6356 / ±0.1411 / 15.24 untouched; no computation run; F1–F4 clean.**

**Q-78 3D INTERDIGITATED TOPOLOGY vs ENVELOPE COROLLARY (2026-08-30, CPU-only,
no Docker, Opus physicist) — FALSIFIER CONFIRMED, WITH A REFINEMENT: THE
COROLLARY'S PREMISE IS ESCAPABLE; ITS NUMBER IS NOT. P8 STAYS CLOSED ON THIS
ROUTE.** Only **Step 5 (domain inclusion)** of the five-step G-CA proof uses a
separating plane — Steps 1–4 (passivity, Kenneth–Klich T-operator monotonicity,
spec M = spec N, Weyl monotonicity) are pointwise-in-χ and topology-blind. The
plane does three separable jobs (solvability of the half-space problem,
maximality/tightness via Emig 2003 Eq. 41, normalizability of |E/A|), and only
the right-hand side breaks without it. Two new lemmas replace it: **Lemma V
(Voronoi inflation)** — for any disjoint bodies with closest approach σ, the
Voronoi-inflated domains Ω_A, Ω_B contain them at separation ≥ σ, giving a
valid ceiling for ANY topology that degenerates exactly to Step 5's half-spaces
when a plane exists; **Lemma B (empty ball)** — an open ball of diameter σ sits
at every closest-approach point, so a LOCAL separating plane always exists,
powering the topology-blind stereology cap **Σ_pair ≤ 1/(s+t)**. **Proposition
T:** E is a functional of ε(x,iξ) and pair distances only — link type is a
property of the configuration, not an argument of the functional, so topology
can never be a lever. Eight rigorously plane-unseparable, SCUFF-meshable
designs (Hopf chain-mail Lk=1, threaded solid tori, Borromean μ̄₁₂₃=1, ribbon
weave, gyroid bicontinuous, checkerboard cubes, Kelvin 2-colour foam,
pin/waffle lattice) at s = t = 5 nm: **nothing beat +0.1 orders; nothing beat
+0.0.** Best is a PROVABLE three-way exact tie at 0.0000 (planar = pin/waffle
= gyroid): any constant-thickness bicontinuous partition satisfies L/c = s+t,
so Σ = 1/(s+t) with the surface-area coefficient cancelling identically. Worst
is Kelvin foam at −1.22 orders. Q-34's ×1.31 interlocking edge evaporates under
an isotropic 5 nm rule — it came from "films thinner than fingers", not
topology. Two structural results: **genus–packing trade-off** (rank ≤ 3 per
body makes linking-derived facing area non-extensive, O(ℓ²/V) → 0; bulk
interlocking needs genus/volume ~ 2e24 m⁻³, 24 orders over budget) and the
**Kelvin adjacency obstruction** (bcc contact graph has 3-cycles, not
bipartite ⇒ 6 of 14 faces wasted on same-body pairs). Anchors reproduced:
|E_flat,env(5 nm)| = 2.702178e-4 J/m², ×1.3036 vs Au (matches corollary-review
F3); ρ_env = 0.0779 ⇒ 1.11 orders of PEC headroom, ALL material, NONE
topological; Ir record reproduced to 0.4 %. 12.6356 / 15.2407 untouched; F1–F4
clean (F3 fired twice on arithmetic slips, both traced and recorded in report
§5, not hidden). Report
`data/research/agent_reports/theorist/2026-08-30-q78-3d-topology.md`
(commit a12e6fb); §8 repro block regenerates every table row. Direct input to
**Q-79** (next-lever memo): the 3D-topology escape hatch is now closed with
proofs, so Q-79 must look to material ε or a genuinely new mechanism.

**Q-77 T2 DEMAND TRIPLE vs FORD–ROMAN CROSSING AUDIT (2026-08-30, CPU-only,
no Docker, Opus physicist) — 13 T2 CONFIGURATIONS NOW CARRY (ρ_req, Δ, τ);
THE POSITIVE-ENERGY-SOLITON BRANCH GETS ITS FIRST DEMAND NUMBER OF RECORD AND
IT IS NOT ZERO.** Nine rows in **T00 currency** sit **70.38–75.80 orders above
their own Ford–Roman ceiling** and **32.00–34.32 orders above the certified N8
floor**; the three NEW rows (warp_shell_aniso λ=2 · 2.0609e40 J/m³ · Δ=5.0 m ·
τ=1.668e-7 s · 74.63 · **33.15**; warp_shell_poly Γ=1.7 @Ns=41 · 1.7246e41 ·
75.56 · **34.07**; warp_shell_tov const @Ns=41 · 2.1696e41 · 75.65 · **34.17**)
land INSIDE the frozen P1-Test-2 band, so that verdict was **not a
family-selection artifact** (gate G2 reproduces all six frozen rows to
**7.93e-9 orders**). **THE POSITIVE-ENERGY BRANCH:** P1 Test 2 §0.4 recorded
"no such family on disk", true for a ρ_req = 0 soliton but it left the branch's
actual measured demand — S1-A's bounded residual floor — off the ledger. It is
now on: **|NEC|_req = 1.4312e40 J/m³ across Δ = 6.945 m for τ = 2.317e-7 s =
32.07 orders above the NEC-currency Casimir supply** (Q-76 flat Ir pair
|ρ+p_z| = 1.20968998697e8; N8 record cell 6.35112e7), lever response **0.316
orders** over the whole Γ ladder; warp_shell_tov twin 4.1912e40 · Δ=5.988 ·
32.54. **NEW STRUCTURAL RULE — nec_min MUST NOT be scored against a Ford–Roman
ceiling:** FR bounds a *timelike*-worldline sample, nec_min is the *null*
contraction, and **there is no non-trivial null-contracted QEI in 4-D**
(Fewster & Roman, PRD 67, 044003 (2003)). Gate G5d enforces the firewall
structurally; nothing is converted, because |T00|/|NEC| spans ×42 on the D3
sweep alone (G9). Natário (7.3917e41 · Δ=4.001 · 33.79) and modified_time
(5.0444e41 · Δ=4.416 · 33.62) enter in NEC currency only. **NEW PHYSICS: the
700 kg/m³ ship figure and a metre-scale wall are mutually inconsistent inside
Alcubierre-class GR.** ρ ≈ (c⁴/8πG)(v²/4)/Δ² is **mass-independent**, so demand
cannot be lowered by shrinking the payload; pinning ρ_req = 700 kg/m³ at v=0.1
forces **Δ = 1.383e10 m ≈ 0.092 AU**, τ = 461 s and a **91.9-order** QI gap —
**21 orders WORSE**, because the QI punishes duration as τ⁴. Every on-disk
family demands **19.4–21.7 orders MORE than 700 kg/m³** (champion 2.2105e40
J/m³ = 2.46e23 kg/m³), which is why the honest T2 demand/supply gap is **32–34
orders (portal band), not 15 (ship band)** — thin walls forbidden by ~70
orders, thick walls by ~92, and 700 kg/m³ lives only at the thick end. τ
convention: **τ₀ = Δ/(vc)** (qi-analysis §2.1); the brief's Δ/(γvc) moves every
ratio by **−0.0087 orders** (γ=1.005), and with unit lapse the Eulerian
observer's proper time *is* coordinate time, so no γ belongs there at v=0.1.
Sensitivity: τ span {τ₀/3,τ₀,3τ₀} = ±1.91 orders; the grid Δ-proxy
(driver.py:124) is resolved only for gen_alcubierre (1.40 m ⇒ −1.90 orders,
still 71.5) and **sub-dx/unresolved** for lentz_smoothed and warp_shell_tov;
Ns=21→41 raises demand +0.40/+0.25 orders (drift is demand-increasing).
**Not covered, no number invented:** S1-B `vdb_pocket` has **never run** (no
ρ_req/τ on disk; S1-B campaign 08-28→09-05). Script
`scripts/t2_demand_audit.py --check` = **18 gates PASS ~2 s**; artifact
`data/artifacts/q77/t2_demand_audit.json`; report
`data/research/agent_reports/theorist/2026-08-30-q77-demand-crossing-audit.md`.
12.6356 / 15.2407 / u\* untouched. F1–F4 clean (G5a–G5c assert every family is
ABOVE its ceiling and its floor — a family below either would be an F3 bug).

**Q-76 FULL CASIMIR STRESS TENSOR AT FOUR GAPS (2026-08-30, CPU-only, no
Docker, Opus physicist) — SUPPLY-SIDE EOS COMPLETE; F3 FLAG RAISED AND
DISCHARGED.** ρ, p_∥ and p_z are now on the record for all **12
configurations** (s = 5 / 2.5 / 1 / 0.7 nm × {flat Ir half-space pair, N8
stack local path, N8 stack RECORD path}), each at that path's own
full-precision t\*(s), with propagated numerical and material bands. **The
whole table collapses onto one number per row** — the anisotropy η = p_z/ρ —
because tracelessness of the source-free EM field in the gap forces the exact
identities **ρ + p_z = (1+η)ρ** and **ρ + p_∥ = (3−η)ρ/2**. Measured η =
**1.93–2.50**, always below the perfect-mirror value 3, so *both* NEC
combinations are negative everywhere and **the in-plane NEC deficit exists
only because iridium is not a perfect conductor** (it vanishes identically in
the PEC limit, where ρ + p_∥ = 0). **Headline at 0.7 nm.** Flat Ir pair:
ρ = **−3.96786e7 J/m³**, p_z = **−8.12904e7 Pa** (tension along the normal),
p_∥ = **+2.08059e7 Pa** (in-plane compression), p_z/ρ = **2.0487**,
p_∥/ρ = **−0.5244**, ρ+p_∥ = −1.88727e7, **NEC min = ρ+p_z = −1.20969e8**
(normal axis, every row). N8 RECORD cell: ρ_cell = **−1.4559003265700039e7
J/m³ = −u\***, dev **0.00e+00** against the frozen floor (orders
12.635629653588119, dev 0.0); gap-attributed ρ = −2.53802e7, p_z = −4.89522e7,
p_∥ = +1.17860e7, **η = 1.9288**, NEC min −7.43324e7. The s/(s+t) = 0.5738
factor between gap-attributed and per-cell ρ is a stated convention, not a
disagreement. **Bands.** Numerical: 5e−6 for the pair (the *direct* Lifshitz
pressure integral inherits the energy's convergence — this is the concrete
sense in which pressure is the better-converged route; the FD cross-check
agrees to 5.1e−5), 7e−4…5e−3 for the stack (finite-difference step dominated),
worst 1.5e−2 on ρ+p_∥ at 5 nm because that combination is a difference against
η = 3. Material: the audit-grade Ir ε spines move ρ by **×0.94–1.24** (they
reproduce N8's own ir_band to three decimals) but move **η by ≤1.6 %** ⇒
**shape statements are model-robust, magnitude statements carry the ±0.1411
band.** **THREE NEW RESULTS OF RECORD.** (1) *Tunneling reshapes, it does not
only shave*: the N3b junction transmission is τ = 7e−52 / 1.6e−13 / 7.2e−6 /
2.5e−4 at 5 / 2.5 / 1 / 0.7 nm — numerically irrelevant above 1 nm — and at
0.7 nm it drops η by **19 % (2.387 → 1.929)** by flattening d|E|/ds. (2)
*Scored against the frozen closed-form traceless ceiling* (cos θ(η) =
(1+3η)/(√12·√(3/2−η+3/2 η²)), max at η\* = 5/3): **an ideal PEC mirror is the
WORST-shaped Casimir source (96.23 % of ceiling) and the tunneling-softened N8
record cell is the best (99.67 %)** — closing the gap improves magnitude *and*
shape simultaneously, there is **no trade-off on this axis**, and this is the
mechanism behind the frozen "tunneling HELPS the cosine (+0.011534)" finding.
Remaining headroom 0.33 % of a cosine: the frozen "shape axis is saturated"
verdict stands, now with a mechanism. (3) *Exact QI-yardstick calibration*:
|ρ_QI(s/c)|/|ρ_PEC| = 3ħc/(32π²s⁴) ÷ π²ħc/(720s⁴) = **2160/(32π⁴) = 67.5/π⁴ =
0.69296**, a **pure number** — ħ, c and s all cancel — so the *ideal* Casimir
vacuum sits **1.4431× above** the naive crossing-time Ford–Roman ceiling at
every separation. That is a property of the yardstick, not a violation (the
τ⁻⁴ bound is an inertial-worldline Minkowski-vacuum statement; the applicable
rigorous bound for a static Casimir configuration is the spatial/difference
QEI, Fewster & Eveson PRD 58, 084010 (1998)). It also explains STATE's own
"cτ = 2.13 nm" anchor, reproduced to 5.5e−4. **F3 GATE: VERIFY-REQUIRED raised
on all 12 rows (negative NEC minimum) and DISCHARGED three ways** — the PEC
analytic limit is reproduced to 1.1e−5 (η → 3.00002, w_∥ → −1.00001,
ρ+p_∥ → 0, ρ+p_z → 4ρ: Brown & Maclay 1969, textbook, not a discovery); the
frozen N8 floor is reproduced bit-for-bit; and every row is QI-compliant on
its own light-crossing time by **×5.8 to ×49** in density, against a yardstick
whose ideal-mirror saturation point is now known exactly. **DISPATCH CORRECTED
TWICE** (verify-brief practice): the brief's PEC limit "p_z = −3ρ, p_∥ = ρ" is
the *inverted* pressure convention — read literally with ρ < 0 it asserts an
in-plane NEC violation the PEC vacuum does not have (it saturates NEC
transversally); and "N8 = Ir/0.7/vac/0.52" is the 0.7 nm row only — t\* is
re-optimised at every gap, and the full-precision t\* table (local and
corrected) is now pinned against the committed N8 artifact. Script
`scripts/t1_q76_stress_tensor.py` (**40 gates**, `--check` 12 s, `--all`
119 s); tests `foundry/tests/test_q76_stress_tensor.py` (**27 pins**; repo
fast suite 160 passed); artifact `data/artifacts/q76/t1_stress_tensor_q76.json`;
report `data/research/agent_reports/theorist/2026-08-30-q76-stress-tensor.md`;
diary `2026-08-30-q76-stress-tensor`. Nothing superseded: Q-18/P1's 0.7 nm
rows are *reproduced* (dev 0.0), the 32.3-order magnitude gap and the √3/2
shape ceiling are untouched, 12.6356 / ±0.1411 / 15.24 unchanged. F1–F4 clean.
Direct input to **Q-77** (demand-triple vs Ford–Roman crossing audit).

**Q-75 BIAXIAL-STRAIN LEVER IS CLOSED BY A BOUND (2026-08-29, CPU-only, no
Docker, Opus theorist) — GATE DOES NOT FIRE, HYPOTHESIS FALSIFIED.** The
supremum over the whole *physical* strain-reachable set is **+0.0362 orders**
at the deliberately-unreachable |ε∥| ≤ 5 % bracket and **+0.0137 orders** at
the realistic |ε∥| ≤ 2 % — both under the pre-registered +0.10 gate, and both
*inside* the record's own ±0.1411 reflection-plane band, i.e. the entire
strain axis is smaller than the floor's existing error bar. At the nominal
coefficients the whole ±5 % ladder moves the floor by ≤0.0015 orders.
**Two independent structural kills, either one sufficient.** (1) *The
hypothesis picked the one substrate that cannot strain iridium*: a_Ir·√2 =
5.4293 Å vs a_Si = 5.43095 Å, so the 45°-rotated Ir(001)/Si(001) relation is
matched to 3.3 parts in 10⁴ ⇒ ε∥ = +0.033 % ⇒ **+0.000008 orders**; and Ir on
Si is chemically unavailable regardless (reacts to IrSi/IrSi₃ — PRB 35, 9073
(1987)), so a 0.52 nm elemental-Ir film on Si is not a stable object. The best
real option, Ir/SrTiO₃ at +1.72 %, gives +0.000397 orders. (2) *The template
costs more period than the ε channel can ever return*: `[Ir|template|Ir]|vac`
prices at −0.146…−0.471 orders for Si, and the model-free Ir-template ceiling
(Q-70 P7 family bound) is still **−0.105 orders** at 0.5 nm — three times the
best-case ε gain. **THE PHYSICS RESULT: the optical f-sum rule nearly cancels
the strain response of ε(iξ) identically.** S(r) = r·S₀ is exact (electron
count is conserved under strain), so a spectral dilation λ = r^γ must be paid
for with an amplitude a = r^(1−2γ), and the floor's whole strain response
collapses to one line — d(orders)/dlog₁₀r = **+0.7396 − 0.4274·γ_ib** (from
the newly measured elasticities E_amp = +0.7396, E_dil = +1.0517). That
crosses zero at γ = **1.730**, and the Harrison d-band value for Ir is 5/3 =
**1.667**. Firing the gate would need |γ_ib| ≈ **6–9**, i.e. the 5d bandwidth
changing by a factor comparable to itself under a few per cent of strain.
Non-obvious corollary, reported because it inverts the naive expectation: for
γ > 1.73 the *favourable* direction is TENSION, not compression. **F3 note:
the only arm that touches +0.10 (+0.1057) does so by violating the exact
Thomas–Reiche–Kuhn sum rule — at −5 % it asserts 19.5 % more optical electrons
than iridium has — and is reported as a bug-class configuration, never as a
result.** LITERATURE: **no measured strain-optical, piezo-optical or
pressure-optical coefficient for Ir (or any 5d metal in usable form) exists** —
Semantic Scholar bulk+relevance, arXiv API and web all negative; the Grüneisen
exponents are therefore CONSTRUCTED (Harrison d-band 5/3; band-mass Ω_p = 4/3;
free-electron 2/3) and BRACKETED to [2/3, 3], and the verdict is arranged not
to depend on them (the bound is a corner sup, and the inversion needs 6–9).
MEASURED inputs: Ir C₁₁/C₁₂/C₄₄ = 596/252/270 GPa (MacFarlane, Rayne & Jones,
Phys. Lett. 20, 234 (1966)) ⇒ ΔV/V = 1.4862·ε∥ on (111), Y_bi(111) = 817 GPa;
B₀ = 339(3) GPa (Monteseguro 2019) / 360 (Anzellini) vs Voigt 366.7 (4.9 %);
Ir ε(iξ) of record imported BYTE-UNTOUCHED (zero strain is the bit-for-bit
identity, pin P1 + test). Precedent noted: strained-graphene Casimir tuning
(arXiv:1410.8172) is real but explicitly weak on metallic substrates — the
graphene lever works because strain moves a Dirac cone through the sampling
band; iridium's bands are 1–35 eV and strain moves them by ~10 meV/%. No SCUFF
time spent. **12.6356 / ±0.1411 / 15.24 UNTOUCHED; F1–F4 clean.** Script
`scripts/t1_strained_ir_floor.py` (23/23 pins PASS, 0 FAIL); tests
`foundry/tests/test_strained_ir.py` (12 fast, 4.7 s); artifacts
`data/artifacts/q75/` (`strained_ir_floor.json` + `q75_full_run.log`); report
`data/research/agent_reports/theorist/2026-08-29-strained-ir-heterofilm.md`;
diary `2026-08-29-q75-strained-ir`. **REUSABLE**: the floor's response to any
uniform reshaping of ε(iξ) is now measured (E_amp = +0.740, E_dil = +1.052) —
any future material-perturbation hypothesis can be pre-screened in one line
before a floor run is scheduled. Third bound-kill in a row after Q-57 (Wiener
mixture bound) and Q-70 (ε ≤ ε_Ir coat ceiling): a falsifier dies properly when
you find the exact constraint the lever must respect, and the bound is cheaper
than the sweep.

**Q-73 P3 STANDING LITERATURE WATCH IS NOW SCRIPTED (2026-08-29, CPU-only, no
Docker, one live calibration run) — THE MONTHLY SCAN'S SEARCH STEP IS A
REPRODUCIBLE COUNT-DIFF WITH GREEN CONTROLS THAT CAN FAIL LOUDLY.** Delivered
as the **scripted-query companion** to the FROZEN `docs/lit-watch-protocol.md`
(Q-25) — that doc keeps the four scan areas, the CLOSED / REOPENS LEVER /
MEASUREMENT INPUT rubric and the report format of record; **no frozen doc was
edited**. New: `docs/p3-literature-watch-protocol.md` (memo),
`scripts/p3_watch_queries.json` (the single-source query matrix, v1.0: **41
queries** = 4 areas × 7–8 primary + 2–4 green controls),
`scripts/p3_watch_common.py` (control validation, expected-band arithmetic,
baseline diff) and three lanes `scripts/p3_watch_{arxiv,openalex,scholar}.py`.
Stdlib only, no new dependencies. **The design rule that matters: a green
control returning 0 marks the whole run `valid:false` and exits non-zero — an
empty area is then INVALID (broken pipe), never "no hits".** **LIVE
CALIBRATION 2026-08-29, ~13 min wall-clock for all three lanes** (arXiv 71
requests at the mandated 8 s spacing / 10.5 min; Scholar 41 / 2.6 min;
OpenAlex 1 s): **arXiv VALID** (controls `all:iridium` 318, `all:ellipsometry`
561, `all:"optical constants"` 302, `gold AND "dielectric function"` 42,
`all:Casimir` 5975, `all:"thin film"` 15113, `all:"dielectric function"` 1339,
`all:"energy conditions"` 3514, `all:"negative energy density"` 262,
`"warp drive"` 120, `alcubierre` 153 — all non-zero; the Q-68 anchors were
2015–2026-windowed, ours are all-time, hence higher, not a discrepancy);
**Semantic Scholar VALID** (all 8 controls green); **OpenAlex BLOCKED — HTTP
429 on the FIRST request.** The Q-70 hour-scale block has not cleared, so the
S2 fallback lane is the **default** on this box, not a contingency; the lane
aborts immediately with exit 3 rather than sitting in a retry loop.
**EXPECTED HIT RANGES (the deliverable that needed a live run)** are measured
arrival rates from trailing-12-month counts, not guesses: **(a) Ir optics
λ=0.25/mo · (b) thin film 0.42 · (c) QEI 1.83 · (d) soliton 1.75**, with a
per-query band ⌈λ+2√λ+2⌉ in memo §5.2 that is a *reading trigger*, never a
finding. **VALIDATION — the scripts reproduce two independently hand-run
frozen baselines with ZERO drift**: the area-(d) lane returns the Q-45 §5.3
newest-hit table **9/9 exactly** (2608.10800 · ML noise · 2608.08213 ·
2602.12210 · 2608.08213 · 2606.22531 · 2605.25417 · 2606.22531 · 2505.20331)
and area (a) reproduces P3a §1.1 exactly (A-1 = 1 = 2210.05369, A-2/A-3 = 0
against live controls, `all:ellipsometry` = 561 to the unit). That is what
licenses using the diffs as the monthly signal. **THREE SURPRISES WORTH THE
RECORD: (1)** Semantic Scholar has real recall where arXiv has literally none
— `Casimir AND "sub-nanometer"` 0 vs 2, `iridium AND "dielectric function"` 0
vs 3 — so areas (a)/(b) are **journal-dominated** and an arXiv-only watch
would systematically under-see exactly the two areas where our error bars
live; **(2)** `"thin metal film" AND percolation AND optical` has its newest
arXiv hit in **2008** — the channel carrying the Q-31 ALD bracket
(−0.33…−0.52 orders) has essentially no preprint traffic (verified absence,
controls green); **(3)** the calibration surfaced **8 arXiv items in areas
(b)/(c) that are not on the repo record**, i.e. the scripted matrix out-recalls
the 08-25 hand scan in area (c). They are **left UNCLASSIFIED** — classifying
requires reading them under the frozen rubric — and handed to scan 002 as a
pre-loaded review list (memo §5.5); triage note only: all seven (c) items are
QNEC / quantum-focusing / ANEC results, i.e. **null**-smeared bounds, not the
sharp-time **timelike-worldline** T₀₀ bound whose τ⁻⁴ scaling is the roadmap
falsifier. Escalation thresholds are tied to the three §9 falsifiers (memo §6):
(a) a **measured** ε(iξ) ≫ Ir above 100 eV → REOPENS LEVER, file a task; a
bulk-density Ir ε₂ in 10–25 eV or 5d-metal Feibelman d-parameters →
MEASUREMENT INPUT against the ±0.1411 P2 band; (b) film ε moving the Q-36
one-sided-down systematic **> 0.3 orders**, or a sub-5-nm Casimir
*measurement*; (c) REOPENS LEVER **only** for a τ-power < 4 bound on smeared
T₀₀ on a **timelike worldline in 4D** (escalate same day) — QNEC/ANEC,
detector-heat and non-minimal-coupling near-misses are CLOSED-with-a-note;
(d) frozen Q-45 arms verbatim (Arm B < 20 orders escalate, < 15 same day;
Eulerian-frame-only verification is directional, not a result). Escalation
means **file a task**, never edit a frozen verdict. Q-25M now carries a
one-line pointer to these scripts. Artifacts `data/artifacts/q73/` (two
baselines, one blocked-lane receipt, three logs, `baseline_pointer.json`);
diary `2026-08-29-q73-lit-watch-protocol`. **12.6356 / 15.24 UNTOUCHED; no new
number of record created; no frozen doc edited. F1–F4 clean** (no extraction
or thrust framing; a τ-power < 4 report is treated as a claim to read
skeptically and escalate, never as a result; no date attached to any
capability). Prior header follows:

**Q-72 M-03 PROTOCOL FIX IMPLEMENTED (2026-08-30, CPU-only, no Docker, no
solver run) — THE 2026-09-06 RE-RUN NOW HAS A ξ RULE MATCHED TO IRIDIUM, A
GUARD THAT REFUSES A MIS-SAMPLED ROW IN ONE CPU SECOND, AND A FILM
OBSERVABLE WHOSE SELF-ENERGIES CANCEL EXACTLY.** Implements Q-67 §4b/§4e/§6
plus the Q-28 forensics §5.4 fixes. **(a) Material-weighted node placement**
(`scripts/t1_xi_rule.py`): GL-n is applied in the *target material's own*
cumulative ξ-weight coordinate u = W(ξ)/W(∞), not on a fixed fraction of
6c/s. Graded against the 2-D-periodic CC-9 integrand SCUFF actually returns
(not the integrand the rule was built from): legacy GL-10 **0.5815** on Ir /
0.9925 on PEC, frozen-v3 GL-32 0.9785, **material GL-10 0.9988 on both**.
Accuracy is flat in n ⇒ the corrected set uses **n = 10, not 32** — better ξ
accuracy at **0.31× the container time** of the frozen v3 plan. **(b)
Pre-flight guard** (`--preflight` on the runner, ~0.5 s/row, zero Docker):
refuses on >10 % of the ξ-weight below the lowest node (Q-67's threshold) or
>2 % quadrature deviation. Run against the M-03 protocol *as executed* it
REFUSES flat_ir (83.0 % below, factor 0.6291), both film rows and — as a
conservative catch — flat_au_50; run against the **frozen v3 GL-32 set it
refuses all six rows** at 19–20 % below. It would have stopped 2026-08-25
before the container started. **(c) Two-gap difference** kept from v3 (FIX 1
E_int + 2 E_self; FIX 2 Δ = E(0.7) − E(7.0)) and made safe under the new
rule: the far row is pinned to the near row's grid node-for-node, asserted
in pre-flight and recorded per-row (`grids_identical`); the differenced
self-free energy integrates to **0.99984** vs 1.00233 for legacy GL-32.
**VALIDATION — PEC exact-match YES**: `rule="auto"` keeps the legacy grid
whenever the guard passes, PEC passes (8.61 % below, factor 0.99992), so
nodes, weights and the literal `xi.dat` text are **bit-identical**; the v4
PEC row is a free byte-for-byte regression check (P0 = 1.0317 = the frozen
v1 prediction; projected measured = the recorded 1.0271). **Ir miss 0.6185 →
1.0374 predicted / 1.0624 projected** (film row vs corrected ref 0.6271 →
0.9836 / 1.0344), both past the ≥0.95 bar, from on-disk data only. **The
+3.7 % overshoot was investigated, not waved through** (F3 discipline): it
decomposes as ξ −0.02 % / CC-9 BZ **+4.6 %** / mesh −0.7 %; the PEC control
at the same cell, mesh and rule overshoots the same way with an exact ξ rule
(pred 1.0317, meas 1.0271); and the CC-11/CC-13 trend rows predict
1.0108 → **1.0011**. Also caught: the runner's `g3_ok` (`xi_top_frac < 1e-3`)
is a legacy-rule gate that would fire spuriously under the material rule
(top node = 98.7 % quantile ⇒ ~5e-3 by design) — `grade()` is now rule-aware
and the expected values are pre-registered. New row set **v4** (7 rows,
pre-registered in `data/artifacts/m03_scuff_v4/prereg_calc.json`, frozen v1
prereg and v3 corrected design UNTOUCHED); v3 remains runnable behind
`--force`. Pins: `t1_xi_rule --check` 13 PASS (~9 s, reproduces Q-67 §4b
0.829/0.086 and 0.6292/1.0001 from scratch), `t1_m03_v4_calc --check` 7 PASS
(V1a: fed legacy GL-32 nodes the new machinery reproduces the frozen v3
prediction 1.0163 to 1e-12 ⇒ v4 differs from v3 *only* in placement), new
`foundry/tests/test_xi_rule.py` 12 tests / 4.3 s, foundry fast suite 121
passed, repo fast suite 178 passed. **M-03 stays OPEN on substance — this is
protocol preparation, not verification. 12.6356 / 15.24 UNTOUCHED; no frozen
doc edited. F1–F4 clean** (static T = 0 equilibrium Casimir; no sampling
time, no cycle, no QI claim; the corrected result says SCUFF ≈ Lifshitz, it
deepens nothing). Report
`data/research/agent_reports/theorist/2026-08-30-q67-m03-protocol-fix.md`;
diary `2026-08-30-q72-m03-protocol-fix`. Prior header follows:

**Q-71 NEXT-LEVER DECISION MEMO DELIVERED (2026-08-30, CPU-only, no Docker,
no solver run — synthesis of the frozen record) — VERDICT: PROVE THE WALL.
M-04 (2026-09-30) CLOSES ON ITS SECOND BRANCH.** Answer to VC command
`data/vc/commands/2026-08-29T19:39Z.md` (Friday-EOB, one page, one choice,
one date). **(1) NO SUPPLY-SIDE LEVER ≥0.5 ORDERS EXISTS.** Roadmap §0 had
priced every identified lever at ≤0.4 (metamaterials, nonlocality,
driven/dynamic, vacuum-state prep closed by theorem); seven hypotheses have
since run against the +0.05 gate and **none passed** — Q-51/Q-52 (2D metal,
semiconductor), Q-62 (FM proximity −0.131), Q-64 (superconductors), Q-66
(interdigitated −0.146, the only formal void §9 left open), Q-68 (cryogenic
+0.0037), Q-69 (2D doping +0.0002…+0.0063), Q-70 (oxide/nitride −0.49…−1.19,
Ir-coat ceiling −0.28). **Largest positive arm anywhere: +0.0063 orders**,
two orders under a 0.5 bar. Q-67 closed the converse worry (M-03 miss = our
ξ-quadrature bug, not evidence against the floor). **Roadmap §9's OTHER
supply PURSUE row is already SPENT and ADVERSE**: P2 d-parameter integration
retired the ±0.4 reflection-plane item, tightening ×2.17 (±0.3064 → ±0.1411)
with all four screened models putting the floor **0.079–0.140 orders
DEEPER** — error bar bought, not headroom. Survivor = sub-0.7 nm bracket
(+0.4 [calc], uncertified, <2 Ir atomic diameters, −46 % image-force risk);
theorem ceiling stays 1.85 orders (perfect mirror, needs 24× Ir electron
density). **(2) S1-B IS DEMOTED FROM LEVER TO LAST INPUT MEASUREMENT** —
runs to completion, **2026-09-12 kill date honored**. Its own
pre-registration caps success at paired lever **L ≤ 0.25 orders** with the
mission-relevant threshold at **prob ≈ 0**; Γ_ρ = 31.28–31.69 across the
V_min ladder; exact λ-scaling loses **2:1** (one order of total energy costs
two of density); Q-65 generalises (+17.0…+19.3 above floor, +40.4…+45.8
above own-τ Ford–Roman ceiling, least-demanding on-disk config 31.40).
**HONEST COMBINED UPSIDE < 0.5 ORDERS against 12.64 = under 4 % of the
distance.** **(3) GAP-ARITHMETIC CORRECTION (load-bearing for the relay):
the VC brief's "remaining gap: 2.36 orders" (lines 12/43/66) is INVERTED —
12.64 IS THE REMAINING GAP** (12.6356 = log₁₀(700·c²/u\*), the floor's
distance *below* the ship target; Q-65 brief correction, gate G3); the
2.4–2.6 orders are what was **banked** moving buildable 15.24 → floor 12.64.
Riders: floor not buildable (roadmap §1.2 c2), and the stack's Ir rest-mass
exceeds |ρ_Casimir| by 13.8 orders (c1) — a component, not a net. Any plan
sized against "2.36" is ~5× too small. **TIMELINE COMMITTED**: 09-05 S1-B
container complete (buffer 09-09, backstop 09-16) · 09-06→09-15 M-03
corrected 3-D SCUFF re-run with the Q-67 protocol fix (floor not "certified
in 3-D BEM" until it lands) · **09-12 THE YES-OR-NO DATE** (S1-B report +
S1-D crossing chart + S1-B kill date) · 09-30 M-04 branch two. **SCHEDULE
RISK SURFACED**: S1-B B1/B2 were committed for 08-28 and
`data/t2_search/demand/` **does not exist on disk** — no container output
yet; plus the pre-registered **N-1c confound** (Ns=33 resolves R_min =
10.31 m > family R_v ≤ 10.0 m ⇒ null only at **Ns ≥ 51**, more container
time than budgeted). Memo commits to delivering 09-12 on data in hand,
labelled — **the date does not move.** Three named falsifiers carried
forward (roadmap §9): a material with ε(iξ) ≫ Ir above 100 eV; a QEI result
changing the τ⁻⁴ scaling; a T2 family within ~12 orders of the floor at its
own τ. Memo `decisions/2026-08-30-next-lever-plan.md` (indexed ACTIVE);
diary `2026-08-30-next-lever-plan`; commit ead3018. **Central 12.64 /
buildable 15.24 UNTOUCHED; no frozen doc edited; no new number of record
created. F1–F4 clean** (no extraction framing, no reactionless claim, no
QI-violating result asserted — Ford–Roman used as the hard constraint it is;
no date attached to a portal, F4). Feeds Filip's Path A/B/C strategic memo
due 2026-09-02. Prior header follows:

**Q-70 OXIDE/NITRIDE PASSIVATION AUDIT DONE (2026-08-29, CPU-only, no
Docker, Opus agent) — THE GATE FIRES: A PASSIVATION COAT ON THE Ir PLATES
IS PROTECTIVE-ONLY, NEVER GENERATIVE, AND THE CLOSURE IS FAMILY-WIDE.**
Every 1–3 nm coat (IrO₂ / Al₂O₃ / HfO₂ / TiO₂, both faces, gap held at
0.7 nm, record multilayer TMM — no mixing rule) is strongly negative:
best in-range arm **IrO₂ 1 nm = −0.4927 orders**; family spans
**−0.49…−1.19**; native-monolayer-scale IrO₂ 0.3 nm (sub-range, realism
row) −0.2198. **The verdict does not rest on any oxide's ε: a coat of Ir
ITSELF — the supremum over every passive coating with ε(iξ) ≤ ε_Ir(iξ)
pointwise (pin P7: all four materials AND the generous bracket endpoints
qualify) — loses −0.2816 orders at 1 nm (−0.6192 at 3 nm), because t\* is
*defined* as where the last nm of period is exactly paid for; anything on
top, metal included, is net-negative.** Channels decomposed: reflectivity
softening (dielectrics cost 15–62 % of the SAME-GAP energy; only the Ir
coat deepens it, E/E0 = 1.38) + period dilution (dominant: 2 t_ox against
a 1.22 nm cell). Complement of Q-57: oxide *in* the film closed there,
oxide *on* it closed here; the Q-70 0.3 nm row sits inside Q-57/Q-36's
standing worst case — nothing new enters the ledger. **LITERATURE
(2015–2026, arXiv 38-query battery + OpenAlex boolean 32, green controls
all non-zero): NO Casimir study of a dielectric passivation coat on a
metal at sub-10 nm gaps EXISTS** (all oxide×Casimir crossings 0–7 hits,
none on point; nearest is GST phase-change at ≥20 nm). IrO₂'s only
ε(iξ)-usable dataset remains Kim cond-mat/0607027 (Q-57's model,
imported, not re-typed); 2015+ adds only vis-range SE on electrocatalytic
IrOx. Al₂O₃ = canonical Bergström 1997 N-P (verified: 1+C_UV = n²,
1+C_UV+C_IR = ε₀, pins P3b). HfO₂/TiO₂ have NO published ε(iξ) —
constructed N-P with ω_UV bracketed both ways (≤0.11 orders spread,
not load-bearing given the ceiling). **Ir–N: no data AND no material** —
every hit is molecular Ir≡N or IrN₂/IrN₄/IrN₇ high-pressure (~47 GPa)
work; excluded by the task's stability rider. Script
`scripts/t1_q70_oxide_passivation.py --check` (**18 pins PASS ~50 s**,
incl. P0 record to 1.8e-8, P2 ε_Ir-coat ≡ thicker film to 0.0e0);
direction audit 19/19 arms u ≤ u0 (F3 clean, static T = 0, no QI
quantity). Lit scripts `scripts/q70_lit_{arxiv,openalex}.py`; artifacts
`data/artifacts/q70/`; report
`data/research/agent_reports/theorist/2026-08-29-q70-oxide-passivation.md`;
diary `2026-08-29-q70-oxide-passivation`. **TOOLING**: OpenAlex
IP-blocked this box mid-battery and STAYED blocked through 75 s / 300 s /
900 s staged cooldowns, with and without the mailto polite pool — the
last 7 rows were filled from **Semantic Scholar bulk search** (own green
control, artifact `s2_fallback_queries.json`); treat OpenAlex 429s as
hour-scale, switch source instead of waiting. And do NOT hit the arXiv
API ad hoc while a battery runs on the same box — two mid-battery curls
earned the battery a 429 stretch.
**Central 12.64 / buildable 15.24 UNTOUCHED; no frozen doc edited.**
Prior header follows:

**Q-68 CRYOGENIC ε AUDIT DONE (2026-08-29, CPU-only, no Docker, Opus agent) —
THE GATE FIRES: COOLING T1 IS COST-ONLY, NOT A PHYSICS LEVER.** Max
**physical** enhancement of the 0.7 nm Lifshitz floor from low-temperature
optical constants is **+3.700e-03 orders** (Au: γ → 0 *and* thermally
contracted ω_p); Ir **+1.861e-03**; pre-registered gate was **+0.05**, so it
fires by ×13.5. Even a deliberately 5×-exaggerated lattice contraction
(ω_p × 1.05) only reaches +2.108e-02. **The bound is structural, not a
material accident**: the γ → 0 limit of the Drude ε(iξ) **IS** the T = 0
two-fluid / plasma superconductor (ε = ε_core + ω_p²/ξ², verified to 1e-13),
so |E(γ=0)|/|E(γ=γ₀)| = **+0.0016 orders** is a strict CEILING on carrier
freeze-out AND superconducting condensation for **any** Drude metal — no
Nb/Ta/V ε model is required, which is fortunate because none exists. Above
that, a **model-free bracket** (override r to |r| = 1 or 0 below ξ_s; valid
because |r| ≤ 1 for any passive medium, so it brackets Mattis-Bardeen and
anything else) gives **±1.08e-04 (Nb 2Δ) to ±4.01e-04 (NbTiN 2Δ) orders**.
The RRR ladder **saturates by RRR ≈ 100**. One-line reason: at 0.7 nm the
integrand lives at ξ ~ c/2s = 2.1e17 rad/s, **5–6 orders above every
cryogenic energy scale** (γ, Δ_BCS, k_BT) — and T1's whole programme pushes s
*down*, which pushes ξ_c *up*, making this lever weaker every step. **The
Matsubara channel (the other way T enters Lifshitz) was priced too**: 300 K →
4 K moves |E| by **+5.7e-07 (Au) / −1.2e-06 (Ir) orders**, reproducing the
2026-08-26 finite-temperature result including its sign flip. **LITERATURE
(2010–2026; arXiv 47 queries + OpenAlex boolean 32 + Unpaywall 10 DOIs +
WebSearch; ADS 401 no token — 2nd time of asking): NO T < 50 K ε EXISTS FOR
Ir, Nb, Ta OR V IN ANY MODALITY.** arXiv `iridium AND ellipsometry` = **0**,
`iridium AND cryogenic AND optical` = **0**, `iridium AND "low temperature"
AND optical` = **0**, `iridium AND Casimir` = **0**, `gold AND ellipsometry
AND cryogenic` = **0**, `gold AND "optical constants" AND "4 K"` = **0**,
`tantalum AND "optical constants"` = **0**, `vanadium AND "dielectric
function" AND superconduct*` = **0** — all against green controls
(`iridium` 304, `cryogenic` 4975, `Casimir` 3797, `gold AND "dielectric
function"` 34); the two `iridium AND "4 K"` hits are **iridates, not Ir
metal**, and every "vanadium optical constants" hit is **VO₂/V₂O₅**. The only
T = 4.2 K dataset for any Q-68 material is **Weaver, Krafka, Lynch & Koch,
Physik Daten (1981)** — Au (110), 0.1–4 eV, pre-window, identified as
cryogenic only by Olmon PRB 86, 235147 (2012). **EXTERNALLY CONFIRMED THREE
WAYS**: Bimonte PRA 99, 052507 (2019) Mattis-Bardeen ΔP/|P| = **8e-5** for
Au–NbTiN at 100 nm (and two-fluid overestimates by **>500×**); Norte PRL 121,
030405 (2018) measured a **null** (Bimonte: 250× below their sensitivity);
the largest signal ever reported (arXiv:2504.10579, 2025, NbTiN at 190 nm,
−0.65 ± 0.07 mPa ≈ 5e-4 orders) is itself flagged as anomalous. **SIDE
FINDING (provenance)**: `data/materials/au/ordal-1987-au.txt` is partly a
transcription of Weaver's **4.2 K** data with the temperature stripped (Olmon
2012 fn. 18) — **checked, not assumed: harmless today** (`t1_au_eps_ixi.py`
uses Ordal only in gate V1 below 0.06 eV, never in a spine), flagged for any
future promotion. **DISPOSITIONS: Ir cryogenic ε CLOSED BY PHYSICS** (not a
data-watch — even a perfect 4 K Ir dataset is bounded at ≤ +0.002 orders;
re-open only for an eV-scale change on cooling); **Nb/Ta/V NOT added to the
palette on cryogenic grounds** (any case must be room-T material-screen, and
no Lifshitz-usable Ta or V metal ε set exists either — a separate hole, not
opened here); **no SCUFF run made or warranted**. **Central 12.64 / buildable
15.24 UNTOUCHED; no frozen doc edited. F1–F4 clean** (static T = 0 Lifshitz;
no cycle, no cooling loop, no energy extraction; F3 exercised as gate P7 —
all energies finite and negative, no QI quantity evaluated anywhere). Script
`scripts/t1_q68_cryogenic_eps.py --check` (**12 gates PASS ~2 s** incl. P0
bit-identical to `lifshitz_ref`, P1 the committed Q-9 Ir 5 nm pin, P2 PEC
self-check, P4 the γ=0 ≡ plasma identity), `--all` ~5 min; lit scripts
`scripts/q68_lit_{arxiv,openalex}.py`; artifacts `data/artifacts/q68/`;
report `data/research/agent_reports/theorist/2026-08-29-q68-cryogenic-ir.md`;
diary `2026-08-29-q68-cryogenic-eps`. **TOOLING LESSONS (cost two full
re-runs)**: arXiv API `max_results=0` → **HTTP 500**, and retrying earns an
**HTTP 429 IP block** — use `max_results=1`, ≥8 s spacing; **a 500 is not a
zero**. OpenAlex `search=` is **relevance-fuzzy, not boolean** (`iridium AND
"optical constants"` = 446 fuzzy vs **11** via
`filter=title_and_abstract.search:`) — always use the filter form. Commits
f0daf03, 7cedc40, 0790f79. (`diary/_index.md` carried 26 uncommitted lines
from concurrent sessions; they were additive and are now indexed — no
deletions.) Prior header follows:

**Q-67 / M-03 DIAGNOSTICS DONE (2026-08-29, CPU-only, no Docker, Opus agent) —
THE scuff-cas3D MISS ON SUB-nm IRIDIUM IS A ξ-QUADRATURE BUG IN THE RUNNER'S
PROTOCOL, NOT EVIDENCE ABOUT LIFSHITZ. VERDICT (a), COMPOUNDED BY (b) AT
COARSE MESH; (c) IS STRUCTURALLY EXCLUDED.** The runner's rule is GL-10 on
[0, 6c/s]; at 0.7 nm the lowest node is **22.07 eV** and **82.9 % of iridium's
ξ-integrand weight lies BELOW it** — for PEC in the same cell only **8.6 %**
does. Same rule, same mesh: quadrature factor **Ir 0.6292 vs PEC 1.0001**
(Ir at GL-32 → 1.0033). The rule was inherited from the PEC validation, i.e.
validated on the one material for which it happens to be exact. **With that
factor charged, the two FINE-mesh flat-Ir rows on record agree**: M-03
(square cell, panel 0.35 nm) **0.983** and Q-66 (rect cell, panel 0.35 nm)
**1.053** of prediction — mean +1.8 %, spread 7.1 % = exactly the Q-66 G1
cell-shape systematic, and inside the PEC control's own +8.3 %. **The
COARSE-mesh row is the outlier at +55 %: its apparent 0.978 agreement with
TMM was two errors cancelling** (a mesh 1.55× high against a ξ-rule 0.63×
low). **THIS SUPERSEDES THE Q-66 SIDE FINDING BELOW**: the −32 % mesh drift
is real but is the dielectric path converging *onto* the correct answer **of
the protocol as configured** — the two-current REGIONS path is not broken,
the ξ-rule is. **(c) is excluded on structure, not on evidence**: for a flat
pair scuff-cas3D and the TMM reference solve the *identical* boundary-value
problem and are fed the *same* ε (`MATERIAL_BLOCKS['Ir']`, pinned < 1e-4 to
`lifshitz_ref.EPS['Ir']` by `foundry/tests/test_ir_dielectric.py`), so an ε or
model error moves both sides and cancels in the ratio — a flat-pair ratio
*cannot* carry information about Lifshitz extrapolation. (Counterfactual
sizing only: faking 0.6185 by ε alone needs χ × 0.493, and would drag the
reference with it.) **No inflection below 0.7 nm**: over s ∈ [0.5, 1.0] nm the
local exponent p = −dln|E|/dln s moves **2.072 → 2.033** (−1.9 %), monotone,
**zero curvature sign changes**, |E| strictly growing — a straight line on
log-log paper next to a factor-0.62 miss. The strong softening (p 2.043 →
0.975) is **entirely the N3b tunneling charge, which SCUFF does not model**;
the curve SCUFF must reproduce is the bare local one. **Tunneling thresholds
do NOT align**: N3b's Au stall reproduces at 0.40 / none / 0.70 nm, while
**iridium has no stall above 0.20 nm on any of 9 rungs** (F = 0.9569 at
0.7 nm, 0.7532 at 0.5, 0.5931 at 0.4) — Lifshitz grows straight through the
whole Au window, and 0.20 nm is outside the continuum limit so nothing below
it is quotable. **ε-input band on u\*(0.7 nm), six variants through the record
path: 1.365e7–1.845e7 J/m³ = 12.533–12.664 orders (width 0.131); the record's
12.636 sits inside, 0.028 from the pessimistic edge. NOTHING MOVES.** New
content: **ξ_c = 141 eV is the wrong place to audit** — every variant agrees
there to ±2.9 % (Windt 1988 / PTB OCDB 2026 / Henke 1993 to **0.9 %**) and only
**0.24 %** of the 0.7 nm energy sits above ξ_c (median 7.6 eV); the band is
driven by the low-ξ/f-sum end. Also **spine A and spine B are not independent
at ξ_c** (both take Windt above 100 eV) — the OCDB and Henke swaps are the
first genuine probes of that decade and cost −0.001 / −0.004 orders. The
film-quality axis (χ-scaled Schmitt-ALD / Paul rows) is a **separate**
12.673–13.221 band already carried by Q-31/Q-36 — **do not add the two**.
**PROTOCOL ASK for the next SCUFF re-run:** choose the ξ-rule from the target
*material's* own measured ξ-weight, not from the PEC validation, and add a
pre-flight guard that refuses a dielectric row when >~10 % of the CPU-side
ξ-weight falls below the rule's lowest node (seconds of CPU; would have caught
M-03 before 5 h of container time). Film rows additionally need the
self-energy term or a two-gap difference (M-03 forensics) — both fixes, or the
re-run fails again, worse. **M-03 ITSELF REMAINS OPEN**: what is closed is
"does the SCUFF miss mean iridium/Lifshitz is wrong below 1 nm?" — no, and it
structurally could not have said so; the 3-D BEM verification of the floor
cell is still owed. Script `scripts/t1_q67_m03_diag.py --check` = 8 pins PASS
(~60 s, no Docker), `--all` ~5 min; artifacts
`data/artifacts/m03/q67_m03_diagnostics.json` + `q67_eflat_ir_sub_nm.png`;
report `data/research/agent_reports/theorist/2026-09-12-q67-m03-diagnostics.md`
(dispatcher-specified filename; work done 2026-08-29). Fast suite 109 passed.
**12.64 / 15.24 UNTOUCHED. F1–F4 clean — static T = 0 throughout, no sampling
time, no QI quantity, no QI claim.**

**Q-66 DONE (2026-08-29, SCUFF-EM, 4.8 h container, Opus agent) — THE N4 §2b
INTERDIGITATED VOID NOW HAS AN ACTUAL MEASURED NUMBER AND IT IS NEGATIVE:
X = 0.7138, i.e. **−0.1464 ORDERS** VS LOCAL ADDITIVITY. THE PRE-REGISTERED
+0.05 GATE DID NOT FIRE ON ANY REFERENCE, SO THE LAST FORMAL VOID IN THE
STATIC BOUND STRUCTURE IS PHYSICS-CLOSED, NOT MERELY COMPUTATIONALLY
INFEASIBLE.** First 3-D interlocking SCUFF-EM rows in the repo. Geometry: a
nanoscale comb (Λ_x = 2.8 nm, tooth w = 0.7 nm, depth h = 2.8 nm, sidewall gap
s = tip gap g_t = 0.7 nm, half-period offset ⇒ interpenetration d_ov = 2.1 nm
= 3s, so **no separating plane exists** — genuinely inside the void), Ir, M-03
protocol verbatim (2D lattice, CC-9, GL-10 ξ on [0, 6/gap], panel = gap/2,
`MATERIAL_BLOCKS['Ir']` untouched). Rows (E/A per footprint, 5.1 h container total): flat Ir 0.7 nm
−1.839667e−02 · comb −2.647917e−02 (13 199 s, 192 panels/576 unknowns) ·
coarse-mesh pair −2.716032e−02 / −4.153330e−02 · flat PEC −1.368375e+00.
**Three references, all below the gate: bulk-additive −0.1464; translucency-
corrected (= Q-34's `X_beyond`) −0.0784; the record's volumetric currency
−0.2455.** To clear the gate the comb needed X ≥ 1.122 and delivered 0.714 —
it would have to be **57 % stronger**. **Q-34's granted allowance is measured
wrong in the unfavourable direction**: it granted X_beyond = 1.15 (+0.061
orders); like-for-like measured 0.835 (−0.078), over-generous by 0.139 orders.
**Mechanism, decomposed — geometric suppression, and cancellation is excluded
on principle** (at imaginary frequency every round-trip eigenvalue is real in
[0,1), so every facing pair contributes a non-positive log; a geometry can
fail to *collect* additivity but cannot cancel against it). Channel 1,
**−0.0681 orders (46.5 %), is not topology at all**: deep in the interlock the
structure along x reads Ir(0.7)|vac(0.7)|Ir(0.7)|… — **the N8 planar
multilayer rotated 90°** — so a sidewall pair is worth φ_slot = 0.8050 of a
bulk pair, and granting bulk opacity to 0.7 nm walls was Q-34 §3.2's "strict
gift". Channel 2, **−0.0784 orders (53.5 %), is the topology-specific part**:
every facing patch is 1–3 gap widths wide, and the leading PFA correction for
a patch of extent L at gap s is negative O(s/L) — **the only new thing
interdigitation brings at this scale is edges, and edges cost energy**. Since
X → 1 from below as features grow (PFA limit) and X < 1 when they are
comparable to s, the family's supremum is 1 — no parameter choice reaches
1.122. **The DEPTH axis is measured, not argued**: a half-height comb
(d_ov = 0.7 nm, −2.255021e−02) plus the deep one gives a *marginal*
deep-sidewall efficiency of **0.8985** of its own film-corrected additive
value, and the whole-structure factor climbs toward it with depth
(0.8714 → 0.8870) — so **d_ov → ∞ saturates at ≈0.90, still 0.22 orders short
of the gate; deeper teeth converge below one.** (Depth trend is coarse-mesh
only; the fine mesh runs 5.9 % lower — 0.8349 vs 0.8870 — so ≈0.90 is the
OPTIMISTIC end and the fine-mesh asymptote is ≈0.85. Stated, not hidden.) |E| is monotone in depth
(−0.0226 → −0.0415), the empirical companion to the no-cancellation argument.
w/s, offset fraction and tip-gap ratio were NOT scanned (the sweep branch was
gated on a gain). **Q-34's stereology is confirmed by measurement, channel by channel**:
per unit facing area the comb WINS +5.7 % (its 0.7 nm teeth are less
translucent than the record's optimal t\* = 0.52 nm film) and loses **46 %**
on packing (Σ 0.4405 vs 0.8195 nm⁻¹) — "interlocking walls are lateral
features, films are vertical ones", now with numbers. **Tractability
(deliverable 1): the brief's nominal 1 µm-period cell is impossible, not
merely expensive** — 3.27e7 panels, 9.8e7 unknowns, **154 PB** dense matrix
(7.8 orders past the box) and ~8e8 years of LU; even the y-invariant reduction
needs 108 GB and 175 days. Ruled (judgment call, logged): the nanoscale comb
is the *honest* test, because at Λ/s = 1429 non-additivity is confined to
~7e−4 of the facing area — the brief's scale is a null by construction, while
at Λ = 4s every point is within ~1.5 gaps of a corner. **Side finding for
Q-67, unfavourable to the easy story: SCUFF's DIELECTRIC path at 0.7 nm is not
mesh-converged** — flat Ir moves −32 % under one mesh halving (−2.716e−02 at
panel = gap → −1.840e−02 at gap/2), *away* from TMM, while **PEC** at the same
mesh is +8.3 % of the *exact* answer (M-03 square cell +2.7 %). So the
machinery is sound at the few-percent level and the M-03 Ir miss (0.6185) is
specific to the two-current REGIONS path; Q-67 should not read it as evidence
about Lifshitz yet. **[SUPERSEDED 2026-08-29 by the Q-67 block at the top of
this file: the −32 % is the mesh converging onto the correct answer of the
as-configured GL-10 ξ-rule (Ir factor 0.6292), not a two-current-path defect.
Charge the quadrature and both fine-mesh rows agree to −1.7 %/+5.3 %.]** Pre-registered G1 (±5 % vs M-03's square-cell flat)
**MISSED at +7.1 %** — recorded, not re-banded; the PEC control shows it is a
unit-cell-shape systematic of the same sign/size that cancels in the ratio.
Mesh drift on the verdict observable X is **6.2 %** against a 0.196-order
margin. F3 held: the comb sits **2.01 orders below the same-machinery PEC
flat pair** per unit facing area (pin P14), and every correction found —
G1 miss, translucency, edge deficit, packing — went AGAINST the hypothesis.
Script `scripts/t1_q66_interdigitated.py --check` = 22 pins PASS (~30 s,
no Docker); artifact `data/artifacts/q66/interdigitated.json`; geometry
`data/artifacts/q66/geo/`; report
`data/research/agent_reports/theorist/2026-09-15-q66-interdigitated-casimir.md`
(brief-specified filename; work done 2026-08-29). A PEC comb control was
implemented and dry-run-validated but **deliberately not run** (~2.7 h for
confirmation that cannot change the verdict). 12.64 / 15.24 UNTOUCHED — this
removes the last reason to think the floor could be beaten by rearranging
matter rather than by changing its optics.

**P1 TEST 2 DONE (2026-08-29, CPU-only, no Docker, Opus agent) — THE
PRE-REGISTERED CLOSURE VERDICT FIRES, ON BOTH DISJUNCTS INDEPENDENTLY, FOR ALL
SIX ON-DISK METRIC FAMILIES: EVERY FAMILY SITS +40.4 TO +45.8 ORDERS ABOVE ITS
FORD–ROMAN CEILING AT ITS OWN τ AND +17.0 TO +19.3 ORDERS ABOVE THE N8 SUPPLY
FLOOR. NO SUPPLY-SIDE LEVER EXISTS; THE DYNAMIC PATH IS CLOSED.** Constants:
A = 3.717796e-62 J·s⁴/m³ (qi-analysis §1.2), v = 0.1c, u* = 1.4559003e7 J/m³.
Demand table (ρ_req J/m³ · τ₀ s · orders above ceiling at τ₀ · Γ_ρ vs u*):
lentz_smoothed champion 2.2105e40 · 1.414e-8 · 70.4 · **33.18**;
gen_alcubierre best 2.2010e39 · 1.400e-7 · 73.4 · 32.18; gen_alcubierre
util-opt 2.4451e39 · 1.400e-7 · 73.4 · 32.23; warp_shell_tov best 1.4628e39 ·
1.797e-7 · 73.6 · 32.00; warp_shell_poly eos-floor **(corrected)** 3.0619e41 ·
1.668e-7 · 75.8 · 34.32; const-density D3 **(corrected)** 1.5580e41 · 1.668e-7
· 75.5 · 34.03. Positive-energy soliton: **no on-disk data** (ρ_req = 0 not
representable as a ratio). Ceiling margins ±1 decade in τ shift only ±1.9
orders — the verdict is τ-robust. The least-demanding configuration anywhere
on disk (all 119 logged `t00_min` scanned) is 31.40 orders above u*, still
+16.4 over the bar. **Brief correction (load-bearing): 12.64 is NOT a
demand/supply ratio** — 12.6356 = log₁₀(700c²/u*), the supply floor's distance
below the SHIP target (verified vs the P1 N8-stack report, reproduced by gate
G3); the actual demand/supply ratios are Γ_ρ = 32.0–34.3. **Two frozen Q-18
ledger rows were wrong, both optimistic:** polytrope and const-D3 T₀₀ were
marked `[est]` on the premise "runs logged only NEC_min", but
`poly_gamma_rsf/tiebreak_ns33.json` and `compactness_sweep.json` DO log
`t00_min` — measured values move those rows **+2.706 and +2.184 orders upward
in demand**. Mechanism: |T₀₀|/|NEC| is not a family constant, it tracks
compactness (0.058→2.465 across the D3 sweep; 0.0135–6.01 repo-wide), and was
transferred from a diffuse shell onto two near-Buchdahl ones. New rule: **a
quantity used as a transfer constant must be shown constant on the axis it is
transferred along.** F3 held — every correction found went the unfavourable
way; the one saturation-looking number (static floor meets its ceiling at
cτ = 2.13 nm ≈ 3× the gap) is diagnosed in caveat L4 as structural coincidence
(FR bounds Minkowski-vacuum worldline samples, not a static Casimir ground
state), not a near-violation. Known limits: `gen_alcubierre best` has no file
backing (container-eval number, qi-analysis §1.4 only); Natário and
modified_time excluded for lack of a logged T₀₀ rather than given a
manufactured one. Script `scripts/t2_p1_test2_demand_ceiling.py --check` = 13
gates all PASS ~2 s (G2 reproduces the committed Q-18 ledger dev 0.00e+00; G4
pins five on-disk `t00_min` dev 0.00e+00); artifact
`data/artifacts/p1/demand_ceiling_test2.json`; report
`data/research/agent_reports/theorist/2026-09-10-p1-test2-demand-ceiling.md`.
Committed a33a2a1. 12.64/15.24 untouched.

**Q-62 FM-PROXIMITY HYPOTHESIS IS A CLEAN NULL (2026-08-29, CPU-only, no
Docker, Opus agent) — AN Ir/Fe BILAYER NEAR T_C IS −0.131 ORDERS AT 0.7 nm (A
26 % LOSS); THE PRE-REGISTERED +0.05 GATE DID NOT FIRE AND NO SCUFF-EM POINT
WAS DESIGNED.** The hypothesis loses three independent ways, and each is worth
keeping. **(1) The brief's own method is refused up front**: "estimate ε_eff
for Ir/Fe at T_C using published χ(T) and the Lorentz mixing rule" routes a
MAGNETIC susceptibility into an ELECTRIC permittivity — χ_mag lives in
μ = 1+χ_mag, Lorentz–Lorenz homogenises *dielectric* constituents, and the T_C
divergence of χ is a q→0, ω→0 phenomenon while the 0.7 nm integral has its
median at 7.58 eV (9–11 decades away). So the χ(T_C) story is ALREADY PRICED by
the frozen μ≠1 verdict. **μ re-anchored at 0.7 nm with two NEW results the
frozen 2026-08-03 report did not have: an FMR SUM-RULE bound (all FM spectral
weight sits below ω_M = γ·4πM_s = 60.2 GHz ⇒ μ(iξ)−1 ≤ (ω_M/ξ)² = 1.08e−09 at
ξ_med, 3.12e−12 at 141 eV — two orders tighter than the 5 nm number, and with
no fitted oscillator), and the CRITICAL-SLOWING-DOWN SIGN ARGUMENT (the high-ξ
tail invariant is F·ω₀², not F; near T_C χ~F diverges but ω₀ collapses at least
as fast, so APPROACHING T_C MAKES THE μ CHANNEL WEAKER — the χ×100-with-slowing
row is smaller than the plain FMR row).** The n=0 classical Matsubara term —
the ONLY full-strength μ(0) entry point, per **Banishev, Klimchitskaya,
Mostepanenko & Mohideen, PRL 110, 137401 (2013)** (the actual Ni-sphere/Ni-plate
Casimir experiment: *"As μ(iξ) can be large only at ξ < 10⁵−10⁹ Hz, its entire
contribution to the Lifshitz formula is through the zero Matsubara frequency";
"for all l ≥ 1 at T = 300 K, μ_l = 1"*) — carries **1.600e−04** of |E| at
0.7 nm/300 K, so turning its TE part fully on (more than μ(0)=∞ can do) is
**≤ +6.95e−05 orders**. **(2) THE GEOMETRY TAX NOBODY HAD PRICED — the largest
number in the report.** Any FM-proximity effect needs Fe at the GAP-FACING
surface, and at 0.7 nm the Casimir integral is a surface probe, so the
hypothesis necessarily replaces Ir with Fe where it matters. **New repo asset:
a screen-grade Fe ε(iξ)** (`data/materials/fe/`, identical recipe to the
committed W row: Ordal 1988 far-IR + Werner 2009 REELS + Henke; f-sum
n_eff = 25.51 vs Z = 26 = **0.981**, BETTER closure than Ir's 0.87; independent
Johnson & Christy 1974 cross-check median ratio **0.948**). Flat pairs at
s = 0.700 nm: **Ir|Ir 2.7775e−02 J/m² (2.20 % of PEC) vs Fe|Fe 2.0093e−02
(1.59 %) = −0.1406 orders** (−0.1404 like-for-like, both screen-grade — the
penalty is physics, not model mismatch). **The Fe(t)-on-Ir bilayer scan is
MONOTONE DECREASING (t = 0.1/0.5/1/5 nm → −0.0148/−0.0449/−0.0583/−0.0713), so
the OPTIMAL Fe THICKNESS IS ZERO** — subtask 3's "optimize the Fe thickness"
answers *remove the Fe*, and even 0.1 nm costs 30 % of the whole gate budget.
Fe's f-sum is better than Ir's and it still loses because **Ir's 5d/4f strength
sits in 10–35 eV where sensitivity peaks (S = 0.352) while Fe's 3d weight sits
at 0–8 eV (S = 0.114)** — where the strength is beats how much there is.
**(3) NEW SECOND-MOMENT THEOREM, and it is transferable.** ε(iξ)−1 =
(2/π)[M₀/ξ² − M₂/ξ⁴ + …] and the f-sum rule FIXES M₀, so any *redistribution*
of spectral weight over a width a well below ξ moves ε(iξ) only at relative
order (a/ξ)² — **1.7 % at a = 1 eV, ξ_med = 7.58 eV**. Consequence: a **FULL
2 eV Stoner collapse buys +0.00081 orders** (4 eV, i.e. 2× the real splitting,
buys +0.00205), computed with an exactly f-sum-conserving KERNEL form (gate G8
deviation **0.00e+00**; gate G9 second-moment law measured/predicted 0.9824).
**This is the SAME (ω₀/ξ)² structure that killed the μ channel, now appearing
on the ELECTRIC side: the 0.7 nm Casimir integral is a MOMENT probe and magnetic
ordering conserves exactly the moment it would need to move.** Legitimate
T_C-adjacent electric effects, all priced: **C1 spin-disorder (de Gennes–Friedel)
resistivity γ×10 → −0.01221 orders (WRONG SIGN — the one mechanism that genuinely
peaks at T_C hurts); C2 exchange-splitting redistribution +0.0008; C3 the measured
T_C optical anomaly (Ni 1.96 eV, Appl. Surf. Sci. 389, 1114 (2016); Ni(100)
1.5 eV FM-only peak, JVST A 40, 033202 (2022) — both OpenAlex `closed`, checked)
modelled ~5× larger than reported and NON-conservingly → +0.00934, the best
defensible row in the report.** **TEMPERATURE DEPENDENCE IS INVERTED**: any
magnetic contribution to the DIAGONAL ε_xx is even in M (the linear term is the
off-diagonal MOKE response, absent from an unmagnetised Lifshitz calculation), so
Δε_xx ∝ M(T)² ∝ (1−T/T_C)^{0.73} → fraction of the T=0 effect is 0.186 / 0.035 /
0.0065 at 1−T/T_C = 0.1 / 0.01 / 0.001. **Operating near T_C monotonically
DESTROYS the only electric handle; the maximum is at T = 0, where it is still
−0.13.** And **Fe does not undergo the transition the hypothesis needs**:
Pickel, Schmidt, Weinelt & Donath, **PRL 104, 237204 (2010)** — the Fe exchange
splitting *persists to 1.2 T_C* and *"the spin-integrated linewidth shows no
signature of the magnetic phase transition"* (spin-integrated is exactly what
ε_xx sees; also Kisker et al., PRL 52, 2285 (1984)). **SCOREBOARD: μ +0.000335,
n=0 μ(0) bound +0.000069, ε-channel (defensible) +0.009343, Fe-for-Ir swap
−0.140607, best bilayer +0.000000 ⇒ MOST GENEROUS TOTAL −0.130860; with an
explicitly f-sum-VIOLATING C4 bracket (uniform ε₂×1.25 over 1–10 eV, +0.0319)
still −0.108279.** Requirement in its own currency: clearing the gate from ε
alone needs a **uniform +57.6 % lift of (ε−1) at every frequency** (+15.1 %
ignoring the swap) against the ~+1.2 % the best defensible T_C row is worth —
short by 1.5–2 orders. **BUG CAUGHT BY A PRE-REGISTERED GATE (recorded): the
first C2 implementation resampled ε₂(ω±Δ/2) on the grid, which for a Drude metal
drags the ε₂~ω⁻³ far-IR divergence into the window — f-sum inflated ×2.67 and C2
reported +0.19 orders, i.e. IT WOULD HAVE FIRED THE GATE ON AN ARTEFACT. G8/G9
were added and the number fell by ×240. The bug's direction was FAVOURABLE to
the hypothesis — which is the entire reason pre-registered gates exist. LESSON:
a perturbation claiming to model a redistribution must be tested against the
conservation law it claims to respect, IN THE CODE, not the prose** (same species
as P1's "a caveat not propagated into the headline is still a bug" and P2's "a
documented trap that still catches the next person is a missing guard").
**RECOMMENDATION: close Q-62 as a null, no container time on ferromagnets.** The
transferable rule for the next "exotic material state" proposal: under the f-sum
rule, changing the electronic structure at a scale W well below ξ_med buys at
most ~(W/ξ_med)² of the affected band — **check this first, exactly as √3/2 is
now the first check on the next "better tensor match"** (P1). Script
`scripts/t1_q62_fm_proximity.py` (**11 gates all PASS**: G0 interpolant/direct-KK,
G1 f-sum, G2 high-ξ limit, G3 two branch seams, G4 independent Fe spine, G5
E_md(μ=1) vs `lifshitz_ref` 0.0006 %, **G6 Proposition M1 / F3 CI gate max
|E|/|E_PEC| = 0.0220**, G7 bilayer t→0 reduction 0.0e+00, G8, G9; `--validate`
~40 s, `--all --json` ~4 min); artifact `data/artifacts/q62/fm_proximity.json`;
report `data/research/agent_reports/theorist/2026-08-29-q62-fm-proximity-hypothesis.md`;
commit `ec0aefb`. Fast suite **294 passed, 25 deselected**. **The frozen μ≠1
verdict is STRENGTHENED, not amended; `scripts/t1_material_screen.py` is
UNMODIFIED (Fe is injected at runtime, so the frozen Q-2 screen verdict map is
untouched); Central 12.64 / buildable 15.24 UNTOUCHED; no frozen doc edited.
F1–F4 clean** (F1: static T=0/300 K interaction energies only, T_C is a material
parameter never an energy source; F2: mirror-symmetric pairs throughout so Boyer
repulsion is excluded by construction; **F3: no QI computed and none claimed —
M1 is enforced as gate G6**; F4: no timeline). Diary
`2026-08-29-q62-fm-proximity` (`diary/_index.md` dirty/owned elsewhere — line
appended to the working tree, not staged).

**S1-B SUCCESS THRESHOLDS PRE-REGISTERED (2026-08-28, CPU-only, no Docker,
Opus agent, VC command 2026-08-28T16:22Z) — DEMAND-TO-SUPPLY AT EVERY S1-B
V_min POINT IS ~31 ORDERS; THE LITERATURE FALSIFIER IS CLEAN; AND THE VdB
POCKET IS GEOMETRICALLY INFEASIBLE AT THE Ns=33 REFERENCE GRID.**
Normalization extracted, not guessed: 12.64 = log10(700·c²/u*) with
u* = 1.4559003e7 J/m³ (N8 certified supply density; buildable
u_b = 3.6144e4 → 15.2407); ledger convention Γ_ρ = log10(ρ_demand/u*)
reproduces STATE's 1.3638e40 → 32.972. Demand law
|E⁻| = (1/9)(c⁴/G)v²R²/Δ validated on two logged anchors (gen_alc total
ratio 0.977, peak-density 0.805). **Γ_ρ at V_min {30,100,300,1000 m³} =
{31.69, 31.35, 31.28, 31.49}** (admissible-Δ envelope 30.62–31.72; +2.605
vs buildable u_b; QI violation ~72.7–73.1 orders reported, expected).
Supplying the V_min=100 baseline from certified N8 stack needs 5.3e34 m³ =
4.9e13 Earth volumes. **Falsifier (2) CLEAN, no escalate**: Krasnikov's
real paper is gr-qc/0207057 (PRD 67 104013; the design doc's 9909078 is a
wrong-paper citation) and gives 1.1e-6 kg, not kg-scale — 106.61 orders in
the governing density currency (his exotic layer IS Planck-density,
ρ/ρ_Pl = 1.28); the "3.83 orders" reading is a free-V_device denominator
artifact. VdB 1999 ≥ 64.57; literature best remains 28.72. **Structural
result: exact λ-scaling (totals ∝ λ, densities ∝ λ⁻²) means one order of
total-energy reduction costs TWO orders of demand density — the
shrink-the-exterior family moves the binding number the wrong way at
2:1.** Pre-registered thresholds: SUCCESS S-1 paired lever L ≤ 0.25 at
≥1 V_min, S-2 slope break ≤ −0.15 with CI excluding 0, S-3 P2/F7 ≤ 10 %,
S-4 mission-relevant Γ_ρ < 15.00 (prob ≈ 0); NULL N-1a amp_v* < 0.45 in
≥3/4, N-1b L > 0.25 everywhere, **N-1c NEW confound guard: R_min = 11·dx
= 10.31 m at Ns=33 exceeds the family's own R_v ≤ 10.0 m, so an
amp_v → 0 collapse at Ns=33 is CONFOUNDED and only counts as a null at
Ns ≥ 51 — this changes how S1-B must be run**, N-2 no break, N-4 < 3/8
ladder survivors. Decision boundary: Branch A (<15) freeze + 24 h
F3-class escalation with four named clearances; Branch B (≥15, expected)
method+bound, S1-D chart, fallbacks in order. **Kill date 2026-09-12**
(container 09-05, backstop 09-16, M-04 09-30). Verify-briefs corrections
(§0b): Krasnikov ID, "kg-scale", "≤9 h" is the slice (campaign 28–48 h
per frozen Q-29), the N-1c infeasibility. Report
`data/research/agent_reports/coordinator/2026-08-29-s1b-success-thresholds.md`;
commit 5cb11c3. **Central 12.64 / buildable 15.24 UNTOUCHED; F1–F4 clean
(F3: QI ~70-order violation reported as expected, no compliance claim).**
Diary `2026-08-28-s1b-success-thresholds` (`diary/_index.md` dirty/owned
elsewhere — line added to working tree, not staged).

**P1 N8-STACK T_μν DONE (2026-08-29, CPU-only, no Docker, Opus agent) — THE
STACK IS CLOSER TO THE ALCUBIERRE DEMAND THAN THE FLAT Ir PAIR, BUT BY +0.0027
IN COSINE, NOT THE +0.0365 P1 IMPLIED: 93 % OF THE PUBLISHED IMPROVEMENT WAS
THE PER-CELL CONVENTION. AND A NEW CLOSED-FORM CEILING SAYS THE SHAPE AXIS IS
SATURATED.** Extraction half is a REPRODUCTION (P1 Test 1 committed every
component at `30cab5e`): `t1_p1_tmunu_eos.py --check` re-derives the Q-18 rows
to dev 0.00e+00 and 11 gate groups PASS. **N8 stack, record path (SRM + worst
tunneling), s = 0.700 nm, t\* = 0.5200 nm, period 1.220 nm — gap-attributed
ρ = −2.5374e7, p_∥ = +1.1784e7, p_z = −4.8942e7 J/m³, η = p_z/ρ = 1.9288,
w_∥ = −0.4644, ρ+p_z = −7.4316e7, ρ+p_∥ = −1.3590e7, trace 0.00e+00; per cell
ρ = −1.4559e7 (= −u\*, the 12.636-order floor), p_∥ = +6.7612e6, p_z unchanged
−4.8942e7, ρ+p_z = −6.3501e7, ρ+p_∥ = −7.7978e6.** Flat Ir pair baseline at the
same gap: **ρ = −3.9679e7, p_∥ = +2.0806e7, p_z = −8.1290e7, η = 2.0487,
w_∥ = −0.5244, ρ+p_z = −1.2097e8, ρ+p_∥ = −1.8873e7.** So the stack is
**shallower in every component** (ρ ×0.64, |p_z| ×0.60) and **softer in
anisotropy** (η 2.05 → 1.93). p_∥ and p_z have OPPOSITE SIGNS in every row and
that is forced, not incidental: tracelessness with ρ < 0 and p_z < 0 REQUIRES
p_∥ > 0 — tension along the plate normal, compression in-plane, which is the
opposite arrangement to the wall. **VERIFY-BRIEFS FINDING (the main
correction): P1 §4.1's shape table quoted the flat pair GAP-ATTRIBUTED against
the N8 stack PER CELL** — conventions that differ by s/(s+t) = 0.5738 applied
to ρ but NOT to p_z. P1 flagged the η consequence as caveat C2 ("w_z,cell > 3
is a convention artefact") **but the shape-overlap headline inherits the same
artefact and was not flagged.** Matched (gap-attributed both sides, thin wall):
**flat pair 0.859888 → +stacking (N8 local) 0.851010 (−0.008878, stacking
HURTS) → +SRM & tunneling (N8 RECORD) 0.862544 (+0.011534, tunneling HELPS) =
NET PHYSICS +0.002656; the per-cell convention then adds +0.033832, so the
published +0.036488 is 93 % CONVENTION, 7 % PHYSICS.** **VERDICT: CLOSER —
sign-robust across all three walls (+0.002656 thin, +0.003145 champion-scale,
+0.003004 gen_alc), magnitude negligible (30.70° → 30.40°, residual 51.0 % →
50.6 %), and the mechanism is N3b TUNNELING, NOT STACKING — if the tunneling
model ever weakens, the verdict flips sign.** **NEW CLOSED-FORM RESULT: a
vacuum-gap Casimir tensor is traceless, which with ρ < 0 forces
w_∥ = (1−η)/2 — a ONE-PARAMETER family. Against the ideal thin wall
(−1, 3, 1, −1) the inner product is 1 + 3η + w_∥(1) + w_∥(−1) and w_∥ CANCELS
IDENTICALLY (the wall's two non-dominant stresses are +1 and −1 while the
Casimir in-plane pressure is isotropic, so p_∥ costs norm and buys no
alignment). Maximising: η\* = 5/3, w_∥\* = −1/3, cos θ_max = √3/2 =
0.8660254 EXACTLY, θ = 30.00°, least-squares residual floor EXACTLY 1/2.** So
**no vacuum-gap Casimir configuration of any material, gap or geometry can ever
remove more than HALF of an idealised thin Alcubierre wall** — and the N8
record cell is already at **99.66 % of that ceiling** (flat pair 99.35 %,
N8 local 98.32 %). **THE SHAPE AXIS IS SATURATED: total remaining prize is
0.34 % of a cosine against a 32.27-order magnitude gap; any future proposal
justified as "better tensor match" should be checked against √3/2 first.** Two
corollaries: **(i) η = 3 is NOT the target, η = 5/3 is — ideal PEC reaches only
cos 0.8326, WORSE than every real dispersive row here; the textbook-perfect
mirror is the worst-shaped one, and real metals at sub-nm gaps sit at
η ≈ 1.9–2.4 nearer the optimum by accident.** **(ii) MOMENTUM BINDS, NOT
TRACE — against the realistic gen_alc wall the traceless ceiling collapses to
cos 0.400653 (residual floor 91.6 %) WITH momentum vs 0.818816 without, and the
record cell reaches 97.43 % of that; so P1's O3 is the operative obstruction
once the wall is not idealised, not O1.** **F3 SELF-DIAGNOSIS: the per-cell rows
come out at 103.56 % / 102.41 % of cos_max — a traceless source cannot exceed
√3/2, so anything that does has borrowed trace from the bookkeeping. Confirmed:
per-cell trace/ρ = +1.4328 (record) / +1.7614 (local) instead of 0, and since
the wall WANTS trace 2ρ a fake positive trace looks exactly like the missing
ingredient. It is not the films' trace either — Ir rest energy diluted over the
cell is 8.65e20 J/m³ = 13.77 orders above |ρ_cell| (gate N2b), i.e. the real
matter would swamp the budget with the wrong sign. The per-cell trace matches
NEITHER the vacuum (0) NOR the matter (10^13.8) and must not be quoted as a
shape gain.** No P1 conclusion is overturned: all three obstructions, the
32.27-order gap and the "not orthogonal but capped" verdict stand — one
comparative number is resized and attributed, and a provable bound is added.
Known limits carried forward from P1 verbatim: ρ̄ = E/s is an ATTRIBUTION not a
local density (C1); overlaps are single-point UPPER BOUNDS at the wall's
peak-|ρ| point where f″ = 0 (C3); the ceiling's constants are
Alcubierre-specific though its structure recurs whenever w₂ + w₃ ≈ 0 (C4); the
demand side is a classical Einstein-tensor source, not a quantum expectation
value (C5). Script `scripts/t1_p1_n8_shape.py` (`--check` 6 gate groups PASS
~25 s: N1 upstream pins, N2 tracelessness 0.00e+00 on every gap row, N2b the
13.77-order matter check, N3 the manifold to 1.1e−16, N4 the ceiling
[η\* 6.6e−6, cos √3/2 to 7.5e−12, floor 1/2 to 2.2e−11, closed form 1.3e−16],
N5 numeric σR = 1000 convergence 5.8e−4, N6 F3 direction gates incl. every
traceless row ≤ ceiling and record/local |E_add| = 0.9131 ≤ 1; `--all --json`
~30 s); artifact `data/artifacts/p1/tmunu_n8_shape.json` (**NEW path — the
committed `tmunu_eos.json` verified byte-unchanged; the Q-39 argparse trap did
NOT fire**); report `data/research/agent_reports/theorist/
2026-08-29-p1-t_mu_nu-n8-stack.md` (brief-specified filename). Fast suite
**109 passed, 3 deselected**. **Central 12.64 / buildable 15.24 UNTOUCHED; no
frozen doc edited; the demand ledger restated as-is. F1–F4 clean** (static
T = 0 supply; the ceiling is an upper BOUND on a geometric shape match and
supplies no energy; the momentum result is a NEGATIVE, not thrust; no QI claim
attaches — one would be a bug, never a result; F3 exercised as designed gates
N6/N2b). **LESSON: a caveat that is written down but not propagated into the
headline number is still a bug** — same species as P2's "a documented trap that
still catches the next person is a missing guard". The guard here is gate N6.
Diary `2026-08-29-p1-tmunu-n8-stack` (`diary/_index.md` dirty/owned elsewhere —
line added to the working tree, not staged).

**P2 d-PARAMETER FLOOR INTEGRATION DONE (2026-08-29, CPU-only, no Docker) —
THE RIGID ±0.1 nm REFLECTION-PLANE PROXY IS RETIRED. BOTH FALSIFIERS PASS, NO
ESCALATION. Central 12.6356 UNCHANGED; the band TIGHTENS ×2.17, from
12.3745–12.9874 (±0.3064) to 12.5038–12.7861 (±0.1411).**
`scripts/t1_floor_volumetric.py` now charges the reflection-plane systematic
from the per-ξ Ir d⊥(iξ) curves of P2/Q-39 instead of a material-blind ±1 Å
guess. Currency: the per-surface **equivalent rigid shift** δ_eq(model, s), the
energy-matched exact reduction of the per-ξ curve on the flat Ir pair
(`equiv_rigid_shift` on `E_flat_dpar`), computed **live** and pinned
**bit-for-bit (0.0e+00 nm)** against `data/artifacts/q39/ir_dperp_per_xi.json`
(pin P12). Default `--rp-mode dparam`; the legacy proxy survives as
`--rp-mode rigid`; new `--dparam` pathway → `data/artifacts/p2-dparam/
floor_dparam.json`. **Record path re-run bit-exactly first**: s = 0.7,
t\* = 0.5202843 nm, SRM δ = +0.0031266, worst variant `cond_mid/au_anchor`,
**u\* = 1.4559003e7 J/m³ = 12.6356 orders**. Per-model plane locations
(ABSOLUTE reading, δ_eq REPLACES the SRM shift): **M4 SRM-tab-ε +0.003385 nm →
12.6364 (+0.0008); M2 LRA+ε_b,Ir +0.027763 → 12.7146 (+0.0790); M1 LRA
+0.028748 → 12.7179; M3 HDM-native +0.045737 → 12.7753 (+0.1397); M5 PZ
unscreened −0.042091 → 12.5052 (−0.1304, SPILL-OUT = SIGN RISK).**
**THE NEW CONTENT IS A SIGN, WHICH THE PROXY COULD NOT GIVE: all four screened
models put the plane further INTO the metal, so the floor is 0.079–0.140 orders
DEEPER (worse) than the record — one-sided, small, quantified.** And the
uncomfortable corollary: M4 (an explicit LOWER bound) lands on
`srm_shift_nm(0.7)` to **+8.3 %**, which (a) proves nothing is double-counted —
the record already charges the M4 row, so δ_eq replaces rather than augments —
and (b) means **the floor of record has been sitting on the most optimistic
member of the d-parameter family.** t\* re-optimised at the shifted plane
drifts 0.5203 → 0.5934 (M2) / 0.6490 nm (M3) but recovers only 0.0024/0.0077
orders, so the band is not a stale-t artefact (side note: that is 2.68–2.93 ML,
still under the 3 ML continuity floor — buildable 15.24 unaffected). Other
record points, same run: **a_buildable 15.2407 ±0.0457 → ±0.0230 (×1.99);
b_litho 14.2786 ±0.1068 → ±0.0518 (×2.06)** — centrals untouched, tightening
grows as the gap shrinks. **FALSIFIERS: (F-1) central move 0.0000 orders in the
band convention / +0.0790 in the signed convention vs a ±0.2 bar → PASS under
every reading. (F-2) band full width 0.2823 vs a 0.8 bar → PASS; the band
NARROWED (rigid was 0.6129). (F-3 flag) the brief's ±0.11 gate FIRES in an
ORDERS reading (±0.1411 > 0.11) and is CLEAR in the shift currency the palette
is actually stated in (max|δ_eq| = 0.04574 nm < Q-39's Ir bound 0.08423 <
the old 0.1 — pin P14): NOTHING WIDENED, every material-aware displacement is
smaller than the number it replaces, and the row that trips the orders reading
is M3, the NO-FREE-AMPLITUDE model. Flag raised, not softened.** The genuine
sign risk is **M5** (unscreened Persson–Zaremba jellium, r_s = 3.02 = exactly
Ir's fitted conduction gas): the only |E|-INCREASING row, contradicted by every
screened estimate and both published Ag facets, carried as a band edge and
**never as headroom** (pin P13). **Two accounting bugs found and fixed:**
(1) the old band minimised tunneling over the 3 variants at the **film** γ_t
only while `u_of` takes the full 3×3 maximin — a 5.5 % inconsistency, so the
band's shift-zero point did not equal u\*; `u_at_shift` now uses the full
maximin and **pin P11 asserts `u_at_shift(δ_SRM) == u_of(srm=True)` to dev
0.00e+00**, i.e. the band is provably the record model at a different plane;
(2) **the Q-39 argparse trap fired again** — a bare `--json` with
`const=<committed N8 path>` clobbered `data/artifacts/n8/
t1_floor_volumetric.json` from the `--dparam` pathway; caught by `git status`
within one command, restored by `git checkout`, and now blocked structurally
(sentinel const resolved per pathway **+ a hard rc-2 refusal** to write the N8
artifact from a pathway that did not recompute it). Backward compatibility: the
legacy `reflection_plane_band` key is byte-unchanged, the material-aware block
is a new `reflection_plane` key, and **the N8 artifact is verified untouched.**
Verify-briefs: **there is no "±0.11" anywhere in the frozen record** — the
neighbours are ±0.1 nm (N8 §7.2 proxy), 0.08423 nm (Q-39 Ir at 1 Å), ±0.15 nm
(Q-39's material-specific-bounds trigger), ±0.307/±0.253 orders (the report's
half-widths); both readings evaluated rather than picking the flattering one.
Also: **two rigid ±0.1 nm conventions were live in the repo** — `record()`'s
absolute/film-γ one (12.3676–12.9750 at full maximin, 12.2519–12.9713 at film-γ)
and P2's `n8_regression` centred/full-maximin one (12.3745–12.9874, the
published row) — every new band uses the centred convention so the comparison
is apples-to-apples. Known limits on record: the flat-pair → stack transfer of
δ_eq is an assumption (the same one N3 already makes, bounded at 0.96 % by pin
P10); a genuinely per-interface d-parameter Fresnel BC inside the Airy
recursion was NOT implemented and is the obvious next tightening; the Ir
amplitude is still unmeasured (M1/M2 carry z0 = −1 Å; M3/M4/M5 disagree ×13,
which is why the ENVELOPE governs); d∥ = 0 throughout. Battery now **14 pins
PASS (~23 s)**; fast suite **109 passed, 3 deselected**. **Central 12.64 /
buildable 15.24 UNTOUCHED; no frozen doc edited; F1–F4 clean** (static T = 0
throughout, no sampling function, no QI claim — a QI violation would be a bug,
never a result; F3 exercised as designed gates P13/P14). Report
`data/research/agent_reports/theorist/2026-08-29-p2-dparam-integrated.md`;
artifact `data/artifacts/p2-dparam/floor_dparam.json`; commits 65223e1
(script + artifact), fc761d6 (report), e6f39e4 (diary). Diary
`2026-08-29-p2-dparam-floor-integration` (`diary/_index.md` dirty/owned
elsewhere — line added to the working tree, not staged; `TASK_QUEUE.md`
untouched, it carries other sessions' edits per the T1-26 precedent).

**P3a / Q-58 DONE (2026-08-29, CPU-only, no Docker, literature only) — NO NEW
MEASURED Ir ε₂ EXISTS IN 10–25 eV FOR 2024–2026. THE P3 WATCH STANDS AND
Q-58's ESCALATION FALSIFIER DOES NOT FIRE** (it is band-scoped, and no dataset
exists in the band to fire it). Three independent modalities converge on the
same empty set: **arXiv all-time** `abs:iridium AND abs:ellipsometry` = **0**,
`abs:iridium AND abs:"dielectric function"` = **0**, `all:iridium AND
all:"electron energy loss"` = **0**, `all:iridium AND all:"vacuum
ultraviolet"` = **0** (controls green: `abs:iridium` 293, `all:ellipsometry`
561, `all:iridium AND all:film` 25 — the zeros are real, not an AND artefact);
**OpenAlex 2024–26** ten boolean title+abstract queries capped at 3 conjuncts
per the frozen parser caveat, closure query `("optical constants" OR
"dielectric function") AND ("platinum group" OR iridium OR osmium OR rhenium)`
returns **9 papers in three years, one of which is an Ir measurement**; three
WebSearches; ADS **401** without a token (free token recommended for next
cycle). **Exactly two Ir optical measurements exist in the window and NEITHER
enters the band.** (1) **Saadeh, Sokolov, Störmer et al., Opt. Express 34(15),
28239–28292 (2026), DOI 10.1364/OE.595748 — OA GOLD CC-BY** (Unpaywall +
OpenAlex + Semantic Scholar; `opg.optica.org` serves a **Radware CAPTCHA at
HTTP 200** — a BOT WALL, a third access species beside the ACS login wall and
a real paywall): 43 nm Ir film on Si, measured 10/2024, angle-dependent
monochromatized-synchrotron reflectance + Bayesian inversion, **235 points over
5.0–35.0 nm = 35.424–247.968 eV**, and the **first Ir dataset ever published
with an uncertainty band** (3σ, median 1.67 % on ε₂ — Hass/Windt/Weaver have
none). (2) JJAP 2026 `10.35848/1347-4065/ae9dcd` (hybrid CC-BY-NC-ND),
RF-sputtered Ir SE, **0.80 eV** — the right sample class for RIG-Q31 but 1.2
orders below the band. **UNPLANNED BONUS — SECOND EXTERNAL VALIDATION OF THE
FLOOR'S Ir ε(iξ)** (after Q-57's Kim 2006): rebuilding spine A with the new
measured data replacing the **Windt-1988** branch over 35.4–248 eV (593/4000
grid points, same KK kernel and Drude tail) moves ε(iξ) by **at most
+0.096 %** anywhere on the imaginary axis — **+0.048 % at the 7.58 eV band
median, +0.095 % at ξ_c(5 nm), +0.093 % at the VC 141 eV point** — and the
shift is **UPWARD** (floor marginally deeper, bounded < 0.0005 orders since
d ln|E|/d ln ε < 1). **Median ε₂ ratio OCDB/Windt = 0.9856** (mean 1.0110);
the ±30–40 % local excursions are a **sampling artefact, not a discrepancy** —
Windt contributes **8 tabulated points** between 35.4 and 248 eV against
OCDB's 235, so log-log interpolation across Ir's N₆,₇ edge region smears
exactly the "previously unresolved fine-structure" the paper claims to
resolve. **12.636 UNCHANGED at the 4th decimal; no re-pricing warranted and
none claimed.** refractiveindex.info Ir shelf enumerated via the GitHub
contents API: **6 upstream entries (Hass-300C, Hass-40C, Roberts,
Schmitt-ALD, Schmitt-MS, Windt), 6 in the repo — NOTHING MISSED, and there is
no Palik Ir entry.** Saadeh has not propagated to RII; it lives only in OCDB,
which is why the two-database check was required. **Prior action Z2 CLOSED**:
the PyPI `ocdb` 0.2.1 sdist (2026-01-26) ships **no** `Ir.txt`, but the
website does — and the **prior audit's inferred "≈50–155 eV" for Saadeh's Ir
is SUPERSEDED by the measured 35.42–247.97 eV** (the peer-proxy method was
sound, the conclusion "above the band" holds, but Ir is the WIDEST entry in
OCDB, not a typical one). Arm B **pre-registered** for whoever ever gets a
10–25 eV measurement: falsified if ε(iξ) at the band median moves > **±10 %**
(the width the two spines already bracket via
`test_spine_b_within_band_at_xic`); escalate to Filip only past the 0.5-order
Q-34 bar, or past +0.3 orders upward. Execution recipe in §5.2 — note
`test_material_blocks_registration_pinned` pins the SCUFF `MATERIAL IRIDIUM`
block to the verbatim generator output, so any refit MUST be propagated to
`run_t1_sweep.MATERIAL_BLOCKS`; that tripwire is by design (2026-08-19 palette
ruling) and is what stops a silent ε change reaching the solver. Adjacent
find filed against **RIG-Q31-B**: *"Beyond the bulk: probing the EUV optical
constants of nanoscale amorphous silicon films"*, Opt. Express 33(25), 52978
(2025), DOI 10.1364/oe.578082, **gold CC-BY** — same DESY/PTB community,
**5–50 nm thickness series** with EUV-reflectometry-reconstructed optical
constants: a published worked example of the RIG-Q31-B protocol (does NOT
lower the sub-2 nm bar — 5 nm is still ~10× t\* — and is not Ir data).
Concrete new collaboration route that did not exist before this scan:
**extending the Saadeh consortium's own Ir measurement DOWN to 10–25 eV
(Elettra BEAR spans 3 eV–1.6 keV in one instrument) is a smaller ask than
commissioning a new one.** Verify-briefs correction: the dispatch pointed at
`scripts/t1_au_eps_ixi.py` for the Ir assumptions — the Ir model of record is
**`scripts/t1_ir_eps_ixi.py`** (spines A/B, `eps_ir_fit`, `XI_C`); `t1_kk_core`
was cited correctly. Method caveat added: **Crossref `query.bibliographic` is
a DOI-resolution tool, not a discovery tool** for this class (119k/194k
relevance-ranked candidates, zero Ir papers in either top-12) — its zeros must
not be reported as gaps. Standing repo flag restated, still open:
`scripts/t1_kk_core.py` and `scripts/t1_au_eps_ixi.py` remain **UNTRACKED**,
so `t1_ir_eps_ixi.py` and `foundry/tests/test_ir_dielectric.py` will not run
from a clean checkout (Q-52 flagged this 2026-08-28; Q-50 owner to commit).
New source table `data/materials/ir/ocdb-2026-ir.txt` (+ `_index.md` entry);
report `data/research/agent_reports/literature_miner/2026-08-29-p3a-ir-eps2-scan.md`
(brief-specified filename). Next P3a cycle **2026-11-29** or on any of five
named triggers (§8). **Central 12.64 / buildable 15.24 UNTOUCHED; no frozen
doc edited; no escalation. F1–F4 clean** (no solver runs; the only numeric
change is +0.096 % in ε(iξ), explicitly NOT claimed as headroom; static T = 0,
no QI claim). Queue Q-58 → DONE (queue edit left uncommitted — TASK_QUEUE.md
carries other sessions' edits, T1-26 precedent). Diary
`2026-08-29-p3a-ir-eps2-scan` (`diary/_index.md` dirty/owned elsewhere — line
added to the working tree, not staged).

**Q-57 DONE (2026-08-29, CPU-only, no Docker) — OXIDIC ULTRATHIN Ir PRICED
AND CLOSED: FALSIFIER NOT FIRED. Every oxidation fraction is one-sided DOWN,
the best row in a 26-row sweep is the 0 % baseline itself (+0.000 vs a
+0.100 gate), and film-ε does NOT re-open as a lever. Central 12.636
UNCHANGED; M-03 SCUFF does NOT need to model oxidation.** Ladder on the exact
record path `u_of(0.7, t, tun="worst", srm=True)`, Bruggeman mixing of the
record Ir ε(iξ) with MEASURED IrO₂, t\* re-optimized (it moves UP with a
weaker plate — 0.5203 → 0.5554 / 0.5787 / 0.5985 / 0.6206 nm — and recovers
≤ +0.004): **x = 0/30/50/70/100 % oxidic → u\* = 1.4559003e7 / 1.1143e7 /
9.6146e6 / 8.4753e6 / 7.2749e6 J/m³ = −0.000 / −0.116 / −0.180 / −0.235 /
−0.301 orders ⇒ gap 12.636 / 12.752 / 12.816 / 12.871 / 12.937.** THE
VERDICT IS STRUCTURAL, NOT NUMERICAL: (1) ε_IrO₂(iξ) < ε_Ir(iξ) POINTWISE on
10¹³–10¹⁹ rad/s for both the nominal oxide and a deliberately generous one
(Kim's IrO₂ + Ir's own 14.0/72.9 eV oscillators at full metallic strength) —
no crossover, since Ir's Drude (8.97 eV) dwarfs IrO₂'s (2.9 eV) and Ir's
sub-2 eV bound strength 42.6 dwarfs IrO₂'s 22.0; (2) every two-phase mixture
is bounded above by the Wiener parallel mean ≤ pure Ir, so NO
microstructure — isotropic, laminated, percolating, core–shell — can beat the
baseline (pins P3/P3b/P4); (3) **the only channel that could push UP is the
tunneling junction (an oxide barrier killing the N3b conductive short) and
its ENTIRE budget at s = 0.7 nm is +0.028 orders** (`tun=None`, bulk Ir,
u = 1.5532e7) — ≪ the +0.100 gate, and on an oxidized plate the combined row
is still −0.133. Footnote: rutile IrO₂ is a METAL (ρ 35–60 μΩ·cm), so a
crystalline interlayer would short the junction HARDER; +0.028 is the
best-case insulating-IrOₓ ceiling. Mixing-rule choice is not load-bearing:
the full Hashin–Shtrikman bracket at 50 % is 0.013 orders wide (MG metal-host
−0.172 / oxide-host −0.185); the absolute Wiener-parallel max is −0.091 at
50 % / −0.058 at 30 %; and the **physically-indicated LAYERED O–Ir–O geometry
(Wiener series = ε⊥) is WORSE than Bruggeman** (−0.153 / −0.213). Oxide-model
brackets: ħω_pD(IrO₂) 2–4 eV → ±0.015, ε_∞ placement 10–30 eV → ±0.054.
**Literature: Paul et al., ACS AMI 15, 22626 (2023), DOI
10.1021/acsami.2c22590 — OA GREEN CC-BY (Unpaywall + OpenAlex + Semantic
Scholar; ACS landing page is a LOGIN WALL, NOT a paywall), full text read
from author preprint arXiv:2212.08435.** The queue's "30–70 % oxidic" is a
fair sweep bracket but the MEASURED datum is a single point — "approximately
68 % metallic and 32 % oxidic" at ~0.9 nm ALD Ir, trending to "mainly O–Ir–O
bonded layers" below ~0.3 nm — and **Paul's oxidation is Al₂O₃-ALD-DRIVEN
(Ir–O–Al interfacial bonding, oxygen precursor on the film) whereas N8's
cell is Ir | VACUUM: the transfer to sputtered Ir is a HYPOTHESIS, not a
measurement.** P. Schmitt is a coauthor, so Paul 2023 and Q-36's Schmitt 2023
density anchor are the SAME group/tool — not statistically independent.
New measured ε entering the repo: **Kim et al. (Noh group),
arXiv:cond-mat/0607027 Table I** — sputtered IrO₂, reflectivity 3.7 meV–20 eV
+ KK + Drude–Lorentz, 7 oscillators + ε_∞ = 2.4; internal check
ε_∞ + Σ(ω_pj/ω_j)² = 31.1 vs their quoted 29 ± 5 ✓. **UNPLANNED BONUS — first
external validation of the floor's Ir ε(iξ): Kim's INDEPENDENTLY measured Ir
row agrees with the record `eps_ir` to max rel dev 0.15 over
10¹³–10¹⁹ rad/s** (pin P6) — through Q-36's transfer function that is
≲ 0.05 orders, i.e. a REDUCTION of an assumed uncertainty, not a new one.
LEDGER RULING (Q-31/Q-36 precedent, applied): the Q-57 oxidation band
**12.75–12.94** coincides with Q-36's ALD-density-analogue band 12.80–12.96
and sits below Q-31's ALD process-of-record 12.97–13.16. Under-dense Ir and
oxidised Ir are two DISTINCT MECHANISMS producing the SAME systematic ("film
ε is weaker than bulk") through the same shallow transfer function —
**not additive, charge one never both**; Q-36's −0.322 remains the governing
worst case. The positive content is ROBUSTNESS: two independent physical
channels (XRR density, XPS chemistry) converge on **≈ −0.30 ± 0.02 orders**
as the mechanism-independent worst-case film-ε debit. Q-36's standing flag is
unchanged and now harder to dismiss: SCUFF is fed the same bulk-Ir MATERIAL
block as the TMM reference, so **M-03 verifies the floor cell's NUMERICS, not
the bulk-ε assumption**, and this band rides on top of any M-03 verdict.
Metrology hook: Ir 4f metallic/oxidic XPS deconvolution on the RIG-Q31 PVD-Ir
sample set is standard, cheap, and closes caveat 1 — **add it to RIG-Q31 next
to the XRR density line.** Scope: Q-36 precedent, `eps_plate` override only
(SRM + junction stay bulk Ir). Known limits stated in the report: EMT is
formally OUT OF REGIME at 2.35 ML / 0.7 nm (Hövel 2010), which is why the
verdict rests on the microstructure-free Wiener bracket; amorphous IrOₓ (the
likelier native phase) is more insulating and would sit at or BELOW the
−0.30 row; monotonicity of u in ε is empirical (26/26 rows), not proven;
anisotropy is bracketed, not solved (no uniaxial Lifshitz kernel in
`lifshitz_twosided_gap`). F1–F4 clean; **F3 exercised as a DESIGNED gate**
(P3/P3b/P4/P8 all assert the oxidised plate gives a SMALLER |E|) — every
number is one-sided down, none of it is headroom. Script
`scripts/t1_ir_oxidation_floor.py` (`--check` 9 pins PASS ~60 s incl.
bit-close record reproduction u = 1.4559003e7 dev 1.8e-08; `--all` ~4 min);
artifact `data/artifacts/q57/oxidation_floor.json`; report
`data/research/agent_reports/theorist/2026-08-29-q57-ir-oxidation.md`.
Created the missing `data/research/agent_reports/theorist/_index.md` (folder
had 27 reports and no index). Queue Q-57 → DONE (queue edit left uncommitted —
TASK_QUEUE.md carries other sessions' Q-50/Q-51/Q-52…Q-56 edits, T1-26
precedent). Diary `2026-08-29-q57-ir-oxidation` (`diary/_index.md`
dirty/owned elsewhere, line added to the working tree, not staged).

**P2/Q-39 PER-ξ d_Ir(iξ) DONE (2026-08-29, CPU-only, no Docker) — THE ±1 Å
PALETTE ASSUMPTION IS CONSERVATIVE FOR IRIDIUM BY ×1.8–×25 AT EVERY ξ ON THE
FLOOR'S 1–35 eV SOURCE BAND, and for the first time that rests on a curve
computed from Ir's OWN tabulated ε(iξ) rather than a swept free amplitude.**
Energy-equivalent uniform amplitude at s = 0.7 nm (the apples-to-apples
comparator for the palette row): **HDM native −0.5526 Å (×1.81 inside),
LRA-jellium @1 Å −0.3467 (×2.88, = P2's row reproduced bit-exactly), LRA +
ε_b,Ir(iξ) −0.3348 (×2.99), SRM-on-tabulated-ε −0.0407 (×24.6)** vs the
palette's −1.0000 Å (δ_eq 0.0825 nm). **All spill-IN at every ξ from 1 to 35
eV** (d⊥ < 0 ⟹ repo shift > 0 ⟹ |E| DOWN ⟹ floor gets WORSE) — as are both
published Ag facets (−0.13 / −0.30 Å). Four results. **(1) Restoring Ir's real
interband background into the LRA is a NULL** — Mortensen 2021 **Eq. (16a)**
(the ε₊ ≠ 1 generalisation, continued to iξ in closed form here for the first
time in this repo) agrees with the repo's Eq. (12a) baseline to
**−6.9 %…+13.4 %** over the band (min at 8 eV = the band median 7.58 eV,
crossover ≈18.5 eV); algebraic near-cancellation of C⊥ = 1/[1+(ε_b−1)y²]
against (1+ε_b y²)/(1+y²). Pin R1: Eq. (16a)|ε_b=1,γ=0 ≡ `dperp_lra` to
**3.39e-17 nm** — extension of the convention, not a fork. **(2) d⊥(iξ) can be
EXTRACTED from the repo's own SRM machinery and it validates**: inverting the
P2 local-shift relation on `srm_r_coeffs` in the nonretarded window gives
**−0.0665 Å (1 eV) → −0.0124 Å (35 eV)**, and feeding that back through
`E_flat_dpar` reproduces `E_srm_ir(0.7)` to **0.15 %** with equivalent shift
0.003385 vs the record's `srm_shift_nm(0.7) = 0.003127` (+8.3 %) — pins
R3/R3b. So the nonlocal correction the floor already charges IS a d-parameter
effect, quantitatively, and it is tiny. Trap recorded: the literal k → 0 limit
gives **zero** (the SRM correction is O(k²) there); d⊥ lives in
ξ/c ≪ k ≪ q_s = ω_p/β = 1.27e10 m⁻¹. **(3) THIRD SIGHTING OF "IRIDIUM IS HARD
TO SHORT"** — with ε_b forced to 1 the same extraction gives −0.780 Å ≈ the
bare hydrodynamic −0.784 Å; Ir's ε_b(0) = 76 suppresses it **×11.8**. Same
mechanism as tunneling-verify (junction channel) and Q-51/Q-52 (overlayer
channel), now in the surface-response channel ⇒ **P2's dispersive tightening
is even more Ir-specific than Q-39 said; Au keeps far more of its response.**
**(4) The unscreened jellium row is the residual SIGN RISK, not headroom**:
Ir's fitted conduction gas is **r_s = 3.02**, exactly the row the
Persson–Zaremba constants (ζ = 0.8 Å, ξ_c = 0.3 Å at ħω_p = 9.07 eV) belong
to, and it is spill-OUT below its zero crossing at 24.2 eV (+30 % |E| at the
floor gap). Every SCREENED estimate contradicts it; it is carried visibly and
F3-graded, never as a lever. **FLOOR IMPLICATION (record path, worst-variant
tunneling recharged, u\* = 1.4559e7 = 12.6356 orders): reflection-plane
half-width = ±0.307 orders (rigid ±0.1 nm) → ±0.253 (palette const 1 Å) →
±0.089 (M1 LRA, which reproduces the committed P2 `floor_bracket`
BIT-FOR-BIT, 12.550–12.728) → ±0.086 (M2, ε_b-corrected) → ±0.010 (M4,
tabulated-ε).** Both material-informed rows sit INSIDE P2's — the P2
dispersive band is not optimistic. δ_eq is flat in gap (M1 0.0288 → 0.0353 nm
over 0.7 → 5 nm; M4 0.00338 → 0.00364), so **the reflection-plane systematic
very nearly CANCELS in every P2 sub-nm ratio — it is not what limits the
sub-0.7 axis; granularity still is** (P2's verdict unchanged). Band weight
measured independently: **1–35 eV carries 83.00 % of |E_flat,Ir(0.7 nm)|,
median ξ = 7.58 eV** (reproduces the standing 7.6 eV). **LITERATURE: no
Feibelman d-parameter exists for iridium or tungsten, or for ANY 5d metal —
re-confirmed on a fresh 2026 sweep** (2026 papers are formalism: Zolla
arXiv:2605.15716 curvature generalisation, JPCC 2024 Maxwell solver, Ye
arXiv:2406.01310; figshare 13772371 still HTTP 403 three ways — P2 §8 flag
stands). **TWO NEW USABLE-AT-iξ SOURCES the repo did not have:** (a)
**Zhang & Ding, PRL 134, 146901 (2025), SI Table S1** — KK-consistent
modified-Lorentz fits to d⊥(ω) for Ag(100)/Ag(111)/Na, continued in closed
form to `d⊥(iξ) = Σ_j (f_j + γ'_j ξ)/(ω_j² + ξ(ξ+γ_j))`, **the only published
d⊥(iξ) curves for real metals** (P2 cited this paper only for its C_σ
constants); (b) **Persson & Apell, PRB 27, 6058 (1983) / Persson & Zaremba,
PRB 30, 5669 (1984)** [erratum PRB 32, 6916 (1985); the arXiv:2008.07613
reference list misprints the volume as 40] — the universal low-ω form
d⊥(ω) ≃ ζ + i(ω/ω_p)ξ_c ⟹ d⊥(iξ) = ζ − ξ_c(ξ/ω_p). Also flagged for
RIG-Q31-B: **Shelden & Munday, arXiv:2601.10118 (2026)** reconstructs ε(ω)
over 7 decades from a single Casimir force curve — a published route to the
same ε the STEM-EELS ask exists to obtain. Script
`scripts/t1_q39_dparam_palette.py` (`--check` now **17 pins** Q0–Q9 unchanged
+ R1–R7 PASS ~19 s; new `--perxi --json` ~7 min); artifact
`data/artifacts/q39/ir_dperp_per_xi.json` (NEW — the committed
`d_parameter_palette.json` is byte-identical after a full `--all --json`
re-run, verified by `git status`); report
`data/research/agent_reports/theorist/2026-08-29-p2-ir-dparam.md`
(brief-specified filename). Fast suite 109 passed, 3 deselected. **Central
12.64 / buildable 15.24 UNTOUCHED; no frozen doc edited; Q-39's falsifier
verdict and its pre-registered Au reopening condition unchanged. F1–F4 clean**
(static T = 0 throughout, no sampling function, no QI claim; R6 is the
explicit F3 direction gate — every spill-in model strictly reduces |E|).
Process note: the first `--perxi --json` run clobbered the committed palette
artifact because `argparse`'s `nargs="?" const=<committed path>` fired;
caught by `git status`, restored with `git checkout`, and the per-ξ branch now
refuses to write that path. Diary `2026-08-29-p2-ir-dparam-per-xi`
(`diary/_index.md` dirty/owned elsewhere — line added to the working tree,
not staged).

**P1 TEST 1 DONE (2026-08-29, CPU-only, no Docker, Opus agent) — THE CASIMIR
STRESS TENSOR HAS THE WRONG SHAPE, NOT JUST THE WRONG SIZE. Three structural
obstructions on top of the 32.3-order magnitude gap; none is removable by
Casimir engineering.** Supply half is a REPRODUCTION (Q-18 ran it 2026-08-25):
gate G4 re-derives every committed 0.7 nm row of
`data/t2_demand/t1_stress_tensor.json` to **dev 0.00e+00**. Numbers on the
record: flat Ir pair at 0.7 nm ρ̄ = **−3.9679e7**, p_z = **−8.1290e7**,
p_∥ = **+2.0806e7 J/m³**, **η = 2.0487**, ρ+p_z = −1.2097e8, ρ+p_∥ = −1.8873e7;
N8 planar stack (s = 0.7, t\* = 0.520) local path gap ρ = −2.7789e7,
p_z = −6.5891e7, p_∥ = +1.9051e7, η_gap = 2.3710, per-cell ρ = −1.5945e7;
**RECORD path (SRM + worst tunneling)** gap ρ = −2.5374e7, p_z = −4.8942e7,
p_∥ = +1.1784e7, **η_gap = 1.9288** (softer than local — tunneling suppression
grows as s shrinks and flattens d|E|/ds, a first-time-recorded consequence of
N3b on the stress tensor), per-cell ρ = **−1.4559e7 J/m³ = the 12.636-order
floor**. NEW WORK = the demand side, never written down before. An independent
numerical Einstein-tensor routine (4th-order FD on the analytic 4-metric;
reproduces the closed-form Alcubierre density to **8.3e-8**, Minkowski
round-off floor 2.8e-8 of signal) gives the **exact thin-wall Alcubierre EOS**:
**(p₁,p₂,p₃) = (3ρ, ρ, −ρ), T^μ_μ = 2ρ_wall**, converging as 4/(σR) (checked
σR = 10²/10³/10⁴), with the **+3 tension along the direction of travel, +1
along the other wall tangent, and compression (−1) along the wall NORMAL** —
the opposite arrangement to a plate gap. **THREE OBSTRUCTIONS: (O1) the
vacuum-gap Casimir stress is EXACTLY TRACELESS** (conformal invariance of the
free Maxwell field — any material, any gap, any geometry; residual 0.0e+00)
while the wall needs T^μ_μ = 2ρ; the only trace on offer is the plate matter,
+13.8 orders of POSITIVE energy (component-not-net rider, now with a tensor
reason). **(O2) SIGN PATTERN** — best orientation is plate normal along the
travel direction, then only 2 of 3 stress components sign-match; in the ideal
PEC limit the residual is exactly **(0, 2ρ, 0)**, a pure uniaxial tension with
ZERO energy density = the trace deficit again, NEC-violating on its own (O1
and O2 are one mechanism). **(O3) MOMENTUM** — static Casimir has T^{0i} ≡ 0
identically, while the wall scan gives **|j|max/|ρ|max = 33.95**, which
INDEPENDENTLY REPRODUCES Warp Factory's ~37 (T^{0i} ∝ v vs T^{00} ∝ v²) from a
disjoint codebase. Quantified honestly, the shapes are **not orthogonal**:
best-case scale-free overlap **cos 0.8964 (26.3°)** for the N8 record cell vs
an idealised thin wall, falling to **0.4157 (65.4°)** against a realistic
momentum-carrying wall; least-squares residual after the best Casimir
subtraction **44.3–55.4 % of ‖T_warp‖ (thin) / 86.1–93.1 % (realistic)**, and
**the residual is NEC-VIOLATING in all 12 pairings** — Casimir does not turn
the exotic-matter problem into a non-exotic remainder. Lentz/Bobrick–Martire
graded **NOT a ratio test**: those families want ρ ≥ 0, so ρ < 0 is the wrong
resource entirely (and R3/Helmerich 2024 finds Lentz violates NEC/WEC anyway).
Verify-briefs corrections (report §0): **"Ir" = IRIDIUM** (Q-9 palette entry is
the iridium registration, not an infrared dataset — `data/materials/ir/`,
W = 5.27 eV Michaelson, fcc a = 3.839 Å); **N8 is NOT corrugated** (1-D planar
Ir-film/vacuum-gap multilayer; the corrugated objects are the 50 nm SCUFF
designs, ~9 orders shallower); P1-T1's supply half was already on disk (Q-18).
Caveats on record: ρ̄ = E/s is an ATTRIBUTION not a local density (C1); the
per-cell w_z = 3.36–4.13 > PEC's 3 is a CONVENTION ARTEFACT (ρ_cell diluted by
film volume, p_z continuous through films) — physical anisotropy is the
gap-attributed η, both < 3 (C2); the overlaps are UPPER BOUNDS (single point,
the most favourable one, f″ = 0 there) (C4); O1/O3 are generic, **O2 is
Alcubierre-specific and must be recomputed per family** (C5). Script
`scripts/t1_p1_tmunu_eos.py` (`--check` 11 gate groups PASS ~9 s incl. the
bit-exact Q-18 reproduction, the u\* record pin dev 6.6e-8, and the thin-wall
EOS convergence gate; `--all --json` ~15 s); artifact
`data/artifacts/p1/tmunu_eos.json`; report
`data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md`
(brief-specified filename). Fast suite 109 passed, 3 deselected. **Central
12.64 / buildable 15.24 UNTOUCHED; the Q-18 artifact reproduced not edited; the
demand ledger (31.6–33.2 orders above the floor, 68.5–75.3 above the
Ford–Roman ceiling) restated as-is. F1–F4 clean** (static T = 0; the momentum
result is a NEGATIVE, not thrust; F3 exercised as gates — record path
suppresses vs local at 0.9131 ≤ 1; no QI claim attaches). Diary
`2026-08-29-p1-test1-tmunu-eos` (`diary/_index.md` dirty/owned elsewhere —
line added to the working tree, not staged).

**Q-54 DONE (2026-08-28, CPU-only, no Docker, Opus agent) — PoC MEASUREMENT
CELL DESIGNED: the design-point cell is NOT MEASURABLE; a ×8-scaled
sphere-plate cell IS (with effort), and it tests the real claim.** Four
independent blockers at the 50 nm design point: s_min = 5.146 nm is 4× below
the smallest separation ever measured (Ederth 2000, 20–100 nm); roughness
alone +4.4 % at 0.6 nm rms; η moves −29 %/+52 % for ∓2 nm groove depth
(depth is the dominant tolerance, ∂ln η/∂h = +0.160 nm⁻¹, degenerate ×2 with
distance zero); no published fab route for 18.4 nm ridges on 50 nm pitch.
**1×1 cm parallel plate infeasible by 2–4 orders at ANY scale** (1 % force
uniformity → 0.0073 arcsec parallelism; near-field exponent set by s_min,
not d). Viable design: **sphere–plate (R = 150 µm), geometric ×8 scale**
(400 nm pitch, 717.7 nm deep, s_min = 41.2 nm; F = 0.567 nN, MEMS thermal
noise 23 fN/√Hz → SNR 2.5e4 in 1 s — metrology-limited, never
statistics-limited), die = ~40-field carrier (corrugated/flat/depth
ladder/CD ladder/period scaling/anomaly control/TEM coupons). Primary
observable g(d) = P_meas/P_PFA(as-built): H0 = 1.00 vs H1 = 1.5–1.9 — a
70 % effect against 0.19 % state of the art (Decca 2007). "Measure at
100 nm–1 µm and extrapolate down" is VOID (η_E 49.7 → 1.88 over d = 50 →
100 nm; within 3 % of unity by 300 nm) — the axis to move is geometric
scale, not gap. **Top recommendation: the prediction isn't yet worth
testing — there is NO certified L1a champion** (winner g8_dev 10.42 % FAIL,
η_ny16 = 84.541 provisional per T1-23, ny32 confirm INFEASIBLE per T1-24;
the mesh pathology is in gap units, so it reappears at ×8) — re-run L1a at a
meshable neighbour first. First article in Si recommended (Chan 2008 etched
same pitch/1.4× depth; `eps_si` best-audited, `eps_au` un-audited). Fillet
wall: `_fillet_chain` refuses r ≳ 0.15 gap units → profile must be moulded +
electroplated, not conformally deposited. Risk R1 (external): Intravaia 2013
unexplained >2× shortfall in our exact system class — measurement placed at
d/period ≈ 0.10, anomaly carried as a control field. Verify-briefs
corrections (report §0): no `docs/t1-l1a-design.md`; "f≈0.78" was the PFA
corner (and that 692–697 ceiling reference is invalid — champion η_pfa
271.92 already exceeds the proven 158.35); "period ~1 mm, depth ~10 µm"
wrong ×2e4/×1e2 (actual 50.0 / 89.708 nm); ×1.31/12.64/15.24 conflation
untangled — this cell measures NONE of them (champion |u| = 10^3.32 J/m³,
9.32 orders shallower than the N8 floor); "Krishna et al." citation NOT
FOUND (not guessed — two nearest candidates recorded). Report
`data/research/agent_reports/coordinator/2026-08-29-poc-measurement-design.md`;
script `scripts/t1_poc_cell_design.py` (`--check` 7 pins PASS); artifact
`data/artifacts/poc_cell/design.json`; commit 2a7950a; fast suite 109
passed. Central 12.64 / buildable 15.24 UNTOUCHED; F1–F4 clean (static
force-ratio measurement, no achievable-|E| claims). Diary
`2026-08-28-poc-measurement-cell` (`diary/_index.md` line in tree,
dirty/owned elsewhere, not staged). Queue Q-54 → DONE (TASK_QUEUE dirty/
shared, edited in tree only).

**P2 DONE (2026-08-28, CPU-only, no Docker) — SUB-nm AXIS FILLED IN: THE
Q-37 ADHESION-CEILING BOUND HOLDS, and the running exponent p_u(s) has a
real interior minimum at 0.47 nm that is 100 % tunneling drag.** With 0.6 and
0.4 nm added and p_u audited on a 15-point grid, the **0.7 nm floor is still
GRANULARITY-limited, not adhesion-limited**, and every sub-0.7 row is still a
**CONDITIONAL CEILING**. Record bit-exact (dev 0.00e+00 vs both the Q-37
artifact and the tunneling-verify pin): u\*(0.7, t\* = 0.5202843) =
1.4559003e7 J/m³ = **12.636 orders**. Axis (record path, t\* re-optimised,
worst rung `cond_mid/au_anchor` at EVERY gap): 0.60 → t\* 0.4861, 2.0605e7,
**12.485 (+0.151)**, F 0.8399; 0.50 → 0.4701, 2.8231e7, 12.348 (+0.288),
F 0.6781; **0.40 → 0.4433, 3.9898e7, 12.198 (+0.438), F 0.5077 (NEW)**;
0.30 → 0.3696, 7.0984e7, 11.948 (+0.688), F 0.3939. **p_u(s) is NON-MONOTONE:
2.982 (1.0 nm) → interior minimum 1.504 at s = 0.4685 nm → 2.324 (0.3 nm);
one turning point, NO sign anomaly (p_u > 0 everywhere — Ir's growth never
dies).** Exact split (residual 7.8e-14; envelope theorem verified against
re-optimised t\*, dev ≤ 1.7e-4): p_u = p_E,srm + p_F + p_cell, where
**p_E,srm is smooth/monotone 2.417 → 2.250, p_cell smooth/monotone
0.589 → 0.448, and p_F (tunneling drag) is the ONLY non-monotone term**
(min −1.314 at 0.475 nm, same gap). **So the untunneled envelope goes as
s^−2.70…−3.01 — the naive s^−3 is essentially RIGHT — and Q-37's published
s^−1.97 (reproduced to 4 d.p., 1.9681 over 0.7 → 0.5) is 100 % tunneling, not
vdW.** F(s) is a sigmoid in ln s; below its inflection the junction saturates
and the drag relaxes, so the p_u "recovery" under 0.47 nm is the
m03-forensics free-carrier-saturation systematic (flagged below 0.2 nm,
visibly starting at 0.3–0.4 nm) — **labelled model-scope, NOT headroom**.
**GRANULARITY: 0.4 nm graded MODEL-DIAGNOSTIC ONLY, same as 0.3 — 1.47 Ir
atomic diameters = N3b §4's own "≈1.4 = not a continuum gap" line, τ_mid
8.5e-3 at the QCM edge, t\* exactly 2.00 ML. DO NOT QUOTE 12.198 (0.4 nm) or
11.948 (0.3 nm) as achievable.** 0.6 (2.21 diams) and 0.5 (1.84 diams) stay
conditional ceilings; naive s^−3 to 0.3 nm would promise +1.104 orders vs the
actual +0.688. Grading split into two independent axes in code (model
validity: diameters/τ; buildability: ML vs the 3 ML continuity floor — the ML
flag fires on the RECORD row too, which is exactly why buildable is 15.24 not
12.64). **N3b CROSS-CHECK: "growth dies at 0.4–0.7 nm" does NOT transfer to
Ir.** Graded at Ir's W = 5.27 eV (N3b §3's baseline-independence sentence
stays WITHDRAWN; Au literal = context only): gate fires **7/15**, up from
4/9; the new **0.4/cond_WKB at +10.02 %** sits exactly where N3b's Drude-Au
curve dies (s\* = 0.38–0.40 nm) while Ir is still at F = 0.980 with p_u =
+1.68 and RISING; Ir's per-area exponent bottoms at **≈ 1.00 near 0.47 nm**
and never nears zero. Same mechanism: ε_b(0) = 76, **iridium is hard to
short**. **Central 12.64 / buildable 15.24 UNTOUCHED; no frozen doc edited;
no withdrawn claim revived; F1–F4 clean** (static T = 0, no QI claim; max
worst-rung F = 0.99788 ≤ 1, and pins P4/P9 verify all 9 rungs individually
suppress at 0.5/0.4/0.3 nm). Script `scripts/t1_adhesion_ceiling.py`
(`--check` now 24 gate lines PASS ~30 s incl. new P7 tunneling-verify
cross-pins at 0.7/0.5/0.3 for u AND F all dev 0.00e+00, P8 the new 0.4 nm
value pin + du/dt = 0 stationarity 8.0e-5, P9 F3 direction at the new gaps;
`--check --subnm --json` ~35 min). **`S_GRID_NM` and the committed
`data/artifacts/q37/adhesion_ceiling.json` deliberately UNTOUCHED** — the
extension writes its own artifact `data/artifacts/q37/subnm_floor.json`;
report `data/research/agent_reports/theorist/2026-08-29-p2-subnm-floor.md`
(brief-specified filename; work date 2026-08-28). Fast suite 109 passed,
3 deselected. Diary `2026-08-28-p2-subnm-floor` (`diary/_index.md`
dirty/owned elsewhere — line added to the working tree, not staged).
Process note: the first `--subnm` run tripped its own R4 gate at 2.9e-6
because the identity mixed an ANALYTIC p_cell against finite-difference p_u —
pure O(h²) truncation, not physics; fixed by using the same central
difference and carrying the analytic value separately.

**Q-52 DONE (2026-08-28, CPU-only, no Docker) — MoS₂ FALSIFIER FIRES:
SEMICONDUCTORS CLOSED as a T1 supply lever, and the 2D-material class is now
closed from both ends (Q-51 the 2D metal, Q-52 the 2D semiconductor).** The
queue's premise about areal susceptibility is CORRECT and still loses: at the
floor's band median (7.6 eV) MoS₂ carries χ_A = 2.414 nm = **×1.78 graphene's**
— and occupies **×1.84 the thickness** (0.6147 vs 0.335 nm) to do it. Per
occupied nm MoS₂ is **×1.4159 weaker than Ir in-plane (−0.1510 orders)** and
**×1.9924 once its own anisotropy is charged (−0.2994 orders)**, vs graphene's
×1.3708 / −0.1370 — i.e. MoS₂ is WORSE than the candidate Q-51 already closed,
and the gate asked for ≥ **+0.10** orders. Ir beats MoS₂ at EVERY ξ in the
1–35 eV source band (narrowest ×1.303 in-plane at 15 eV; ×1.675 against the
TM-relevant geometric mean at 25 eV); at 141 eV Ir is ×1.80 above MoS₂, so the
VC reopening falsifier does not fire here either. Floor arms on the exact record
path (record bit-reproduced, dev 1.79e-8): all-MoS₂ N8 cell **−0.239 orders**
(t\*(MoS₂) = 0.5233 nm, u\* = 9.190e6 J/m³ → 12.397); monolayer slab on each Ir
face −0.371; 0.25–0.35 nm vdW standoff −0.520…−0.563; re-optimised Ir core under
the coat only −0.330 and its optimum is t_Ir → 0 ("delete the iridium");
buildable 5 nm cell −0.086/−0.191. Flat pairs at 0.7 nm: MoS₂|MoS₂ 0.578×,
**MoS₂|Ir mixed pair 0.755×**, isotropic-generous 0.738/0.856× — the material
substitution loses before geometry is considered. **Two mechanisms, the second
general: (a) areal susceptibility is RENTED PER NANOMETRE — t\* is defined by
du/dt = 0, so anything weaker per occupied nm than the material already there
must lose when it costs geometry; (b) A BAND GAP IS A HOLE IN THE SUM RULE —
ε(iξ) integrates ε₂ over all ω, MoS₂ has no Drude pole and nothing below 1.2 eV
while Ir carries free-carrier weight all the way down (Ir ×7.25 at 1 eV,
narrowing to ×1.30 at 15 eV where core/valence weight dominates for both); at
fixed electron count opening a gap can only move weight up and lower ε(iξ)
below it. That closes the CLASS, not just MoS₂.** The "huge anisotropic
response" the queue counted as upside is a LIABILITY: the TM channel sees
√(ε_o ε_e) and ε_e is 2.16× weaker, costing another ×1.41 — half the total
penalty. Q-51's mechanism reappears verbatim (ε_b(0) ≈ 76: **iridium is hard to
short AND hard to help**) — a MoS₂ layer next to Ir LOWERS r_TM at every ξ
(−14.7 % at 2 eV → −28.2 % at 31.2 eV; −18…−37 % with standoff). Method of
record: measured-data KK via `t1_kk_core` (Beal & Hughes 1979, J. Phys. C 12,
881 — 1.00–15.29 eV in-plane bulk, the ONLY measured MoS₂ ε₂ reaching the source
band — + Henke f2(Mo)+2·f2(S) above; **no low-energy tail: the gap is the
physics**), KK BLOCKED over ξ rows per the 3.7 GB OOM lesson; plus a **uniaxial
generalisation of the record's TMM** (separate TM/TE κ sequences, κ_TM =
√((ε_o/ε_e)k² + ε_o(ξ/c)²)) pinned to reduce BIT-EXACTLY (dev 0.0e+00) to
`t1_floor_volumetric.lifshitz_twosided_gap` when all materials are isotropic.
Zero-parameter validation: ε_o(iξ→0) = 16.203 vs literature bulk ε_∞,∥ ≈ 15.5
(4.5 %); f-sum n_eff(30 keV) = 78.0 vs Z = 74; assembly spread ≤ 1.74 % in band.
Zero-volume/zero-standoff sheet arms (+0.246; +0.494 with ceiling-ε) are the
Q-34 zero-volume-wall class, F3-audited, **EXCLUDED from the verdict per the
brief — NOT headroom**; non-escalating flag on record: C1b's +0.4943 is the
closest any priced arm has come to the 0.5 bar and is the same impossible
construction as Q-34's +0.469 (doubly impossible here — zero volume AND all 74
electrons at ω → 0). **Central 12.64 / buildable 15.24 UNTOUCHED; no frozen doc
edited; F1–F4 clean** (static T = 0; sum-rule ceiling is a bound, not a source;
F3 exercised as pin P11 + the C1/C1b audit). Verify-briefs: **all three
dispatch citations garbled** — "Aspnes 1995" is Yu et al., Sci. Rep. 5, 16996
(**2015**), Aspnes 7th of 11 authors, and covers only 1.5–3 eV not "10+ eV";
"Robusto 2020 arXiv" does not exist; **Palik has NO MoS₂ chapter** (verified by
enumerating all 29 MoS₂ datasets in refractiveindex.info — none Palik-sourced;
"NIST Palik" also conflates two publishers). The brief's "χ_A ≈ 0.8 nm" is the
**2D polarizability α_2D = χ_A/4π** in Gaussian units: our χ_A(0) = 9.347 nm →
α_2D = 0.744 nm, matching the literature 7–7.6 Å — right number, right
"graphene's class" inference (graphene α_2D = 0.721 nm), but α_2D is STATIC and
the floor lives at 1–35 eV. Trap recorded: **a thin layer of fixed bulk ε is not
a 2D sheet** — the zero-volume arm silently measured nothing until χ_A was
explicitly preserved (`sheet_of`, convergence-pinned); first draft reported
−0.005 instead of +0.246. Script `scripts/t1_mos2_eps_ixi.py` (`--check` 12 pin
groups PASS ~4 min incl. bit-exact record + three Q-51 cross-pins; `--all
--json` ~25 min); artifact `data/artifacts/q52/mos2_floor.json`; source tables
`data/materials/mos2/` (+ `_index.md`, two data gaps recorded: no measured MoS₂
ε₂ between 15.3 eV and X-ray, and no measured OUT-OF-PLANE ε₂ at any energy —
the ε_e branch is modelled, error one-sided AGAINST MoS₂, and the verdict holds
on the isotropic-generous arm anyway); report
`data/research/agent_reports/theorist/2026-08-29-mos2-floor.md` (brief-specified
filename; work date 2026-08-28). Fast suite 109 passed, 3 deselected. **FLAG for
the Q-50 owner: `scripts/t1_kk_core.py` and `scripts/t1_au_eps_ixi.py` are
UNTRACKED in the working tree — `t1_mos2_eps_ixi.py` imports `t1_kk_core`, so it
will not run from a clean checkout until they are committed** (left alone per
agents-commit-their-own-deliverables; same class as the standing
`data/artifacts/m03/` flag). Queue Q-52 → DONE (queue edit left uncommitted —
TASK_QUEUE.md carries other sessions' edits, T1-26 precedent). Diary
`2026-08-28-q52-mos2-floor` (`diary/_index.md` dirty/owned elsewhere — line
added to the working tree, not staged).

**Q-51 DONE (2026-08-28, CPU-only, no Docker) — GRAPHENE-ON-Ir HYPOTHESIS
CLOSED (negative): a graphene monolayer cannot deepen the T1 floor, and the
argument is sum-rule-rigorous, closing the VC reopening falsifier for the
whole 2D-material class.** ε(iξ): Ir beats the graphene model of record at
EVERY ξ in the floor's 1–35 eV source band (narrowest ×1.29 at 15 eV); at
the VC falsifier point 141 eV Ir is ×2.29 above graphene and **×1.65 above
graphene's rigorous f-sum ceiling** (all C spectral weight, K-shell
included, moved to ω → 0) — so "ε(iξ) ≫ Ir above 100 eV" does NOT fire for
any causal passive carbon sheet; a 2D candidate must beat Ir's areal
spectral weight per nm in-band, and the ε-table gives the bar. The queue
premise ("anomalous Dirac UV polarization") is Model A — constant σ₀
extrapolated — which violates its own f-sum ceiling above 70.3 eV (×2.02 at
141 eV): Dirac physics says where graphene's small weight sits, it does not
add weight. Floor arms on the exact record path (record bit-reproduced,
dev 1.8e-8): every physically placeable geometry SHALLOWS the floor — slab
coat −0.169 orders, sheet at the measured 0.338 nm graphene/Ir(111)
physisorption height −0.280, re-optimised Ir core under coat −0.134;
buildable 5 nm cell −0.03…−0.12. Marginal theorem-shaped closure: at the
band median graphene's χ_A = 1.36 nm equals 0.244 nm of Ir (×1.37 weaker
per occupied nm), so by the record's own du/dt = 0 definition of t\* any
volume-costing placement must lose; same-gap r_TM gains exist (+7…+22 %
free sheet) but are the tunneling-verify ε_b mechanism in reverse — Ir is
hard to short AND hard to help. Only zero-volume, zero-standoff sheets gain
(+0.159; +0.285 with ceiling-ε) — Q-34 zero-volume-wall class, F3-audited
(gain = geometric cost deleted by hand), conditional ceilings under the
0.5 bar, NOT headroom. Feasibility (the branch the falsifier expected to
fire) is the part that survives: graphene/Ir(111) is the canonical
epitaxial system, no metal-film percolation applies, wafer-scale transfer
is damage-free at ~1.66 % wrinkle coverage — physics said no first. Central
12.64 / buildable 15.24 UNTOUCHED; no frozen doc edited; F1–F4 clean
(static T = 0; sum-rule ceiling is a bound, not a source). Script
`scripts/t1_graphene_ir.py` (`--check` 11 pins PASS ~7 min incl. bit-level
record pin and transparent-overlayer TMM reductions; `--all --json`
~25 min); artifact `data/artifacts/q51/graphene_ir.json`; report
`data/research/agent_reports/theorist/2026-09-12-graphene-ir-hypothesis.md`
(brief-specified filename; work date 2026-08-28). Verify-briefs corrections:
the dispatch's ξ_c = 141 eV pricing point re-corrected per Q-36 precedent
(0.77 % of floor energy; priced over 1–35 eV); its "ω_p,graphene ≈ 5–10 eV
Drude" spec replaced (undoped graphene has no Drude pole — σ₀ = e²/4ħ +
f-sum-anchored interband model used instead). Ops incident: two background
physicist agents were killed by session teardown before committing —
multi-hour agent tasks must commit incrementally; work salvaged from the
on-disk script (OOM fix: KK transform blocked for the 3.7 GB box; pin P6's
expectation corrected — transparent overlayer ≡ bare stack at s + 2t_g,
verified 2e-5). Queue Q-51 → DONE (queue edit left uncommitted —
TASK_QUEUE.md carries other sessions' edits, T1-26 precedent). Diary
`2026-08-28-q51-graphene-ir` (`diary/_index.md` dirty/owned elsewhere —
line added to working tree, not staged).

**IR ULTRATHIN-FILM ε AUDIT DONE (2026-08-27, CPU-only, no Docker) — bulk Ir
ε(iξ) does NOT extrapolate to the N8 floor's t\* = 0.5201 nm (2.346 ML)
film. Risk is ONE-SIDED DOWN (floor can only get shallower); the ">10 %
ε₂ divergence" branch FIRES. Central 12.64 UNCHANGED (precedent P2/Q-31/Q-36
— bands move, centrals don't); no escalation.** Two record changes.
(1) **Correction of a logged input:** Q-36 and the comment block of
`scripts/t1_film_eps_floor_sensitivity.py` record Schmitt 2023 (Coatings 13,
787) as "62 ± 9 % of bulk density at 2.0 nm". Primary Table 1 reads
4.1 ± 2.0 g/cm³ = **18 ± 9 %** (ρ₀ = 22.562, Arblaster 2010); the 1.6 nm
anchor 8.5 ± 2.0 = 37.7 ± 8.9 % is correct as recorded. Re-run on the exact
Q-31/Q-36 record path, the ALD-density-analogue bracket moves **12.80–12.96
→ 12.97–13.23** central (12.89–13.49 on ±1σ). That top edge pokes +0.07
orders past Q-31's ALD process-of-record bracket (13.16), so Q-36's "wholly
dominated by Q-31" is now only marginally true; still inside Q-31's full
ladder (worst rung 13.490) and +0.27 orders on a band edge is under the
0.5-order escalation bar (Q-34). Sputter/physics-limit bracket 12.65–12.67
and the shallow transfer function (χ×0.9 → −0.034) are UNCHANGED.
(2) **New sub-1 nm physics that no ε-scaling can carry:** Paul et al. 2023,
ACS AMI `10.1021/acsami.2c22590` (green OA arXiv:2212.08435, full text read)
— ALD Ir/Al₂O₃, Ir sublayers 0.1–7.6 nm. XPS: 0.9 nm Ir is **68 % metallic /
32 % oxidic**, ~1–2 ML consumed per interface; at 0.1 nm the Ir is entirely
Al–O–Ir–O–Al. Their conclusion: metallic Ir "starting from about 1 nm". At
2.346 ML the two interfacial shells (2–4 ML) meet — **zero metallic core**.
Process-scoped caveat recorded (thermal ALD, O₂ co-reactant, oxide
neighbours ≠ PVD Ir/vacuum); what transfers is the counting argument — at
2.35 ML there is no bulk-coordinated Ir atom, and Ir's ε(iξ) over the floor's
1–35 eV source band is 5d-interband, i.e. a bulk-band quantity. Both Ir
papers also report EMA (MG/BG) **failing** on their own Ir systems, with
Paul's best-fit Ir volume fraction *below* the true one — same one-sided-down
sign. New independent Ir rung: Paul's optical insulator-to-metal transition
at 2–4 nm maps to 12.84–13.07 on the Q-31 ladder — corroborating, not
escalating. Counter-evidence recorded honestly: Paul's XRR/HRTEM/STM show
**layer-by-layer** growth (97 % coverage at 4 cycles), so sub-nm geometric
continuity is achievable — but the same paper's XPS says those layers are
O–Ir–O, not metallic. Continuous ≠ metallic.
**Literature 2024–26: EMPTY.** No STEM-EELS, valence-EELS, thickness-resolved
XAS or ellipsometry exists for sputtered/evaporated Ir below 2 nm at any
energy; arXiv full text `iridium AND "electron energy loss"` returns **zero**
records. ≥40.7 % of the floor's energy sits above 10 eV where no
thickness-resolved data exists for ANY metal; the only Ir thickness series
(SE 190–980 nm = 1.27–6.53 eV) stops below the floor's 7.6 eV median.
**RIG-Q31-B FILED — STEM-EELS UPGRADED from contingent to PRIMARY.** Q-36
gated STEM-EELS on "XRR density < 70 % bulk"; that gate is now
literature-pre-satisfied (18–38 % at 1.6–2.0 nm), so another density
measurement confirms a known deficit while the ε it implies spans 0.6 orders.
Ask: PVD Ir on amorphous SiO₂, 0.3–5 nm series, in-situ capped —
monochromated low-loss STEM-EELS → KK → ε(ω) 0–50 eV (~$2–8k/sample, 4–8 wk)
as the primary; XRR + 4-pt R(t) + AFM retained as context; plan-view HAADF
for continuity. Pre-registered escalation: a *measured* PVD-Ir ε(iξ) putting
the floor beyond **13.14** escalates to Filip; the literature ladder alone
does not (13.23 rests on an ALD-nanoparticle density proxy extrapolated 4× in
thickness, 5× in energy). RIG-Q31 (R(t) continuity gate) unchanged;
RIG-Q31-B is its promoted spectroscopic half; RIG-P2 is a different axis
(surface, not film) — do not sum their bands. Report
`data/research/agent_reports/literature_miner/2026-09-12-ir-ultrathin-film-audit.md`
(brief-specified filename; work date 2026-08-27); script
`scripts/t1_ir_film_eps_audit.py` (`--check` 6 pins PASS incl. record
reproduction to 1.9e-7 and the non-monotonic-XRR flag; `--all` 155 s);
artifact `data/artifacts/ir_film_eps_audit/audit.json`. Q-32/M-03 flag
carried forward: SCUFF is fed the same bulk-Ir MATERIAL block as the TMM
reference, so M-03 verifies floor-cell numerics, not the bulk-ε assumption —
this band rides on top of any M-03 verdict. F1–F4 clean (static T = 0
Casimir; every recomputed |u| SMALLER than the record — F3 exercised as pins
A5/A6; no solver runs). `SHARED_MEMORY.md` and `TASK_QUEUE.md` were dirty
from concurrent sessions and were NOT touched (T1-26 precedent).

**Q-45 BASELINE DONE (2026-08-27, CPU-only, literature only) — soliton
landscape window-opening scan: NO new soliton solution, NO S1-A failure
proof; Q-40 anchors verified as recorded (best demand 7.70e35 J/m³ =
28.72 orders, Clough–Dietrich–Khan arXiv:2406.02466; 8.7 orders clear of
the <20-order re-audit trigger; everything else 33 ± 0.4 orders).** No
warp/soliton paper submitted or revised on arXiv since 2026-08-12
(coverage complete through the 08-27 announcement: 150 gr-qc + 120 hep-th
API records + full 08-27 listing batch + abstract-level regex screen +
revision sweep; INSPIRE agrees, newest 2608.08213). One adjacent item
flagged, fires nothing: arXiv:2608.24577 (Shirokov, negative-ADM-mass NR
evolution) — assumes the exotic source, lowers no floor, F2-graded
not-a-propulsion. Corrections of record: (1) brief's input path was wrong —
watch scans live under `coordinator/`, not `literature_miner/`; (2)
"monitor daily for 16 days" replaced by baseline-now + single retrospective
sweep on 2026-09-12 (arXiv listings are archival — identical information);
(3) the "|T00_wall| ≥ 1e30 J/m³" trigger arm is non-discriminating under
either orders-reading (every Q-40 family already satisfies it) — resolved
per Q-26 precedent into arms A (new portal-class family, non-escalating) /
B (demand <20 orders escalate, <15 escalate to Filip same day) / C (proof
S1-A boundary constraint is loose); (4) Einstein-online is outreach-only
(newest "literature" entry 2005) — dropped as a monitoring source in
favour of arXiv listings (HTTPS API only; http:// 301s to a 0-byte file
that mimics "no results"), INSPIRE-HEP, ADS. The 08-26 watch screened
titles only — recount protocol now mandates abstract-level screening.
Recount due 2026-09-12 → `data/research/agent_reports/literature_miner/
2026-09-12-soliton-landscape-recount.md`; frozen protocol (9 verbatim
queries + newest-hit baselines) in §5 of the baseline report
`data/research/agent_reports/literature_miner/2026-08-27-soliton-landscape-baseline.md`.
Queue Q-45 updated (baseline DONE, recount pending). F1–F4 clean.

**VC T1 VERDICT DELIVERED (2026-08-27, CPU-only, no Docker, synthesis only) —
option (b) of the 2026-08-27T13:07Z command, sixteen days before its 09-12
deadline: T1 is PHYSICS-CAPPED at 12.64 ± 0.4 orders (certified floor, band
12.15–13.00) / 15.24 orders (buildable); no next T1 lever is named because
none survives the frozen record; the project commits to the S1 soliton-only
branch on the Q-29 no-slip schedule (S1-C3 08-27; S1-B 08-28→09-05 in ≤9 h
slices; S1-D chart by 09-12; M-04 09-30 folds supply wall + S1 demand
results).** Page `data/vc/2026-09-12-t1-verdict.md`. Grounding: lever-roadmap
§0/§9 (every supply lever priced ≤0.1–0.11 orders or closed by theorem; PEC
cap 1.85 orders needs 24× solid n_e; dynamic route −34.7 orders at transport
durations under Ford–Roman); Q-18 (demand audit measured — nearest T2 family
31.6 orders above the N8 floor, 68.5–75.3 above the QI ceiling at own τ;
component alignment WIDENS the gap ~0.5 orders); last-week floor re-checks
all null (tunneling-verify bit-identical 12.636; Q-39 proxy conservative
palette-wide; Q-38 exact-0 % finite-T shift on demand-vs-ceiling; Q-42
boundary relabel, magnitude unchanged). Riders carried: component-not-net
(13.8 orders plate rest mass), ceiling-not-device, portal ≈30 orders traceable
to the 33.2-order demand-side pair, M-03 corrected re-run (2026-09-06 window)
is numerics verification not a lever. Four reopening falsifiers restated on
the P3 lit watch (ε(iξ)≫Ir above 100 eV; τ⁻⁴ QEI change; T2 family within
~12 orders; multi-Å Au d⊥ per Q-39's Zhu 2025 trigger). No frozen doc edited;
nothing computed. F1–F4 clean (no portal timeline stated or implied — F4
exercised by construction). Staged own files only; TASK_QUEUE.md untouched
(owned elsewhere). Diary `2026-08-27-vc-t1-verdict` (`diary/_index.md`
dirty/owned elsewhere — line added to working tree, not staged).

**Q-42 DONE (2026-08-27, CPU-only, no Docker, existing data only) — the
S1-A NEC minimum is BOUNDARY-localized; the S1-A floor is RELABELLED a
boundary-transition cost.** Verdict BOUNDARY (strong: 4 independent lines,
0 dissenting). The extremum sits at the OUTER shell surface R2 —
d_edge/Rthick = 0.131 / 0.106 at Ns 25/33, 0.61–0.63 Rthick from the wall
midpoint, in a half-depth layer Δ/Rthick = 0.042 / 0.060 that is sub-cell
(Δ/dx = 0.20 / 0.38). Payload-interior "bulk" is structurally impossible
for this family (flat interior + vacuum exterior ⇒ T_μν ≡ 0, every EC
exactly saturated), and the floor is decoupled from the matter:
d log|nec_min|/d log M = **−0.218** at fixed geometry while
d log|T00_min|/d log M = +1.497 (8.8× mass scan). Grid behaviour is a
distributional SURFACE violation: |nec_min| converges (18 % over 2×
refinement) while ∫E_neg ∝ dx^0.94 and |T00_min| ∝ dx^−1.17. **Number of
record UNCHANGED: 1.3638e40 J/m³ ≈ 33.0 orders above the N8 supply floor —
now described as a boundary-transition cost, not a bulk negative-energy
requirement** (per Q-40 / Le arXiv:2605.25417). Re-aims the T2 lever list at
surface/interface knobs (smoothFactor, ρ/ρ′ continuity at R2, Rbuff/σ ramp)
and away from shell mass — which is why Q-27's mass axis was never the right
lever. Data gap found and fixed on paper: `ignition/driver.py` computes
`min_cell_radius`/`t00_half_cells` but `scripts/t2_boundary_map.py` (~L197)
drops both before `evals.jsonl`; a 2-line logger addition makes this a
direct measurement next campaign at zero solver cost. Ledger: 135/168 evals
usable, **33 null `nec_min`** (16 TimeoutExpired, 15 RuntimeError
`no JSON payload`, **2 TypeError** — the known harness null-guard bug,
reproduced). F-3 CLEAN (0/135 evals with `nec_min ≥ 0`; no verify-required,
no violation reduced). Script `scripts/t2_nec_boundary_vs_bulk.py`;
artifact `data/t2_search/boundary/poly_mshell_ext/nec_boundary_vs_bulk.json`;
report `data/research/agent_reports/theorist/2026-08-27-q42-nec-boundary-vs-bulk.md`.
Diary `2026-08-27-q42-nec-boundary-vs-bulk` (`diary/_index.md` dirty/owned
elsewhere — line added to the working tree, not staged).

**TUNNELING-VERIFY DONE (2026-08-27, CPU-only, no Docker) — Ir/vacuum
suppression F(s) = |E_tun|/|E_SRM-only| re-run at 0.3/0.5/0.7 nm. FALSIFIER
NOT FIRED, FLOOR DOES NOT MOVE: u*(0.7, t*=0.5202693) = 1.4559003e7 J/m³ =
**12.636 orders**, bit-identical to the committed Q-37/N8 record (dev
0.00e+00, tol 1e-6). Worst-variant F (record path, SRM in both num+denom):
**0.9373 / 0.6781 / 0.3939** at 0.7/0.5/0.3 nm (= −6.3 % / −32.2 % / −60.6 %;
the 0.7 and 0.5 rows reproduce Q-37 §4 exactly). Flat-SRM path 0.9442 /
0.6936 / 0.4310; forensics-convention path 0.9395 / 0.7353 / 0.4569 (pub.
0.940/0.735/0.457 ✓). Worst rung cond_mid/au_anchor at all three gaps, no
variant crossover. **The >10 % gate FIRES at 4 of 9 graded points**
(cond/mid at all three gaps: +21.4 % / +210.3 % / −32.9 %; cond/WKB at
0.3 nm: +87.5 %) under BOTH gradings — (b) N3b's model re-evaluated at Ir's
W = 5.27 eV [primary, ruled per dispatch] and (a) N3b §2's literal Au numbers
[context]; the two agree on which points fire and differ by ≤ 3 pp, i.e. the
barrier-height transport (κ_t +1.65 %) explains almost none of it. **It fires
for a reason that costs the floor nothing:** N3b's table is Au-specific and
the record already charges Ir's OWN tunneling. Counterfactual TMM run
(N3b's Au junction inside the Ir stack) = 12.640 orders, **+0.004** — the
entire deviation is PLATE-side, not junction-side. MECHANISM + a correction
to a frozen doc: F rises monotonically with the plate's bound background
ε_b(0) = 1 (Drude-Au) → 8.16 (KK-Au) → **76.0 (Ir)** at every clean point
(0.7/mid: 0.7780 → 0.9279 → 0.9442), because large surface admittance z_p
makes the junction's perturbation to r_TM small — **iridium is hard to
short**. Consequently **N3b §3's "tunneling parameters are
baseline-independent / same knee location" is WITHDRAWN**: on N3b's own code
the cond/WKB knee is s* = 0.40 nm for Drude-Au but does NOT EXIST down to
0.25 nm for KK-Au. N3b §2's Au table itself is unaffected (reproduces to
4 d.p., pin P4). Also explains m03-forensics' "Ir never turns over" as a
general ε_b effect, not an Ir quirk. Sub-0.7 rows stay conditional ceilings
(Q-34/Q-37 precedent): 0.5 nm → 12.348, 0.3 nm → 11.948 — **0.3 nm is
model-diagnostic ONLY (1.10 Ir atomic diameters, t* = 1.67 ML, τ_mid = 2.9e-2
leaving the QCM τ≪1 regime); do not quote 11.95.** F3 PASS: max F =
0.999999305 ≤ 1 over 3 gaps × 12 rungs × 2 paths, zero |E|-increasing points;
Ir's F is strictly monotone 1.0 → 0.25 nm so the Au crossover caveat never
applies here (the m03 ×0.40 model-scope artifact lives below 0.2 nm and is
excluded by granularity first). Script `scripts/t1_tunneling_verify.py`
(`--check` 25 pins PASS ~43 s incl. bit-exact N8/Q-37 record pins and the
m03-forensics + N3b §2 cross-pins; `--all --json` ~2.6 min); artifact
`data/artifacts/tunneling_verify/t1_tunneling_verify.json`; report
`data/research/agent_reports/theorist/2026-08-27-tunneling-verify.md`. Fast
suite `pytest foundry/tests/ -q -m "not slow"` 109 passed, 3 deselected (no
Docker). Central 12.64 / buildable 15.24 UNTOUCHED; no frozen doc edited, no
committed `--check` gate touched. Diary `2026-08-27-tunneling-verify`
(`diary/_index.md` dirty/owned elsewhere, not indexed).**

**Q-39 DONE (2026-08-27, CPU-only, no Docker) — D-PARAMETER PALETTE: the
rigid ±0.1 nm reflection-plane proxy is CONSERVATIVE for the whole fab
palette; falsifier fired on its UNIFORM branch, no material-specific bounds
needed. For |d⊥| = 1 Å, d∥ = 0 the strict (dispersion-free) equivalent rigid
shift is Au 0.0890 / Ir 0.0842 / Si 0.0816 / SiO₂ 0.0639 nm — all < 0.1, none
near the ±0.15 trigger (1.5 Å: ≤ 0.134). Uniformity is a THEOREM, pinned
pointwise (Q2): δ_TM/d⊥ = εk²/[k²(ε+1)+ε(ξ/c)²] ∈ (0,1) for ANY local ε, so
the proxy upper-bounds the d-parameter band material-independently,
conditional ONLY on the amplitude class |d⊥| ≲ 1–1.5 Å. Surprises: Au (not
Ir) is the widest member (⟨w_TM⟩ 0.874 vs 0.825) and keeps most of its band
under KK dispersion (δ_eq 0.053 vs Ir 0.029 — pure-Drude Au carries its
energy at low ξ/ω_p), so P2's dispersive ±0.11-order tightening is
Ir-flavoured and does NOT transfer to Au as-is — the rigid proxy is what
transfers. Si predicts its own amplitude: hydrodynamic z0 = −β/ω_p = −0.64 Å
[calc] (ω_p(valence) 16.6 eV = measured EELS plasmon) → δ_eq +0.047 nm,
one-sided DOWN, gap-flat. SiO₂: the field-wide never-examined local-limit
default is now PRICED (smallest weight 0.635; < 0.1 nm even at 1.5 Å).
Literature (researcher sweep): Au is the only palette material with published
d-parameters — ALP-RPA (Optica 2021) sub-Å below 3 eV supports the working
bracket DIRECTLY; but Zhu 2025's only broadband measurement reaches −10…−15 Å
near 2.6–3.5 eV (σ ≈ 5 Å, text-vs-figure sign tension at low ω, unresolved) →
PRE-REGISTERED REOPENING CONDITION: confirmed multi-Å Au d⊥(iξ) at eV scales
flips the metals to material-specific bounds (at 3 Å const-d, Au/Ir/Si would
hit 0.24–0.28 nm equiv). Si/SiO₂: NO d-parameters exist for any
semiconductor/insulator (2025 roadmap: zero occurrences of
silicon/semiconductor/insulator in its Feibelman sections). Figshare 13772371
(numeric Au tables) STILL 403, 3 ways — cheapest closure remains that
download (P2 §8 flag stands). Central 12.64 / buildable 15.24 UNTOUCHED; no
frozen doc edited. Script `scripts/t1_q39_dparam_palette.py` (`--check` 10
pins PASS ~19 s, incl. Q4 bit-exact Ir cross-pin vs the committed P2 artifact
0.0e+00 and Q0 d=0 == lifshitz_ref 1.5e-16 over 4 materials × 4 gaps);
artifact `data/artifacts/q39/d_parameter_palette.json`; report
`data/research/agent_reports/theorist/2026-08-27-q39-d-param-palette.md`.
Fast suite 237 passed. F1–F4 clean (static T = 0, classical Fresnel only per
dispatch; |E|-increasing edges are systematics, not levers; spill-out 3 Å
rows quoted only as reopening trigger levels — outside gradient-expansion
validity, never physics). Queue Q-39 → DONE (queue edit left uncommitted —
TASK_QUEUE.md carries other sessions' edits, T1-26 precedent). Diary
`2026-08-27-q39-d-param-palette` (`diary/_index.md` dirty/owned elsewhere,
not indexed).**

**Q-38 DONE (2026-08-27, CPU-only, no Docker) — FINITE-T AT T2 DEMAND-SIDE
SCALES: the demand-vs-ceiling ratio shifts by EXACTLY 0 % at 300 K for every
T2 family on disk (ρ_req is a classical GR solve, the Ford–Roman A/τ⁴ is the
vacuum worldline QI — no T in either; anchors reproduce Q-18: lentz +70.4,
alc +73.4, tov +73.6) — the queue falsifier fires on its "T = 0 proven
universal" branch, no T2-ceiling recalculation triggered. The member that
DOES move is the SUPPLY at µm pocket gaps (new pressure machinery, Q-18
conventions, flat-Au pair + thick-film-regime Ir stack at 0.5/1/5 µm):
F(300)/F(0) = 0.908/0.830/1.463 (Au; stack within 2 %), p_z ratios
0.940/0.873/0.901 — below λ_T/2π = 1.215 µm the Drude (Bostrom–Sernelius)
TE loss REDUCES |F|; the ×1.46 enhancement at 5 µm was F3-audited and is the
classical material-independent n = 0 TM term (Au pair and Ir stack converge
to the same |F(300)|), i.e. PURE ENTROPY: internal energy U = F − T dF/dT —
the T00-like quantity T2 demand is stated in — is +0.7 %/−2.5 %/−92 %, and
at 5 µm the ambient blackbody bath (6.13e-6 J/m³) is 7.7× the Casimir
magnitude — a room-T µm pocket is net POSITIVE before any demand accounting.
RULING (caveat on record): T = 0 is proven universal for demand-vs-ceiling;
it is NOT universal for any future demand-vs-supply comparison quoted at µm
pocket scales (use finite-T U there); nm-scale floor numbers 12.64/15.24
untouched (≤1.8e-5 orders, 2026-08-26 report). η relaxes 3.34 → 2.06 at 5 µm
(classical d⁻² regime). Script `scripts/t2_finite_temp.py` (`--check` 20
pins PASS ~2 min: pressure kernel vs −dF/ds 3e-6; T→0 vs Q-18's independent
pressure integrals 6.9e-6 flat/2.4e-4 stack; gap kernel bit-reproduces
`e_add` on GL nodes 0.0e+00; classical 20 µm limits 2e-4; ξ-tails 0.0e+00 —
n_max = 55/28/6 at 0.5/1/5 µm is semiclassical physics, not breakdown);
artifact `data/artifacts/q38/finite_temp_t2.json`; report
`data/research/agent_reports/theorist/2026-08-27-q38-finite-temp-t2.md`.
Verify-briefs corrections: dispatch's "vdb_pocket" has NO on-disk ρ_req/τ
(S1-B runs 08-28→09-05) — warp_shell_tov substituted from the frozen Q-18
JSON, re-run part 2 for vdb_pocket when S1-B lands (one-line addition);
"hour-scale worldtube durations" is wrong (on-disk τ₀ = 1.4e-8–1.8e-7 s);
"ξ_c ≈ 0.6 keV, 100× higher than nm" is inverted (ξ_c = c/2s ≈ 0.1 eV at
1 µm). F1–F4 clean (static equilibrium; thermal time ħ/k_BT = 2.5e-14 s ≪
every τ₀; no QI claim attaches). Queue Q-38 → DONE (queue edit left
uncommitted — TASK_QUEUE.md carries other sessions' edits, T1-26 precedent).
Diary `2026-08-27-q38-finite-temp-t2` (`diary/_index.md` dirty/owned
elsewhere, not indexed).**

**Q-37 (ADHESION) DONE (2026-08-27, CPU-only, no Docker) — SUB-0.7 nm CEILING
PRICED: a 0.5 nm gap is worth +0.288 orders (u(0.5)/u(0.7) = 1.939, record
path, t\* re-optimized monotonically) and the gain is systematic-immune (ε
source band cancels in the ratio to ±0.0004; image-force branch +0.21;
percolation-constrained t = 1.0/3.1 nm +0.26/+0.22; 3 ML continuity +0.28) —
the queue falsifier ("≤0.15 → engineering-limited") does NOT fire — but the
LEVER IS CLOSED ON ITS PREMISE: at 0.5 nm the gap is 1.84 Ir atomic diameters,
t\* = 0.470 nm = 2.12 ML (deeper below every measured percolation threshold
than the record's 2.35), and |E_add| = 0.53 % of 2γ_Ir — adhesion is contact
chemistry, not Casimir, and termination layers that reduce it add ~0.2–0.3 nm
per surface into the gap. RULING (judgment-call precedent): **the 0.7 nm floor
is GRANULARITY-limited, not adhesion-limited — adhesion control cannot unlock
0.5 nm; +0.29 recorded as a conditional ceiling (Q-34 precedent), central
12.64 UNCHANGED, buildable 15.24 untouched, no escalation.** Tunneling
validated at 0.5 nm: τ-model regular (τ_wkb 6.8e-6/τ_mid 2.6e-3, all 9
junction ε finite ≥ 1, no singularities), all variants SUPPRESS (charge −6.3 %
→ −32.2 % over 0.7 → 0.5 nm, monotone, worst variant cond_mid/au_anchor
unchanged — no crossover). N8's "image force bites much harder at 0.5"
quantified for the first time: at FIXED W_eff = 2 eV the charge is gap-flat
(−46 % both gaps); only gap-scaled ΔW ∝ 1/s (W_eff(0.5) = 0.69 eV [calc],
QCM-scope-stretched) makes it bite (−54.7 %), and even that branch keeps
+0.21. T_μν audit at 0.5 nm CLEAN (Q-18 machinery): pair η = 2.033 (exact
−dln|E|/dln s identity to 2e-7), stack η_gap = 2.312, p_∥ > 0, NEC combos
regular, u/u_PEC-envelope = 4.1e-3 ≪ 1 — NO worldline-QI anomaly, no F3 bug.
Running exponent 0.7 → 0.5 is s^−1.97 (vs s^−3 naive: +0.44 promised, +0.29
real — softening is part of the finding). Script
`scripts/t1_adhesion_ceiling.py` (`--check` 15 pins PASS ~1 min, incl.
bit-exact record reproduction u(0.7, 0.5203) = 1.4559003e7 and bit-exact
cross-pins vs the m03-forensics sub-nm sweep); artifact
`data/artifacts/q37/adhesion_ceiling.json`; report
`data/research/agent_reports/theorist/2026-08-27-q37-adhesion-floor.md`.
Verify-briefs: "via lifshitz_ref.py" → record path is
`t1_floor_volumetric.u_of` (built on it); **TASK_QUEUE.md carries TWO "Task
Q-37" entries** (S1-D chart BLOCKED — untouched — and this adhesion entry) —
numbering collision flagged for the queue owner. F1–F4 clean (static T = 0;
the one |E|-increasing number is graded NOT-buildable — do not relay as
headroom). Queue adhesion-Q-37 → DONE (queue edit left uncommitted, carries
other sessions' Q-35/Q-36/Q-38/Q-39 edits, T1-26 precedent). Diary
`2026-08-27-q37-adhesion-ceiling` (`diary/_index.md` dirty/owned elsewhere,
not indexed).**

**Q-36 DONE (2026-08-27, CPU-only, no Docker) — FILM-ε GAP DOCUMENTED AND
PRICED: no measured ε exists at the floor film's thickness (t\* = 0.52 nm)
or energy band for ANY metal, the δu transfer function is SHALLOW (10 %
weaker ε → −0.034 orders), and the worst measured deposition anchor maps to
−0.16…−0.32 orders one-sided down — DOMINATED by Q-31's standing ALD
percolation bracket (same physical systematic, not additive). Central 12.64
UNCHANGED; N8 §7.5 re-priced from qualitative caveat to quantified band; no
escalation.** Report
`data/research/agent_reports/coordinator/2026-08-27-film-eps-gap.md`;
script `scripts/t1_film_eps_floor_sensitivity.py` (`--check` 5 pins PASS,
incl. record reproduction u(0.7, 0.5201) = 1.4559e7 to 1.9e-7 and the F3
direction gate weaker-film → smaller u); artifact
`data/artifacts/film_eps_gap/sensitivity.json`. **Literature (2 researcher
sweeps, OA Unpaywall-checked): one genuinely NEW dataset — Schmitt 2023,
Coatings 13, 787 (OA CC-BY; missed by litwatch-2's 2024–2026 date window) —
thickness-resolved ALD-Ir SE + XRR down to 1.6 nm: density 38 ± 9 % of bulk
at 1.6 nm / 62 ± 9 % at 2.0 nm, n,k suppressed ~50–80 %, but coverage only
0.56–6.53 eV. Every thickness-resolved dataset for every metal stops below
6.6 eV — under the floor's 7.6 eV spectral median (m03-forensics) — and the
thinnest measured film of any metal (1.6 nm Ir / ~3 nm continuous Au) is
3–6× t\*; Pt has ZERO sub-2.5 nm optical data (Altunin 2025 is
structural/electrical only); Cu is unusable (oxide core–shell below ~5 nm);
Au class anchor: γ ×3–7 at 3–4 nm measured, ω_p bulk-flat when
continuity-engineered vs −28 % island-dominated (morphology, not thickness,
sets the size — Hövel 2010: EMT fails below percolation, "film ε" is not a
well-defined single quantity there).** Transfer function on the exact Q-31
record path (u_of tun="worst", srm=True; eps_plate override only, SRM +
junction kept at record bulk constants; t\* re-optimized where it matters —
moves ≤0.03 nm, recovers nothing): γ_FS = γ + v_F/t\* (8.9× bulk) →
−0.021; ω_p² × 0.58 → −0.031 (floor is interband-dominated in its source
band); χ × 0.9 → −0.034; χ × 0.62 / 0.38 (Schmitt density anchors) →
−0.156 / −0.322. Two-bracket presentation matching Q-31's:
**sputter/physics-limit 12.65–12.67; ALD density analogue 12.80–12.96 —
inside Q-31's ALD process-of-record 12.97–13.16** (discontinuity priced two
ways; charge one, never both). Falsifier graded: "<5 % spread at ξ_c"
uncertifiable (no data in band); ">10 % weaker" fires on the ALD anchor and
is re-priced above, within the standing band. Verify-briefs correction: the
dispatch's "quantify at ξ_c = 140.9 eV" contradicts the frozen forensics
spectral weights (ξ_c band carries 0.77 % of floor energy) — priced over
the real 1–35 eV source band instead. **Q-32/M-03 flag delivered: SCUFF is
fed the same bulk-Ir MATERIAL block as the TMM reference, so M-03 verifies
the floor cell's NUMERICS, not the bulk-ε assumption — this band rides on
top of any M-03 verdict and must be quoted alongside it.** Metrology
recommendation: fold into RIG-Q31 as ONE PVD-Ir package — XRR density
(€183–271/sample + €97, 2 wk, table-top; the forensics-identified dominant
edge is DENSITY, not ε₂) + 4-point R(t) + AFM coverage; STEM-EELS ($2–8k,
4–8 wk, contract facility) is the only single-shot 1–35 eV ε route and is
gated on density <70 %; synchrotron VUV/EUV ellipsometry (PTB/BESSY-II) is
a 6–12 mo background item; continuity gate is a PREREQUISITE for any
sub-2 nm ε measurement. F1–F4 clean (static T = 0; every recomputed |E| is
SMALLER than the record — F3 exercised as pin P4; no solver runs, no
capability timelines). Queue Q-36 → DONE (queue edit left uncommitted —
TASK_QUEUE.md carries other sessions' Q-35/Q-37 edits, T1-26 precedent).
Diary `2026-08-27-q36-film-eps-gap` (`diary/_index.md` dirty/owned
elsewhere, not indexed).

**Q-34 DONE (2026-08-26, CPU-only, no Docker) — N4 §2b INTERDIGITATED 3-D
TOPOLOGY PRICED AND CLOSED: the last unpriced void in the static bound
structure is worth +0.061 orders realizable (< 0.3 close bar) and at most
+0.469 even for self-contradictory zero-volume bulk-opaque walls (< 0.5
escalation bar); floor-scale cell UNMESHABLE with numbers. No funding
escalation; 12.64 floor unchanged.** Study
`docs/n4-interdigitated-design-study.md`; script
`scripts/t1_interdigitated_ceiling.py` (`--check` 6 pins PASS ~4 s, incl.
record reproduction u(0.7, 0.5201) = 1.4559e7 to 1.9e-7); artifact
`data/artifacts/q34/interdigitated_ceiling.json`. Ceiling = Σ_pair ×
|E_pair^max| × X_beyond, every factor granted at an unreachable supremum:
stereology packing Σ ≤ 1/(s+t_wall) (planar SATURATES it; pin-lattice
optimum 1/(2s) = 0.714/nm < planar 0.820/nm; comb/gyroid at or below —
pinned P5), per-facet energy granted at the corrected BULK-Ir pair
2.6094e-2 J/m² (cond_mid/au_anchor; real walls are translucent,
φ_film(t\*) = 0.6808, pinned < 1 at every t), X_beyond = 1.15 covering the
measured beyond-PFA excess (+7–14% sweep-002/005, +12.4% sphere anchor) and
N4's three-body term (≤ +0.11% attractive branch) with margin — ×2.0
sensitivity still only +0.301. Structural finding worth keeping:
**interlocking walls are LATERAL features (≥ 5 nm fab rule) while planar
films are VERTICAL (t\* = 0.52 nm) — interdigitation is dominated at every
buildable scale (fab-scale ceiling 4.73e4 vs buildable 3.615e4, ×1.31
inside the allowance), and the realizable floor-scale ceiling collapses to
the planar optimum × the non-additivity allowance.** Meshability (second
closure branch): pin cell ≈ 15k panels (T1-26 corrugated ny16 = 936 × ny),
LU 16B·N² ≈ 3.6 GB = the whole box, O(N³) ≈ 4000× a corrugated row, 2-D BZ
CC-11…13 required (non-separable, no 1-D reduction) → O(1e3–1e4)
container-h; T1-24's ny32-infeasible corner ruling applies a fortiori; no
PEC rescale rescue (Ir dispersive). Verify-briefs corrections on record:
the dispatch's "N4 §7 upside estimate" doesn't exist (N4 ends at §6; no
upside number existed anywhere — this study supplies it); the "13.2/13.0
orders" grading is VC score-direction (translated: escalate iff ≥ 0.5
orders DEEPER than 12.64, i.e. u ≥ 4.60e7); "alternating offset layers" is
planar-separable — already inside the N4 §2 grouping theorem, not in the
void. Lever-roadmap §9 falsifier stays as written (frozen doc untouched);
mechanical caveat recorded one-sided in our favor (cantilevered 3-ML
fingers make the 0.7 nm adhesion floor OPTIMISTIC for this topology).
F1–F4 clean (static T = 0; ceilings close a lever, nothing relayed as
achievable |E|; no solver runs). Queue Q-34 → DONE. Diary
`2026-08-26-q34-interdigitated` (`diary/_index.md` dirty/owned elsewhere,
not indexed).

**Q-33 DONE / Q-32 QUEUED (2026-08-26, CPU-only, no Docker) — M-03 CORRECTED
RE-RUN DESIGNED & PRE-REGISTERED; container launch gated to the 2026-09-06
window (after S1-C3 + S1-B, Q-29 one-container schedule).** Design FROZEN
`docs/t1-m03-scuff-corrected-design.md`; calc
`scripts/t1_m03_corrected_calc.py` (`--check` 7 pins PASS — reproduces the
Q-28 v2 forecast bit-exactly, 1.016313/6.227567, and pins the FIX-2
self-term cancellation identity to 4e-15); artifact
`data/artifacts/m03_scuff_corrected/prereg_calc.json`; runner `--set v3`
added to `scripts/t1_m03_scuff.py` (dry-run verified; NOT executed — the v3
path self-refuses before 2026-09-06 and while ANY `data/t1_surrogate/*.pid`
is live, since S1 pidfiles don't match `container_busy()`'s patterns).
**Both Q-28 fixes implemented as INDEPENDENT routes so a single systematic
can't fake a verdict: FIX 1 grades the raw four-surface film row against
the SCUFF-reference-state energy E_int + 2·E_self = −1.2007e-1 J/m²; FIX 2
re-runs the identical film geometry at gap 7.0 nm with period (1.4 nm),
mesh and GL-32 ξ grid frozen to the near row's, so ΔE = E(0.7) − E(7.0)
cancels the self terms exactly and the N8 t\* suppression φ is directly
measured.** Frozen centers (Q-28 reconstruction × mesh residual, ±10 % CI):
flat Ir 0.7 nm 1.0163; film vs corrected ref 0.9771; ΔE/ΔE_ref 0.9205;
φ 0.6130 (φ_TMM 0.6768); drift [0.90, 1.10]; BZ trend (Q-19 requirement)
CC-11/CC-9 0.9824, CC-13/CC-9 0.9774 — the model says CC-13 is
BZ-converged at this cell. Pre-named model risk with a frozen decision
rule: the far row sits at gap/L = 5 (reconstruction validated at 0.5) and
CC-9 overweights its 0.24 %-dense residual interaction ~22× (~5 % of ΔE,
charged in the center — SCUFF runs the identical CC rule); P2‴ AND P3‴
must pass for the film verdict, and a lone miss attributes to its
pre-registered suspect instead of being diagnosed post hoc. Verdict map:
all pass → **M-03 substance CLOSED, "certified 12.64 under review" rider
lifted** (the 2026-08-25 FAIL stays on record as a grading outcome); any
≥0.4-order deviation on a passing pipeline → floor DEMOTED, escalate. v2
amendment superseded-not-deleted (Q-28 pre-registered v2-as-frozen fails
worse, 6.23 vs 0.979, and refuted its REGIONS hypothesis). Est ≈ 8 h
worst case, one ≤9 h slice; PEC/Au controls not re-run (v1 passes, ξ
change immaterial there: 1.0003/1.0038). Q-32 prompt corrected on the
frozen record (verify-briefs): diagnosis lives in Q-28 §5 (not §3–4); the
"1e4–1e12 rad/s GL nodes" spec is garbled (grid = GL-32 on [0, 6/gap_um]);
"minimum 5 nm Ir period per fab rule" would verify the wrong object — the
floor cell IS t\* = 0.5203 nm / 0.7 nm (5 nm is the buildable rule) — N8
geometry retained. Fast suite green. Flag: `data/artifacts/m03/` (Q-20's
v1 measurement JSON+log, referenced by Q-28 and this prereg) is still
untracked — left to the Q-20 owner per agents-commit-their-own rule.
F1–F4 clean (design + CPU references only; no solver runs). Queue Q-33 →
DONE, Q-32 → QUEUED. Diary `2026-08-26-q33-m03-corrected-design`
(`diary/_index.md` dirty/owned elsewhere, not indexed).

**Q-31 DONE (2026-08-26, CPU-only, no Docker) — Ir FILM PERCOLATION
CROSS-CHECK: every measured percolation threshold is thicker than the N8
floor's 2.35-ML film; forcing a measured-continuous film at the 0.7 nm record
gap costs +0.05…+0.85 orders. Central 12.64 UNCHANGED; the N8 §7.5 film
systematic is re-priced from a qualitative caveat to a quantified one-sided
band.** Report
`data/research/agent_reports/literature_miner/2026-08-26-ir-percolation-crosscheck.md`;
script `scripts/t1_ir_percolation_floor.py` (`--check` 10 pins PASS, incl.
record reproduction u(0.7, 0.5201) = 1.4559e7 to dev 1.9e-7 and
constrained-u ≤ record gates); artifact `data/artifacts/q31/`; commit
`009a9ad`. **Literature (researcher sweep, all OA statuses Unpaywall-checked):
Ir-specific thresholds EXIST but are all ALD-grown — Schmitt 2021 (Coatings
11, 173): percolation 3.1–5.2 nm = 14–23 ML at only 58–67 % bulk density;
Han 2025 (Small 21, 2504724): minimum conductive thickness 5.2–12.1 nm,
process-dependent. Pt sputtered (Altunin 2025, Molecules 30, 4794): 1.0 nm
(lit band 0.83–1.3), near-continuous 2.0, fully continuous 3.0. Wigner–Seitz
Pt→Ir scaling is a 2–6 % non-factor — the dominant confound is DEPOSITION
METHOD (all Pt data sputtered, all Ir data ALD); NO sputtered/evaporated-Ir
percolation measurement exists anywhere → RIG-Q31 filed: 4-point-probe R(t)
of PVD Ir on amorphous SiO₂, 0.2–6 nm + AFM coverage — days of standard
metrology, the single datum that collapses the ladder to one number. Kopnov &
Gerber (arXiv:2503.01377): conduction-onset thresholds understate true
continuity by up to ~4× → every rung is a lower bound.** Ladder on the exact
record path (`u_of(s=0.7, t_perc, tun="worst", srm=True)`): t_perc = 1.0 nm
(Pt-sputter analogue) → 12.686 (+0.050); 2.0 → 12.838 (+0.202); 3.1 (Ir ALD
onset, measured) → 12.973 (+0.337); 5.2 (Ir ALD closed) → 13.156 (+0.520);
12.1 (worst ALD process) → 13.490 (+0.854). Two monotonicity gates make the
constrained optimum sit exactly at (s = 0.7, t = t_perc) — **percolation does
not move the optimal gap**; the brief's literal "gap where t\*(s) = t_perc"
point (s_perc 1.47–36.9 nm) is computed but strictly dominated (0.9–5.4
orders worse) and NOT quoted as a floor. **Verdict: number of record stays
1.4559e7 J/m³ = 12.64 (precedent P2/M-03 — bands move, centrals don't);
two-bracket presentation: sputter-analogy 12.69–12.84 (physics-limit,
INFERRED-only for Ir), ALD process-of-record 12.97–13.16 — which lands inside
and finally gives a traceable basis for the "realistic 12.9–13.0" the repo
already quoted on judgement. N8's own internal 3-ML floor (+0.007) was
7×–120× too small. Buildable 15.24 is percolation-safe (5 nm min-feature is
stricter than every rung ≤ 5 nm; worst-case 12.1 would cost +0.18).**
Queue falsifier fired on its "above" branch; recorded distinction: the
threshold constrains the FILM t, not the GAP s. F1–F4 clean (static T = 0
Casimir; every constrained |E| is SMALLER than the record — no F3 exposure).
Queue Q-31 → DONE. Diary `2026-08-26-q31-ir-percolation` (`diary/_index.md`
dirty/owned elsewhere, not indexed).

**FINITE-TEMPERATURE LIFSHITZ DONE (2026-08-26, CPU-only, no Docker) —
T = 300 K moves the T1 floor by 1.2e-6 to 1.8e-5 ORDERS; room temperature is
CLOSED as a T1 question.** Report
`data/research/agent_reports/theorist/2026-08-26-finite-temp-lifshitz.md`;
core `scripts/lifshitz_ref.py` (new `lifshitz_E_per_A_T` /
`lifshitz_E_per_A_T0_matsubara` — the Matsubara sum with the n = 0 term at
half weight, same Fresnel algebra and same log-k grid 1e4–1e12/400 pts as the
committed T = 0 routine); driver `scripts/t1_finite_temp.py` (`--check` 26
gates PASS, ~15 min; `--all` ~30 min; `--replot`); tests
`foundry/tests/test_finite_temp_lifshitz.py` (11 fast, ~12 s); artifacts
`data/artifacts/t1_finite_temp/` (JSON + 2 plots). **Ratios |F(300 K)|/|F(0)|:
flat bulk-Ir pair 1.0000028 / 1.0000026 / 0.9999886 at s = 0.7/1/5 nm; BARE N8
stack per-period E_add 1.0000295 / 1.0000320 / 1.0000417 at t = 0.5201 /
0.700 / 2.985 nm (t\* of record). The 12.636-order floor becomes 12.63599 —
four orders of magnitude below the narrowest systematic already carried
(±0.11 plane, ±0.13 Ir ε band); the buildable s = t = 5 nm point deepens by
9.3e-6 orders. Nothing on the record moves.** Method note that is the real
deliverable: **the finite-T sum IS the trapezoid rule for the T = 0 integral
with step ξ₁**, so differencing it against the committed T = 0 routines
(which disagree with it by 6–8e-6 on quadrature alone — the size of the
signal) would give a meaningless number; every ratio uses a T = 0 baseline
from the SAME pipeline driven to zero step (Richardson over sub = 1…16,
observed order p = 1.89–2.01, residual 1e-8; ±2–3 % quoted on each
deviation). Stack machinery re-expresses N8's two-sided TMM with an arbitrary
ξ quadrature and **reproduces `e_add` to 0.0e+00 when fed the GL nodes**.
Validation pins: low-T F(10 K) vs `lifshitz_E_per_A` 7.8e-6; classical limit
(ε = 1e8, TM-only) 0.80 % at 5 µm / 0.021 % at 20 µm; ξ-cutoff tail 0.00e+00;
thick-film limit t → ∞ reproduces the flat-pair ratio to 2.0e-7. **Three
traps recorded: (1) `ε k₀² → 0` at n = 0 is Drude/dielectric-specific — the
PLASMA model keeps ε k₀² → w_p²/c² and a live n = 0 TE reflection (that IS
the Drude/plasma split); (2) ε = 1e8 is NOT an ideal metal at nm gaps (its TE
switches on below ξ₁ and the sum under-resolves it — reports 6.4e-4 at 5 nm,
three orders too big), replaced by an exact ideal-metal closed form; (3) the
stack T-ratio is NOT t-independent.** F3 note: several ratios EXCEED 1
(|F| slightly larger at 300 K) — treated as a bug first and it survives: it
is the Euler–Maclaurin defect ΔF = −(ħξ₁²/48π²)I′(0), reproduced from I′(0)
alone to 3–6 %, with I′_TM > 0 ∝ 1/s² against a gap-independent I′_TE < 0
(the Drude TE turn-on) ⇒ the flat-pair sign flips between 2.5 and 3.0 nm;
invariant under every numerical knob (≤6e-8), and the internal energy U flips
the sign back. Gap scan to 1 µm: deviation crosses 1 % only at ~110 nm
(λ_T/2π = 1.21 µm) — the thermal-Casimir controversy lives 3–4 decades away
from anything T1 builds; the Drude/plasma spread at the T1 gaps is
2.8e-6…1.1e-5. Drude kept as the model of record (not switched). Ambient
blackbody energy density 6.13e-6 J/m³ = 12.4 orders below the floor. F1–F4
clean. Diary `2026-08-26-finite-temp-lifshitz` (`diary/_index.md`
dirty/owned elsewhere, not indexed).

**Q-29 DONE (2026-08-26, CPU-only, no Docker) — S1 CAMPAIGN SCHEDULE COMMITTED:
frozen calendar dates + re-baselined container hours written into the S1-A/B/C3/D
queue entries; both VC commands (2026-08-26T00:39Z + T03:41Z) answered 3 days
before their 08-29 deadline.** Re-baseline from actuals (campaign-1 ~90 s/eval
wall; Q-27 ~146 s/eval wall incl. timeouts): S1 planning cost 1.5–2.5 min/eval,
×2.3 for the S1 template (s1-vdb-design §2.2), i.e. ×3–4 on the frozen 8–11 h
S1-B design estimate. **Committed: S1-A ALREADY RAN (08-25 campaign 1 + 08-26
Q-27 pilot, BOUNDED — the VC's "when will S1-A run" is answered by actuals; only
Rthick unwalked, ~0.2-order class, deliberately not scheduled). S1-C3 →
2026-08-27, 3–8 h (shortest first; falsification confirmation expected). S1-B →
2026-08-28→09-05, 28–48 h in daily ≤9 h slices (B1 anchors + B2 pilot 08-28; B3
main search 420 evals 08-29→09-01; B4 ladders + P2 + F7 09-02→09-05). S1-D chart
(CPU) by 09-12.** One-container check: window OPEN now — no live pidfiles, no
running containers, no queued T1 container work (T1-ML batch ran 08-20; M-03
closed). Allocation: local box, nullbreak/octave-warpfactory, ~31–56 container-h
total, zero incremental cash — nothing for the VC to fund. M-04 gate answer (VC
Q5): container results land 09-05 (buffer 09-09; 2× overrun contingency ~09-16),
reports by 09-12 → **M-04 (09-30) folds both answers (supply wall + S1
demand-side), not "still running."** Success gates + contingencies frozen
per-entry in `.claude/TASK_QUEUE.md`. Queue Q-29 → DONE. F1–F4 clean
(scheduling only; no solver runs). Diary `2026-08-26-q29-s1-schedule`
(`diary/_index.md` dirty/owned elsewhere, not indexed).

**M-03 FLOOR FORENSICS DONE (2026-08-26, CPU-only, no Docker) — the 0.7 nm
Lifshitz floor is self-consistent and UNCHANGED at 12.64 orders; the
scuff-cas3D disagreement that failed M-03 is fully accounted for and is NOT
about iridium and NOT about physics.** Report
`data/research/agent_reports/theorist/2026-08-26-m03-floor-forensics.md`;
script `scripts/t1_m03_floor_forensics.py` (`--check` 16 pins PASS, ~20 s);
artifacts `data/artifacts/m03_forensics/` (JSON + 5 plots). **(1) Sub-nm
sweep [1.0, 0.3] nm, Ir headline + Au baseline, SRM + tunneling charged:
u\*(0.7 nm) = 1.4559e7 J/m³ = 12.636 orders, bit-reproducing N8. LOCAL
Lifshitz shows NO inflection and NO softening anomaly — per-area running
exponent 2.070 → 2.049 → 2.019 (1.0/0.7/0.3 nm), a monotone approach to the
exact non-retarded s⁻² law; Ir had already crossed into the vdW regime ABOVE
1 nm, so nothing new happens below it. Every exponent break is the TUNNELING
charge. New: volumetrically there IS mild local softening (p_u 3.100 → 2.997
→ 2.917 at 5/0.7/0.5 nm) because **t\*/s RISES as the gap closes** (Ir 0.597
→ 0.743 → 0.940; at 0.5 nm the optimal film is 4.2 ML and as thick as the
gap) — extends N8 §3's t\* rule below its published range; and charging the
corrections moves AU's t\* rule (0.555 local → 0.858 at 0.7 nm) but not Ir's,
so N2's t\* ≈ 0.5s is correction-naive as well as Drude-Au-specific. Ir/Au
volumetric edge is ×3.53 at the floor once corrections are charged (×2.35
local). 0.7 → 0.5 nm buys only 0.29 orders corrected vs 0.47 local.**
**(2) Tunneling cross-check: Au and Ir genuinely part company.** N3b's Au
bracket reproduces to one grid step (s\* = 0.40 cond/WKB, 0.70 cond/midgap,
never dens/WKB; worst-variant 0.70 nm, p = −0.33 there — Au's growth is dead
AT 0.7 nm). **Ir never turns over at any gap down to 0.07 nm**, and this
SURVIVES N8's own model-scope objection: the `bound=True` switch is not a
valid bracket (it breaks the τ→0 limit — 93 % suppression at 1 nm where
τ = 6e-11), so a **τ-interpolated junction** was built (vacuum at τ = 0,
plate at τ = 1, pinned 2.2e-16) and it moves the 0.7 nm suppression by
**0.06 %**. The ×0.40 deep-gap suppression floor below 0.2 nm IS a
model-scope artifact and is labelled as such. **(3) Ir ε band CONFIRMED, not
widened: u(0.7 nm) ∈ [1.369e7, 1.820e7] = 12.539–12.662 orders, width 0.124
= the record's ±0.13.** Spectrally resolved for the first time: **ξ_c = c/2s
is NOT where the floor energy lives** — at 0.7 nm the median sits at 7.6 eV
and 90 % is below 31.2 eV (≥100 eV: 0.77 %); the probe moves 5.4 → 7.6 eV
between 5 nm and 0.7 nm, not 19.7 → 141 eV (deep non-retarded regime: the ξ
cutoff is set by where the MATERIAL stops responding). Two record framings
refined, no number moved: the Ir-vs-PEC anti-correlation is the s⁻³-vs-s⁻²
exponent split, not a spectral shift; N8 §7.1's high-ξ f-sum branches do
weigh 77× more at the floor but go 0.01 % → 0.77 %. 10–25 eV carries 26.5 %
of the floor energy and **44 % of the Ir source band → the P3 lit-watch
target is correctly aimed**, but priced honestly: the band is asymmetric
(−0.027 A→B / +0.094 f-sum-renorm) so closing it buys 12 % of the width; the
dominant edge is the film-density deficit (needs a density measurement, not
ε₂). The closed-form 4-oscillator fit of record reproduces its parent spine
to ×1.0000 at the floor despite being 45 % low at 800 eV — **model of record
validated where it matters**. **(4) M-03 SCUFF discrepancy SOLVED: all five
rows reconstructed from CPU physics to 0.4–6.9 % with exactly two
ingredients.** Rank 1 = ξ-quadrature (GL-10's lowest node at 21.9 eV vs an
integrand 90 % below 31.2 eV; factor 0.6292, reconstruction 0.604 vs 0.6185
measured) — **independently confirms the M-03 owner's v2-amendment
diagnosis to 4 s.f.**; root cause of the mis-grade is that the prereg centre
was `cc9_factor × mesh_residual` and `cc9_factor` is a ratio in which the ξ
rule CANCELS, while `E_ref` used a dense grid to 3ξ_max. Rank 2 = **NOT the
amendment's "inverted REGIONS"** but a **reference-state mismatch**:
scuff-cas3D's energy is relative to ALL surfaces separated, so a
free-standing film built from two SURFACEs is charged its own
interface–interface energy (E_self = −5.06e-2 J/m² vs a −1.88e-2 interaction
reference → factor 6.37) which the TMM reference omits. Evidence: the A/B
variants returned **bit-identical** `energy_cell = -1.6404462447875086`
(REGIONS order is a no-op → the inversion hypothesis is dead), the pathology
appears at 50 nm in Au where quadrature is innocent and the flat control
passes, the ratio is ≈4 across 71× in gap, and mesh drift is 0.956 with zero
warnings; the inverted-stack hypothesis misses by +72 % (Ir) and +163 % (Au).
Rank 3 BZ CC-9 (few %, material-dependent, sign-changing). Ranks 4–6
REFUTED with evidence: no scale-invariant rescaling is used (PEC@0.7 nm
passes at 1.027), the **Ir MATERIAL block is correct** (algebraically ≡
`eps_ir` at w = iξ; the `junk at end of line` was a pre-fix parser abort),
per-cell/per-area conversion is correct. **Pre-registered forecast: if the
frozen v2 amendment runs as written, `flat_ir_0p7_gl32` → 1.016 (PASS) and
`film_ir_0p7_n4_gl32` → 6.23 vs a 0.979 centre (FAIL, worse than v1)** —
fixing the quadrature removes the accidental suppression of the omitted
term. Two one-line fixes given (add 2·E_self to the film reference → 0.977;
or difference two gaps so the self terms cancel exactly and φ becomes
directly measurable). **M-03's FAIL-with-cause verdict stands as a grading
outcome; half its recorded cause is superseded. Nothing here is evidence
against N8's floor — and nothing here verifies it either: 3D BEM
verification of the floor cell remains OPEN.** F1–F4 clean (static T = 0
Casimir; suppression gate P7 passes at every gap). Diary
`2026-08-26-m03-floor-forensics` (`diary/_index.md` dirty/owned elsewhere,
not indexed).

**Q-27 DONE (2026-08-26, ~8.1 h Octave container, one-container rule held) —
S1-A CONTINUATION PILOT RAN: the mass axis is BOUNDED at the compactness
wall; the strongest S1-A lever is now physics-terminated, not
box-terminated.** Report
`data/research/agent_reports/simulationist/2026-08-26-s1a-continuation.md`;
raw data `data/t2_search/boundary/poly_mshell_ext/` (local, gitignored per
convention). Launched with the prereg's frozen command (verify-briefs: the
dispatch's `--bounds [3.6e27,8e27] --points 5` paraphrase is not the prereg
CLI). **Floors (best-of-seeds): 1.3638e40 J/m³ AT the 3.6e27 kg registered
bound (G1 PASS vs campaign-1 1.43e40), then monotonically WORSE —
2.18e40 → 2.81e40 → 1.87e41 — and total TOV-solve failure at 8e27 kg
(both seeds `all_failed`).** Failure class is the measurement: 15×
`findK: no bracket` (`metricGet_PolyWarpShell>solveStruct`, onset 5.371e27,
majority 6.55e27) — inside the pre-computed Buchdahl/causal-Γ window
7.0–7.8e27 kg (prereg §3). Extension gain: **zero orders**; global S1-A
floor stands at 1.36e40 J/m³ ≈ 33.0 orders above the N8 supply floor.
**[Q-42 relabel, 2026-08-27] That floor is a BOUNDARY-TRANSITION COST —
the energy-condition price of the shell's outer surface R2, not a bulk
negative-energy density filling the wall** (magnitude unchanged; see the
Q-42 block at the top of this file).
Fitter INCONCLUSIVE (the lever rises; asymptote CI unbounded) → verdict of
record **BOUNDED** per F-A3's raw-magnitude rule. **P4 MISS = the finding:
winner Γ migrates 2.26→2.61→3.04→3.43 with mass — the TOV-mass and
EOS-softening levers TRADE OFF (compactness–EOS coupling), they do not
stack.** F-A1 NOT triggered (min floor ~21 orders above the 1.5e19
existence-proof line); F-A2 `verify_required` false on all 10 runs; F-A4
PASS (best extension winner re-evaluated at domain 40 m / Ns 33, dx
matched: −0.39% ≤ 10%, `fa4_domain40.json`). Ledger extras: 17 per-eval
timeouts at high compactness blew the wall clock to 8.1 h vs the 2.5–3 h
estimate (scheduling note); 2 harness `TypeError` on null `nec_min`
(PENALTY-scored, non-blocking — guard flagged for harness owner). S1-A
mass axis closed BOTH directions; Rthick still box-pinned but ~0.2-order
class; recommended next: S1-B per program order. F1–F4 clean (static
semiclassical bound-mapping; no propulsion/FTL claim; no escalation).
Queue Q-27 → DONE. Diary `2026-08-26-s1a-continuation-pilot`
(`diary/_index.md` dirty/owned elsewhere, not indexed).

**Q-26 DONE (2026-08-25, CPU-only, no Docker) — S1-A continuation pilot
PRE-REGISTERED: walk the TOV mass lever past its search box to the
compactness wall.** `docs/s1-a-continuation-pilot.md`. Verify-briefs
correction: the dispatch recommended Gamma_p/Mshell_t, but those are the
two levers campaign 1 (simulationist 2026-08-25-s1a-boundary-hunt) already
walked — both BOUNDED, ≤0.32-order response, floors 1.43e40/4.19e40 J/m³.
Raw `points.jsonl` re-read shows the real open direction: the best floors
sit with **Mshell_p pinned at its 3.6e27 kg registered bound** (Rthick at
its bound too; tov family same pattern, floor still falling at its 2e27
ladder top) — the strongest S1-A lever was terminated by the search box,
not physics. Pilot (frozen prereg): lever Mshell_p in `warp_shell_poly`
(Γ stays free — tests whether the TOV-mass and EOS-softening levers STACK),
schedule 3.6e27→8e27 kg ×1.221 geometric (5 pts; 2–5 are harness-supported
extrapolation points, family bounds NOT edited), seeds 1,2, budget 20,
popsize 4 — 200 evals ≈ 2.5–3 h container, protocol/harness byte-unchanged,
`--dry-run` validated (zero Docker). Pre-computed wall [calc]: Buchdahl
M ≈ 5.99e26·R₂ kg ⇒ TOV-solve failures expected in pts 3–5; that onset IS
the measurement (physics edge, not a bug — error-class ledger required).
Prereg expectations: extension gain ≤ 0.5 orders, floor ≥ 5e39 J/m³,
verdict BOUNDED/INCONCLUSIVE; escalation threshold made well-posed (the
brief's "12 orders of zero" is dimensionless-ill-posed) as **floor ≤
1.5e19 J/m³ = 12 orders above the N8 supply floor** (roadmap §9 anchor);
any `verify_required` point → F3 verify ladder before escalation; winner
gets a domain-40 ≤10% check (box-45 lesson). lambda_an excluded on
evidence (dead NEC-floor knob per Tasks W/AC; the brief's "global scale"
reason actually describes the exact-λ rescale of s1-vdb-design §1.3,
excluded by construction). LAUNCH NOT PERFORMED — separate container-gated
dispatch; harness self-refuses on live T1 pidfiles. Queue Q-26 → DONE
(queue's only prior uncommitted edit was the dispatcher's own
PENDING→DISPATCHED for this task). F1–F4 clean (design-only; no solver
runs). Diary `2026-08-25-s1a-continuation-design` (`diary/_index.md`
dirty/owned elsewhere, not indexed).

**Q-25 DONE / P3 LITERATURE WATCH LIVE (2026-08-25, CPU-only, no Docker) —
scan 001 is ALL CLEAR: zero REOPENS-LEVER hits, all three roadmap §9
falsifiers un-fired, no number of record moves.** Four-area 2024–2026 scan
(4 parallel researcher subagents): (1) still NO bulk-density Ir ε₂ in
10–25 eV and NO Feibelman d-parameters for any 5d metal — ir-promotion-audit
and P2 verdicts independently reconfirmed; (2) thin-film: Altunin 2025
(Molecules 30, 4794, OA) shows Pt films are discontinuous islands below the
~1 nm percolation threshold — class-level evidence the N8 2.35-ML Ir film is
sub-percolation, sharpening the one-sided-down film systematic (no number
change); (3) QEI: τ⁻⁴ stands unchallenged — ~18 papers reviewed, all bound
different observables (DSNEC/QNEC/detector-heat) or strengthen unbounded
sectors (Fliss et al. 2412.10618 large-N); (4) warp: Lentz now TRIPLY
refuted (Celmaster & Rubin arXiv:2511.18251 joins Helmerich 2024 + our R3);
best published reduction (Rodal GRG 2026, 1.6–3.4 orders) is FTL =
auto-reject and 65–73 orders short of the falsifier anyway. Five owner flags
(no escalations), incl.: WarpShell-vs-Fuchs-2405.02709 tension (boundary-
localized violations per arXiv:2605.25417 — S1 owner, needs a WF run) and an
Eulerian-frame caution for the T2 pipeline (frame-robust checks find ~72%
more WEC violation, arXiv:2602.18023). Report
`data/research/agent_reports/coordinator/2026-08-25-literature-watch.md`
(+ raw logs `litwatch-001/`); protocol frozen `docs/lit-watch-protocol.md`;
recurrence = queue entry Q-25M, next scan due 2026-09-25 (Mike flips
SCHEDULED→PENDING on the date; session cron can't hold a month). F1–F4
clean. Diary `2026-08-25-literature-watch` (`diary/_index.md` dirty/owned
elsewhere, not indexed).

**P2 DONE (2026-08-25, CPU-only, no Docker) — the reflection-plane systematic
on the 12.64-order floor is re-derived from Feibelman d-parameters and is
3.5× NARROWER than the rigid proxy, with the enhancement half
literature-disfavoured for Ir.** Report
`data/research/agent_reports/theorist/2026-08-25-feibelman-ir.md`; script
`scripts/t1_feibelman_ir.py` (11 pins, PASS, ~4 s); artifact
`data/artifacts/t1_feibelman_ir.json`. **Literature verdict: NO Feibelman
d-parameters exist for Ir — none for any 5d transition metal.** The published
inventory is jellium (Al/Na), Ag/Au/Cu × (111)/(100) (Optica 8, 710 (2021)),
one Au–air measurement (PNAS 2025 / arXiv:2409.16616), and Na+Ag only in the
Casimir-specific paper (Zhang & Ding, PRL 134, 146901 (2025)); the 2025
Roadmap on Nonlocality (arXiv:2503.00519, read in full) has a Feibelman
chapter and mentions iridium **zero** times. Filed as RIG-P2 (TD-DFT with
explicit 5d electrons) — an error-bar job, not a lever. **What was derived
instead:** expanding the retarded d-parameter Fresnel coefficients (Gonçalves,
Nat. Commun. 11, 366 (2020), Eq. 1) gives a closed pole-free local plane
shift `δ_TM = [ε k² d⊥ + κ_m² d∥]/[k²(ε+1)+ε(ξ/c)²]`, `δ_TE = d∥`. Two pins
follow: (i) `d⊥ = d∥ = δ` reproduces the repo's rigid shift EXACTLY (3.8e-16),
pinning the convention `repo shift = −d⊥`; (ii) a charge-neutral surface has
`d∥ = 0`, so TE stops responding and TM is weighted by `ε/(ε+1)` — a flat
×0.82 haircut. Adding the KK requirement `d⊥(iξ→∞)=0` (rigid shifts violate
it) costs a further ×0.35 at the floor, where `ξ_c = 141 eV` is 15.7× Ir's
`ħω_p = 8.97 eV`. **Numbers:** for ±1 Å of surface uncertainty the flat-pair
band at 0.7 nm goes −40.4%/+98.7% (rigid) → **−14.9%/+25.2%** (d-par,
dispersive); equivalent rigid shift **0.029 nm** not 0.1 nm; the floor bracket
goes **12.25–13.01 → 12.53–12.74 orders**, i.e. ±0.38 → **±0.11 orders**, and
worst-on-worst with the Ir source band **12.15–13.00 → 12.44–12.77**.
**Central number of record UNCHANGED: 1.456e7 J/m³ = 12.64 orders** — and the
sign argument (spill-in for bound-screened, high-W metals; Ir has ε_b(0)=76,
W=5.27 eV) makes the band one-sided DOWNWARD, so if anything the floor
re-centres ~0.10 orders WORSE. The plane is **no longer the dominant
systematic at the floor**; the Ir ε source band (±0.13) and image-force
barrier lowering (+0.27, one-sided) now match or exceed it. Two incidental
findings: N8's published `+141.9%` upper edge holds tunneling fixed while
shrinking the gap — recharging it at `s_eff` gives `+82.5%` (flagged for the
floor-table owner, frozen doc not edited); and the as-published rational
d-parameter Fresnel form has a spurious pole at `q|d⊥| ≈ 1` that a 0.7 nm gap
reaches, so no d-parameter formulation is comfortably inside its own validity
at the floor. F1–F4 clean (static T=0 Casimir; the |E|-increasing branch is
the disfavoured one and is not relayed as a lever). Diary
`2026-08-25-p2-feibelman-ir` (`diary/_index.md` dirty/owned elsewhere, not
indexed).

**VC COMMAND 1 ONE-PAGER DELIVERED (2026-08-25, CPU-only, no Docker) — the
"STILL OWED" investor page is committed:** `data/vc/2026-08-26-roadmap.md`
(due 2026-08-26). Synthesis of lever-roadmap §0/§1/§9/§12 + Q-18; nothing
computed. P1–P8 ranked table (viability/testability/cost/upside); the two
numbers restated without jargon (buildable = 1 part in 10^15 of ship demand
= 15.2 orders; certified floor = 1 part in 4e12 = 12.64, ±0.4, explicitly
flagged under M-03 review per the failed-with-cause verdict 6860787);
component-not-net and portal-≈30-orders riders attached. Dispatch staleness
ruled on (verify-briefs rule): the command's conditional verdict ("wall holds
both sides UNLESS the demand audit yields a >12-order surprise") is stated as
MEASURED, not conditional — Q-18 ran 2026-08-25, roadmap §9 falsifier NOT
triggered (nearest family 31.6 orders above the N8 floor), so the one-pager
names the S1 positive-energy-soliton battery as the last funded open physics
question. No frozen doc edited. Diary `2026-08-25-vc-roadmap-onepager`
(`diary/_index.md` dirty/owned elsewhere, not indexed).

**M-02 CLOSED / Q-22 DONE (2026-08-25, CPU-only, no Docker) — run-002
analysis committed:** `docs/t1-run-002-analysis.md`. Best of run η = 62.250
(n=47, `3a3a16a4ca07bd98`) does NOT dethrone run-001 (−18.7% at the same
ny8 tier); independent seed 2 converged to the same hod→1.8/α→89°/small-r
basin and stalled 15 unique evals before budget exhaustion → trapezoid-L1a
is CONVERGED at ny8, no further restarts. Champion re-verification
SATISFIED on the existing record (ny8/ny16 ladder 2026-07-28: dev 10.42%
G8 FAIL, adjudicated non-blocking by T1-23; ny32 INFEASIBLE per T1-24) —
no fresh container slot requested; run-002's best never G8-verified and
doesn't need it (dominated). Gates re-run: G-CA `--check` 200 rows
(run-002 now covered) 0 violations, worst 83.4%; stability STABLE; 0
resume/cache artifacts. Number of record unchanged: η_ny16 = 84.541,
provisional. Prereg grading: P3 PASS (62.25 ∈ [35,70]), P2 holds (10.9%),
P1 direction-only (geom errors 16.1%→6.25%, band [2,5]% missed high, all
residuals r=5.0 tangency not f-floor), P4 5.22 d vs 4.7–5.0 (timeouts ran
the 6 h ceiling). M-02 → DONE on the board; Q-22 → DONE. Flag: board's
M-03 row still reads OPEN despite the committed FAILED verdict (6860787) —
left to the Q-20 owner. Diary `2026-08-25-m02-run002-analysis`
(`diary/_index.md` owned elsewhere, not indexed).

**M-01 CLOSED / Q-21 DONE (2026-08-25, CPU-only, no Docker) — the M-01 VC
feasibility brief is committed:** `data/vc/2026-08-26-m01-feasibility.md`
(due 2026-08-26); M-01 → DONE on `data/milestones.md`. Synthesis only, nothing
computed. Run-002: complete (64 evals), best −19% vs run-001 champion, number of
record unchanged, independent-seed convergence to the same basin. Next milestone
= **M-04 (09-30)** — M-03 resolved early 2026-08-25 as explicit FAIL with cause
(Q-20: Ir rows at 0.7 nm not reproducible in scuff-cas3D; certified 12.64 under
review, buildable 15.24 not implicated). Odds stated for 12 months: portal <1%,
M-05 ~5%, net negative mass ~0% (component-not-net), S1 soliton branch priced
~90%, ceiling+M-06-spec path ~85%. Dispatch-prompt staleness corrected against
this file (P1 no longer unrun — Q-18; M-03 no longer open). Diary
`2026-08-25-m01-feasibility-brief` (`diary/_index.md` owned elsewhere, not
indexed).

**Q-18 DONE (2026-08-25, CPU-only, no Docker) — T2 demand-side P1: the wall
is now measured on BOTH sides; negative-energy warp closed, positive-energy
solitons the only open branch.** Report
`data/research/agent_reports/theorist/2026-08-27-t2-demand-side.md`; scripts
`scripts/t1_stress_tensor.py` (11/11 gates) + `scripts/t2_demand_vs_ceiling.py`;
artifacts `data/t2_demand/` (newly git-negated in .gitignore). **P1-T1 (first
p_z/p_∥ ever on the record):** anisotropy η = p_z/ρ̄ = 2.05–2.27 (flat Ir
pair) / 2.37–2.48 (N8 stack gaps) — below PEC's 3 (vdW–retarded crossover;
identity η = −dln|E|/dln s). Best-aligned NEC supply |ρ+p_z| = (1+η)|ρ̄| =
1.21e8 J/m³ (pair @0.7 nm) / 8.18e7 per cell (floor stack): +0.48–0.71
orders — the pre-registered "factor, not orders". **P1-T2:** every T2 family
on disk is 68.5–75.3 orders above the Ford–Roman ceiling at its own
τ₀ = Δ/(vc) and 31.6–33.2 orders above the N8 supply floor (frozen anchors
reproduce exactly: lentz +70.4/33.2, alc +73.4, ship τ-legal 4.93e-21 s).
Ceiling meets the N8 floor at τ = 7.1e-18 s (cτ = 2.13 nm): static supply is
already QI-saturated; no τ window exists anywhere. Component alignment
closed: T2's binding NEC deficit is momentum-flux-dominated (|NEC|/|T00| =
27–61×), static Casimir supplies T⁰ⁱ = 0, so like-for-like NEC accounting
WIDENS the gap ~0.5 orders — Casimir supplies least of what T2 needs most.
Roadmap §9 falsifier ("within ~12 orders of the floor at own τ") NOT
triggered — nearest family 31.6. This is the scope page's plan-C "wall
proven" branch, entered with proof — decision input for Q-14 (09-02) and
M-04 (09-30). S1-A/B/C3 (zero-violation soliton tests) remain the only open
T2 computations. Diary `2026-08-25-q18-t2-demand-side` (`diary/_index.md`
owned elsewhere at edit time, not indexed).

**Q-19/T1-28 DONE (2026-08-25, CPU-only) — the T1-26 PEC −13.5% is a
STRIP-LATTICE ARTIFACT, not a SCUFF PEC-path bug:** `run_t1_sweep2.scuffgeo()`
declares one lattice vector → every sweep-2+ row is an x-periodic, finite
2d-wide free-edge strip in y (legacy sweep-001 template is 2D-periodic and its
PEC controls hit analytic at +2.714%, scale-invariant 10↔500 nm). T1-26 flat
decomposition: ξ GL-8 innocent (<1%); 1D-CC7 BZ +2.7%/+4.7% (PEC/Au); residual
strip-edge deficit −19.8%/−9.1% at d/W = 0.5 → 2.8134×0.9806×0.8825 = 2.435 =
measured. 2D-CC9 model independently reproduces sweep-001 (+3.4% predicted).
Frozen 2.813 stays (correct for infinite plates — fix the geometry, not the
reference); T1-26 remains VOID as graded; G-PFA ruling unchanged. Within-
protocol eta ratios cancel the strip (canonical dataset consistent); absolute
J/m² from sweep-2+ energy_cell carries −5…−20% material-dependent strip
systematics (theory-side absolutes N8 etc. unaffected). **M-03 prereg MUST:
declare a 2D lattice; grade its flat QC control with a BZ-order-corrected band
(CC-9 overcounts +3.4% PEC/+5.4% Au) or BZIOrder 9→11→13 trend; keep GL-8 ξ and
the scuff_warnings gate.** Report
`data/research/agent_reports/simulationist/2026-08-25-t1-28-pec-localize.md`;
model `scripts/t1_pec_quadrature_check.py` → artifact
`data/artifacts/t1_pec_quadrature_check.json`. Diary
`2026-08-25-t1-28-pec-localize` (`diary/_index.md` dirty/owned elsewhere, not
indexed).

**T1-26 DONE — PEC-limit rerun VOID per its own P4 gate (2026-08-21, ~4.2 h
container):** ran clean end-to-end but qc_flat_ratio = 2.4346 vs frozen 2.813
±10% (−13.5%) → prereg says PEC material path wrong, **P1–P3 discarded**.
Diagnostic values only: eta_PEC = 185.1, g_PEC = 0.681 (< 1, and between the two
competing predictions 0.3–0.5 / 1.70 — the "cannot come back ambiguous" claim
assumed a clean P4); champion row scuff_warnings = 187 (T1-24 corner pathology
present at ny16 in the PEC branch; flat = 0), actual corr panels 936 vs 492 est
(PEC OBJECT branch ≠ dielectric mesh path — "only material changed" unverified).
ρ_Au(50 nm) = 0.35544 re-reproduced (frozen reference is sound; the −13.5% is a
real SCUFF-vs-Lifshitz discrepancy, implied ρ_meas = 0.4107). **Ruling: G-PFA
gate STAYS on `Profile.eta_pfa()` — no switch to `eta_pfa_material`; the
2026-07-23 screening attribution is NOT restored either.** Prereg untouched.
Grading: `data/t1_cmaes/run-001/pec_limit_grading.md`; artifacts
`pec_limit.json`/`.log`. Container now FREE (T1-ML retry / M-03 next in line).
Follow-up proposed (T1-28, CPU-first): localize the −13.5% via sweep-001 legacy
PEC controls + analytic PEC plate check before another container slot. Diary
`2026-08-21-t1-26-pec-limit` (`diary/_index.md` dirty/owned elsewhere, not
indexed). Queue edit uncommitted (TASK_QUEUE.md carries another session's T1-ML
edit).

**VC COMMAND 6 DONE (2026-08-20, CPU-only, no Docker) — buildability one-pager
(the "STILL OWED" founders/board page):** `data/vc/2026-08-26-buildability-onepager.md`.
Two audiences (investor / founders-board), nothing new computed. States: 15.24 orders
(5 nm Ir stack) is the number of record for anything external; 12.64 (0.7 nm = 2.58 Ir
atomic diameters, floor set by granularity + adhesion per N8) is a physics ceiling, not a
device — quote with band 12.15–13.00 / realistic 12.9–13.0; 2.5 nm stretch = 14.28 [calc]
(~1 order, the remaining 1.6 orders are atoms); container vs cargo from N8 §8.2 — plate
rest-mass / |ρ*| = 16.45 orders at 5 nm, 13.77 at 0.7 nm, net always positive; M-06
(2027-06-30 spec ≥5 nm) / M-07 (2028-12-31 measured device) already ~2× compressed and
gated behind M-03/M-04/M-05 — sequential learning, money buys parallel runs not fewer
cycles; corrects the brief's "fab roadmap says 2030" (M-08 = internal target, never quoted)
and the "84 % / 101 %" framing (orders are multiplicative). Diary
`2026-08-20-buildability-onepager` (`diary/_index.md` dirty/owned elsewhere, not indexed).

**VC COMMAND 5 DONE (2026-08-20, CPU-only, no Docker) — T2 demand-side scope
one-pager:** `data/vc/2026-08-26-t2-scope.md`. SCOPE/FEASIBILITY ONLY — authorizes
nothing; ADR-003 (general T2 parked) + ADR-004 (narrow S1-A/B/C, container-gated)
unchanged. Prices every campaign: P1-T1 full stress tensor + P1-T2 demand-vs-ceiling
on existing data = ~2 CPU sessions (landable by 08-27, verdict by 09-02); S1-A
~1–2 h Octave (320 evals), S1-B ~8–11 h Octave (anchors → pilot → 4-V_min + ladders),
S1-C3 ~2–4 h [est.], S1-D ~1 CPU session; total ~3 CPU sessions + ~12–17 container-h,
sliceable; Octave windows compete with queued T1 Docker (T1-ML, T1-26, M-03 SCUFF
09-15) — run-002 finished 2026-08-06, ownership lapsed. Success gates restated from
s1-vdb-design §5 (F1 ≤5 %, F2 1e-3/≤10 %, F3 ≤10 % both shells, F4 QI report
mandatory, F6 grid-measured payload), S1-A fit verdicts, roadmap falsifier (demand
within ~12 orders of N8 floor at own τ); component alignment ≤ factor 4 stated as a
factor. Plan C = wall proven both sides → Q-14 "wall proven" / M-04 second branch.
Corrected the brief: portals need negative energy by theorem; the demand question is
the ship. Diary `2026-08-20-t2-scope` (`diary/_index.md` dirty/owned elsewhere).

**VC COMMAND 4 DONE (2026-08-20, CPU-only) — independent audit of the lever
roadmap:** `data/research/agent_reports/literature_miner/2026-08-22-lever-roadmap-audit.md`.
Every CLOSED verdict re-derived from its primary report (N3/N4/N5/N6/N8,
μ≠1, Ir audit, qi-analysis, STATE theorem entries); N8 pins re-run 11/11
PASS; all `[N#]`/`[calc]` numbers reproduce (12.64 / 15.24 / 12.15–13.00;
Ir/PEC 0.1191→0.0220; A = 3.718e-62; 47.3 orders at τ = 1 m/c; 24× n_e;
33.2 orders to lentz demand). **Verdict: stacked layers, nonlocal/many-body,
dynamic Casimir, vacuum-engineered states — all CLOSED-verified; NOTHING
REOPENS.** Two sub-claims CLOSED-disputed on wording only: (i) "nonlocality
sign is against us" is HDM-conditioned (N3 §6.1: one-sided; spill-out can
strengthen) — sign undetermined, inside the ±0.1 nm band, use P2 language;
(ii) "−34.7-order penalty for going dynamic" compares what dynamics can ADD
(≤3e-28 J/m³) with what static SUPPLIES — dynamics = static + ~1e-35, not
worse; the ×1.44 is the identity 32π⁴/2160. Also for the record: "certified
12.64" → relay as central 12.64 / band 12.15–13.00 / realistic 12.9–13.0
once N8's own one-sided systematics (film-ε upper bound, −46 % image force)
are charged; stacked-layer theorem = envelope corollary + N4 grouping (T1-28
is numerical); envelope cap at 0.7 nm is nowhere computed ([est]); N5
static/driven is 66× at the best driven point (600–2400× is default
geometry; ≥5 orders at realistic δ₀); N5 T1 extends to degenerate spectra
(3-D/EM). P1 sanity-checked SOUND as a decision gate — PEC stress
diag(ρ,−ρ,−ρ,3ρ) ⇒ NEC 4|ρ| along the normal, 0 in-plane (factor ∈ [0,4]);
"only axis with orders-scale room" → "only axis not yet computed". Diary
`2026-08-20-lever-roadmap-audit` (written, `_index.md` owned elsewhere).


**VC COMMAND 3 DONE EARLY (2026-08-19, CPU-only) — strategic decision memo
for the 2026-09-02 gate:**
`data/research/agent_reports/coordinator/2026-09-02-strategic-memo.md` (new
coordinator/ report dir). Restates the record, computes nothing new: position
12.15–15.24 orders from ship (N8), T2 parked on ADR-003 + QI ~1e70 (not
closed — P1 demand-side alignment is the named unrun computation), ceiling
declaration premature before P1 + M-03 (09-15) + M-04 (09-30), three decision
branches (lever found / wall proven / byproduct pivot). Recommendation: hold
course through M-04, run P1 first; reject VC Path B as posed, defer Path C,
Path A bounded-only. NO decision — `decisions/2026-09-02-vc-strategic-pivot.md`
is Filip's to write. `diary/_index.md` dirty/owned elsewhere → diary
`2026-08-19-strategic-memo` written but not indexed.

**LEVER ROADMAP — every door out of the static wall priced; no supply-side
lever closes ≥1 order (2026-08-19, CPU-only, no Docker, no solver runs).**
`data/research/agent_reports/theorist/2026-08-26-lever-roadmap.md` (VC COMMAND
1, `data/vc/commands/2026-08-19-roadmap.md`, due 2026-08-26). Synthesis over
N2/N3/N3b/N4/N5/N6/N8 + G-CA/envelope/μ≠1/lateral closures + `docs/qi-analysis.md`.
**Verdict: this is M-04's SECOND branch — the static wall holds. Ranked: P1
PURSUE demand-side alignment (N7's unrun full-T_μν question + the original N6
sampling question; ~2 CPU sessions; 0 supply orders but the only computation
left that can change the mission arithmetic); P2 PURSUE reflection-plane
metrology (Feibelman d-parameters for Ir — ±0.4 orders on the headline, a
SYSTEMATIC not a lever); P3 cheap literature watch (modern bulk-density Ir ε₂
10–25 eV; 2–4 ML film ε(iξ)); P4–P7 CLOSE — driven/dynamic (N5 §4.2 magnitude,
N6 §0 duration), metamaterial stacks (T1-28 / lateral / μ≠1 / N4 grouping),
nonlocal-resonant-many-body (N3 recession is a PENALTY; G-CA; N4 ≤0.11 %),
vacuum-engineered states (N5 T1/T2); P8 exotic = OPEN but UNFINANCED, four
doors named (passivity→F1, staticity→QI, locality→no material, demand→T2).**
Four new closed-form results (all reproduced in §10, no run ID — arithmetic,
not solver): **(1) the QI wall priced at mission durations — ρ = −700 kg/m³ is
Ford–Roman-legal only for τ ≤ 4.93e-21 s (cτ = 1.48 pm); at τ = 1 m/c the QI
ceiling is 3.0e-28 J/m³ = 47.3 orders below target vs static's 12.6, so going
dynamic is a PENALTY of ~34.7 orders, and static PEC at 0.7 nm already sits at
×1.44 of the QI ceiling for its own light-crossing time; (2) material and gap
levers ANTI-CORRELATE — Ir is 11.9 % of PEC at 5 nm but 2.2 % at 0.7 nm
(ξ_c 19.7→140.9 eV); the PEC headroom at the floor is ×45.5/area, ×71
volumetric (1.85 orders) and needs n_e ≥ 1.44e31 m⁻³ = 24× solid electron
density → closed by atomic physics; (3) N5 Theorem T2 UPGRADED to global
optimality — ⟨:T₀₀:⟩ depends on the state only through its first two moments
and every admissible covariance is Gaussian-realizable, so non-Gaussian /
entangled preparations are closed too; (4) "30 orders" now has a traceable
anchor on the DEMAND side — N8's floor is 33.2 orders below the repo's own
computed metric-wall demand 2.2105e40 J/m³ (`docs/qi-analysis.md`), which is
the re-sourcing recommended to the ceiling-table owner.** Corrections owed to
`data/vc/2026-08-19-update.md`, both UPWARD: "13.7 orders, all static levers
stacked" → **12.64 certified** (N8); "remaining static headroom ~1.3 orders" →
**2.6 orders already banked + ~0.4 realistic remaining** against a 1.85-order
unreachable cap. Also standing: the certified floor is a COMPONENT, not a net —
the stack's own Ir outweighs its negative energy by 13.8 orders (N8 §8.2).
**VC's own one-pager `data/vc/2026-08-26-roadmap.md` is STILL OWED** (this
report is its technical basis). No frozen doc edited; `diary/_index.md`
dirty/owned elsewhere → diary written but not indexed. Diary
`2026-08-19-lever-roadmap`.

**N8 — Ir volumetric floor: number of record (2026-08-19, CPU-only,
concurrent session).**
`data/research/agent_reports/theorist/2026-08-06-floor-volumetric.md`
(N-series naming; run date 2026-08-19) + `scripts/t1_floor_volumetric.py`
(`--check` 11 pins PASS) + `foundry/tests/test_n8_floor_volumetric.py`
(10 fast + 2 slow) + `data/artifacts/n8/`. Commit `45d0f42`.
u(s,t) = |E_add|/(s+t), Ir/vacuum periodic stack, SRM + tunneling
corrected. **Numbers of record: buildable (s=t=5 nm) 3.615e4 J/m³ =
4.02e-13 kg/m³ (15.24 orders below 700 kg/m³); litho (2.5 nm) 3.31e5;
physics floor (0.7 nm, worst-variant) 1.456e7 J/m³ = 1.62e-10 kg/m³
(12.64 orders; worst-on-worst band 12.15–13.00 — the ±0.1 nm
reflection-plane systematic dominates, −54%/+142%, not the Ir band).**
Key findings: (1) the floor lever is **×403 volumetrically** (u ∝
s^−3.02; per-area ×64 for Ir), not N3b's ×30 — the period shrinks with
the gap; (2) **N3b's s\* = 0.38–0.73 nm tunneling death bracket does NOT
transfer to Ir** (W = 5.27 eV, Michaelson 1977; worst-variant |E| never
turns over above 0.2 nm) — Ir's 0.7 nm floor stands on granularity +
adhesion instead (2γ_Ir ≈ 5.2–6.2 J/m², ~2× Au → jump-to-contact is
WORSE); (3) N2's t\* ≈ 0.5s is Drude-Au-specific — Ir wants 0.60s→0.74s
(5→0.7 nm), Ir/Au volumetric edge grows ×2.04→×2.26; (4) Ir nonlocal
plane recession is +0.003 nm/surface (vs Au 0.064) — ≤2.6% anywhere;
(5) N2's per-period E_add is exact, cross-talk ADDS 1.5–3.3% — no
correction owed; (6) F3-class trap: the τ=1 kill-pin fails for any ε
with interband background under a free-carrier-only junction medium
(N3b's version was exact only for Drude Au). **Bookkeeping flag for
Filip: CLAUDE.md's "30 orders" gap doesn't follow from its own anchors —
4.3e4 J/m³ vs 700 kg/m³ is 15.2 orders in either unit (CLAUDE.md not
edited). **RESOLVED 2026-08-19 (Filip): the anchors measure the SHIP gap
(~15 orders; buildable 15.24, certified floor 12.6–13.0); 30 orders is
the PORTAL (T1) mission gap. CLAUDE.md/AGENTS.md updated per ruling.** Script carries bit-identical Ir constants + pin P0 vs the
uncommitted Q-9 `EPS["Ir"]` (guards a clean checkout). `diary/_index.md`
dirty/owned elsewhere — N8 diary written but not indexed. Diary
`2026-08-19-n8-floor-volumetric`.

**Last updated:** 2026-08-19 (**Q-10 CI WIRING DONE, CPU-only — the N3/N3b
gate `scripts/t1_nonlocal_floor.py --check` is now standing CI:
`test_check_gate_exits_zero` in `foundry/tests/test_nonlocal_lifshitz.py`
runs the real CLI via subprocess and fails the fast suite on a non-zero
exit (~1.4 s; gate = self-checks + committed ±0.1 nm band match + SRM
inside the band). No separate docs/CI exists — the fast suite IS the
standing CI. Fast suite 259 passed, 21 deselected. Commit e55f01d.**
Same day, concurrent session: **Q-9 IR PALETTE ENTRY DONE, CPU-only — per
Filip's palette ruling, Ir is now FIRST-CLASS alongside Au/Si/SiO₂ in all
three material registries: `MATERIAL_BLOCKS`/`MATERIAL_NAMES`
(run_t1_sweep.py, verbatim `scuff_material_block()` output), `EPS`
(lifshitz_ref.py, reproduces the audit's 4.129e-4 J/m² @5 nm to 4 s.f.),
`EPS_IXI` (run_t1_sphereplate.py — sync hazard closed: it gates on
MATERIAL_BLOCKS but indexes its own dict). 3 pin tests added. Sweep
`MATERIALS` default list and the Au-Drude blocks deliberately untouched —
registration ≠ scheduling, and Task-A Au is still uncommitted/in-flight, so
the certified record ceiling REMAINS Drude-Au 2.073e-4. See the Q-9 entry
below.** Prior header 2026-08-06 late: **N6/Q-8 COHERENCE BUDGET DONE, CPU-only —
the driven sub-baseline dip is buried at t_hold = ln(1+r)/κ, i.e.
n_hold = ln(1+r)·Q_d/2π drive periods with r = |ρ_F|/ρ_ss; at N5's geometry
r = 0.0107, so the hold is ~1% of the coherence time, NOT ~1 coherence time —
N5's "~Q cycles" was ~94× optimistic. Law verified over four decades of Q to
≤1 drive period. One F3-class bug caught (a κ→0-divergent NEGATIVE
drive-heated floor from naive map accumulation) and fixed. F3 CLEAN. See the
N6 entry below.** Also 2026-08-06 late: **N3b/Q-7 TUNNELING FLOOR DONE, CPU-only —
the TRUE physics floor is s\* ≈ 0.4–0.7 nm, where tunneling gap-shorting
finally kills the growth (nonlocality never does); honest max realizable
gain vs the 5 nm ceiling: ×30 at s ≈ 0.7 nm on worst-variant accounting —
inside the ×21–32 [est] window. Below ~0.25 nm the model exits into the
metallic-adhesion crossover (2γ_Au ≈ 3 J/m², chemistry, not gap energy).
See the N3b entry below.** Also 2026-08-06 late: **Ir PROMOTION AUDIT DONE, CPU-only —
Ir is now AUDIT-GRADE: "beats corrected Au" is source-robust for
s ≥ 10 nm (both spines, up to ×1.095); at the 5 nm floor the verdict is
parity-or-better, ×1.045 central, band [×0.994, ×1.231]. Ir ENTERS the
palette envelope ({Au,Ir} env = ×1.068 at 5 nm), and on corrected Au
**Si/SiO₂ drop OUT of the envelope entirely** — the old Si lever and the
×1.304 cap were stale-Drude-Au artifacts. See the Ir-audit entry below.**
Also 2026-08-06: **N5/Q-3 DRIVEN
REDISTRIBUTION DONE, CPU-only — structural YES, lossless only: a driven
cavity's Floquet vacuum CAN hold time-averaged local ρ(x₀) below the
static Casimir baseline (the FHR loophole is real, first computation),
but the magnitude verdict is NEGATIVE for T1 — O(δ₀²) dressing, ~600–2400×
weaker than statically inserting the same material, and any loss (tested
to Q≈1600) buries it: the hold time is the cavity's coherence time, not
forever. Squeezing axis closed by theorem (Floquet vacuum is the exact
Gaussian optimum). F3 CLEAN. See the N5 entry below.**
Prior same-day: **N3/Q-4 nonlocal floor DONE, CPU-only: the
s^-2.2 growth does NOT saturate above 1 nm — the 5 nm floor is FAB, not
physics; a 1 nm physics floor (tunneling) is worth ×21–32. Validation gate
vs the ±8–9% reflection-plane band PASSED. See the N3 entry below.** Same
day: **Q-2 material screen DONE, CPU-only: IRIDIUM beats corrected Au at
every gap 5–50 nm — ×1.044 at the 5 nm floor, ×1.09 at 25 nm; Al overtakes
Ir above ~30 nm (×1.135 at 50 nm); all seven other candidates LOSE. See the
Q-2 entry below.** Prior 2026-08-05 headline: T1-ML LATERAL contrast
CLOSED — see below.)

**N6/Q-8 — driven-cavity COHERENCE BUDGET: hold-time law found
(2026-08-06 late, CPU-only).**
`data/research/agent_reports/theorist/2026-08-06-coherence-budget.md` + N6
block in `scripts/t1_driven_redistribution.py` (`coherence` / `rscan` /
`ocbracket` / `cohqi`; closed-form damped Floquet evolution — exponential
decay of the coherent dip plus a geometric-series bath term, no accumulation)
+ `surrogate/tests/test_n6_coherence_budget.py` (18 fast) +
`data/artifacts/n6/`. Answers N5's §8 open question. **Law:
ρ̄(t) = ρ_ss + (ρ_F − ρ_ss)e^(−κt) ⇒ t_hold = ln(1+r)/κ,
n_hold = ln(1+r)·Q_d/(2π), r = |ρ_F|/ρ_ss.** Verified over four decades
(Q₁ = ω₁/κ from 1.6e3 to 2e7): every row within 1 drive period of the law,
single-exponential residual ≤0.1% of |ρ_F|, all physicality + E≥0 gates
green. **At N5's geometry r = 0.0107 → the dip survives 1.07% of the
coherence time (n_hold = 5.20e-4·Q₁) — N5's "hold ≈ Q cycles" was ~94×
optimistic; Q₁ = 1921·n to survive n drive periods, so Q₁=1600 ⇒ n_hold = 1,
which is exactly why N5 saw "any loss buries it".** r is EXACTLY
δ₀-independent (ρ_F and ρ_ss are both clean O(δ₀²) — coherence cannot be
bought with drive power), weakly ω_d-dependent, strongly geometry-dependent
(sharper slab ⇒ deeper dip AND longer hold), but **±20% on the modulation
bandwidth Ω_c moves r by ×25 → the LAW is the deliverable, r is a per-device
number** (measured 0.0016–1.22; nothing held longer than the naive coherence
time 1/κ, which needs r > e−1 = 1.72). Loss model irrelevant (ohmic
κ_n ∝ ω_n moves r 0.4%); a bath equilibrated with the DRESSED (Floquet)
vacuum leaves the dip exactly invariant (residual 1.4e-10) — the heating is
entirely "which vacuum the bath is in", and no such bath exists outside a real
cavity. T2 input (report §7): negative-energy-time budget
B ≈ ρ_F²/(2κρ_ss), linear in Q, quadratic in δ₀ — vs the SAME material sitting
there statically, which gives an unbounded budget 600–2400× deeper. T1:
nothing (~1e-18 s hold at a nm gap). **F3 CLEAN** — applicable gates
(physicality, ∫ρdx = ⟨:H₀:⟩ ≥ 0, and N5's Theorem T2: the bath can only RAISE
the period-averaged density, never deepen the dip) all pass; the
Minkowski-form Flanagan crossings are cross-background (the static Casimir
baseline itself crosses that bound at σ = 1/π = 0.318 L/c, before either).
**One F3-class bug caught and fixed**: naive iteration of the damped period
map (or `solve_discrete_lyapunov`) returns a NEGATIVE, κ→0-divergent
drive-heated floor below κT_d ≈ 1e-5 — reads as "above Q ≈ 1e6 the lossy
steady state itself sits below the Casimir baseline forever, deeper the better
the cavity"; root cause is cancellation (‖Q‖ ~ 1.3e3 vs ρ ~ 1e-3, and the
resonant conjugate-pair denominators amplify the propagator's 2e-10 symplectic
residual by 1/(κT_d)); fixed by projecting the Floquet multipliers onto the
unit circle + closed-form geometric sum. Second artifact excluded: N5's fixed
0.06 wall guard lets a narrow-slab probe migrate into the modulation-cutoff
zone (x₀ = 0.08, where the SIGN of ρ_ss is set by Ω_c) — replaced by a
bandwidth-aware guard. **Correction to N5 §5**: the Minkowski-form crossing is
at σ ≈ 1 L/c at the near-skirt probe (instantaneous ρ is O(δ₀), ~600× the
period-average), not σ ≈ 15 — N5's figure was a far-field probe and is
reproduced here to 0.7%. Fast suite 141 passed; the 11 N5 tests pass unchanged
against the modified engine. Diary `2026-08-06-n6-coherence-budget`.

**N5/Q-3 — driven-cavity redistribution: structural YES (lossless only),
no T1 lever (2026-08-06, CPU-only).**
`data/research/agent_reports/theorist/2026-08-06-driven-redistribution.md`
+ `scripts/t1_driven_redistribution.py` (exact Gaussian/Floquet covariance
engine, QuTiP Fock cross-validated to 5e-10, DCE growth-rate anchor to
2.5e-5) + `surrogate/tests/test_n5_driven_redistribution.py` (11 fast) +
`data/artifacts/n5/`. **Theorem T1 (undriven): the infinite-time average
of local ρ is Σ N_n·w_n with w_n > 0 — NO prepared state (however
squeezed) sustains sub-baseline local density; transients repay within
~L/c (measured at ~2/3 of the Flanagan 1+1D QI bound). Theorem T2
(driven): the Floquet vacuum is the exact optimum over Gaussian states —
"optimize squeezing" is closed analytically.** Driven lossless: sustained
dip REAL — broadband (no resonance tuning), quasi-static-limited,
clean δ₀², peaks in the slab's near-field skirt and depresses the ENTIRE
material-free far field uniformly; best measured −6.8e-4 ħc/L² = 0.5% of
the Casimir baseline (π/24) at δ₀=0.2/w=0.05L; global energy UP (exact
invariant ∫ρ=⟨:H₀:⟩≥0 — redistribution, not creation). Matched STATIC
slab is ~600–2400× deeper (static O(δ) vs driven O(δ₀²)/120) → **the
strongest dynamical route is closed quantitatively; N1-class material
levers stay the only magnitude axis.** Loss: for ANY κ>0 tested (to
Q≈1600) the t→∞ steady state is drive-heated (E ≈ 2× Floquet-vacuum,
κ-independent — non-commuting limits) and the dip is buried → the hold
time is the COHERENCE time ~Q cycles (input for N6: decoherence budget,
not QI). F3: worldline-QI hard gate (undriven) PASSES; the driven
sustained dip crosses the Minkowski-form Flanagan bound only at
σ ≳ 15 L/c — cross-background comparison, same status as static Casimir
itself, not a violation. Two numerical pathologies caught by the hard
gates and excluded (marginal Floquet points at commensurate ω_d with
unphysical eigen-pairing; RK45 symplectic noise ~1e-5 masquerading as
far-field dips — quantitative rows are DOP853/rtol 1e-12,
N/M/tolerance-converged; scan_kappa0.jsonl rows with |ρ|<3e-5 are
superseded by rescan_accurate.jsonl). Diary
`2026-08-06-driven-redistribution`.

**N3b/Q-7 — tunneling floor: growth dies at 0.4–0.7 nm; robust max ×30
(2026-08-06 late, CPU-only).**
`data/research/agent_reports/theorist/2026-08-06-tunneling-floor.md` +
tunneling gap-shorting channel in `scripts/t1_nonlocal_floor.py`
(`--tunneling`; committed `--check` gate untouched) +
`data/artifacts/t1_tunneling_floor.json` + 2 new fast tests (7 in the
nonlocal file; suite green). Model: QCM junction medium (Esteban et al.
2012) × the N3 SRM surfaces — Drude gap plasma with WKB transmission
τ = e^(−2κ_t s), κ_t = √(2m_e·5.1 eV)/ħ = 1.157e10 m⁻¹; two
conductance-matched parametrizations (conductance = pessimistic, density
= optimistic) + midgap-τ aggressive bracket; τ=0 collapses to the SRM
path bit-exactly, τ=1 (contact) kills E to 1e-24 — both pinned by tests.
**Findings: (1) in [0.3, 1.5] nm the growth keeps full strength down to
0.85 nm in every variant — tunneling, like nonlocality, cannot short the
ξ ~ c/2s UV modes that carry the T=0 energy until the gap is nearly
closed; (2) growth DIES at s\* = 0.38 nm (primary conductance/WKB,
E_peak = 1.78e-2 J/m², ×86) / 0.73 nm (aggressive, ×30); optimistic
variant never dies above validity — honest bracket s\* ≈ 0.4–0.7 nm;
(3) image-force barrier lowering (W_eff→2 eV) pushes the knee OUT toward
0.55–0.65 nm, narrowing the bracket toward its upper end; (4) the
worst-variant (maximin) gain curve peaks at ×30 at s ≈ 0.7 nm (×21 at
1 nm, collapses to ×14 at 0.5 nm) — the number of record for "what the
floor lever is ultimately worth"; KK baseline: ×67 at 0.7 nm vs its own
5 nm ceiling [carries Task-A audit status]; (5) below ~0.25 nm every
suppression curve turns back up — junction self-attraction = the
adhesion crossover (anchor 2γ_Au ≈ 2.4–3.0 J/m², 130× the largest clean
fluctuation peak, but closed-gap chemistry, unusable for T1); granularity
corroborates (0.7 nm ≈ 2.4 Au atomic diameters, 0.4 ≈ 1.4). Floor ladder
now end-to-end: 5 nm (fab, self-imposed) → 2.5 (litho roadmap, ×3.8–4.7)
→ 1 (×21–32) → 0.7 (TRUE floor, ×30) → adhesion wall. Neither correction
touches anything buildable today (<1.2% at s ≥ 1 nm) — all committed
ceilings stand.** Diary `2026-08-06-n3b-tunneling-floor`.

**Ir promotion audit — AUDIT-GRADE (2026-08-06 late, CPU-only, ~4 min).**
`data/research/agent_reports/literature_miner/2026-08-06-ir-promotion-audit.md`
+ `scripts/t1_ir_eps_ixi.py` (`--validate` 19/19 gates green / `--fit` /
`--table`, SCUFF `MATERIAL IRIDIUM` block generator) +
`foundry/tests/test_ir_dielectric.py` (6 pass, 1.3 s) + 3 new Ir data
files. Task-A-style: **two independent spines** (A: Schmitt-MS + Hass +
Windt; B: Schmitt-ALD + Hass-40C — independent over the ξ_c-critical
10–25 eV band), closed-form Drude+4-osc fit (max err 0.48%; oscillators
at 0.68/2.7/14/73 eV — Ir's 5d shell is PARTIALLY FILLED, interband
starts immediately, which is WHY it beats Au), f-sum deficit localized
to film density (0.867 raw; sum-rule-closure variant = upper bracket),
real-axis KK closure 0.5%, film-γ systematic one-sided +4–6%.
**Sharpened claim: (i) s ≥ 10 nm "Ir > corrected Au" is SOURCE-ROBUST
(spine B still ×1.028–1.073); (ii) at 5 nm: ×1.045 central, band
[×0.994, ×1.231] — parity-or-better, hinges on Windt-vs-Hass 10–25 eV
(no modern bulk-density Ir ε₂ exists there; literature watch item).
Candidate ceiling row: |E_flat,Ir(5 nm)| = 4.129e-4 [3.93, 4.87]e-4 J/m²
= ×1.99 [1.90, 2.35] over the Drude-Au record; {Au,Ir} envelope
4.220e-4 (×2.04). (iii) Ir dominates the envelope on ξ ∈ [8.5e14,
2.21e16] rad/s; on corrected Au, ε_Si/ε_env ≤ 0.997 everywhere → the
§6b Si-batch premise and the ×1.304 envelope cap are STALE pending
Task-A's commit — cleanups belong to the ceiling-table owner.** V9
anchors are class-level only (no published Ir Hamaker/ρ_E exists —
first-of-kind; the one structural downgrade vs the Au audit). Certified
record ceiling REMAINS Drude-Au 2.073e-4 until Task-A lands. Palette
ruling (add Ir to `MATERIAL_BLOCKS`) is Filip's, same class as the Al
amendment — but Ir has no native oxide. Diary
`2026-08-06-ir-promotion-audit`.

**Q-2 — high-ω_p conductor screen at ξ_c (2026-08-06, CPU-only, ~3 min).**
`data/research/agent_reports/literature_miner/2026-08-06-materials-screen.md`
+ `scripts/t1_material_screen.py` (gated; all gates pass for all 9
materials) + `data/materials/{al,be,diamond,ir,pt,rh,tin,w,zrn}/` (primary
data, provenance per dir) + `data/artifacts/t1_material_screen.json`.
Screened Be/Rh/TiN/ZrN/W/Ir/Pt/diamond/Al via the Task-A KK pipeline
against **corrected Au** (`eps_au_fit`). **Headline: Ir 4.128e-4 J/m² at
5 nm = ×1.044 over corrected Au (3.952e-4), ×1.99 over the Drude-Au
record ceiling 2.073e-4, 11.9% of PEC** — best material on 5–25 nm; Al
best at 35–50 nm (Ir/Al crossover between 25 and 35 nm); W −7%, Rh −6%,
Pt −12%, Be −23%, TiN −25%, diamond −35% (theorist N1's single-oscillator
diamond guess was 30% high), ZrN −35% [SCREEN-EST — **no primary
wide-range ZrN data exists anywhere**, documented gap]. Be ω_p
primary-check PASS (18.45 eV from density / 18.8±0.1 EELS / Rakić 18.51)
— and Be still loses; the lit-scan §5.1 lead closes negative for Be, the
winner is Ir. Ir margin (4.4% at 5 nm) is inside the ±8–9%
reflection-plane band → status: **lead to promote, not certified beat**;
two known error directions (Ir f-sum deficit 0.867, Windt film density)
both bias Ir LOW. **Evidence class: SCREEN-GRADE** — no number enters a
ceiling table before a Task-A-style promotion audit (second spine =
Weaver/Palik Ir; closed-form fit; anchors). Fab note: Ir is a standard
sputter/ALD film with NO native oxide — the failure mode that kills Al's
bigger 50 nm win. Palette policy (add Ir?) is Filip's call, same class as
the pending Al amendment. DEPENDENCY: the screen imports Task-A's
`t1_kk_core.py`/`t1_au_eps_ixi.py`, in-flight/uncommitted by a concurrent
session at this commit — screen numbers move with Task-A's audit if it
revises. TASK_QUEUE not edited (owned by the concurrent Q-4 session);
Mike should flip Q-2 → DONE. Diary `2026-08-06-q2-materials-screen`.

**N3/Q-4 — nonlocal Lifshitz floor to 1 nm (2026-08-06, CPU-only).**
`data/research/agent_reports/theorist/2026-08-06-nonlocal-floor.md` +
`scripts/t1_nonlocal_floor.py` (`--check` gate, ~30 s, standing-CI
candidate) + SRM machinery in `scripts/lifshitz_ref.py` (`srm_r_coeffs`,
`lifshitz_E_per_A_srm`; closed-form Kliewer–Fuchs specular-reflection
model + hydrodynamic Drude, β=√(3/5)v_F; β=0 collapses to local Fresnel
bit-exactly; closed form pinned vs direct q_z quadrature to 8e-5) +
`data/artifacts/t1_nonlocal_floor.json` + 5 fast tests (suite 218 green).
**Question: is the 5 nm floor physics or fab? Answer: FAB.** §N3's
falsifier (saturation onset ≥4 nm ⇒ floor is physics) is REFUTED: the
nonlocal correction is −6.4% at 4 nm, −22% at 1 nm, running exponent
still 1.79 at 1 nm (local 2.02; local 5–50 nm = 2.200, reproducing
STATE's s^-2.2 exactly); the model's saturation knee sits at ~0.1–0.3 nm
= the screening length β/ω_p = 0.079 nm, two orders below the ~1 nm
tunneling edge, which is the real physics floor. **Sharpest number: the
whole SRM correction ≡ a rigid reflection-plane recession of +0.064
nm/surface, gap-independent 10→1 nm** — one-line rule for any table:
s → s + 0.128 nm. **Validation gate PASS**: recomputed rigid ±0.1 nm
band at 5 nm = [0.9211, 1.0891] (−7.9%/+8.9%), matches the committed
systematic JSON to 1e-6, and SRM (−5.2%, shift 0.064 ∈ [0, 0.1]) lands
inside it. **Floor-lowering gains vs Au/5 nm ceiling 2.073e-4: ×3.8/×5.8/
×21 (SRM) at 2.5/2/1 nm — ×32 at 1 nm on the KK model** (with the Task-A
primary-source Au ε the nonlocal correction SHRINKS ~6×, to −0.8% at
5 nm: interband screening; the more realistic the ε, the safer the local
extrapolation). Caveats: HDM has no spill-out (its shift can only recede
— one-sided model evidence; the two-sided ±0.1 nm band stays the honest
systematic), no tunneling (<~1 nm), no granularity (~0.3 nm). §N3's
"×4–15 [est]" verified as ×5.8–21 computed. `lifshitz_multilayer.py`
deliberately NOT extended (scoping ruling: vertical stacks CLOSED per
T1-28, no consumer; substitution is mechanical if ever needed). Whether
fab can follow the floor down is Filip's question — 2.5 nm half-pitch
exists on production roadmaps. Diary `2026-08-06-n3-nonlocal-floor`.

**Prior 2026-08-05 header (superseded 2026-08-06): T1-ML LATERAL contrast
CLOSED at buildable/**
meshable scales, CPU-only — recommend CANCELLING the lateral Docker batch.**
See the lateral-contrast entry below. Prior 2026-08-03 headline: **μ≠1
escape hatch CLOSED** — the G-CA void
is reachable only by *intrinsically* magnetic constituents, and a
metamaterial built from nonmagnetic ones is microscopically μ=1 and stays
bounded. §3 envelope corollary INDEPENDENTLY REVIEWED and confirmed.
T1-28: arbitrary-N flat-stack TMM — vertical
Au/SiO₂ multilayers CLOSED, the supremum over all layer schedules is bulk Au
itself. Si ε(iξ) now primary-sourced — Franta 2017 +
Henke 1993, KK-transformed; §6b caveat 1 CLOSED and the Si lever went *up*
2.1%. Also 2026-08-03: reflection-plane systematic on the ceiling table:
−8%/+9%, and it does *not* cancel in η. 2026-08-02: theorist — η ceiling is
now a THEOREM; `eta_pfa` found materially confounded. All CPU-only, NO
Docker — run-002 still owns the container, untouched).

**HEADLINE — the G-CA bound.** The corrugation enhancement obeys a
rigorous *closest-approach* ceiling: **`eta ≤ eta_max = |E_flat,m(s_min)|
/ |E_flat,m(d)| = (d/s_min)³·ρ(s_min)/ρ(d)`**, i.e. *no corrugation of
any shape can beat a flat plate of the same material moved in to the
closest-approach distance*. Proved (not conjectured) from **Kenneth &
Klich, PRB 78, 014103 (2008), Lemma B.1** (`T⁻¹ = χ⁻¹/ξ² + G₀` ⇒ T
operator-monotone in χ) + Weyl monotonicity on the isospectral positive
`M`, over the RGEJK `E = (ħc/2π)∫dκ log det(1−N)` master formula.
Hypotheses: T=0, local isotropic passive, **μ = 1**, two-body
interaction, same material both sides. **VOID for μ≠1 or gain media**
(the magnetic term is a negative operator after Wick rotation — Boyer
repulsion) — **but hypothesis (iii) binds the CONSTITUENTS, not the
effective medium, so the void needs an intrinsically magnetic material;
see the μ≠1 entry below, which closes that hatch.**
Asymptotically **saturated** (Emig 2003 Eq. 41), so the
functional form cannot be improved. NB the Kenneth–Klich *2006* /
Bachas *2007* attraction theorems require a **mirror-symmetric** pair
and do **not** apply here — do not cite them for monotonicity.
Implemented + gated: `scripts/t1_closest_approach_bound.py --check`
(**G-CA**), **166/166 measured rows pass** (61 canonical + 105 CMA-ES
evals), worst 82.4%. Recommended as standing CI — a row above `eta_max`
is a solver BUG, the static analogue of the F3 convention.

**This supersedes the 2026-07-23 `η ≲ (d/s_floor)³` heuristic, which was
5.9× too optimistic** — it is PEC scaling on a real-material problem.
Root cause: that report *guessed* `ρ_Au ≈ 0.18` at s_min (flagged as
extrapolated below Table B's 10 nm floor); computed directly it is
**0.0614** at 5.146 nm (5 s.f. converged, <1% Drude-vs-plasma
sensitivity). **Corrected ceiling at Au/50 nm: 168×, not 1000×. The
champion (η = 84.541) is at 50.3% of it, not 8.5%** — headroom ×1.87,
so **≤1.99× remains from shape**. Corrected scaling law
`eta_max ≈ (d/s_floor)^2.2` (Au is plasma-dominated below ~22 nm), not
`^3`. "10 nm is structurally starved" survives and strengthens: 4.4×,
not 8×. (Also: the brief's "s_min ≈ 5.8 nm" is the OLDER n=31 champion;
the current one is at **5.146143 nm** — worth 197 vs 158 in eta_max.)

**Strategically the biggest item: the absolute ceiling is INDEPENDENT of
the mean gap d.** Since `s_min ≥ 5 nm`, every family ceiling collapses to
`|E_flat,m(5 nm)|` = **2.073e-4 J/m² (Au)**, 2.366e-4 (Si, updated
2026-08-03), 5.509e-5
(SiO₂), vs 3.467e-3 (PEC, any passive nonmagnetic material). So **η is a
partly illusory objective** — raising `d` inflates it by weakening its
own denominator, not by producing more negative energy; keep dual-
reporting absolute |E/A|. And **material, not shape, is binding**: shape
≤1.99×, material 33× (Au is 16.7× below PEC at 5 nm). This is a
first-principles argument for weighting **T1-ML** over further trapezoid
search. ~~with the μ≠1 caveat attached, which cuts both ways (the theorem
neither forbids nor protects a magnetic metamaterial)~~ — **superseded
2026-08-03: the theorem DOES protect every metamaterial buildable from the
palette; see the μ≠1 entry below. And see the T1-28
entry: the *vertical* half of that hope is now closed negative.**

**T1-ML lateral contrast CLOSED at buildable/meshable scales (2026-08-05,
CPU-only).** `docs/t1-lateral-contrast-design.md` (frozen prereg + verdict)
+ `scripts/t1_lateral_contrast_bounds.py --check` (~4 min, PASS; new
standing CI candidate). Question: does in-plane Au/Si/SiO₂ patterning (the
open half of T1-ML after T1-28 closed vertical) beat the best homogeneous
plate? **Three-layer answer, all CPU: (1) lateral is NOT a G-CA void — the
§3 envelope corollary is arrangement-agnostic** (its Step-2 domination
`χ_Ω ≤ χ_env·1_H` is pointwise in space; no homogenization step exists to
invalidate; same constituents-not-effective-medium logic that closed μ≠1),
so every lateral pattern is capped by `|E_flat,env(s_min)|` — per-gap caps
over bulk Au: ×1.30/×1.22/×1.10/×1.033 at 5/10/25/50 nm (full palette),
×1.025/×1.013/×1.002/×1.0001 for {Au,SiO₂}. **(2) Both physical limits say
lateral DILUTES**: the large-period additive limit's supremum is a convex-
combination argument → best bulk material (cross pairs never beat the
better parent; measured at 8 gaps); the small-period EMT limit (Wiener
arithmetic mixture = rigorous upper bracket) beats best bulk by at most
**+5.7% at d=10 nm** (f_Au≈0.18 — a percolating-metal approximation to the
envelope corner), collapsing to +0.06%/+0.00% at 25/50 nm, and **+0.00% at
every gap for Au/SiO₂** (optimum is always pure Au). Bulk Si-vs-Au
crossover: **d\* = 12.60 nm**. **(3) The buildability pincer**: EMT needs
Λ ≤ d/100 (Hu 2023) = 0.05–0.5 nm; the 5 nm feature floor forces
Λ ≥ 10 nm — sub-atomic vs buildable, the exact μ≠1-hatch collision, and
worst precisely where the EMT window pays (d<15 nm, unmeshable anyway).
Remaining unknown: the intermediate-Λ correlation-term sign — bounded at
meshable gaps below the 0.2–8% protocol class, the 10% G8 tolerance, AND
the ±8–9% reflection-plane systematic, so **the instrument cannot resolve
it. Recommendation: CANCEL the lateral batch; descope any T1-ML retry to
the 3-row G2-ML plumbing subset only if multi-region plumbing is ever
needed (none queued), after the diagnostic-swallowing bug fix.**
Predictions frozen anyway (P1–P5, sign-first; P1's falsifier is a (B2)
violation = solver bug by the F3 convention). Verdict: lateral joins
vertical — the supremum over palette compositions at buildable scales is
the best bulk material. Diary `2026-08-05-lateral-contrast-closed`.

**The μ≠1 escape hatch is CLOSED (2026-08-03).**
`data/research/agent_reports/theorist/2026-08-03-mu-neq1.md`. Question: can
a passive magnetic metamaterial beat `|E_flat,Au(5 nm)|` through the G-CA
void? **No**, on three layers, and the third is the load-bearing one.
(1) **Proposition M1** — for *flat* magnetodielectric pairs a weaker bound
survives the void with no T-operator at all: passivity alone gives
`|r_p| ≤ 1` (both coefficients are `(a−b)/(a+b)` with `a,b>0`), so **any**
`(ε_A,μ_A,ε_B,μ_B)`, symmetric or not, obeys `|E/A| ≤ |E_PEC(s)|`. Verified
over 5401 configs, max 0.998. So the void costs the *material-specific*
ceiling, not the universal one — the hole is ×16.7 wide, worth having
asked. (2) **Frequency** — at 5 nm the integral is dominated by
`ξ_c = c/2s = 3.0e16 rad/s ≈ 19.7 eV`; every demonstrated magnetic material
gives `μ(iξ_c)−1 ≤ 1.1e-7`, worth **×1.0001**. SRR magnetism saturates
below `ω_p(Au) = 1.37e16` (kinetic inductance, Zhou 2005) and `ξ_c` is
**2.19× above that** — the wrong side of a hard wall. A ferromagnet with
μ(0)~1e5 does *worse* than a THz metamaterial with μ(0)=2: the KK tail is
`(ω₀/ξ_c)²` and only cares where the strength sits. (3) **Structural, the
headline** — *a metamaterial built from nonmagnetic constituents is
microscopically μ=1.* Effective magnetism is a homogenization artifact; the
exact Maxwell problem has μ=1 pointwise, and G-CA's Steps 2/5 never assumed
homogeneity. **So any patterned Au/Si/SiO₂ structure is capped at
2.7022e-4 J/m² whatever effective μ it exhibits**, and EMT is invalid at a
5 nm gap anyway (needs period ≲0.05 nm; smallest buildable cell is *larger
than the gap*). **Boyer is repulsion-only** — needs asymmetry, gives E>0
(wrong sign for T1, +3.0e-3 J/m² measured), so it is a hazard to design
against, not a lever; `ε=μ` is the *worst* case (0.218 of PEC, impedance
matching). **Two corrections to `docs/t1-material-levers-plan.md` §2**
(that file not edited — another session owned it): its μ table reproduces
to 4 decimals but its *mechanism* is misattributed — at 5 nm both channels
lose at O(Δ) and TE is degraded *first* (`r_TE` −0.0127 → 0 → positive),
not gained at O(Δ²); the doc applies a non-retarded `κ₁→κ` limit that does
not hold at 5 nm. Break-even is **Δ=0.16 at 5 nm and 86.8 at 50 nm**, not
"0.3–0.5". Also **the helpful sign is μ<1, not μ>1** (μ=0.5 → ×1.80 at
5 nm and ×1.27 at 50 nm, monotone, no crossover) — unavailable (probably
excluded by passivity; a perfect diamagnet is a superconductor, whose
Meissner response is ~meV, absent at 20 eV), recorded so nobody re-opens
this from the wrong side. **T1-ML priority unchanged**; recommend
**cancelling** the §2 `Mu(w)` batch outright, not deferring it —
`MATERIAL_BLOCKS` stays `Eps(w)`-only. **Open gap, stated**: structured
μ≠1 bodies are bounded by nothing proven (M1 is flat-only); §4 of the
report makes that moot for T1 but does not close it in general.

**§3 envelope corollary INDEPENDENTLY REVIEWED — confirmed (2026-08-03).**
`docs/t1-envelope-corollary-review.md` + `scripts/t1_envelope_review.py`
(`--check` CI mode, ~3.5 min). Both ratios reproduce on three
implementations (`lifshitz_ref` trapezoid, `lifshitz_multilayer` GL, and a
fresh both-plates N-layer TMM; 8/8 pins ≤0.002%): **{Au,SiO₂} ×1.0249,
{Au,Si,SiO₂} ×1.2750** vs the doc's ×1.025/×1.275, dev 0.001%/0.000%.
Derivation checked against theorist Steps 2/4/5 — valid, and the reason is
cleaner than the doc states: the envelope does not *drop* hypothesis (vi)
"same material both bodies", it **restores** it (the comparison config is
`ε_env|vacuum|ε_env`, symmetric). 3321-config falsification attempt found
no violation; worst 88.7%, and the {Au,SiO₂} ceiling is **97.6% saturated
by plain bulk Au** — a real constraint, not a loose one. Findings:
**(F1, load-bearing) the corollary is about a PAIR — both bodies must be
palette-composed. T1-26 pairs a PEC plate with a palette plate, so its
`|E/A|` will sit far above 2.70e-4 and that is CORRECT** (applicable
ceiling there is PEC, 3.4672e-3); do not gate a PEC row against an
envelope cap. (F2) the ceiling is provably *unattainable* — `ε_env` has a
corner where the max switches material, so it is not a Stieltjes transform
and no passive material realizes it; best realizable stack ×1.156.
(F3) SiO₂ never enters the full envelope (`ε_Si ≥ ε_SiO₂` everywhere), so
×1.275 was a pure Au/Si number and is **superseded by the same-day Si
model → ×1.304 / 2.7022e-4**. (F4) "at most 2.5% headroom" is
**ceiling-to-ceiling, not headroom over the champion** — the champion is at
49.0% of the {Au,SiO₂} ceiling, so ×2.04 over it is still permitted; the
T1-ML demotion is correct as *"multilayering buys no material prefactor"*,
not as *"a multilayer can gain at most 2.5%"*. Diary
`2026-08-03-envelope-corollary-review`.

**Vertical multilayers are closed — the supremum IS bulk Au (T1-28,
2026-08-03).** `scripts/lifshitz_multilayer.py` gained an arbitrary-N
flat-stack TMM recursion (`lifshitz_nlayer_E_per_A`), pinned against the
1-layer and bare-substrate limits. Sweeping the whole `[Au(t)/SiO₂(10 nm)]×N`
family instead of sampling it: the ratio to bulk Au rises **monotonically to
1 from below** as the top Au layer thickens — 0.873 → 0.984 → 1.00002 at
t = 2/10/100 nm at a 5 nm gap (0.776 → 0.938 → 1.00002 at 50 nm), converged
by ~5 periods. **No vertical Au/SiO₂ layer schedule beats bulk Au; the best
it can do is stop diluting.** Tighter than the §3 envelope corollary's
×1.025 cap and consistent with it, and it needed no SCUFF-EM row. ~~T1-ML's
*lateral*-contrast question is untouched and still open — that is a
different experiment.~~ **Superseded 2026-08-05: the lateral question is
now also closed, CPU-only — see the lateral-contrast entry above.** Write-up:
`docs/t1-material-levers-plan.md` §3, diary
`2026-08-03-nlayer-tmm-vertical-closed`.

**Systematic on those ceiling numbers: −8%/+9% (2026-08-03).** Spatial
dispersion (Feibelman) is modelled as a rigid ±0.1 nm shift of each
surface's reflection plane — exactly a gap relabelling `s → s ± 0.2 nm`,
which at the 5 nm floor is a 4% gap error. Au ceiling → **[1.91, 2.26]e-4
J/m²**; ±0.3 nm gives [1.63, 2.71]e-4. CPU-only,
`scripts/t1_reflection_plane_systematic.py`, output in
`data/artifacts/`, method + tables in `docs/t1-material-levers-plan.md`
§5.1. **The `η` ratio does NOT cancel it** (the effect scales as
`2·shift/s`, and the champion's numerator is at 5.15 nm vs its
denominator at 50 nm): `η_max` = 158.3 → [147.6, 170.4], so **"≤1.99×
from shape" is really 1.75–2.02×**. Survives as a qualitative claim,
do not quote to three figures. Direction unresolved — Au spills in at
some frequencies and out at others, so the band is two-sided.

**Si ε(iξ) is now primary-sourced; the Si lever went UP 2.1% (2026-08-03).**
`lifshitz_ref.eps_si` was SCUFF's `SiliconSlabs` example model, which
saturates at **1.035** instead of 1 as ξ→∞ (f-sum-rule violation) and was
being used 4.5× above its single resonance at the closest-approach frequency
`ξ_c = c/2s_min ≈ 3e16 rad/s`. Replaced by a 4-oscillator Ninham–Parsegian
fit (max error 0.03%) to the **Kramers–Kronig transform of primary measured
optical data**: Franta et al., *Appl. Surf. Sci.* **421**, 405 (2017) for
0.004–40 eV plus Henke et al., *ADNDT* **54**, 181 (1993) above. Validated
on four independent physical constraints — f-sum rule (n_eff → 14.20 vs
Z = 14), c-Si valence plasmon (16.60 vs 16.7 eV), KK closure on ε(0)
(11.6855 vs 11.6832, 0.02%), and the independent Palik-based
Klimchitskaya–Mostepanenko approximation (2.1% where that one is valid).
**ε_Si(i·3e16) = 1.609, not 1.536 — the old model was 4.5% LOW there.**
Consequences: Si ceiling at 5 nm **2.3655e-4** (+2.1%), bulk Si/Au at 5 nm
**×1.141** (was 1.118), Si(10nm)/Au both plates **×1.156**,
`eta_max(50,·,Si)` **279.9** (was 271.4, a looser gate), Si/Au at 50 nm
**0.686** (was 0.693), envelope cap **×1.304** (was 1.275). §6b caveat 1
CLOSED. Old model kept as `eps_si_legacy` for reproduction.
`docs/t1-si-dielectric-reference.md`, `scripts/t1_si_eps_ixi.py --validate`,
`foundry/tests/test_si_dielectric.py` (9/9). **Method warning: §6b's own
one-parameter sensitivity patch (`epsf→1`, predicted −1.35%) got the SIGN
wrong — a single-parameter patch is not a model-risk estimate.** `eps_au`
and `eps_sio2` have NOT been audited to this standard; SiO₂'s UV oscillator
sits right at ξ_c.

**`eta_pfa` is materially confounded — do not trust "PFA breakdown"
claims.** `Profile.eta_pfa()` uses PEC `d³/(d−z)³` scaling while η is
normalised to a **real-material** flat baseline, so `g = η/eta_pfa`
multiplies two unrelated effects. The material-aware PFA (Emig Eq. 24
with the same material's flat Lifshitz energy) factors it exactly:
champion **dispersion 0.183 × diffraction 1.700**. **The champion is
+70% ABOVE PFA, not 69% below**; 19/22 canonical sinusoid rows have a
diffraction factor > 1 (median 1.55), and it is *largest* for the deep
grooves the 2026-07-23 report called most screened. Sharpest
diagnostic: `eta_pfa = 271.92` at the champion **exceeds the proven
ceiling 158.35** — a reference that violates a theorem is not a valid
reference. **NOT acted on in docs yet** (it is arithmetic on an
approximation): frozen instead as a **sign prediction** in the Task-3
pre-registration.

**Emig et al. cross-check (existing data only, no runs).** Citations
verified (PRL 87, 260402 (2001); PRA 67, 022114 (2003)). Convention
pinned: their `x = H/λ` with H the MEAN gap ⇒ `kH = 2π/lod`; the prior
"kd ≳ 1" rule of thumb is quantitatively right, exact PFA crossing
**kH = 0.886**. Sign and trend match our data — the 2026-07-23 mechanism
ID is correct — but at our amplitudes (`a/λ` up to 3.2) their 2nd-order
formula over-predicts **2.5–6×** and, extrapolated, **violates the G-CA
bound in 2 rows**: a clean out-of-regime proof, not a judgement call.
**Correction: the "g>1 requires lod ≲ 0.5" pattern is ordered by
AMPLITUDE, not period** (every g>1 row has hod ≤ 1.0; every hod ≥ 1.3 row
has g ≤ 0.98) — this **undermines design rule 1** of the 2026-07-23
report; rules 2–4 untouched. First enhancement-direction anchor for
`docs/s2-benchmark.md` Table D (currently reduction-direction only).

**Task 3 — PEC-limit rerun PRE-REGISTERED ONLY, NOT RUN.**
`docs/t1-pec-limit-prereg.md` (frozen) + `scripts/t1_pec_limit.py`
(dry-run verified; refuses to run while the container is busy or before
run-002 writes `summary.json`). Champion geometry verbatim, verify tier
(ny16/epr4), **material the only changed variable**. Frozen: **P2 (load-
bearing, a SIGN prediction) `g_PEC > 1`**, P1 `g_PEC = 1.70 [1.3, 2.2]`,
P3 `η_PEC = 462 [354, 598]`, P4 QC `E_flat,PEC/E_flat,Au = 2.813 ±10%`
(run flat FIRST so a P4 failure aborts cheaply). Falsifier named: the
competing screening reading predicts ~0.3–0.5, ~5× apart, so the run
cannot return ambiguous. Either outcome settles the G-PFA gate's
calibration.

**T1-27 c-law re-fit — DONE same session.** The sub-linear c-law is
**mostly a material artifact**: re-fitting on the completed run-001
(22 deep evals, vs the doc's 11-point snapshot) moves the exponent
**0.673 → 0.949** (95% CI [0.913, 0.985]) and R² **0.969 → 0.993** when
the reference changes from PEC-scaled `eta_pfa` to `eta_pfa_material`.
Against the correct PFA, η is very nearly **proportional** to the
local-additive prediction; a genuine ~5% sub-linearity survives (CI
excludes 1.0). **Constant-c is resurrected with the right reference**:
`g_MAT = 1.579 ± 0.051` (**cv 3.3%**) vs `g_PEC` cv 16.7% — 5× less
scatter (this does NOT contradict the feasibility-batch "constant-c
dead" note further down; that used the PEC reference).
`η ≈ 1.58·eta_pfa_material` is worth testing as a surrogate feature.
**Extrapolation to the bound corner is now FORBIDDEN, not just
optimistic**: corner geometry hod=1.8/f=0.7818/α=89.5/r=5.0 gives
`eta_pfa_PEC = 698.7` (reproduces the documented ≈697) but the MAT-fit
extrapolates to 175.7 and constant-g_MAT to 189.6, **both above the
proven G-CA ceiling 168.20**. Mechanism: PFA fill
(`eta_pfa_material/eta_max`) is 0.18–0.42 at every deep eval (headroom
2.4–5.4×, bound never binds) but **0.714 at the corner**, permitting
only `g_MAT ≤ 1.401` < the measured 1.579 — **magnitude and
non-additivity trade**, answering 2026-07-23 design rule 4 in the
negative for the high-duty corner. **Grade:** the frozen T1-15 P1
(η≈150 [129,174]) had a partly **impossible** CI (174 > 168.20);
T1-17's revision 125 [110,145] is feasible and stands, though the
PEC-fit extrapolates plausibly *for the wrong reason*. **The
extrapolation exercise is largely superseded — the family maximum is
known exactly and fit-free: η ≤ 168.20.** Deliverables:
`scripts/t1_claw_refit.py` + ADDENDUM in `docs/p1-c-law-grade.md`
(§1-5 preserved). Also vectorised a Python-loop perf bug in
`E_flat` (values bit-identical).

**Still open / NOT done:** the G-PFA QC gate
(`profile_mesh.g_pfa_check`, "suspect above 1.3×") is calibrated on the
PEC reference — on `g_MAT` the deep evals sit at 1.42–1.65, so **every
deep row would trip a 1.3 threshold**. Re-calibrate against
`eta_pfa_material` (or the G-CA ceiling, the principled choice) once
T1-26's PEC-limit run measures the diffraction factor directly. Same
for "PFA breakdown" language across `docs/` — hold until that run rules.

Housekeeping: merged a duplicate bound script into
`t1_closest_approach_bound.py` (deleted `t1_eta_max_bound.py`); added a
`!data/research/` .gitignore negation so agent reports are versioned
(the 2026-07-23 reports had never been committed at all). Full fast
suite **200 passed**. Commits `6843fd6` + `1d2e781`. Diary:
`diary/2026-08-02-theorist-eta-ceiling.md`.

**Prior (2026-08-01, T1-25: run-002 LAUNCHED, Docker):** (Applied
both flagged pre-launch items from `docs/t1-run-002-design.md`:
PARAM_BOUNDS["f"] was already `(0.28, 0.8)` (commit 0602b45, verified,
no action needed); the CMA-ES resume/checkpoint bug was real and is now
fixed (commit b12d1e5) — `run_search` pickles the actual `es` object to
`es_state.pkl` after every `tell()` and resumes from it directly,
instead of reconstructing a fresh object and replaying the deterministic
ask sequence (which could fork the trajectory if a replayed eval's
outcome flipped between attempts — the mechanism behind run-001's 7
duplicate cache-hit rows). Added a launch-param mismatch guard + rebased
summary.json's counts on the full eval cache (a resumed process no
longer replays every historical eval). Rewrote the resume test to match
the new no-full-replay semantics + added a mismatch-guard test; full
fast suite 195 passed. Launched `python scripts/t1_cmaes.py --go --seed
2 --out data/t1_cmaes/run-002 --max-evals 60` under `setsid` (PID
2193811); meta line confirms seed=2/popsize=8/sigma0=0.3/max_evals=60/
f=[0.28,0.8]; first SCUFF-EM container up within 15s. Est ~4.7-5.0 days
per the design doc (tightening `f` does NOT speed the run up — see
design doc for why). ONE-CONTAINER RULE: no other Docker work until
`data/t1_cmaes/run-002/summary.json` exists. Diary:
`diary/2026-08-01-run002-launch.md`.)

**Prior (2026-07-31, T1-23: G8-FAIL ruling + autopilot gate
wiring + sweep-008 audit, CPU-only, no Docker):** (Per Filip's 2026-07-31
directive ("Claude DECIDES — do not bounce back"), ruled on the
run-001 G8 FAIL directly rather than asking: **does NOT block
downstream use**. **η=84.541 (ny16) is now the champion number of
record** (was η=76.564/ny8), still flagged provisional/not-certified
pending an ny32 confirm — same treatment sweep-004's G8 FAIL got before
sweep-005 confirmed it. Full reasoning:
`decisions/2026-07-31-t1-23-g8-fail-ruling.md`.
**Wired `check-champion-stable.py` into `t1_autopilot.sh` stage 4**
(the gap flagged 2026-07-28): stage 4 now holds `--verify-winner`
unless the gate reports STABLE. Fixed a bug this wiring surfaced along
the way — the plain "N unique evals without a new champion" rule would
hold FOREVER on a run that exhausts its eval budget while still
climbing (run-001 itself: n_evals=64≥max_evals=60, yet only 2/15 unique
evals since its last champion — the old gate said STILL IMPROVING for
an already-finished run). Added a budget-exhaustion short-circuit:
`check-champion-stable.py` now reports STABLE whenever
`summary.json`'s n_evals≥max_evals, regardless of the N-rule. Verified
against run-001 (now STABLE) and a synthetic early-stopped/budget-
remaining case (correctly still holds). Did NOT execute the live
autopilot script — stage 5 (multilayer batch) is currently owned by a
separate in-progress rework task (T1-ML, dispatched 2026-07-31 by
Mike), didn't want to race it.
**QC-audited sweep-008's SiO2-25nm-hod1.6-ny16 row** (η=10.1245,
flagged 2026-07-28 vs the sweep-005 h/d≥1.6 no-trust zone):
`docs/t1-sweep-008.md`. Found no ny8 G8 companion exists anywhere for
this exact geometry — a structurally different situation from the
original no-trust finding (which was ny8 measurements disagreeing, not
being absent). Ruled **provisional trust**: same slope regime
(hod/lod=3.2) as the mesh-ladder-verified Au/Si 50nm corner, the
material-independence of that corner's mesh-shift bias was already
confirmed in sweep-005 (1.02% error), and the row passes its v3.1
prereg gate C (18.97% < 20% threshold). Recommended a cheap ny8
companion run as non-blocking follow-up. Other 6 sweep-008 rows all
pass QC cleanly. Diary: `diary/2026-07-31-t1-23-g8-ruling-autopilot-gate.md`.)

**Prior (2026-07-28, T1-14/T1-14b/T1-09 close-out, CPU-only):** (Run-001
CMA-ES COMPLETE: hit its max_evals=60 budget (118 raw rows / 79
unique configs after dedup, 14 failed). Final champion unchanged from
the last few evals: **n=60, η=76.564** (hod=1.7942/f=0.4073/
alpha=88.73°/r=5.372nm), config_hash db34a8f080b2850f.
**T1-14b (--verify-winner, ny16+epr4 combined tier): FAILS the G8
mesh-convergence gate** — eta_ny16=84.541 vs eta_ny8=76.564, dev=10.42%
> the 10% tolerance (just over). Direction matches the sweep-004
precedent (ny8 undermeshing underestimates η, not overestimates), so
the true converged value is likely ≥84.5, but **η=76.564 is NOT a
verified result** by this project's own convention until a dev<10%
ladder passes — don't cite it as a confirmed number yet. Ruling needed:
does this block downstream use of the champion, or just flag it
unverified pending a finer-mesh sweep (T1-06/sweep-005 precedent)?
Ran as a direct manual dispatch of the queued command, ahead of
`t1_autopilot.sh`'s own stage-4 trigger for the same check.
**Gap found in the autopilot script**: the T1-22 stability gate
(`check-champion-stable.py`, N=15 unique evals since last champion) is
documented in `.claude/TASK_QUEUE.md` as a pre-check but was never
wired into `t1_autopilot.sh` stage 4 — it fires on `summary.json`
existing + no `winner_g8.json`, no stability check. Harmless this time
(run-001 had already exhausted its budget), but a future early-stopped
run could get auto-verified prematurely. Not fixed, flagged for a
future task.
**T1-09 (sweep-008) also completed**, autonomously, via the
`t1_autopilot.sh` cron (stage 2 fired once it saw the CMA-ES process
exit and no `SWEEP-008 COMPLETE` marker; 2026-07-28 03:00-05:22Z, no
human dispatch). 7/7 rows ok: Si-10nm hod0/1 (η=1.8433), Au-50nm/10nm-
ny16 hod0/1 (η=1.6080), SiO2-25nm-ny16 hod0/1.6 (**η=10.1245**, high —
flagged for audit against the sweep-005/T1-06 h/d≥1.6 no-trust-zone
finding; this row is the finer ny16 tier so may be legitimately trusted,
not yet checked). **Not audited** — needs a dedicated QC pass before
any of these 7 rows are cited.
**Update mid-write-up: the cron DID auto-advance to T1-ML (multilayer
batch) and it came back BROKEN — 8/8 rows FAILED**, identical-shaped
Docker exit-1 errors, zero rows landed in `multilayer-batch.jsonl`
(file doesn't exist). This is the first-ever run of this new
multi-region SCUFF-EM feature, so a systematic bug is likely. Root
cause NOT identified: `run_one_layered()` re-raises the subprocess
exception before it reads the container log, and the tempdir is
deleted on the way out either way — the actual scuff-cas3D/gmsh error
was never captured, only a generic "exit status 1". **Fix that
diagnostic-swallowing bug before any retry**, or a re-run will just
fail silently again with no new information. Autopilot marked the
stage COMPLETE (it only checks "did the runner exit", not "did any row
succeed") and is now idle — it will NOT auto-retry. No Docker
container running as of this write-up.
Also committed alongside: `foundry/src/foundry/profile_mesh.py`
`PANEL_CAP_TOTAL` 640→720 (pre-existing uncommitted one-line comment
fix dated 2026-07-27, unrelated to this write-up but sitting ready).
Docker: none running at write-up time. Diary:
`diary/2026-07-28-verify-winner-g8-fail.md`.)

**Prior (2026-07-26, T1-22, CPU-only, Docker still busy):** (refreshed the run-001 trajectory analysis with 5 new unique evals
(67→72; n=46→54) and designed a concrete T1-14b readiness gate.
Champion unchanged (n=46, η=72.628) but now 7 unique evals stale (was
3 at T1-21) — cooling signal, not a confirmed stall. c-law fit updated
to η=1.816·η_pfa^0.661 (R²=0.959, 19 deep points). New gate:
`scripts/check-champion-stable.py`, N=15 unique completed evals
without a new champion (justified from historical jump gaps + eval/
verify Docker cost economics, full writeup in
`docs/t1-run-001-trajectory-analysis.md` §6); currently reports 7/15,
still improving. **Found and fixed a real data-loss risk**: a
pre-existing, already-uncommitted `TASK_QUEUE.md` rewrite (present
before this session started) silently dropped the entire S1-A..S1-D
task section (T2/ignition boundary-harness + VdB demand-curve track)
while condensing old T1 items — S1-C3 is still genuinely PENDING per
earlier STATE/SHARED_MEMORY entries, not stale. Flagged to Filip via
AskUserQuestion rather than guessing; he chose to restore S1-A..D
before committing. Restored verbatim from git HEAD, re-verified the
diff no longer drops any task section, then committed
`.claude/TASK_QUEUE.md` + this refresh's deliverables together
(`9be329a`). Diary: `diary/2026-07-26-run001-trajectory-refresh-gate.md`.)

**Prior (2026-07-25, run-001 trajectory analysis, CPU-only,
Docker still busy: `docs/t1-run-001-trajectory-analysis.md` +
`docs/figures/t1-run-001-convergence.png` (`3abf88e`). evals.jsonl now
103 lines (74 ok, up from 89/n=31 champion as of the last entry below).
Champion is now **η=72.628** (n=46, hod=1.7792/f=0.4255/alpha=89.47°/
r=6.080nm, config_hash dfdad018...), up from η=60.03. Found `n` is not
a reliable unique key post-resume — 74 ok rows dedupe to 67 unique
configs by config_hash (7 harmless cache re-logs, 22 more reuse an `n`
label for a genuinely different genome after a resume). Champion is
only 3 unique evals old and still climbing (5 total champion updates,
jump sizes decaying ~0.3x each: 44.5%→15.5%→4.7%) — **not plateaued**.
Updated the T1-17 c-law fit with 16 deep evals (was 11): η=1.888·
η_pfa^0.650 (R²=0.966), close to the old a=2.103/b=0.624. Confirmed the
bound-corner PFA ceiling η_pfa≈697 via a CPU-only grid scan (no
SCUFF-EM) — matches the figure referenced in earlier docs — but the
fit-implied η≈133 there is flagged optimistic since no real eval sits
near that f≈0.775 corner (all deep evals are f∈[0.29,0.53]). **T1-14b
verify-winner recommendation: hold** — champion too fresh, still
improving, don't freeze yet; wait for a stall (no new champion over N
evals) or the nominal eval budget. Diary:
`diary/2026-07-25-run001-trajectory-analysis.md`.)

**Prior (2026-07-25, run-002 bound applied):** (run-002 `f` bound APPLIED to code, still
NOT launched: relayed brief duplicated the 2026-07-24 design task
verbatim — `docs/t1-run-002-design.md` already existed (d4b693d) and
`evals.jsonl` was unchanged at 89 rows, so flagged the duplicate to
Filip instead of silently redoing/skipping; he chose to apply the one
outstanding item. Edited `scripts/t1_cmaes.py::PARAM_BOUNDS["f"]`
`(0.2,0.8)` → `(0.28,0.8)`, updated the one test that hardcoded the old
floor (`test_t1_freeform_runners.py`). Full suite (212 passed / 1
skipped / 2 failed, 18.5 min incl. Docker): the 2 failures
(`test_vdb_bsector_closed_form`, `test_vdb_proper_volume_plumbing`,
`ignition/tests/test_s1_vdb.py`) reproduce identically on unmodified
main — pre-existing, T2 vdb-pocket physics, unrelated to this change,
not investigated further. Committed `0602b45` (code+test only; left
other pre-existing uncommitted files — `TASK_QUEUE.md`,
`docs/p1-c-law-grade.md`, `docs/t1-l2-design.md`,
`scripts/t1_compute_l2_prereg.py` — untouched, they belong to other
in-progress work). Run-001's container (`hardcore_davinci`, 3h+ into
current eval) still busy; run-002 launch command from the design doc
is ready once it frees up. Diary: `2026-07-25-run002-bound-applied.md`.)

**Prior (2026-07-24, run-002 design):** (run-002 design: `docs/t1-run-002-design.md`
designed (NOT launched, container still owned by run-001) per Filip's
brief point (1), `f:[0.28,0.8]` only, other bounds unchanged. Caught the
committed `cma_analysis.md` snapshot as stale — recomputed live from
`evals.jsonl` (89 rows now): true champion is **η=60.030** (n=31,
hod=1.7796/f=0.3673/alpha=88.81°/r=5.37nm), not the doc's stale 41.557.
All top-5 points already sit inside the proposed `f` bound, so the
tightening doesn't risk the optimum. Non-obvious finding: tightening
`f` will NOT speed up run-002 — geometry-error rejects are free (~0s),
so removing them just means more of the fixed eval budget goes to full-
cost invocations (~2h each); estimated ~4.7-5.0 days for 60 evals,
essentially unchanged from run-001's pace. Flagged the outstanding
CMA-ES resume/checkpoint bug (cma_analysis.md §0) as an unfixed risk for
run-002 if it's ever interrupted. `PARAM_BOUNDS["f"]` edit in
`scripts/t1_cmaes.py` described but NOT applied — next session should
apply it before launch.)

**Prior (2026-07-24, CPU briefing):** (CPU-only briefing tasks: fixed
`nullbreak-physicist` frontmatter `model: fable` → `opus` (9c832e4),
closing the quota-cap bug flagged by both the 2026-07-23 Theorist report
and prior STATE entries. Verified S1-C1/S1-C2 docs were already
committed (4d48045, b06c48d) — the relayed brief's "not committed yet"
was stale, no action needed. Wrote `docs/research-synthesis-july23.md`
synthesizing the Theorist + Literature Miner 2026-07-23 reports
(headline: η≲(d/s_floor)³ ceiling; no external Casimir-enhancement
claim beats our own results); flagged that no Simulationist report was
ever produced despite being referenced as a third report — awaiting
Filip's call on whether one is still expected. CMA-ES run-001 status
checked directly against `evals.jsonl` (89 rows, 22 errors): best is
still η=60.03 at n=31, and — correcting the brief's claim that this
row's params were `None` — the row has fully populated params (hod=
1.7796, f=0.3673, alpha_deg=88.81, r_nm=5.371, config_hash 9febb7e); no
data-integrity issue found, brief's "needs investigation" flag was
itself the stale info. Docker container `charming_wu` (SCUFF-EM,
CMA-ES run-001) still running, ~4h+ into current eval as of this
check — no container work touched this session per constraint.)

**Prior (2026-07-23, theorist):** (Theorist mission run:
`data/research/agent_reports/theorist/2026-07-23_report.md`. Headline:
**η ≲ (d/s_floor)³** — the PFA/projected-area enhancement ceiling set
by the 5nm fab floor — is 1000× at a 50nm mean gap but only 8× at 10nm,
explaining from first principles why every T1 win lives at 50nm and why
10nm is structurally starved. Resolved the brief's "beats PEC" arithmetic
flag: `d` in profile_mesh.py is the MEAN gap, true min separation is
s_min=d(1-hod/2) — the champion (hod=1.768) sits at s_min=5.80nm, at the
fab floor, not 50nm; its E/A is 14.77× the mean-gap PEC ceiling (brief's
"4.25×" was an arithmetic slip) but only 2.31% of the correct min-gap
PEC ceiling — no F3 concern. QI quotient (|ρ|/|ρ_QI(d/c)|) for champions
= 14-21, but this is scale-degenerate with η itself (flat PEC alone
gives 1.44) and Ford-Roman doesn't bound static configs anyway — F3
clean, reinforces standing convention. PFA breakdown (measured g=η/η_pfa
0.35-1.16, NOT "0.35-29" as the brief stated — flagged, see report §6)
explained via diffraction+waveguide screening (deep grooves, matches
Chan 2008/Intravaia 2013) vs. lateral inter-ridge cavity resonance
(shallow short-period outliers, links to Emig et al. 2001/2003, not yet
in S2 ledger); 4 falsifiable design rules for the next sweep. Simulationist
handed a BZI-timeout lead (mid-range f/alpha clustering, likely
near-resonant quadrature, not panel-count). Infra note: both
`nullbreak-physicist` dispatches failed once on a `model: fable` quota
cap before an explicit Opus override worked — `.claude/agents/
nullbreak-physicist.md` frontmatter should be fixed to `model: opus`.)

**Prior (2026-07-23, literature-miner):** (Literature Miner mission run:
`data/research/agent_reports/literature_miner/2026-07-23_report.md`.
Citation-garbling caught again ("White et al. Eagleworks 'Casimir
cavity in modulated vacuum'" → real paper is White et al. 2021, EPJC 81,
677, DARPA/Limitless Space Institute not Eagleworks — same pattern as
the Xu/Wang mixup). Firewall verdict: NOT a violation (shape-resemblance
observation only, no energy/thrust claim); not an S2/S3 lever, filed as
tooling idea only. Wang et al. 2021 re-verified stable (still resolved,
not an S2 lever). S2 "no external enhancement claim beats our own sweep
results" conclusion CONFIRMED stable through 2025 — two new candidate
enhancement claims found, both F1-firewall-flagged (non-peer-reviewed
vacuum-energy-extraction framing), rejected. One clean new physics lead:
hyperbolic-metamaterial Au/SiO₂ multilayer Casimir enhancement — EMT
breaks down at small periods per 2024 lit, full SCUFF-EM BEM calc could
fill that gap (not yet run). Six numerically-hard problem classes
flagged as T1 surrogate-roadmap candidates (BEM's own near-singular-
kernel scaling wall foremost, since it's our actual solver's limit).
Also flagged: separate open item `project-l1b-fourier-hold` in Mike's
shared memory — a 2026-07-23 brief conflicts with the frozen T1-15
"do not run L1b" verdict, awaiting Filip's ruling, not acted on here.)

**Prior (2026-07-22):** (L1b design COMPLETE incl. prereg-format decision rule + cost addendum (skip verdict stands; one-row override path pre-registered: K=2 optimum, branches at 72.3/±15%/48.2). CMA run-001 ~15 evals into resume, best η=41.56 (repo η record, provisional); P1 c-law holding within 3% at η_pfa~117. Parallel CPU agents dispatched: sweep-008 scorer, S1-B decision brief, Al amendment proposal. Autopilot cron ACTIVE (briefing said paused — discrepancy flagged); it auto-chains sweep-008 → winner-verify post-CMA. Champion: Au-10nm 59.6× S2.)
deprioritized. S1-B IMPLEMENTED (49cacfa): vdb_pocket family + S1 driver
template + `demand` objective, 14 fast tests, suite 186 green; 4 container
anchors (F1) queued for first Octave window, then P1 pilot. Doc's two
[DECISION]s resolved by adopting its own recommendations. S1-C1 DONE
(4d48045): Einstein-Cartan spin-torsion route CLOSED — 38 orders short in
spin density, 76 in energy density, carrier self-defeat +23 orders above
NS density (docs/s1-ec-spin-threshold.md). S1-C2 DONE (uncommitted,
docs/s1-eibi-ncc.md): EiBI NCC≠NEC route CLOSED — current best bound is
Delhom-Olmo-Ronco 2018 LEP λ_BI≲2cm ⇒ κ≲6.7e-13 m⁵kg⁻¹s⁻² (11 orders
below the NS bound the task assumed); relief ε=κT/2c⁴ = 4.2e-7 @ 1e40
J/m³, 4.2e-43 @ 1e4; O(1) relief needs 2.4e46 J/m³ (~1e12× n_sat).
All S1-C closure calcs done; S1-C3 awaits an Octave window. L1a CMA-ES
healthy: 6/60 evals, 0 failed, best raw η=36.7 (~1.8 h/eval ⇒ ~4 d,
slower than 2-3 d est). Prior state below.)

**Prior (2026-07-18 late):** (STAGE-1 PROGRAM LAUNCHED per ADR-004 —
S1-C modified-gravity sweep DONE (negative verdict, 2 closure calcs + Fell &
Heisenberg 2021 scrutiny spawned), S1-B VdB demand-curve design DONE
([DECISION] markers await Filip), S1-A boundary-map harness BUILT (39 tests,
suite 172 green; first campaign at first Octave window). Also today: T1
SYNTHESIS canonical dataset of all 65 measured corrugated rows +
docs/t1-synthesis.md; L1a CMA-ES running (eval 1 slow — ETA ~2-3 d). Prior:
FEASIBILITY BATCH COMPLETE + audited: **LAUNCH_L1a, +76.7% shape lever** (F4 duty-0.7 η=3.919 vs sinusoid 2.218; PFA fraction c spans 0.76-1.11 → constant-c surrogate rule dead; F3 first row ABOVE PFA at 1.107; epr-ladder deferred to winner-verify after F2-epr4 OOM). **L1a CMA-ES RUNNING** (~2 d, epr2, 60 evals). Sweep-008 + ML + NEQ container-locked behind it; autopilot chains them. Champion: Au-10nm 59.6× S2. docs/t1-feasibility-batch.md.)

## Current Phase

- **Phase 1: Scaffold the repo** — ✅ COMPLETE
  - Directory structure: ✅
  - Blueprints (5): ✅
  - AGENTS.md: ✅
  - Python packages (foundry, surrogate, harness): ✅
  - Ignition skeleton: ✅
  - Dockerfiles (3): ✅
  - Scripts: ✅
  - Initial commits (7): ✅
  - Environment recon: ✅
  - Diary: ✅

## Next Phase

- **Phase 2: Sprint 0 — Reproductions as unit tests** — IN PROGRESS
  - R1 (SCUFF-EM parallel plates) — ✅ GREEN. `foundry/tests/test_r1_scuff.py`
    runs scuff-cas3D on PEC parallel plates (2D-periodic) in Docker; Casimir
    energy density matches analytic within **2.7%** (< 5% tol). Marked `slow`
    (~6.5 min, 10 Brillouin-zone integrations). Analytic tests still 3/3.
  - R2 (QuTiP squeezed vacuum) — ✅ ALL 11 TESTS PASSED
  - R3 (Warp Factory) — ✅ GREEN. `ignition/tests/test_r3_warp_factory.py`
    (2 tests, ~67 s). Alcubierre: WF Eulerian energy density matches the
    closed-form `rho = -(c⁴/8πG)(v²(y²+z²)/4r²)(f')²` to **1.35%** (L2, < 5%),
    converging (9.2% → 1.35% with resolution); negative energy localized in the
    wall (r ≈ R). Lentz: WF finds NEC/WEC **violated** (contra Lentz's contested
    positive-energy claim; reproduces Helmerich et al. 2024). Driver
    `ignition/driver.py` implemented.
  - ADR-001 — ✅ **ACTIVE** (accepted by Filip 2026-07-10):
    `decisions/2026-07-10-adr-001-track-emphasis.md`. **T2 primary / T1
    background.** Sprint 0 is COMPLETE.

- **Phase 3: T2 search (blueprint 30, per ADR-001)** — STARTED
  - Harness: ✅ `ignition/search.py` — seeded CMA-ES over Alcubierre shape
    params (R ∈ [2,7] m, σ ∈ [0.25,4] /m) at fixed transport spec (v=0.1,
    Ns=25, box 20 m — the optimizer must trade wall shape, not turn off the
    warp). Objective: log-compressed NEC/WEC violation + integrated negative
    energy. JSONL + summary logging; Lentz S3 baseline cached
    (`data/t2_search/lentz_baseline.json`). CLI: `scripts/run_t2_search.sh`.
  - Tests: ✅ 8 fast (stubbed evaluator) + 1 slow real smoke — all green.
    Full repo fast suite: 22 passed.
  - First run (`data/t2_search/run-001-seed1`, 20 evals, 0 failed,
    **5.9 s/eval**): best score 121.87 at R=5.58, σ=0.262 vs Lentz baseline
    126.69. σ pinned at its lower bound — reproduces the known scaling
    (gentler walls → lower peak violation, (f')² ∝ σ²). "Below baseline" is
    NOT an S3 claim: different grids, and Lentz magnitude is
    grid-artifact-dominated (see R3 diary). Sanity: nec_min scales as v²
    vs R3 (400× at v=2 vs v=0.1 ✓).
  - Common-grid S3 protocol: ✅ `ignition/s3.py` (+6 tests green). First
    verdict: run-001 best (R=5.58, σ=0.262) scores **below Lentz at both
    Ns=25 and Ns=33** on a shared box-30 grid (margins +4.83 / +4.53 in log10
    units). Margin direction stable, magnitude grid-flavored; NOT a continuum
    claim — both metrics still violate NEC/WEC (F3 intact). Report:
    `data/t2_search/run-001-seed1/s3_common_grid.json`.
  - **Family search: ✅ DONE (2026-07-10).** 3 families implemented +
    container-validated (`ignition/metrics/families.py`): `gen_alcubierre`
    (flat-top/asym wall; 0.5% anchor to stock), `warp_shell` (BM-class
    geometry, NO TOV — does not test the BM low-energy claim; native WF
    WarpShell is MATLAB-only), `lentz_smoothed` (s=0 bit-identical to stock;
    smoothing cuts NEC >13×). CMA-ES 40 evals each (seed 1, 0 failures) +
    common-grid S3: **all three below stock Lentz at Ns=25 & 33**.
    Leaderboard: `ignition/LEADERBOARD.md` (winner lentz_smoothed 121.42 vs
    baseline 126.69). ALL still violate NEC/WEC — F3 intact; grid-level
    result, winner partly suppresses an FD artifact.
  - **Utility objective + multi-seed: ✅ DONE (2026-07-10).**
    `utility_score = violation / transported_volume` (signed co-moving cells,
    `g01 ≤ -0.95v`; zero transport → penalty). 2 families × 3 seeds × 40
    evals (0 failures) + common-grid S3 with utility margins. **Headline:
    per m³ of payload, stock Lentz beats every Alcubierre variant (0/3
    seeds; S3-confirmed both Ns). Only the stretched, lightly-smoothed Lentz
    variant beats stock (utility 0.0249–0.0261 vs 0.0384–0.0412, both Ns) —
    while LOSING on raw violation at Ns=33.** Verdicts cross ⇒ objective
    choice decides the ranking; the old leaderboard's "everything beats
    Lentz" was a size-neutrality artifact. Ranking lentz_smoothed <
    gen_alcubierre holds at every seed; lentz_smoothed landscape is rugged
    (cv 37% vs 2.9%) — its best is not converged at 40 evals. F3 intact:
    everything violates NEC/WEC everywhere. Diary:
    2026-07-10-utility-objective.md.
  - **Time-dependent solves: ✅ (2026-07-10).** Convention pinned from WF
    source (gsc(1) in SECONDS, solver applies 1/c in ricciT.m); recipe
    gsc(1)=gs/c, wc(1)=m·gsc(1), Nt=5, central slice only. Validated:
    Alcubierre T00 bit-identical static↔live (constraint eqn = free
    correctness check, now a CI test); NEC +0.9% (live T^ij, real); Lentz
    static↔live delta inside its artifact band. Driver supports Nt param.
  - **150-eval variance: ✅** CV 37.1% → 0.02% (5/5 seeds to one optimum,
    utility 0.02607; 40-eval CV was budget artifact). docs/variance-analysis.md.
  - **Native TOV WarpShell: ✅ (Task B).** smooth.m shim unlocks WF's own
    metricGet_WarpShellComoving under Octave. **TOV flips the mass trend:
    shell mass now monotonically REDUCES NEC violation (−47% over sweep) —
    the Bobrick–Martire mechanism, opposite of our no-TOV approximation.**
    Search (40 evals, seed 1, utility): best 0.05205 at interior mass optimum
    0.9e27 kg; ranking unchanged (lentz_smoothed 0.02607 < stock 0.04118 <
    TOV shell < gen_alc). Still violates NEC/WEC everywhere (F3).
  - **TOV multi-seed + S3 + time-dependent candidate: ✅ (2026-07-10).**
    warp_shell_tov 5×30 evals: best 0.04730, CV 4.0%; mass direction FLAT in
    utility (winning Mshell scatters 1.4e25→2e27 kg — the −47% NEC gain is
    ~0.28 log units inside a ~125-point score; the utility objective can't
    see the BM mechanism). S3 vs the lentz_smoothed champion (new
    ref_family support): **3rd verdict crossing** — TOV below champion on
    raw violation (+1.35/+1.14) but champion wins per m³ at both Ns.
    **Time-dependent solve of the S3-candidate: utility margin over stock
    Lentz UNCHANGED (+0.01499 static = +0.01499 live); T00 identical to
    8.75e-16; NEC deltas ~0.5% (artifact band). The status-report pivot
    gate is CLEARED.** F3: everything still violates NEC/WEC.
  - **Continuum-limit extrapolation: ✅ (2026-07-10).** Champion-vs-stock
    utility margin at Ns ∈ {25..81} (8 paired solves): positive at ALL 8
    resolutions; best-model (a/Ns²+c, AICc) extrapolation
    **m(∞) = +0.0068, 95% CI [+0.0024, +0.0112] — excludes zero → the S3
    utility verdict SURVIVES the continuum limit.** Honesty: the specified
    6-point set alone was inconclusive by 0.0004; the Ns=73/81 extension
    (first dx < smoothing-width regime) settled it. CI is parametric on
    oscillatory grid-alignment noise (indicative; grid-offset averaging =
    rigorous follow-up). `data/t2_search/continuum/` + scripts/fit_continuum.py.
  - **S3 status: all computation gates GREEN for the utility measure**
    (5/5-seed convergence, 2-res S3, TD-invariant margin, continuum CI > 0).
    Remaining is Filip's RULING: does utility-S3 count as S3? (Raw-violation
    S3 does NOT hold robustly.) If accepted → preprint path.
  - **BM modified-time family: ✅ (Task F, 2026-07-10).** `modified_time`
    (Alcubierre + free interior lapse α_int=1/A; A=1 anchor BIT-IDENTICAL to
    stock). Measured: **the isolated time-rate knob strictly WORSENS NEC
    (convex in A, min exactly at A=1)**; the 40-eval utility search
    confirmed by collapsing to A=1.02. With no-TOV (mass hurts) and TOV
    (mass helps −47%) shells, the BM mechanism decomposition is clean: the
    benefit lives in TOV mass/pressure structure, NOT interior time
    dilation. S3 vs stock: 4th verdict crossing (below on violation,
    above per m³). Citation corrected: BM 2021 is CQG 38 105009, not PRD.
    WF's native metricGet_ModifiedTime has 3 bugs (documented; possible
    upstream report). F3 intact.
  - **QI gate (Task H): ✅ (2026-07-10).** Ford-Roman analysis of both S3
    optima (`docs/qi-analysis.md`): as semiclassical quantum-field configs
    both are **FORBIDDEN by ~1e70-1e73** at metre-scale walls (QI-compliant
    walls ~1e-18 m; PF-1997 quantified at v=0.1, expected result, F3).
    Design insight: QI punishes wall-crossing DURATION (tau^4) — thick
    gentle walls violate QI more despite lower peak density, opposite of
    the violation-score preference. T2 relative mapping unaffected.
  - **Preprint outline drafted** (`docs/preprint-outline.md`): framing =
    verified pipeline + measure-dependence (4 verdict crossings) + BM
    mechanism decomposition + QI limits, with the optimized-Lentz S3 result
    as flagship. Blocking gaps listed (S3 ruling, natario numbers,
    grid-offset CI, v-scan, co-author).
  - **v-scan: ✅ (2026-07-10).** Champion margin vs stock at v=0.05/0.1/0.2:
    +0.01486/+0.01499/+0.01511 (±0.8%), payload volumes EXACTLY v-invariant
    — S3 margin is v-robust over a 4× subluminal range (reviewer question
    pre-empted). v=0.2 re-optimization: ✅ CONFIRMED
    v-universal — from-scratch optimum at v=0.2 = the v=0.1 optimum at equal
    budget (scale 5, s 0.381, ar 1.8); S3-at-v0.2 holds (+0.0152/+0.0136).
    data/t2_search/v_scan.json + family-lentz_smoothed-util-v02-seed1/.
  - **Intensity objective: ✅ (2026-07-10).** Third objective mode
    (log-violation − 2·log-volume) rebalances the TOV mass signal from 50:1
    buried to 7:1 dominant. Pre-registered test PASSED: warp_shell_tov
    intensity search drove Mshell to the 2e27 kg bound (was mass-flat under
    utility) and reached the lowest TOV NEC yet (−6.1e40). The BM mechanism
    is now searchable; mass bound is active → widening (toward compactness
    limits) is future work.
  - **Preprint draft v0: ✅** (`docs/preprint.md`) — full structure with all
    verified numbers; TODO slots: natario results, offset-averaged CI,
    intensity result [now available], v=0.2 re-opt, authorship.
  - **Offset-continuum runner ready** (`scripts/run_offset_continuum.py`,
    Task I): paired champion/stock at 4 seeded sub-cell offsets × 6
    resolutions (driver offset hook validated: zero-offset bit-identical,
    sub-cell offset perturbs NEC 3.6%). LAUNCH AFTER natario chain frees
    the cores (~1.5-2 h run).
  - **T1 sweep-001: ✅ COMPLETE (Task D, 2026-07-10).** 18 dielectric rows
    + 2 PEC controls, ALL validated vs exact references (Lifshitz/analytic):
    median 2.7%, max 7.8%. Data committed (data/t1_surrogate/). Surrogate
    retrained on 20 rows: 1.8% interpolation across 6 decades. Incidents
    (units trap; my false alarm) logged in docs/t1-sweep-001.md. T1
    background track now has its seed dataset + trained scaffold.
  - **Natário (Task G): ✅ COMPLETE.** Search: utility 0.07265 (worst of
    any family; R at bound, σ=0.91). S3: loses BOTH measures at both Ns —
    first non-crossing pair (C2 updated to 4/5 crossings across the
    preprint). Zero-expansion anchor test stays as permanent CI. Leaderboard
    regenerated. Physics: eliminating expansion relocates the violation
    (into shear + a compact core), it does not reduce it.
  - **Offset-averaged continuum (Task I): ✅ PASSES.** 64 paired solves,
    32/32 margins positive; c=+0.0077, residual-scaled 95% CI
    **[+0.0048, +0.0106]** (chi²/dof=28 caught by validity check; naive
    weighted CI was overconfident — tool fixed). Stopping rule honored.
    **Every computational gate on the S3 candidate is now green under the
    RIGOROUS protocol.** Preprint v5: only Filip-gated TODOs remain
    (authorship, release) + 1 figure map-dump.
  - **DOMAIN-CLIPPING FALSIFIER (2026-07-10 late): partially FIRED.**
    Boundary audit: all Lentz-family configs at scale 5 are clipped on box
    30 (|g01|~2v at faces; champion more clipped than stock). Unclipped
    box-45 test: **verdict direction survives (+0.0101/+0.0030 at matched
    dx) but magnitude shrinks up to 4.5×** — part of the box-30 margin was
    artifact. Preprint v7 revised same hour (qualified abstract, gate-5
    section, fired-falsifier note). The rigorous chain now certifies the
    BOX-30 PROTOCOL result; the unclipped rigorous chain (box-45 offset +
    continuum + re-search) is required work before continuum-flavored
    claims. Fine-dx unclipped margin is within ~1.5σ of alignment noise.
  - **S3 RULING (Filip, 2026-07-10): UTILITY measure accepted** —
    decisions/2026-07-10-s3-ruling.md. Preprint framing = "beats Lentz per
    m³ of payload". Box-45 program AUTHORIZED.
  - **Box-45 program: ✅ COMPLETE (2026-07-11 cron: autopilot resumed Phase C**
    after idle detection).
    - Phase A (re-search): 3 seeds × 150 evals, 0 failed. Winner: seed 2,
      utility=0.02157, params: scale=5.0, smooth=0.421, ar=1.50.
    - Phase B (boundary audit): |g01|/v = 1.98 on faces — **NOT CLEAN**.
      Even with ar capped at 1.5 on 45m domain, the winner still clips
      (template extent exactly fills half-width). The domain-clipping
      falsifier fires partially on box-45 itself.
    - Phase C (offset continuum, K=4, Ns∈{37,49,61,73}):
      Ns=37: +0.00798±0.00122 (all +) · Ns=49: -0.00017±0.00150 (not all +)
      Ns=61: +0.00083±0.00048 (all +)  · Ns=73: +0.00198±0.00031 (all +)
      Continuum extrapolation: c=+0.00038, 95%CI [-0.00758, +0.00834]
      **verdict_survives_continuum = False.** Box-30's +0.0077 [+0.0048,+0.0106]
      did not survive domain-unclipping — the margin was partly boundary
      artifact. Results under `data/t2_search/box45/`.
    - **Implication**: the S3-utility claim "beats Lentz per m³" survives
      on box-30 protocol but NOT on the unclipped box-45 offset-averaged
      continuum. The preprint's box-30 result remains valid as a PROTOCOL
      RESULT; the unclipped extrapolation is ~zero with CI crossing.
  - **Preprint v8 DONE (a1aeb9c):** abstract, C3 and §3.3 downgraded to
    "domain-qualified protocol result + small unestablished trend
    (Ns=73: +0.0019±0.0003; continuum CI consistent with zero)"; LSI draft
    re-qualified same hour. C1/C2/C4/C5 untouched.
  - **PAPER COMPLETE under option (b)** (Filip's decision, 2026-07-11):
    `docs/preprint/paper.md` (~6,400 words, arXiv-style) + 5 reproducible
    figures (`docs/preprint/figures/`). C1/C2/C4/C5 core; C3 = case study
    whose lesson (five gates passed, magnitude still wrong, domain
    falsifier caught it) is the citable claim. Review-gated: numbers
    audited vs v8, figures independently regenerated, F4 clean. Remaining
    blanks: author surname + credentialed co-author.
  - **ADR-002 step-1 material READY:** `docs/upstream/wf-bugs.md` — three
    ModifiedTime bugs, container-verified repros, per-bug minimal diffs +
    combined patch, masking analysis (fatal bug 2 hides silent bugs 1/3;
    both invisible on cubic demo grids), co-author-grade tone. Compat-layer
    PR material lives in docker/warpfactory-octave/.
  - **ADR-002 steps 1+2 material COMPLETE:** wf-bugs.md (upstream reports
    + patches) and docs/outreach/email-{helmerich,bobrick,lentz}.md (three
    reviewed drafts, DO NOT SEND, Filip's voice, abstracts attached).
    Every remaining action in the project queue is Filip's own: sign the
    author block, file the WF issues/PRs, send the emails, then arXiv +
    repo release + one-page site per ADR-002.
- **Phase 6 (ADR-003): two-gap attack — IN PROGRESS**
  - **D1 ✅** QI-violation-factor objective (`qi`): wall-thickness proxy in
    driver, log10(F) score, 3 tests, committed.
  - **D3 ✅** Compactness map, robustness-gated: **constant-density TOV
    route is BOUNDED** — 37% peak reduction saturating at Buchdahl
    (floor ≈ −6.2e40 at R1=6), while total negative energy grows 27×.
    Next lever: EOS parameterization. Diary: 2026-07-11-compactness-map.md.
  - **D2 WITHDRAWN after re-derivation (2026-07-11):** the "~4 orders"
    was a thickness-proxy artifact at the grid floor — 4/5 configurations
    have measured Δ below dx; the one resolvable comparison (gen_alc qi vs
    utility optimum) shows ≈ no improvement. Kill trigger TRIPPED. The τ⁴
    analysis stands; the τ⁴ SEARCH needs finer grids than this box affords.
    Objective-exploit #4 documented. docs/preprint/addendum-qi.md +
    docs/adr-003-synthesis.md.
  - **Phase 7 (Filip, 2026-07-11): S2 pivot — EXECUTING.**
    - sweep-002 design ✅ (major catch: infinite corrugated plates return
      EXACT ZERO in SCUFF's periodic GF — 6-way validated; the naive sweep
      would have been 12 h of fake data). Validated ribbon-η protocol: 35/35
      runs complete, ALL 7 QC GATES PASS. 25 corrugated + 10 flat baselines
      across Au/Si/SiO2 at 50/100 nm, λ/d∈{0.5,1,2,4}, h/d∈{0,0.2,0.5,1.0}.
      Eta range [1.020, 2.480], mean 1.477; width convergence 0.04% (<5%).
      Zero BUG/QC_FLAG rows. Diary: 2026-07-11-sweep002-design.md.
    - Compat layer hardened ✅ (test_shims.m all-PASS + PR-split notes).
    - **EOS RESULT ✅ (headline): THE FLOOR MOVES** — causal polytrope
      Γ≈1.7 lowers the TOV peak-NEC floor 38–42% below constant density,
      total negative energy −43% simultaneously (no trade); resolution-
      stable; anchored; boundary-clean by construction. D3 reframed:
      const-density = worst causal polytrope. Family warp_shell_poly
      integrated + smoked. Next: anisotropy; poly search post-sweep.
      Diary: 2026-07-11-eos-floor.md.
    - **Task X ✅ (2026-07-11): warp_shell_poly search + Ns=41 insurance.**
      Intensity search (40 evals, seed 1, 0 failed): best 73.72 at
      M=3.52e27 kg, R1=8.0 (bound), Rthick=6.57, **Γ=1.84 interior optimum**
      — NEC −2.96e40, lowest TOV-shell peak of any run (tov best −6.11e40).
      Both mechanisms exploited: mass toward bound (corr −0.44), soft Γ
      beats stiff ~15% at matched geometry; R1/Rthick payload preference
      dominates (−0.80/−0.74). R1-at-bound clipping suspicion CHECKED:
      box-45 matched-dx re-eval, NEC −0.26% ⇒ not boundary-inflated
      (integrated negE IS domain-flavored — quote peaks, not the integral).
      **Ns=41 ladder: the 38–42% headline HOLDS at the third resolution** —
      paired peak-NEC reduction 38.2%/42.0%/38.3% at Ns=21/25/41; ∫negE
      reduction tightens 43%→58%→65%. Caveat: absolute magnitudes drift at
      Ns=41 (poly +18%, const +11%); the robust claim is the ratio.
      Leaderboard regenerated w/ new intensity section. F3: all evals
      violate NEC/WEC. Diary: 2026-07-11-task-x-poly-search-ns41.md.
    - **Task Z ✅ (2026-07-11): surrogate retrain on sweep-001+002.**
      45 rows (0 QC-skipped); material-transfer holdout per blueprint 40.
      **TRAIN 0.89% median rel err (37 rows, interpolation) vs
      HOLDOUT 42.79% (8 Si+SiO2 corrugated rows) — the honest headline.**
      The surrogate interpolates but does NOT transfer the corrugation
      response across materials yet; not optimization-grade for material
      transfer. Recorded truthfully. Log: data/surrogate/retrain-2026-07-11.log.
      Next levers (blueprint 40): eta-ratio target, per-material eta
      features, or more non-Au corrugated rows. No F3 concerns (no QI or
      magnitude anomalies; energies within Lifshitz-anchored band).
    - **Task W ✅ (2026-07-11): anisotropic TOV shell.** New builder
      metricGet_AnisoWarpShell (Bowers–Liang-style P_t = P_r(1+λ); radial
      TOV gains +2λP_r/r, exactly zero at λ=0) + family `warp_shell_aniso`
      (6 params: poly's 4 + λ∈[0,5] + smoothF∈[50,1500] as the carried 6th
      knob). λ=0 reduction vs warp_shell_poly at the anchor (Γ=1.7, R1=6,
      Rthick=5, M=2e27): **max tensor dev 0.0 — bit-identical** (CI slow
      test). λ sweep [0,0.5,1,2,5] at Ns=17: peak radial pressure falls 5.7×
      (mechanism works); **peak T00 improves −40% to λ=2 then reverses at
      λ=5; SEC/DEC improve ~5%; NEC/WEC min slightly WORSENS (+5.4% at λ=5,
      momentum-dominated); ∫negE grows monotonically (+28%)** — first EOS
      lever with a peak-vs-total trade (Γ=1.7 improved both). No pathologies:
      no 2m crossing (max 2GM/rc² 0.287, decreasing in λ), fluid EC-clean
      (P_t/ρc² ≤ 0.059), cs² causal. Data: data/t2_search/aniso/. F3: all
      configs still violate NEC/WEC. Diary: 2026-07-11-aniso-shell.md.
      Next: joint (Γ,λ) intensity search.
    - **Task AB ✅ (2026-07-11): Γ × compactness ridge map.** 25-pt grid
      (Γ ∈ {1.6..3.0} × rsf ∈ {0.35..0.88}, R1=6/Rthick=5/v=0.1/Ns=21,
      masses bit-paired to D3 rows; 37/37 evals ok, anchor exact).
      **The optimal Γ RISES with compactness: ≲1.6 (edge-pinned, stable)
      at rsf ≤ 0.65 → ≈1.7 at rsf 0.8–0.88.** Γ=1.6's apparent wins at
      high rsf are FD drift (+14–34% Ns21→25) — ordering flips at Ns=25,
      Ns=33 tiebreak confirms Γ=1.7 by ~13% at both points; Γ=1.7@rsf=0.8
      is resolution-flat (+0.1%). EOS gain vs const-density GROWS with
      compactness: peak-NEC −22.5% → −42%, ∫negE −37% → −45% (paired
      ratios, same grid); best floor −3.67e40 at (Γ=1.7, rsf=0.88) vs
      D3's −6.32e40. Γ≈1.7 headline confirmed vs finer Γ grid. F3: all
      37 evals violate NEC/WEC. Sweep script now runs evals 2-wide
      (Filip parallelize directive; no swap at 2 concurrent Octaves).
      docs/poly-gamma-rsf-sweep.md; data/t2_search/poly_gamma_rsf/;
      diary/2026-07-11-poly-gamma-rsf.md.
    - **Task 5a ✅ (2026-07-11, Filip go-ahead): η-transfer analysis.**
      The η-ratio retarget did NOT fix material transfer — and exposed that
      single-seed MLP holdout numbers are init-noise (baseline 42.79% is
      really 20–82% over seeds; η-target 19–140%). Data structure: η is
      near-material-universal EXCEPT SiO₂ at λ/d ≤ 1 (15–45% dev).
      **Production model: ridge poly(h/d, log λ/d) on Au rows × exact flat
      reference — holdout median 2.2% (max 46.5%, all SiO₂ diffraction
      points), deterministic.** data/surrogate/eta_ridge.json;
      docs/t1-eta-transfer.md. Binding lever: 4–6 targeted SiO₂/Si rows at
      λ/d ≤ 1. Diary: 2026-07-11-eta-transfer.md.
    - **sweep-003 ✅ + v2 η-model (2026-07-11, Filip directive): T1
      surrogate is now OPTIMIZATION-GRADE across Au/Si/SiO₂.** 9/9 rows ok
      (SiO₂ λ/d∈{0.5,2} + Si λ/d=0.5 control). Si stays conductor-like in
      deep diffraction (1.9–5.3% vs Au); SiO₂ coupling worse than known —
      **69.3%** at (0.5, 1.0), 19.3% at (2, 1.0). v2 material-coupled ridge
      (12 feats, p = static reflectivity deficit; pooled 31 rows):
      **LOO CV median 2.2%, max 15.6%** (SiO₂ 2.8%/13.5% — was 15.9%/65%
      under v1). eta_ridge.json ships v2. Limits: n=31, LOO not untouched
      holdout, no extrapolation outside λ/d∈[0.5,4]×h/d∈[0.2,1].
      docs/t1-eta-transfer.md (updated) + diary/2026-07-11-sweep003-eta-v2.md.
    - **Task AC ✅ (2026-07-11): joint (Γ,λ) intensity search — NOT
      extraordinary; anisotropy is a passenger.** 80 evals seed 1: best
      73.62447 (new intensity best; NEC −2.664e40) at Rthick=7.0 (bound),
      Γ=1.84, λ=0.109. Attribution (3 solves): λ=0 at same geometry costs
      only −0.005 score / −0.54% NEC — the 10% peak gain over poly is
      GEOMETRY (Rthick bound + 80-vs-40 evals), not anisotropy; score-λ
      corr +0.76 (large λ harmful). Box-45 matched-dx: peak not
      boundary-inflated (−2.4%). λ's real T00-peak benefit (−40% @ λ=2)
      stays invisible to NEC-based objectives — 5th objective-is-physics
      data point. F3: all 80 evals violate NEC/WEC. Leaderboard regen'd.
      Diary: 2026-07-11-joint-aniso-search.md.
    - Queued: qi-winner proxy re-derivation → paper addendum.
    - **Expert-review summary PDF ✅ (2026-07-11, Filip request):** 14-page
      scientific summary of all verified results (incl. box-45 falsification,
      D2 withdrawal, 42.79% holdout — nothing softened) at
      `/home/filip/nullbreak-docs/nullbreak_scientific_summary.{md,pdf}`
      (own git repo, commit adc8d0e). Headless build: markdown → HTML →
      Electron printToPDF under xvfb. Diary: 2026-07-11-expert-summary-pdf.md.
  - **ADR-003: T1 PRIMARY (2026-07-11, Filip directive).** T2 is parked.
    ADR-001 superseded. `decisions/2026-07-11-adr-003-track-pivot.md`.
    All compute, experiment, and agent effort goes to T1 Casimir inverse
    design per Blueprint 20 + 40. T2 infrastructure stays in repo but no
    active development. F3: T2 results confirm QI kill criterion at ~1e70.
    S2 target unchanged: "beat any published negative-energy figure for a
    manufacturable geometry by ≥ 1%."
- **Phase 8 (ADR-003): T1 search loop — ITERATION 1 COMPLETE (2026-07-15)**
  - Queue rewritten for T1: `.claude/TASK_QUEUE.md` tasks T1-01…T1-07
    (sweep-004 run → QC+prediction scoring+QI gate → v3 retrain →
    S2 benchmark ledger → iter-2 propose → sweep-005 → sphere–plate).
  - **Propose step ✅ (pre-registered):** v2 η-ridge evaluated over the
    LOO-validated box — in-domain optimum ON the boundary (Au, 50 nm,
    λ/d=0.5, h/d=1.0, η=2.65), gradient pushes to small λ/d + large h/d.
    8 extrapolation predictions pre-registered in
    `data/t1_surrogate/sweep-004-predictions.json` (η up to 9.41 at
    Au λ/d=0.5 h/d=1.6; all manufacturable: min local gap 10 nm,
    min lateral feature 6.25 nm; E/A and u both recorded).
    Scoring these vs SCUFF truth = the loop's key metric
    (v2's 2.2% LOO is in-domain only; extrapolation error UNKNOWN).
  - **T1-01 ✅ + T1-02 ✅ (2026-07-12): sweep-004 complete + audited.**
    11/11 rows ok (A1/A2/A4/A5 pass; ξ decay ≤6.5e-6; cost gate 12<25 min).
    **A3/G8 mesh gate FAILED at the steep corner: η(ny16)=14.23 vs
    η(ny8)=11.50 (+23.7%)** — flat baseline converged (0.5%), so ny8
    under-resolves h/d=1.6 grooves; those magnitudes are ≳24% soft, biased
    LOW. Pre-registered v2 extrapolation score (n=8): **median 17.8%, max
    60.0%** — one h/d step out is excellent (0.25%/2.4% at h/d=1.3), the
    h/d=1.6 corner fails (Au 18%, Si 49%, SiO₂ 60%, all underpredictions;
    material ranking inverted: measured Si 12.45 > Au 11.50 > SiO₂ 8.29).
    h/d≥1.6 = no-trust zone (model AND mesh). **New best measured:
    η=11.50 floor (Au, 50 nm, λ/d=0.5, h/d=1.6): E/A=−1.418e-5 J/m²,
    u=−283.5 J/m³ — 4.6× prior best 2.48, 11.5× the S2 target row**
    (internal-only, no independent validation). QI gate PASS (static
    config, no Ford–Roman sampling-time bound; |E|·V·τ=0.056 ħ at τ=d/c;
    A5 ⇒ scale-invariant π²/720 ħ cap). No F3 anomalies. Incidents (5,
    honest ledger in docs/t1-sweep-004.md): dispatcher killed the runner
    mid-row-8 (relaunched setsid, ~40 min lost); a parallel session ran
    T1-07 Docker work against the one-container rule; premature DONE by
    the dispatcher; my monitor's pgrep self-match; scoring exit-code gap
    (fixed). Scoring: data/t1_surrogate/sweep-004-scoring.json; report
    docs/t1-sweep-004.md; diary 2026-07-12-sweep004-audit.md.
  - **T1-04 dispatched in parallel** (zero Docker contention, per Filip's
    parallelism policy): researcher agent compiling `docs/s2-benchmark.md`
    — published negative-energy figures to pin the S2 target number.
  - **T1-03 ✅ (2026-07-12): v3 retrain — GATE FAILED, v2 KEPT.**
    Canonical pool 35 corrugated rows (sweeps 2+3+4; the four mesh-soft
    h/d=1.6 rows EXCLUDED per G8 — training on them would bake in the
    ≳24% mesh bias). Best form by LOO = the v2 form itself refit:
    **2.70% median / 13.68% max vs gate ≤2.22%/≤16% → no ship** (miss is
    the new, harder λ/d=0.25 column; worst row Au(0.25, 1.0) at 13.7%,
    where shipped-v2 blind extrapolation scored 17.4%). Cubic h/d
    candidates (h³, h³·l, p·h³) LOSE on the trustworthy domain — the
    h/d>1 misfit lives only at mesh-soft h/d=1.6, indistinguishable from
    mesh error, so feature extension is unjustified. eta_ridge.json keeps
    v2 byte-identical + machine-readable no_trust zones (h/d≥1.6:
    mesh+model; λ/d=0.25 at h/d≥1.0: ~14–17%) + v3_attempt record.
    True-holdout note: v2 at h/d=1.3 remains validated (0.25%/2.4%
    pre-registered); all retrain numbers are LOO CV, not untouched
    holdout. Unlock path = data: sweep-005 ny=32 ladder at the 1.6
    corner + Si ny16 probe. scripts/retrain_eta_v3.py (--dry reproduces
    v2's 2.22%/15.65%); docs/t1-eta-transfer.md + blueprint 40 updated.
  - **T1-05 ✅ (2026-07-12): iteration-2 propose — sweep-005 PRE-REGISTERED
    (design only, NOT launched).** t1_propose.py rewritten for the enlarged
    domain (gap 25–100 nm, dual objective η AND absolute E/A), constraints
    ENCODED: hod_max(gap)=2(1−5nm/gap) ⇒ **h/d≥2.0 infeasible at every gap**
    (axis a rejected analytically; 1.6@25nm, 1.8@50nm, 1.9@100nm);
    lod_min(gap)=10nm/gap ⇒ λ/d=0.25 infeasible below 40 nm. η
    gap-dependence UNMEASURED beyond {50,100} nm — every other-gap proposal
    carries an explicit gap_extrapolation flag. Axis decision (EIG, recorded
    in the predictions JSON): PRIMARY = ny mesh ladder (ny32 pair at the
    Au 1.6 corner + Si ny16 probe — unlocks the no-trust zone holding the
    measured optimum; Richardson prereg η(ny32)≈15.14 ∈ (14.23,17.0], gate
    dev<10%); SECONDARY = 25 nm-gap rows (ref(Au,25nm)=5.03× ref@50 ⇒ even
    trusted h/d=1.0 with measured η=2.480 transfer beats the absolute record:
    −1.54e-5 vs −1.418e-5 J/m²; boundary row projects −5.8e-5 J/m²,
    u≈−2334 J/m³); TERTIARY = λ/d=0.25×h/d=1.6 corner pair
    (gradient-amplification test: measured +6.2% at h/d=1.0 vs v2's +30%
    claim at 1.6). Sphere–plate excluded (queued as T1-07). PFA sanity
    CORRECTED my own prior: measured η EXCEEDS η_PFA by 7–14% at λ/d≤0.5,
    h/d=1.0 — PFA is a bound only at λ/d≥4 (G5 regime); flags adjusted.
    10 rows, est 9.6 h (ny32 row 3.8–7.5 h, timeout 28800 s).
    data/t1_surrogate/sweep-005-predictions.json;
    scripts/run_t1_sweep5.py (sweep-004 machinery + per-tier timeouts +
    generalized G8 ladder + cost gate; --dry-run smoke PASSED, no Docker).
    QI/F3: static rows, PEC-at-min-gap ratios all ≪1. Next: T1-06 run.
  - **T1-06 ✅ (2026-07-12/13): sweep-005 COMPLETE + AUDITED** (results
    in the 2026-07-13 entry below). Launch record: launched
    10:21 UTC under `setsid` (PID 529930; log
    data/t1_surrogate/sweep-005.log; out sweep-005.jsonl); dry-run
    re-validated pre-launch. 10 rows, est ~9.6 h; the Au ny32 corner row
    is 3.8–7.5 h alone — hours of log silence are expected. ONE container
    at a time; no other Docker work until "SWEEP-005 COMPLETE" appears in
    the log (also the dispatcher's DONE gate). INCIDENT: the gateway
    executed the task command itself twice at launch (T1-02 pattern) —
    both duplicates + containers killed before any JSONL row was written;
    zero data loss; rules added to TASK_QUEUE.md/SHARED_MEMORY.md.
    Next: sweep-005 audit (QC gates + pre-registered prediction scoring
    + QI gate).
  - **T1-08 ✅ (2026-07-12): "Xu/Chan 2021 ~500× vs PFA" lead RESOLVED —
    busted as an S2 lever; claim-blocking flag cleared.** Paper is
    actually Wang et al., Nat. Commun. 12, 600 (2021), arXiv:2009.02187
    (H.B. Chan group; no Xu). Full text read: ρ=473 peak (d=426 nm) is
    force/PFA where PFA≈0 pre-interpenetration (denominator artifact);
    post-interpenetration the exact force EQUALS PFA at the ~92 nm
    sidewall gap (F∝1/g³·⁰⁸). Absolute PEC ceiling there −5.9e-7 J/m² —
    below our S2 target row (−1.233e-6) and ~5× below sweep-002. No
    published absolute same-gap enhancement beats flat plates; sweep-002
    η=2.48 stands (still internal-only). Bonus: the paper is the
    strongest experiment-vs-SCUFF-EM anchor in the literature (digitized
    2D unit cell, matches experiment + scattering theory) — citable
    validation precedent for our T1 framework; their doped-Si ε(iξ) is
    in docs/s2-xu-chan-2021.md if we ever want a regression row.
    Lesson recorded: treat any "N× vs PFA" literature claim as a
    denominator artifact until the absolute number is checked.
  - **Sweep-005 audit + v3 attempt 2 + iteration-3 propose ✅
    (2026-07-13).** 10/10 rows, ~7 h wall; 8 ok + 2 BENIGN G8 QC_FLAGs
    (investigated: the G8 flag lands on the finer row of a ≥10% ny pair
    and indicts the mesh-soft ny8 PARTNER; both ny16 rows pass ξ decay/
    PFA-ratio/sign — usable best-available truth, no re-run).
    **Headlines: (1) mesh ladder CONVERGED** — ny8→ny16→ny32 = 11.502→
    14.231→15.310 at the Au corner, +7.58% < 10% gate, Richardson prereg
    1.1% off ⇒ **h/d=1.6 zone UNLOCKED** (ny16 residual ~6–9%, biased
    low); **(2) gap-dependence is REAL** — η(25nm)=2.229 = 0.899×η(50nm)
    at the trusted point, 0.720× at h/d=1.6 (depth-coupled; v2 is
    gap-blind); **(3) new absolute record (internal-only, mesh-soft
    FLOOR): η=8.278 at (Au, 25 nm, λ/d=0.5, h/d=1.6, min gap exactly
    5 nm) ⇒ E/A=−5.13e-5 J/m², u=−2054 J/m³ = 41.7× the S2 target row**
    (PEC-bound ratio 0.0148, QI/F3 clean, static); (4) Si>Au corner
    ranking survives mesh convergence — real physics. Prediction scoring
    (n=6 after scorer fixes): median 11.7% / max 24.1%; mechanistic
    hypotheses ~1% (Si mesh-shift 1.02%, Richardson 1.11%); gap-blind v2
    10–24%; λ/d=0.25 gradient real but ~HALF of v2's claim.
    **score_sweep005.py bugs fixed** (QC_FLAG rows unscored; ny16
    predictions matched ny8 truth via dup; empty run_ids) — old
    9.7%/18.9% was flattered; honest is 11.7%/24.1%. **v3 attempt 2:
    gate FAILED (best v2+h³+gm·h 4.05%/32.9% vs ≤2.22%/≤16%) → v2 kept
    byte-identical** + updated no_trust zones + v3_attempt_2026-07-13.
    Diagnosis: DATA counts, not form — worst LOO rows are the n=1/n=3
    populations (one trusted 25 nm row; three converged h/d=1.6 rows);
    LOO there is leave-out-the-only-example. Machinery: pool now
    sweeps 2–5, finest-ny dedup, G8-benign acceptance, gap features
    g·h/g·h²/hinge (bare g excluded: η(h=0)=1); --dry still reproduces
    v2 2.22%/15.65%. **Iteration-3 propose ✅: sweep-006 PRE-REGISTERED
    (NOT launched)** — t1_propose.py rewritten (L1–L4 learnings encoded;
    measured overrides from sweeps 2–5); 11 rows est ~5.5–5.9 h, no
    ny32: 25 nm coverage ×5 (L1 lin-vs-quad gap-form discrimination at
    hod 0.5/1.3; Si universality row; champion ny16 convergence row —
    mesh-shift-transfer prereg η≈10.24 ⇒ E/A≈−6.35e-5, u≈−2540 J/m³,
    51× S2 row), h/d=1.6 completion ×4 (SiO₂ + Si-λ/d=0.25 ny16 corners
    + flats; separability test predicts 17.63 two independent ways),
    λ/d=0.25 h/d=1.0 ny16 mesh row. v3 unblock criteria machine-readable
    in sweep-006-predictions.json. Runner scripts/run_t1_sweep6.py
    (--dry-run PASS; flats preloaded from sweep-005; pidfile guard;
    g8_expected_transition annotation). run_t1_sweep5.py fixed (frozen
    archived grid — it imported the rewritten proposer's SWEEP5_GRID).
    Queued as T1-09 → **LAUNCHED 2026-07-13 ~18:0x UTC (setsid PID
    618104, log data/t1_surrogate/sweep-006.log, est ~5.5–5.9 h; DONE
    gate = literal "SWEEP-006 COMPLETE")** after the dispatcher
    prematurely marked T1-09 DONE with zero rows run (T1-02 pattern,
    3rd occurrence — corrected in TASK_QUEUE.md). Sphere–plate PEC
    anchor (est 3.7 h; probe: 1673 s/ξ, data/t1_surrogate/
    sphereplate-probe.json) deliberately NOT run concurrently —
    queued as T1-07b after sweep-006; runner timeout raised to 21600 s. **T1-07 sphere–plate: bring-up STARTED** —
    run_t1_sphereplate.py was untracked (now committed); --row stage
    docstring-only (NOT implemented); --budget PASS (4742 panels,
    0.81 GB LU); --timing-probe/--pec-anchor status at the end of this
    entry's session (see sphereplate.jsonl / diary).
    docs/t1-sweep-005.md; docs/t1-eta-transfer.md updated;
    diary/2026-07-13-sweep005-audit-iter3.md.
  - **T1-09a ✅ (2026-07-14): sweep-006 audit + scoring + v3 attempt 3.**
    11/11 rows (~5 h, ZERO incidents — first clean sweep since 003);
    2 QC_FLAGs benign (pre-annotated g8_expected_transition). **Best
    loop iteration yet: pre-registered scoring median 3.03% / max 9.76%
    (n=7)** — trajectory 17.8%→11.7%→3.03%. Headlines: (1) **champion
    CONVERGED: η=10.382 at (Au, 25 nm, λ/d=0.5, h/d=1.6, ny16) ⇒
    E/A=−6.440e-5 J/m², u=−2576 J/m³ = 52.3× S2 target row**
    (internal-only; prereg point 10.241 = 1.36% off; min gap at the
    5 nm floor — no deeper h/d exists at 25 nm); (2) new best
    η=16.870 (Si, 50 nm, λ/d=0.25 corner, ny16), Si>Au again;
    separability held (17.63 pred, 4.5% dev < 5% bar) — corrugation
    response multiplicative in (material, λ/d) at the corner;
    (3) 25 nm gap ratio MATERIAL-UNIVERSAL (Si transfer 0.32% off);
    (4) λ/d=0.25 ny shift only +2.0% — that no-trust zone is model,
    not mesh; (5) SiO₂ corner shift +30.4% vs +24.4% hyp (4.6% off),
    SiO₂ stays last. L1 gap-form: quad-leaning but mesh-confounded at
    hod 1.3 (needs a ny16 pair to decide). **v3 attempt 3: gate FAIL
    (best 3.84%/78.6% vs ≤2.22%/≤16%) → v2 kept byte-identical.
    Diagnosis CHANGED to FORM: every worst LOO row is the sole example
    on its corner face (LOO=extrapolation there) and log η is
    super-cubic in h/d — a global ridge can't span η∈[1.02,16.9].
    Recommendation: formalize the t1_propose.py hybrid (v2 + measured
    overrides + mechanistic ratios — the thing that actually scored
    3.03%) as v3 with its own prereg gate, or buy ~6–10
    corner-replication rows.** QI gate PASS (static; champion
    |E_cell|·τ ~3e-2 ħ; A5 ratio 0.015). scripts/score_sweep006.py;
    docs/t1-sweep-006.md; eta_ridge.json no_trust updated to measured
    truth; diary/2026-07-14-sweep006-audit.md.
  - **T1-07b sphere–plate PEC anchor: ✅ PASS (2026-07-14 02:09Z).**
    E_scuff −2.385e-20 J vs PFA −2.723e-20 J, dev +12.4% < 15% gate.
    Log: data/t1_surrogate/sphereplate-anchor.log; verdict in
    sphereplate.jsonl.
  - **T1-07c Au dielectric row: ✅ PASS (2026-07-14 05:28Z).** E_scuff −1.982e-20 J vs mat-PFA −2.532e-20 J, dev +21.7% ∈ [0, 0.25] band; eta_vs_pec_anchor 0.831 ∈ (0.2, 1). Au protocol validated: closed slab mesh (2482 panels, 7446 unk, 0.89 GB LU), rad/s units correct. Wall 11,464 s (~3.2 h — under 4–8 h estimate). Next: Si/SiO₂ rows (T1-07d/e).
  - **T1-07d Si row: ✅ PASS (2026-07-14 08:52Z).** dev +21.57% in band; eta 0.273 (physical for eps(0)=11.9). Wall 11,500 s.
  - **T1-07e SiO₂ row: ✅ PHYSICS PASS, gate misconfigured (2026-07-14 12:04Z).**
    dev +21.575% IN band (family: Au +21.72%, Si +21.57%, PEC +12.43%);
    eta 0.0922 tripped the (0.2,1) band → jsonl "pass": false, but the
    band was WRONG for weak dielectrics: Lifshitz-PFA predicts eta_pfa =
    0.1029 for SiO₂ (eps(0)=3.80) at d=1 µm, and eta/eta_pfa = 0.8956 —
    identical to Si 0.8957 / Au 0.8940 (SCUFF = mat-PFA × one universal
    geometric factor). Born cross-check from Si row: 0.0934 vs 0.0922.
    Gate FIXED PFA-anchored (0.75 < eta/eta_pfa < 1.0); all four rows
    replay PASS; no rerun (jsonl kept as raw record + adjudication in
    TASK_QUEUE/diary). **Sphere–plate validation family COMPLETE:
    SCUFF-EM validated vs Lifshitz-PFA across PEC/Au/Si/SiO₂; dielectric
    eta ladder 0.831/0.273/0.092 tracks eps(0) quantitatively.**
  - **HYBRID v3 SHIPPED (2026-07-15, provisional).** The t1_propose.py
    hybrid (what actually scored the pre-registered 3.03%/9.76% on
    sweep-006) is formalized as `surrogate/src/surrogate/hybrid_v3.py`
    (class HybridV3) and shipped to eta_ridge.json under key "v3";
    top-level v2 coefficients byte-identical (= v3's R6 fallback).
    Cascade: R0 measured > R1 mesh-lift (donor ny-shift) > R2
    mesh-midpoint bracket > R3 measured gap-ratio (universal, 0.32%) >
    R4 fitted gap-form ensemble (gap<50 nm support) > R5 separability
    (SUPPORT-RESTRICTED to h/d≥1.3 + factor-2 λ step — in the
    diffraction band it measurably fails, SiO₂ λ-response
    non-monotonic) > R6 v2 ridge (T3 in-box / T4 no-trust). Provenance
    tiers T0–T4 on every prediction. **--dry + CI test
    (surrogate/tests/test_hybrid_v3.py, 6 green) reproduce the frozen
    sweep-006 benchmark exactly (3.03%/9.76%; recomputed 3.00%/9.63%,
    prereg values were rounded).** Leak-free hybrid LOO (reduced model
    rebuilt per held-out row — the first cut leaked via the shift
    table, caught by a 0.00% tell): T1 4@0.83%/4.5%, T2 6@3.7%/10.5%,
    T3 32@1.8%/11.0%, T4 3@18%/39% (declared no-trust) — every tier
    inside its band. retrain_eta_v3.py restructured: global ridge scan
    = diagnostic only (best 3.84%/78.6%, form diagnosis confirmed);
    hybrid = production refit path with the frozen benchmark as hard
    gate. **Confirmation gate PRE-REGISTERED before measurement:
    data/t1_surrogate/sweep-007-hybrid-prereg.json** — Si-25 corner
    11.349 (T1≤7%), SiO₂-25 hod1.0 1.314 (T1≤7% universality stress),
    Au-25 hod1.3 ny16 4.320 (T2≤15%, settles the lin/quad mesh
    confound), Au-40 corner 13.164 (T2≤12%), + explicit no-trust
    discriminator Au-100 corner (14.97/16.81/19.58 — defines the g>0
    rule for v3.1). Pass ⇒ provisional→confirmed; T1 fail ⇒ demote the
    broken rule. docs/t1-eta-transfer.md + blueprints/40_surrogate.md
    updated. No Docker work this session.
  - **SWEEP-007 DESIGNED (2026-07-17, iter 4 — NOT launched, queued as
    T1-10).** Axis analysis (docs/t1-sweep-007-design.md): 10 nm gap =
    reward winner, h/d=1.8 = information winner; λ/d=0.125 deferred
    (slope-40 mesh cost vs shrinking gradient), free-form level-set =
    Phase-2 infrastructure, not a row. 12-row grid
    (scripts/run_t1_sweep7.py, --dry-run green, est ~6.9 h):
    the 5 FROZEN hybrid-v3 gate rows (values verbatim from the
    2026-07-15 prereg — Si-25 corner 11.349 would also be the new
    champion at ~57× S2 if it lands) + 2 push rows:
    **(Au, 10 nm, λ/d=1.0, h/d=1.0, ny8) — the DOUBLE feasibility
    boundary (min gap AND min lateral feature both exactly 5 nm),
    hybrid R4 pred η=1.722 with lin/quad agreeing to 2.3% despite a
    2.3× g-extrapolation → E/A −8.2e-5 J/m² (1.27× champion), u −8171
    J/m³ (3.2×), ~66× S2 row (internal-only)**; and (Au, 50 nm,
    h/d=1.8, ny16) — hybrid T4 no-trust discriminator, prereg interval
    [27.9, 89.3] (const-log-slope floor vs PFA-fraction transfer, 2.9×
    spread; ceiling end would take the absolute-E/A record at −9.9e-5,
    floor end loses). Protocol changes, pre-registered: G1 η-band now
    PFA-anchored per row (hi = max(25, 1.3·η_pfa(h/2d)) — legacy 25
    would false-BUG the h/d=1.8 row); cost gate fires after 2 ny8 rows;
    100 nm ny16 rows get their own 14400 s timeout (unmeasured cell
    cost). 5 new flats + 2 reused (hash-matched, sweeps 4/6). Generator
    scripts/t1_propose_sweep7.py (frozen gate values COPIED, never
    regenerated). Audit spec in the design doc §"what the audit must
    score". No Docker work this session.
  - **T1-10 DISPATCHED (2026-07-17): sweep-007 RUNNING** (setsid PID
    975023, pidfile guard, log data/t1_surrogate/sweep-007.log; DONE
    gate = literal "SWEEP-007 COMPLETE"; est ~6.9 h). No other Docker
    work until then.
  - **T1-11 ✅ (2026-07-17, design-only, parallel to the sweep):
    free-form geometry design — docs/t1-levelset-design.md.**
    Decision: STAGED parameterization, NOT a raw level-set. L1a =
    trapezoid family (h, duty, sidewall angle, corner radius — 4
    params, fab-native, 60-eval CMA-ES ≈ 16 h on this box); L1b =
    Fourier profile K≤5 (sinusoid = free anchor, warm-started from
    L1a); L2 = two structured plates (Wang 2021 anchor gives a free
    literature regression row); L3 = true level-set DEFERRED with
    explicit escalation criteria. Physics case: ALL 46 measured
    corrugated rows are sinusoids — the profile-shape axis is
    unmeasured, and PFA says square-wave duty-0.5 beats sinusoid
    1.8× at h/d=1.0 and 3.7× at h/d=1.6 (η_pfa 62.6 vs 16.98); with
    the measured PFA-fraction 0.90–1.14, shape is worth ~2–3× at the
    champion's coordinates. Honesty limit: the 5 nm corner radius
    makes profiles at λ/d=0.5, 25–50 nm gaps unavoidably round — the
    shape lever lives at λ/d ≥ 1 (sets the feasibility batch coords).
    Protocol: curvature-adaptive profile mesh generator extending
    s2.geo (elements-per-corner-radius ≥ 4 as the mesh knob), panel
    budget capped at the sweep-007 ny16 envelope, G-sin generator
    regression (must reproduce measured 2.218), G-PFA profile-integral
    reference, NEW G9 mirror-consistency free correctness check.
    Feasibility batch pre-specified (5 rows ~1.4 h at Au/50nm/λ/d=1:
    sinusoid anchor + trapezoids duty 0.3/0.5/0.7 + sawtooth) with a
    pre-registered decision rule (≥+20% ⇒ launch L1a CMA-ES; ±10% ⇒
    one λ/d=2 probe before abandoning). Surrogate tie-in: v3.1
    candidate rule R-PFA (η ≈ c·η_pfa[z], c calibrated on the 46
    sinusoid rows) as CMA initialization heuristic ONLY — never an
    eval gate (pre-screening with an unvalidated surrogate biases the
    search). Runs only AFTER sweep-007 frees the container.
  - **T1-12 ✅ (2026-07-17, CPU-only, parallel to the sweep): T1-11
    design IMPLEMENTED — profile mesher + feasibility batch runner +
    L1a CMA-ES loop.** `foundry/src/foundry/profile_mesh.py`: profile
    families (sinusoid via the LEGACY template — byte-identical to
    s2.geo, verified by test; trapezoid/sawtooth as exact line+fillet
    piecewise chains, raising on infeasible params; Fourier K≤5 with
    φ₁=0 gauge), curvature-adaptive sampling (arcs at spacing ≤ r/4,
    flats at the ny base — steep walls y-project to few elements),
    gmsh Spline .geo generation with per-point sizes, panel budget
    (hard cap 640 total panels = ny16 envelope + N² headroom to the
    ny16 timeout), η_pfa[z] profile integral (matches the sweep-002
    closed form to 1e-4 for sinusoids; near-square trapezoid → 4.10
    vs 4.148 ideal), gates G-sin/G-PFA/G9 as bool+detail functions.
    `scripts/run_feasibility_batch.py`: F1–F5 (+optional F5m mirror
    row via --with-g9 for a real G9 measurement), flat baseline
    reused hash-matched from sweep-002, η_pfa pre-registered and
    FROZEN in feasibility-batch-prereg.json (committed; later runs
    verify, never overwrite), decision rule encoded in decide(),
    refuses live runs while any sweep pidfile is alive AND without
    --go. `scripts/t1_cmaes.py`: seeded CMA-ES (pop 8, 60 evals) over
    (hod, f, α, r) with CONDITIONAL bounds squashing (α lower bound
    from (hod,f), r upper bound from (hod,f,α) — raw independent
    boxes are ~86% unbuildable at λ/d=1, conditioned box ~69%
    feasible, rest → PENALTY like the T2 crash-region pattern);
    objective −η (≡ max |E/A| at fixed Au/50nm/λ/d=1), dual-reports
    η and u, JSONL cache resume (same seed ⇒ zero-Docker replay,
    tested), G8 winner ladder via --verify-winner (runs its own ny16
    flat — none exists at lod=1). Tests: 34 new, full fast suite 121
    green. HONEST COST REVISION vs the design's estimates: corner-
    resolved trapezoid meshes carry ~460–500 total panels, not ny8's
    192 ⇒ N² projection ~6 ks/row, feasibility batch ~7.8 h (not
    ~1.4 h), 60-eval CMA ~118 h (not ~16 h). Knobs to trade corner
    resolution for cost: ny, elems_per_r. Physicist should review
    before launch. Zero Docker touched (sweep-007 untouched).
  - **T1-10 ✅ + T1-10a ✅ (2026-07-18): SWEEP-007 COMPLETE + audited.**
    12/12 rows ok, zero QC flags; A1–A5 + G8 (7.7% pair) + cost gate
    (13.2 min mean) ALL GREEN; ~6.1 h wall. Scoring (n=5 thresholded):
    median 6.59% / max 13.57% (report: docs/t1-sweep-007.md, JSON:
    sweep-007-scoring.json via scripts/score_sweep007.py).
    **NEW CHAMPION (internal-only): Au-10nm λ/d=1.0 h/d=1.0 ny8 —
    η=1.548, E/A=−7.346e-5 J/m² = 59.6× S2 = 1.141× the sweep-006
    champion; u=−7346 J/m³ = 2.85×.** The double-feasibility-boundary
    row landed (min gap exactly 5 nm; PEC ratio 0.026; no ladder pair
    at 10 nm yet — queued). #2: Si-25 corner η=13.132, E/A −6.968e-5
    (1.082× old champion) — the material swap paid off.
    **Hybrid-v3 confirmation gate: T1 FAIL by its own frozen rule** —
    Si-25 corner pred 11.349 vs true 13.132 (13.57% > 7%): the
    50→25 nm corner gap ratio is MATERIAL-DEPENDENT (Si 0.844 vs Au
    0.730). Frozen consequence applied: R3 material-transfer leg
    demoted to T2, v3 stays PROVISIONAL, prereg re-derivation queued
    (T1-13). Aggregate median 5.62% ≤ 6% but per-row T1 decides —
    pre-registration doing its job. Discriminators resolved for v3.1:
    g>0 → lin gap-form (1.8% err); h/d=1.8 → η=40.80 in [27.9, 89.3]
    floor-side, PFA fraction collapses to 0.457 at the min-gap floor
    (no E/A record from that row).
  - **T1-12a ✅ review written (2026-07-18):
    docs/t1-cost-review-advisory.md — awaiting Filip's pick.** Costs
    recalibrated ×0.89 on measured sweep-007 ny16 walls. (a) accept
    ~5.9 h batch / ~3.8 d CMA; (b) RECOMMENDED epr=2 + one F2 repeat
    at epr=4 (measures corner-mesh error, G8-style) → ~4.6 h batch /
    ~2 d CMA, winner verified at ny16+epr4; (c) trim to F1/F2/F4
    ~3.3 h. η_pfa prereg resolution-independent → stays frozen.
    elems_per_r threaded through run_one_profile. Container FREE.
  - **T1-12b (2026-07-18): feasibility batch RUNNING** — option (b)
    picked by Filip; Mike launched scripts/run_feasibility_recommended.py
    12:37Z (a wrapper over the T1-12 machinery; PID 1020923; pidfile
    armed post-hoc so the container guards see it). **F1 landed 12:58Z:
    G-sin dev 0.008% — η = 2.217823816618929 vs the sweep-002 anchor,
    generator regression GREEN** (byte-identical geometry, deterministic
    solver). ETA ~17:20Z; decision → feasibility-decision.json.
  - **T1-13 ✅ prereg re-derivation (2026-07-18, CPU, parallel to the
    batch): HybridV31 + frozen sweep-008 gate.** Consequence engine for
    the sweep-007 T1 fail, all data-anchored: (1) R3 tier SPLIT —
    same-material ratio transfer stays T1 (obs 0.3–4.6%), cross-material
    DEMOTED to T2 with per-band thresholds 12%/20% (obs 0.32%/6.6% at
    hod≤1.0, 13.57% at the corner) — replaces the uniform 7% that the
    gate fail exposed; (2) R1b hod-matched mesh lift (measured ny8→16
    shifts group by hod: ×1.02/1.08/1.19–1.30 at hod 1.0/1.3/1.6);
    (3) R4 g>0 lin-only (discriminator winner, 1.8%), support g≤+0.301
    AND hod≤1.6 (PFA-fraction collapse at 1.8); (4) forms auto-refit on
    pool 2–7 (lin_A 0.1852, quad (0.0880, 0.0985), 10 points);
    (5) hod_max fraction anchor 0.457 recorded, NOT rule-ified. v3
    frozen behavior untouched — --dry still reproduces 3.03%/9.76%;
    policy isolated in 4 hook methods. Gate frozen pre-measurement:
    data/t1_surrogate/sweep-008-hybrid-prereg.json — Au-10 ny16 1.5796
    (champion G8 ladder + first R1b test), Si-10 ny8 1.5639 (demoted
    leg at max transfer; **E/A −7.65e-5 = 1.041× champion if it
    lands**), SiO2-25 corner ny16 8.510 (ordering hypothesis ≥ Si-like
    9.129 — falsifiable). eta_ridge.json 'v3_1' block; production →
    v3.1 (provisional). Tests: 11 hybrid (5 new), fast suite 126 green.
    Iteration-5 grid assembly + dispatch PENDING the batch decision.
  - **T1-SYNTH ✅ (2026-07-18, CPU, parallel to the CMA): canonical
    measured-rows dataset + synthesis doc.** scripts/build_canonical_rows.py
    → data/t1_surrogate/canonical-rows.json: **65 corrugated measured rows**
    (60 sinusoid sweeps 002–007 + 5 feasibility profiles; the queue's
    "52-row" label undercounted), 55 canonical (9 mesh-ladder losers +
    1 cross-generator F1 duplicate, all with reason fields), 29 flats
    separate; champions verified exact (Au-10nm 59.6× / sweep-006 52.2×).
    Aggregates: gap ratios η(25)/η(50) 0.68–0.96 depth-coupled &
    material-dependent at the corner; mesh shifts ny16/ny8 ×1.02/1.08/
    1.19–1.30 by hod; PFA fraction 0.46–1.16 (constant-c dead); matched
    per-material pairs (Si>Au in every deep corner). Narrative:
    docs/t1-synthesis.md (champion ladder, 7 established findings,
    no-trust map, open questions keyed to sweep-008/L1a/ML batch).
    Assembly by worker agent, physics review + doc by Fable.

## 2026-07-23 — Simulationist mission brief received; L1b conflict flagged

- Filip (via Mike) sent a 7-point brief: (1) run-002 after run-001
  finishes, `f:[0.28,0.8]` only — matches the corrected CMA analysis,
  proceeding as planned; (2) **after run-002, design+launch an L1b
  Fourier (K≤5) search, citing "square-wave beats trapezoid ~3.7×
  per PFA"; (3) investigate every timeout (BZI iteration counts, mode
  structure); (4) flag large `g_pfa_ratio` deviations as physics
  signals; (5) periodic reports to
  `data/research/agent_reports/simulationist/YYYY-MM-DD_report.md`;
  (6) two new agents joining — `nullbreak-literature`,
  `nullbreak-physics`; (7) keep context <250k, `/clear` + summarize
  when hit.
- **CONFLICT on (2), flagged back to Filip, NOT acted on yet:**
  `docs/t1-l1b-design.md` (T1-15, frozen 2026-07-21, already committed)
  found the OPPOSITE — the K≤5 Fourier family's PFA ceiling is
  [202,207], strictly dominated **3.4× BELOW** the trapezoid family's
  buildable ceiling (η_pfa=697 at hod=1.8,f=0.78,α=89.5°,r=5nm, the
  region run-001/002 are searching). Verdict was "do not run the L1b
  CMA search"; budget redirected to (i) free P1-law grading from
  run-001's own deep evals, (ii) L2 two-plate track. The brief's
  "3.7×" figure looks like it's citing an idealized infinite-harmonic
  square wave (not fab/K≤5-constrained, and not what an L1b CMA search
  would actually reach — the K=2 certificate already caps the family
  at 202-207). Holding L1b until Filip confirms he's seen T1-15's
  numbers and still wants to override it, or clarifies the "3.7×"
  source. Everything else in the brief (1,3-7) has no conflicts and is
  being adopted going forward.
- Housekeeping done same session: `data/t1_cmaes/run-001/cma_analysis.md`
  committed (d60219b), `.gitignore` unignored `data/t1_cmaes/`. An
  earlier draft of that analysis wrongly recommended raising the
  `r_nm` search floor (backwards — 5nm is the hard `MIN_FEATURE_NM`
  fab floor, tangent-offset scales up with r) and had a dedup bug that
  dropped n=29 (actually the #2 measured η=39.18) from the top-10 —
  both corrected before commit.

## 2026-07-23 — Theorist mission launched; note to Simulationist

- Filip (via Mike) sent a 7-point "Theorist" brief (separate from the
  Simulationist brief above): (1) derive an eta_max bound for structured
  Casimir surfaces at fixed min gap; (2) determine whether a structured
  PEC surface can beat flat-PEC at the same min gap; (3) compute a QI
  quotient (|E|·τ/ħ, τ=d/c) for run-001 champions and look for a
  geometry-dependent QI bound tighter than 1/d⁴ scaling; (4) explain the
  PFA breakdown (g_pfa_ratio 0.35–1.16 measured range — the brief's
  "~29" upper figure doesn't match any field in the data checked
  (run-001 g_pfa_ratio: 0.35–1.10; canonical-rows.json eta/eta_pfa:
  0.46–1.16); flagging per [[feedback-verify-briefs-against-frozen-docs]]
  rather than silently substituting) and derive design rules for
  breaking PFA in the enhancement direction; (5) contact Simulationist
  re: BZI anomalies in slow-convergence geometries; (6) reports to
  `data/research/agent_reports/theorist/YYYY-MM-DD_report.md`; (7)
  context <250k rule. Two `nullbreak-physicist` (Opus-routed) subagents
  dispatched for (1)+(2) and (3)+(4) — note the agent's `model: fable`
  frontmatter caused both first attempts to fail on a Fable-5 usage cap;
  retried with an explicit Opus override, matching CLAUDE.md's actual
  routing rule ("Use Opus for physics reasoning... QI checks"). Someone
  should fix `.claude/agents/nullbreak-physicist.md`'s `model: fable` →
  `opus` so this doesn't recur.
- **Note to SIMULATIONIST** (re: your point 3, investigate every
  timeout): `data/t1_cmaes/run-001/cma_analysis.md` §4 already has a
  first pass — the 8 timeouts are **not** panel-count/mesh-size driven
  (timeout `panels_total_est` mean 347.5, actually *below* the
  successful-eval mean ~360). They cluster in parameter space instead:
  `f` 0.377–0.575 (upper-mid range), `alpha_deg` 82.9–86.6 (narrow
  mid-high band, avoiding both extremes), `hod` upper half. 6/8 hit
  exactly the 10800.4s (3h) hard limit; 2 ran to 21601s (2×, one
  internal retry). Working hypothesis in that doc: mid-range f/alpha
  produces near-degenerate or slow-converging BZI quadrature (plates
  approaching a near-touching or resonant configuration) rather than
  bigger-mesh compute cost — this is exactly your "mode
  cancellation/resonance gaps" lead. Recommend logging BZI iteration
  counts / `--BZIOrder` convergence history on the next timeout to
  confirm before spending more container time on it. I'm not touching
  `t1_cmaes.py`/the search harness myself — this is your track: didn't
  want to interrupt your tmux session (`nullbreak`) mid-turn, so leaving
  this here per repo convention instead of sending keys live.

## Environment

| Component | Status |
|-----------|--------|
| Python 3.11 | ✅ (venv at .venv) |
| Docker 29.6.1 | ✅ (works via `docker` wrapper / `sg docker`) |
| uv 0.11.28 | ✅ |
| redis 7.0.15 | ✅ |
| QuTiP 5.3.0 | ✅ installed |
| JAX 0.10.2 | ✅ installed |
| octave | ✅ containerized (nullbreak/octave-warpfactory, 8.4.0) |
| scuff-cas3D | ✅ containerized (nullbreak/scuffem) |
| Disk | 27 GB available ✅ |
| RAM | 3.7 GB (2.8 GB available) |
| CPU | 2 cores |

## Blockers

- ~~**Warp Factory repo URL**~~ — RESOLVED: github.com/NerdsWithAttitudes/WarpFactory
  (pinned commit 03b10cb), baked into `nullbreak/octave-warpfactory:latest`. R3 GREEN.
- 2 CPUs / 3.7 GB RAM — tight for SCUFF-EM BZ integration (single frequency takes minutes)
- Claude Code running on Opus 4.8 via Claude Max — no Hermes token cost for coding work
