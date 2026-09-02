---
tags: [t1, t2, casimir, iridium, alloys, demand-side, quantum-inequality, verify-briefs, q-107]
type: diary
status: active
date: 2026-09-02
---

# 2026-09-02 — Q-107 demand-side material screen: falsified by a theorem and a 2-second table

Q-107 arrived as an @nullbreak-physicist dispatch: screen W, Re, dilute-doped
Ir and ≥9 e⁻/atom alloys for an ε(iξ) shape that "preferentially enhances
ρ/p_∥ matching at the dominant T2 frequencies (1–40 eV)", derive each
candidate's "demand-side QI compliance margin gain vs Ir", subtract the
Casimir supply penalty, and report the net. Falsifier: net ≤ 0.5 orders for
all candidates.

**Verify-briefs first.** The demand side of the ledger — the T2 triple
(ρ_req, τ, Δ) in `docs/qi-analysis.md` §3 and the Ford–Roman ceiling
A/τ⁴ — has no material argument at all. A material enters exactly once,
through the Lifshitz supply integral. So the "demand-side gain vs Ir" is
identically zero for every material and the brief reduces to "does anything
beat Ir on supply", which Q-2 (08-06), Q-81, Q-99 and Q-101 already answered
NO. The "1–40 eV band where the soliton stresses peak" is the *supply*
band (83.00 % of the 0.7 nm floor from 1–35 eV, median 7.58 eV, Q-103)
mislabelled as a property of the metric; the metric's own frequency scale is
ħ/τ₀ ≈ 5e-8 eV, nine orders lower. Ruled in-session (judgment-call
precedent), no Opus spent.

**Priced anyway** so the net has a number:
`scripts/t1_q107_demand_material_screen.py` (39/39 gates, ~2 s). Part A
evaluates ρ_QI(τ₀) for both on-disk T2 families with every candidate's
ε(iξ) passed in and shows the spread is exactly 0.0 (70.38 / 73.36 orders
violation, 33.18 / 32.18 above u*, matching qi-analysis §3 and Q-77; Q-104's
9.291909e-31 reproduced to 5e-5). Part B: local Lifshitz at 0.7 and 5 nm on
the frozen quadrature for W, Pt, Rh (08-06 spines, 5 nm ratios reproduced
±0.001), corrected Au, Re/Os (like-for-like κ = 0.748/0.899 and f-sum
CEILING bounds, no wide-band optics on disk), Ir₀.₉{Re,Os,W}₀.₁ VCA,
Ir₀.₅Pt₀.₅, Ir₀.₅Au₀.₅, Ir/Pt/Rh ternary, the pointwise-max envelope of all
screened spines, and PEC. Every measured or like-for-like row is ≤ 0 (best
Ir₀.₅Au₀.₅ +0.0002 — Au and Ir are degenerate at 0.7 nm to 0.4 %); envelope
+0.022; the only rows with a visible plus sign put a dopant at its undamped
free-gas ceiling, which overstates Ir itself by +0.1266 (Q-101 §1.4,
reproduced as the calibration row) — max physical net +0.104 (Os CEILING),
calibrated −0.022. PEC = +1.66 (×45.49, roadmap §7.1). **Falsifier holds;
hypothesis falsified.** Fifth NEGATIVE on the Ir supply axis.

Brief corrections written into the report §1: no demand-side frequency
band; ρ/p_∥ is a gap number (η(ξ→0) = 2, Q-103), not a material one;
per-atom valence ≥ 9 is the wrong criterion (Pt 10 and Au 11 both lose to
Ir; the lever is n_val per volume, Q-101). Report
`data/research/agent_reports/theorist/2026-09-03-q107-demand-material-screen.md`,
artifact `data/artifacts/q107/`. 12.6356 / ±0.1411 / 15.24 / u* untouched;
F1–F4 clean, no F3.
