---
tags: [t1, casimir, iridium, thin-film, percolation, n8, systematics, q31]
type: diary
date: 2026-08-26
---

# Q-31 — Ir film percolation vs the N8 floor

Q-25 flagged Altunin 2025 (sputtered Pt films are island arrays below a
~1.0 nm percolation threshold). N8's physics floor sits at s = 0.7 nm with an
optimal film t\* = 0.5201 nm = **2.35 Ir(111) monolayers** — sub-percolation
by every measured threshold. Q-31 priced the constraint.

**Literature.** Ir-specific thresholds DO exist and are both OA, but every one
is ALD-grown: Schmitt 2021 (*Coatings* 11, 173) 3.1–5.2 nm (14–23 ML, and only
58–67 % of bulk density even there); Han 2025 (*Small* 21, 2504724) MTC
5.2–12.1 nm, process-dependent. All Pt data is sputtered, all Ir data is ALD —
**the dominant confound is deposition method, not material** (Wigner–Seitz
Pt→Ir is a 2–6 % correction). No sputtered/evaporated Ir measurement exists →
filed **RIG-Q31**: four-point-probe R(t) of PVD Ir on amorphous SiO₂, 0.2–6 nm
+ AFM coverage, days of standard metrology. Kopnov & Gerber (arXiv:2503.01377)
says conduction-onset thresholds understate true continuity by up to ~4×, so
every rung is a lower bound.

**Computation.** New driver `scripts/t1_ir_percolation_floor.py` imports the
frozen N8 machinery (`u_of(s, t, tun="worst", srm=True)`) — that file was NOT
touched. 10 pins PASS, including bit-level reproduction of the record
u(0.7, 0.5201) = 1.4559e7 J/m³ = 12.6356 orders, t\*/s = 0.7433 / 0.5969 at
0.7 / 5 nm (matches M-03), and a gate that every constrained u ≤ the record u\*.

Two monotonicity facts make the constrained problem trivial: u falls
monotonically in t above t\*, so the constrained optimum is exactly on the
constraint; and u(s, t_perc) rises monotonically as s → 0.7 nm, so
**percolation does not move the optimal gap**.

| t_perc | class | u(0.7,t_perc) | orders | Δ |
|---|---|---|---|---|
| 1.0 | Pt sputter (analogue) | 1.2963e7 | 12.686 | +0.050 |
| 2.0 | Pt near-cont. (analogue) | 9.1388e6 | 12.838 | +0.202 |
| 3.1 | Ir ALD onset (measured) | 6.7026e6 | 12.973 | +0.337 |
| 5.2 | Ir ALD closed (measured) | 4.3888e6 | 13.156 | +0.520 |
| 12.1 | Ir ALD worst process | 2.0371e6 | 13.490 | +0.854 |

**Verdict.** Central number of record UNCHANGED (1.4559e7 J/m³ = 12.64
orders); N8 §7.5's film systematic is re-priced from a qualitative
one-sided-DOWN caveat (its internal 3-ML floor costs only +0.007 orders —
7×–120× too small) to a quantified band: sputter-analogy 12.69–12.84
(physics-limit statement), **ALD process-of-record 12.97–13.16**. That ALD
bracket lands inside the "realistic 12.9–13.0" the repo was already quoting on
judgement — Q-31 supplies the first traceable reason for it. Precedent
followed: P2 and M-03 moved bands, not the central number.

**Buildable 15.24 is percolation-safe** — the 5 nm min-feature rule is
stricter than every rung up to 5 nm; t_perc = 5.2 costs +0.005 orders, the
pessimistic 12.1 costs +0.18.

**Falsifier (queue).** Fires on its "above" branch — every measured threshold
is above 0.7 nm, floor shifts worse by +0.05…+0.85 orders. Recorded
distinction: the threshold constrains the FILM t, not the GAP s; against the
correct axis (t\* = 0.5201 nm) it fires harder (1.9×–23×), and s = 0.7 nm is
untouched by this report.

**Trap avoided.** The brief's literal reading — "the gap where Ir reaches the
percolation thickness", i.e. solve t\*(s) = t_perc — is a strictly *dominated*
design point (s_perc = 1.47 … 36.93 nm; 0.9–5.4 orders worse than staying at
0.7 nm). Computed and reported, but explicitly not quoted as a floor: t\* is a
soft optimum, s is not.

F1–F4 clean. Static T = 0 Casimir, no QI claim; every constrained number is
SMALLER in |E| than the record, so this can only move the floor away from any
bound (no F3 exposure).

Report `data/research/agent_reports/literature_miner/2026-08-26-ir-percolation-crosscheck.md`;
artifact `data/artifacts/q31/ir_percolation_floor.json`.
`diary/_index.md` dirty/owned elsewhere — not indexed.
