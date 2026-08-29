# 2026-08-29 — Q-70: oxide/nitride passivation layers on Ir (gate FIRES)

**Task**: Q-70 — literature audit (2015–2026) for ε(iξ)/Casimir data on
oxide coatings (IrO₂, Al₂O₃, HfO₂, TiO₂) on metals + Ir nitrides, then
price a 1–3 nm passivation coat on the record cell's Ir films at
s = 0.7 nm. Pre-registered gate: FIRES on < +0.05 orders vs bare Ir.

**Verdict: GATE FIRES, with the expected negative sign.** Best in-range
arm IrO₂ 1 nm = **−0.49 orders**; the 1–3 nm family spans −0.49…−1.19.
Model-free ceiling (coat of Ir itself, the sup over every passive coat
with ε ≤ ε_Ir pointwise — pin P7): **−0.28 orders at 1 nm** — the whole
coating family is closed by t\*-optimality, not by any one ε model.
Two negative channels decomposed: reflectivity softening (Al₂O₃ halves
the same-gap energy) and period dilution (dominant; 2 t_ox against a
1.22 nm cell). Complement of Q-57: oxide *in* the film was closed there,
oxide *on* the film is closed here. 12.636 / 15.24 untouched.

**Lit audit**: no Casimir study of a dielectric passivation coat on a
metal at sub-10 nm gaps exists (arXiv + OpenAlex boolean batteries, green
controls all non-zero). IrO₂'s only ε(iξ)-usable dataset remains Kim
cond-mat/0607027 (already in repo via Q-57); 2015+ adds only vis-range SE
on electrocatalytic IrOx. HfO₂ has real-axis n,k only — ε(iξ) constructed
with brackets (not load-bearing, ceiling carries the verdict). **Ir–N: no
data and no material** — all hits are molecular Ir≡N or IrN₂ high-pressure
(~47 GPa) work; excluded by the stability rider.

**Machinery**: `lifshitz_twosided_gap` (record-path multilayer TMM, the
family under `foundry/tests/test_multilayer.py`) with the coat ε(iξ)
entering directly — no mixing rule. 18 pins PASS: record reproduced to
1.8e-8; transparent-coat == bare @ s+2t_ox; ε_Ir-coat == thicker film
**exact to 0.0e0**; N-P statics reproduce ε₀/n²; Kim bookkeeping; ε
ordering vs Ir. Direction audit: 19/19 arms u ≤ u0 (F3 clean).

**Tooling incidents**: OpenAlex IP-blocked this box mid-battery and
stayed blocked through 75 s / 300 s / 900 s staged cooldowns (with and
without the mailto pool); the last 7 rows were filled from Semantic
Scholar bulk search with its own green control
(`data/artifacts/q70/s2_fallback_queries.json`). Treat OpenAlex 429s as
hour-scale — switch source instead of waiting. The arXiv battery also
collected 429 backoffs partly because I curl'd export.arxiv.org directly
mid-battery for an unrelated lookup — don't touch an API from the same
box while a battery is running on it.

**Files**: `scripts/t1_q70_oxide_passivation.py`,
`scripts/q70_lit_{arxiv,openalex}.py`, `data/artifacts/q70/`,
report `data/research/agent_reports/theorist/2026-08-29-q70-oxide-passivation.md`.
