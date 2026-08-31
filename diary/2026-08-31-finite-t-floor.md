---
tags: [diary, t1, casimir, lifshitz, iridium, finite-temperature, transport, wiedemann-franz]
date: 2026-08-31
---

# 2026-08-31 — the finite-T Ir floor, with γ(T) taken from transport data instead of a knob

CPU-only, no Docker, ~1 h wall (40 min of it the 4 K Matsubara sums).

**Why this existed at all.** Two frozen reports already touched temperature
and each priced exactly half of it. 2026-08-26 swept the Matsubara spacing
ξ₁(T) with ε held at the audit γ; Q-68 (2026-08-29) swept ε via a free
RRR knob at T = 0. Nobody had put γ(T) and ξ₁(T) in the same run, and
nobody had asked what a *published* Ir transport measurement says γ(T)
actually is. That is the whole delta.

**The result is a bound, and a boring one, which is the point.** Over
4–300 K, over sputtered-film to RRR = 1000 single crystal, |E_flat,Ir|
moves at most +1.65e-3 orders at 0.7 nm. The u\* floor of record goes from
12.63560 to 12.63395 orders below 700 kg/m³ in the most generous corner.
That is 83× under the ε-source band we already carry.

**The finding I did not expect to be the headline.** The audit-grade
optical γ = 3.39944e14 rad/s implies ρ = 20.67 μΩ·cm — 3.97× bulk Ir. My
first instinct was "the fit is wrong". It isn't. Jog & Gall (JAP 130,
115103 (2021)) give λ_eff = 7.4 nm for Ir, so their own Fuchs–Sondheimer
parameters put a *5 nm epitaxial* layer at 8.1 μΩ·cm before you add grain
boundaries (their Δρ_gb = 0.86 μΩ·cm) or roughness. The audit ε was built
on evaporated and sputtered films; it is film-like because the data are
film data. For a T1 stack whose plates are 0.5–5 nm that is the *right*
model, not an error — and it means the interesting physics is Matthiessen,
not cryogenics: 15.5 of the 20.7 μΩ·cm is residual, so cooling to 4 K
removes only the phonon quarter and γ falls 26 %, not 1000×. The
"RRR = 1000 at 4 K" row that a naive reading would quote is a
counterfactual about a bulk crystal, not about a 2-atomic-layer plate.

**Two free cross-checks fell out, and both landed on the digit.** The
audit-γ rows reproduce 2026-08-26's thermal ratios exactly (1.000002739 vs
1.0000028 at 0.7 nm; 0.999988959 vs 0.9999886 at 5 nm) *including* the sign
flip between 2.5 and 3 nm, which is a diagnostic of the n = 0 Drude TE
turn-on and would not have survived a mishandled n = 0 term. And the γ = 0
row reproduces Q-68's +1.6488e-3 / +2.2241e-3 orders. The two scripts share
only `lifshitz_ref`, not the γ model, so I promoted that to a hard gate
(P6). Cheap regression insurance for free.

**Where I had to be honest rather than complete.** The brief asked for
tabulated κ(T) at 4 / 77 / 300 K. κ(300 K) = 147 W/(m·K) is easy (CRC,
corroborated twice). κ(4 K) and κ(77 K) are not: Ho–Powell–Liley, Touloukian
TPRC Vol. 1 and White & Woods all 403'd from this box. Rather than invent
numbers with a citation attached, I ran the chain in the equivalent
direction — anchor on ρ(T), report κ(T) as the WF *output* — and said so in
§2.2 with the failed sources named. WF at fixed Lorenz number is one-to-one,
so nothing is lost, and it dodges the 77 K Lorenz-ratio problem (L/L₀ is
0.6–0.9 there for transition metals, and converting a κ table with L₀ would
have overestimated γ(77 K) by up to 40 %). The 300 K row *is* run both ways
and they agree at L/L₀ = 1.044 — a real validation of the briefed path, and
the only place I could get one.

**One brief artifact avoided.** The "ξ_c ≈ 141 eV" premise that Q-80/Q-81/Q-82
kept having to correct is c/2s, the exponential *cutoff*, not the weight
centroid; the frozen band-weighted median is 7.58 eV. I re-derived the
mechanism at 7.58 eV instead: γ/ξ = 2.95e-2 there, but δε/ε = +6.11e-3 and
δr²/r² = +5.60e-3, which integrates to the 0.38 % ceiling. Consistent chain,
and it does not smuggle the artifact back in.

**Direction unchanged.** Cryogenics is cost-only for T1, now on transport
data rather than an assumed RRR. Worse than neutral, actually: the lever
*grows* with gap (2.22e-3 at 5 nm vs 1.65e-3 at 0.7 nm), so the direction T1
is pushing — smaller s — is the direction that makes cooling matter less.
And the axis is nearly symmetric and small either way: a 2× dirtier film
costs about what perfect purity at 0 K gains.

F1–F4 clean. No frozen invariant touched. Report
`data/research/agent_reports/theorist/2026-08-31-finite-t-floor.md`.
