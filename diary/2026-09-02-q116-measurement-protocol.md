---
tags: [diary, q116, t1, experiment, metrology, physicist]
date: 2026-09-02
---

# 2026-09-02 — Q-116 T1-floor measurement protocol

**Done.** `data/research/agent_reports/coordinator/2026-09-15-q116-measurement-protocol.md`
(938 lines), `scripts/t1_q116_f3_check.py` (18/18 PASS, <1 s),
`data/artifacts/q116/f3_check.json`. Opus physicist drafted, Fable dispatched,
re-ran the check and verified §1/§11 against the frozen record. CPU-only, no
Docker, no solver run, no new floor number.

## Verdict
- **LOW** for the brief's target (10 % absolute Ir/vac/Ir interaction at 0.7 nm).
  Two blockers, neither environmental nor financial:
  1. Absolute gap zero. |E| ∝ d^−2.0487 ⇒ 2.93 % per 10 pm; 10 % needs Δd ≤ 34 pm.
     No metal–metal d = 0 definition is better than ~50 pm ⇒ 14.6 % alone.
  2. The frozen prediction is ±0.1411 orders = +38.4 %/−27.7 %. A 10 % measurement
     would beat the theory rather than test it.
- **MEDIUM** for RT-1 (shape test: sweep 0.5–3 nm on one Ir(111) terrace, one
  characterised Ir tip, fit the frozen Lifshitz curve with d₀ free, test η) and
  RT-2 (10 % absolute at 2–3 nm; quadrature 8.74 % / 7.86 %).
- Every vacuum/thermal/vibration/drift spec is met by commercial 2026 4 K LT-UHV
  STM/AFM. Dilution fridge and magnet are useless here (Q-88 ≤ 0.0017 orders; Ir
  is non-magnetic). qPlus SNR 3.5e6 in 1 s; gap stable against jump-to-contact
  for k = 1800 N/m up to R = 1 µm.
- **Cryo-torsion balance ruled out**: |F/A| = 81.29 MPa at 0.7 nm ⇒ a 1 cm² pair
  carries 8129 N and needs 0.034 nm flatness; POC §7's ≳ 0.6 µm limit stands.
- € band: A collaboration on an existing LT-STM 0.42–0.76 M, 18–24 mo
  (recommended) · B new instrument 1.96–3.64 M · C greenfield 2.46–5.64 M. The
  €3 M falsifier fires only at top-of-B / C and is not binding: €5 M still cannot
  define d = 0 to 34 pm.
- Either relaxed target is a **certification** instrument like M-03: it can
  collapse the ±0.1411 band and cannot move the 12.6356-order gap.

## F3
u* = 1.4559e7 J/m³ at τ = s/c = 2.3349e-18 s vs |ρ_QI| = 1.2508e9 ⇒ ratio 1.164e-2
(86× margin). TF length, N8 period, gap all WITHIN. Ideal PEC exceeds the naive
Minkowski bound by exactly 32π⁴/2160 = 1.4431, gap-independent (convention →
difference inequality, gate G18). The Δ = c/ω_p = 22 nm row exceeds by 1.13e4 and
is kept as a labelled misapplied-τ bug demo (gate G14 asserts it is the only one).

## Verify-briefs (5)
1. F–R formula/A live in `docs/qi-analysis.md` §1.2, not STATE L10 / Q-108.
2. My own brief's "Feibelman d⊥ ~ 0.05–0.1 nm" was Q-39's palette-wide worst case;
   Ir's frozen δ_eq = +0.003385 nm = 3.4 pm (Q-24 pin P12), 26× overstated. The
   physicist caught it and argued the blocker from the experimental zero.
3. "Q-68 / 08-31 finite-T report" are two items (Q-68 = ε channel; 08-31 = Q-88).
4. Q-31's +0.33…+0.52 is a film-thickness systematic; a bulk Ir(111) pair does
   not test it.
5. "Schmitt 2023" UNVERIFIED — frozen citation is Schmitt 2021, Coatings 11, 173.
The queue quoted both E_flat anchors correctly.

## Literature
POC §11 anchors reused. Sub-nm force spectroscopy added and Crossref-verified
(Ternes Science 319 (2008); Kröger NJP 11 (2009); Néel PRL 98; Berndt PCCP 12;
Giessibl MRS Bull. 2023; Procopio–Villarreal–Mochán J. Phys. A 39 (2006) for the
unquantified nonlocal channel). 2024–2026 pass: no Casimir measurement below
~20 nm exists (Ederth 2000 record; Xu et al. arXiv:2504.10579 at ~190 nm).
15 items UNVERIFIED; "Hauptmann/Berndt" unpinnable, do-not-cite.

## Housekeeping
Q-115 is another session's work in progress (script in 8135802, report not yet on
disk, `data/artifacts/q115/` untracked) — left untouched. Pre-existing dirty
scripts/test files in the tree are not mine and were not committed.
12.6356 / ±0.1411 / 15.24 / u* untouched. F1–F4 clean, no F3.
