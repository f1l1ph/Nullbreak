---
tags: [theorist, roadmap, levers, casimir, qi, t1, t2, vc]
type: agent-report
date: 2026-08-26
run_date: 2026-08-19
task: VC COMMAND 1 (data/vc/commands/2026-08-19-roadmap.md) — ranked lever
      roadmap for the orders remaining between the certified static-Casimir
      floor and the 700 kg/m³ ship target
inputs: N2 (2026-08-06-volumetric-stack.md), N3 (nonlocal-floor.md),
        N3b (tunneling-floor.md), N4 (three-body.md), N5
        (driven-redistribution.md), N6 (coherence-budget.md), N8
        (floor-volumetric.md), 2026-08-05-new-physics.md,
        2026-08-03-mu-neq1.md, docs/qi-analysis.md,
        docs/s1-modified-gravity.md, docs/s1-eibi-ncc.md,
        docs/t1-lateral-contrast-design.md, STATE.md
compute: CPU-only, no Docker, no solver runs. All new numbers are closed-form
         arithmetic reproduced in §10.
status: delivered — coordinator merges; no frozen doc edited
---

# Lever roadmap — what is left between the certified Casimir floor and the ship

**Evidence tags used throughout.**
`[N#]` = number of record from a logged N-series run + artifact (traceable).
`[calc]` = closed-form arithmetic done in this report; formula and one-line
reproduction in §10; not a solver run, not a number of record.
`[lit]` = published literature.
`[est]` = order-of-magnitude estimate for prioritization only.

---

## §0 Verdict in one table

The honest answer to the VC's question — *"where do the other ~12.6 orders
come from?"* — is: **on the supply side, they do not.** No lever on this list
closes more than **~0.4 orders** of certified headroom beyond N8's floor, and
the theorem-permitted ceiling above that floor (perfect-mirror limit at the
same gap) is **~1.9 orders**, reachable only by a material with ~24× solid
electron density. The remaining ~10.7–12.2 orders have **no identified
mechanism**.

| # | lever | viable? | upside (orders) | verdict |
|---|---|---|---|---|
| **1** | Demand-side alignment (T2 sampling + full T_μν) — *the only unrun item* | unknown | 0 on supply; **the only axis with orders-scale room at all** | **PURSUE** (single priority) |
| **2** | Sub-0.7 nm gap + reflection-plane metrology | yes, bounded | +0.4 [calc], uncertified; ±0.4 systematic tightening | **PURSUE (bounded)** |
| **3** | Materials beyond Ir | yes, tiny | ≤0.1 realistic [N1/Q-2]; ×45.5 theorem cap unreachable [calc] | **CLOSE as a lever, keep as literature watch** |
| **4** | Metamaterial bulk stacks (vertical / lateral / μ≠1) | **no — closed by theorem** | ≤0.03–0.11 [T1-28, lateral, μ≠1] | **CLOSE** |
| **5** | Nonlocal / resonant / many-body | **no — sign is against us** | ≤0 (nonlocality is a −0.4…−2.6 % *penalty*) [N3/N8] | **CLOSE** |
| **6** | Driven / dynamic Casimir (DCE, Floquet, modulated boundaries) | structurally yes, **magnitude no** | ≈0; **−34.7 orders vs static at transport durations** [calc] | **CLOSE** |
| **7** | Vacuum-engineered states (squeezed, prepared, gain, thermal) | **no — closed by theorem** | 0 | **CLOSE** |
| **8** | Exotic / unknown physics | unknown | unbounded but **unidentified** | **OPEN, UNFINANCED** |

**The single sentence for M-04** (deadline 2026-09-30, "≥1 candidate mechanism
with ≥1 order of certified headroom beyond the 0.7 nm floor, OR an explicit
proof the static wall holds"): *this report is the second branch.* No
mechanism with ≥1 order of certified headroom exists on the supply side; the
static wall holds to within the perfect-mirror limit, and the only doors left
are dynamic (quantified and closed below, adversely) or exotic (unidentified).

---

## §1 The arithmetic of record, and what the numbers actually anchor to

### 1.1 Supply

| point | u (J/m³) | ρ (kg/m³) | orders below 700 kg/m³ | source |
|---|---|---|---|---|
| buildable Ir/vac stack, s = t = 5 nm | 3.615e4 | 4.02e-13 | **15.24** | [N8] |
| litho roadmap, s = 2.5 nm, t\* = 1.63 nm | 3.312e5 | 3.69e-12 | 14.28 | [N8] |
| **certified physics floor, s = 0.7 nm, t\* = 0.52 nm** | **1.456e7** | **1.62e-10** | **12.64** | [N8] |
| floor, worst-on-worst systematics | 6.3e6 – 4.4e7 | 7.0e-11 – 4.9e-10 | 13.00 – 12.15 | [N8] |

Target: 700 kg/m³ = **6.291e19 J/m³** [calc]. The band on the floor is
dominated not by any material uncertainty but by the ±0.1 nm/surface
reflection-plane convention (−54 %/+142 % at 0.7 nm = **±0.4 orders**) [N8
§7.2].

### 1.2 Three caveats that must travel with any "12.64 orders" quote

1. **It is a component, not a net.** The same stack carries iridium at
   ρ_Ir = 2.256e4 kg/m³ × fill 0.426: its *positive* plate rest-mass density
   exceeds |ρ\*| by **13.8 orders** [N8 §8.2]. Closing 12.6 orders in the
   Casimir component would still not produce a net-negative-energy region.
   Any roadmap that stops at "|ρ_Casimir| vs 700 kg/m³" is understating the
   problem by more than the problem it is stating.
2. **The 0.7 nm point is not buildable.** It is a physics floor set by Ir
   granularity (0.7 nm = 2.58 Ir atomic diameters) and adhesion
   (2γ_Ir ≈ 5.2–6.2 J/m², jump-to-contact *worse* than Au) [N8 §6, §7.4].
   The buildable number stays **15.24** orders. The 2.6 orders between them
   are a fab programme (M-06/M-07), not a physics result.
3. **It leans on bulk ε for a 2.35-monolayer film.** Direction is
   unambiguous (real ultrathin-film ε is weaker), so **(b) and (c) are upper
   bounds** on that axis [N8 §7.5].

### 1.3 Demand — and where "30 orders" actually comes from

The 700 kg/m³ anchor is a class-level ship target (Filip ruling 2026-08-19:
15 orders = ship, 30 = portal). The repo's *own computed* metric-side demand
is far larger: the `lentz_smoothed` champion needs
|T00| = 2.2105e40 J/m³ at its wall [docs/qi-analysis.md §3.1], i.e.
2.46e23 kg/m³ — **20.5 orders above the 700 kg/m³ anchor** [calc], and
**33.2 orders above N8's certified floor** [calc]. That is the traceable
origin of the project's "~30 orders" portal figure, and it closes N8's
bookkeeping flag from the demand side rather than the supply side: 15 orders
is supply-vs-ship-anchor; ~33 orders is supply-vs-computed-metric-demand.

**Both walls are real and they are different walls.** Do not let the 12.64
number be relayed as "12.6 orders from a ship."

---

## §2 The Ford–Roman wall, quantified — the load-bearing new arithmetic

Everything time-dependent on this list is governed by one inequality
(4-D massless scalar, Lorentzian sampling, Ford & Roman 1995; the coefficient
is the one already used in `docs/qi-analysis.md`):

```
rho_sampled(tau)  >=  -3 hbar / (32 pi^2 c^3 tau^4)   ==  -A / tau^4
A = 3.718e-62  J s^4 / m^3
```

Three numbers follow, and they decide levers 1 and 6 [all calc]:

| question | answer |
|---|---|
| For how long may a QI-legal state hold ρ = −700 kg/m³ (−6.29e19 J/m³)? | **τ ≤ 4.93e-21 s** (cτ = 1.48 pm — sub-atomic) |
| What density is QI-legal at a transport-relevant duration τ = 1 m/c = 3.34e-9 s? | **3.00e-28 J/m³ = 3.3e-45 kg/m³ → 47.3 orders below target** |
| Does the *static* Casimir configuration sit near the same scale? | Yes: PEC at 0.7 nm gives ρ = 1.80e9 J/m³ vs the QI ceiling at τ = s/c of 1.25e9 J/m³ — **×1.44**. At 5 nm the same comparison is −6.9e5 vs −4.8e5 [2026-08-05 §0]. The coincidence holds across the whole floor ladder. |

**Reading, and it is the most important structural fact in this document.**
The static Casimir slab *already sits at the free-field quantum-inequality
scale for its own light-crossing time.* There is no unclaimed factor sitting
inside "make it dynamic": QIs are not a constraint the static programme has
been dodging and dynamics could exploit — they are a ceiling the static
programme is already pressed against, and which *falls as τ⁻⁴* the moment you
ask for a mission-relevant duration.

Consequence, stated as bluntly as it deserves: **at transport durations the
QI ceiling is 47.3 orders below the target, versus the static configuration's
12.6. Going dynamic is not a lever worth ~0 orders; it is a penalty worth
~34.7 orders.** Static Casimir is exempt only because it is a ground state
(nothing radiates out of it, and the QI constrains the *difference* from that
background) — which is precisely why it has always been the exotic-matter
workhorse.

Two riders, both honest:
* **Sharp-time spatial averages are genuinely not QI-bounded in 4-D**
  (Ford, Helfer & Roman, PRD 66, 124012 (2002)) — the one formally open door.
  §6.4 prices it.
* **Quantum interest** (Ford & Roman, PRD 60, 104018 (1999)): a negative pulse
  must be repaid, with interest, within a bounded delay. Pulsed schemes cannot
  be netted out over a cycle.
* On the demand side the same inequality bites harder: the repo's two T2
  optima are QI-forbidden by **68–75 orders**, and a QI-compliant warp wall is
  **Planck-scale** (Δ_max = v√(3/π)·ℓ_P ≈ 0.098 ℓ_P at v = 0.1c)
  [docs/qi-analysis.md §3–4].

---

## §3 Lever 1 — Driven / dynamic Casimir (DCE, Floquet vacuum, modulated boundaries)

**(a) Viable?** *Structurally yes, quantitatively no, and now also
temporally no.*

* The FHR redistribution loophole is **real and was computed here first**: a
  driven cavity's Floquet vacuum holds period-averaged local ρ below the
  static Casimir baseline, indefinitely if lossless, in a region with no
  material present [N5 §0.2, §4.1]. Best measured dip −6.8e-4 ħc/L² = **0.5 %
  of the static baseline**.
* **Magnitude verdict (controlling result: N5 §4.2).** The dressing is
  O(δ₀²) with prefactor ~1/120; inserting the *same material statically* is
  O(δ) and **600–2400× deeper**. Modulating a material is ~3 orders worse
  than placing it.
* **Duration verdict (controlling result: N6 §0).** `ρ̄(t) = ρ_ss + (ρ_F −
  ρ_ss)e^(−κt)` ⇒ `t_hold = ln(1+r)/κ`, `r = |ρ_F|/ρ_ss`. At N5's geometry
  r = 0.0107, so the dip survives **1.07 % of the coherence time**, verified
  over four decades of Q to ≤1 drive period. At a nm gap (ω₁ = 9.4e16 rad/s,
  optimistic UV Q ~ 10): **t_hold ~ 1e-18 s** [N6 §7].
* **Squeezing/state optimization on top of the drive is closed by theorem**
  (N5 T2, and see §7.1 below for the upgrade from "Gaussian optimum" to
  "global optimum").
* **The QI cap (§2), applied.** A realizable drive has ω_d ≤ optical, so
  τ_d ≥ 1.6e-16 s ≈ 10 τ_gap at 5 nm; the sustained driven surplus is
  suppressed by (τ_gap/τ_d)⁴ ≈ 1e-4 → **≲50 J/m³ on top of −4e4 J/m³**
  [2026-08-05 §N5]. A microwave drive — the only regime where DCE has been
  demonstrated (Wilson et al., Nature 479, 376 (2011)) [lit] — is
  ~1e-24-suppressed.

**(b) Testable?** Yes, and it already was: N5 (11 tests, artifacts
`data/artifacts/n5/`) and N6 (18 tests, `data/artifacts/n6/`). The residual
open items — Floquet–Lindblad dissipator, finite-T bath, 3+1D skirt scaling
[N5 §8, N6 §9] — all move the verdict the *wrong* way (a thermal bath lowers
r like 1/(1+2n̄)) or are structural-only. There is no experiment or
computation on this project's budget that can reverse the magnitude verdict,
because the magnitude verdict is a ratio of O(δ₀²) to O(δ).

**(c) Cost.** Zero to close (already spent, ~2 sessions). ~1 session each for
the residuals, not recommended.

**(d) Upside.** **≈ 0 orders**, and *negative* at mission-relevant durations:
−34.7 orders relative to static (§2). Hard cap on the sustained driven
surplus at 5 nm: +50 J/m³ on −4e4 J/m³ = **+0.0005 orders** [2026-08-05 §N5,
est].

**Verdict: CLOSE.** Closed on magnitude by N5 §4.2, on duration by N6 §0, on
state-space by N5 T1/T2, and on scaling by the τ⁻⁴ arithmetic of §2. The
class stays scientifically interesting (the FHR loophole computation is
publishable) and is worth exactly nothing to T1.

---

## §4 Lever 2 — Metamaterial bulk stacks (vertical, lateral, μ≠1)

**(a) Viable? No. This is the most thoroughly closed area in the repo,** by
four independent arguments:

| sub-lever | closing result | cap |
|---|---|---|
| Vertical multilayers (arbitrary N, any schedule) | T1-28 arbitrary-N flat-stack TMM: **the supremum over all layer schedules is bulk Au itself** | ×1 |
| Lateral in-plane patterning | 2026-08-05 lateral closure, three independent ways: the envelope corollary is **arrangement-agnostic** (Step-2 domination χ_Ω ≤ χ_env·1_H is pointwise in space); both physical limits *dilute*; the buildability pincer (EMT needs Λ ≤ d/100 = 0.05–0.5 nm vs the 5 nm feature floor) | ×1.30 at 5 nm (full stale palette); **×1.068 for {Au,Ir}** |
| μ ≠ 1 metamaterials | 2026-08-03: the G-CA void needs *intrinsically* magnetic **constituents**; a metamaterial built from nonmagnetic ones is microscopically μ = 1 and stays bounded. §3 envelope corollary independently reviewed | closed |
| Interior bodies / N-body stacks | N4 §2 grouping argument: split at any vacuum plane; each gap obeys the envelope ceiling. **"Only remaining static void" was wrong and is corrected** | per-gap ceiling, tiled |
| Bianisotropic / chiral / topological media | 2026-08-05 §N8 (proposed, unrun): TI θ-terms are wrong-sign, O(αθ/π) ~ 1e-2, and their gaps (~0.3 eV) are absent at ξ_c = 19.7–141 eV | ≤1e-2, wrong sign |

**(b) Testable?** The only unclosed sliver is N4 §2b: a genuinely
interdigitated three-body 3-D topology where **no plane separates the material
into two half-space-confined groups**. It escapes the corollary's *premise*
(geometry, not three-body physics). It is also unmeshable by our SCUFF
pipeline — the same instrument-vs-window collision that closed lateral
contrast — and G-CA's own closest-approach accounting says nothing lives
there. Recorded, low priority, no test recommended.

**(c) Cost.** Zero (closed). The unclosed sliver would cost a solver we do not
have.

**(d) Upside.** **≤ ×1.068 = 0.03 orders** on the current best material;
≤ ×1.30 = 0.11 orders if the stale full-palette envelope is restored. Note
the envelope cap *shrinks* as the gap closes (×1.033 at 50 nm, ×1.30 at
5 nm on the stale palette; on corrected Au, Si/SiO₂ drop out of the envelope
entirely) — so at the 0.7 nm floor this lever is worth less than its own
systematic.

**Verdict: CLOSE.** Consolidation of already-closed verdicts; nothing new is
owed.

---

## §5 Lever 3 — Nonlocal / resonant / many-body enhancements

**(a) Viable? No — and for nonlocality the sign is against us.**

* **Nonlocal response.** N3 established that the SRM/hydrodynamic correction
  is exactly a **rigid reflection-plane recession** — for Drude Au +0.064
  nm/surface, for audit-grade Ir **+0.0031–0.0037 nm/surface** (17–20×
  smaller, because Ir's interband background screens the longitudinal
  plasmon) [N3, N8 §5]. A recession always *reduces* |E|: the charge on u is
  −0.39 % at 5 nm and −2.6 % at 0.7 nm. **The more realistic the ε, the
  smaller the effect** — this channel is converging to zero, not opening.
  Nonlocality also does *not* set the floor: its saturation knee is at the
  screening length β/ω_p = 0.079 nm, two orders below the granularity floor.
* **Resonant geometries / shape.** Closed by the G-CA theorem (Kenneth &
  Klich, PRB 78, 014103 (2008), Lemma B.1 + Weyl monotonicity over the RGEJK
  master formula): **no corrugation of any shape beats a flat plate of the
  same material moved in to the closest-approach distance**, asymptotically
  saturated (Emig 2003 Eq. 41), so the functional form cannot be improved.
  Measured: 166/166 rows pass the `--check` gate; the champion sits at 50.3 %
  of its ceiling, leaving ≤1.99× *from shape at fixed mean gap* — and that
  1.99× is an η artifact, not extra negative energy (raising d inflates η by
  weakening its own denominator).
* **Three-body / many-body non-additivity.** N4: superadditive in the
  queue's sense at all 216 grid points, but the mechanism is *transmission*
  and it is capped per-gap by the grouping argument. The irreducible
  three-body term is **screening-type (weakens binding)** for all metallic and
  Si interiors, up to +8.3 % of E_tot. The single place genuine three-body
  physics *helps* — a SiO₂ interior at g = 5 nm — is **≤0.11 % of E_tot**,
  ~80× below the reflection-plane systematic. A curiosity, not a lever.
  Cross-talk in the periodic stack likewise *adds* only 1.5–3.3 % [N8 §7.6].
* **Tunneling.** N3b/N8: not an enhancement, a suppression (−6.3 % at
  0.7 nm for Ir); its only role is to set a floor, and for Ir it does not
  even do that (granularity and adhesion do) [N8 §6].

**(b) Testable?** The genuinely valuable measurement in this area is not a
lever, it is a **systematic**: the ±0.1 nm reflection-plane band is
−54 %/+142 % at the floor = ±0.4 orders on the headline, and it dominates
everything else [N8 §7.2]. Replacing the rigid ±0.1 nm convention with
Feibelman d-parameters for Ir (literature + CPU, ~1 session) is the cheapest
credibility improvement available anywhere in T1. See §9, P2.

**(c) Cost.** ~1 session for the d-parameter tightening; 0 for the rest.

**(d) Upside.** **≤ 0 orders as a lever** (nonlocality is a penalty,
non-additivity is screening). Up to **+0.15 orders** as a *systematic
re-centering* if the plane band collapses upward — with equal probability of
−0.34 orders downward. Honest expected value: 0.

**Verdict: CLOSE as a lever; PURSUE the reflection-plane metrology as a
systematic (P2).**

---

## §6 Lever 4 — Vacuum-engineered states (squeezed, prepared, active/gain, thermal)

**(a) Viable? No — and the closure is by theorem, not by measurement.**

### 6.1 Prepared / squeezed states: closed, and now closed globally

N5's **Theorem T1**: in a static cavity, for *any* state, the infinite-time
average of the local excess density is Σ_n N_n w_n(x₀) with strictly positive
weights. **No prepared state — however squeezed — holds time-averaged local
density below the static baseline.** Transients repay within ~L/c (measured
at ~2/3 of the optimal Flanagan bound). N5's **Theorem T2**: for a driven
system the Floquet vacuum is the exact optimum *over Gaussian states*.

**Corollary (new here, [calc], and it costs nothing):** for a free field,
:T₀₀(x): is a quadratic form in the field operators, so ⟨:T₀₀:⟩ decomposes
into (i) a non-negative contribution from the first moments and (ii) a linear
functional of the covariance matrix V. Every V admissible under
V + iΩ/2 ⪰ 0 is realized by some Gaussian state, and every state — Gaussian
or not — must satisfy that same constraint. Therefore

> inf over **all** states of the (time-averaged) local energy density
> = inf over **Gaussian** states.

Time-averaging is linear and preserves the argument. So N5's T2 is not a
Gaussian-sector result: **"prepare a cleverer, non-Gaussian, highly
entangled state" is closed globally.** (Scope: free/quadratic dynamics, which
is exactly the N5/N6 setting.) This should be recorded as an upgrade to N5 T2
rather than a new claim.

### 6.2 Gain / active media

Recorded kill (2026-08-05): a gain medium invalidates the passivity
hypothesis of G-CA **and** the equilibrium free-energy framework the energy
statement lives in. The "Casimir energy" of an active medium is not a
ground-state energy; it is pumped. **F1 sits directly behind that door** —
any scheme whose output is "net energy out of the vacuum" is rejected, not
computed. N5 is the disciplined version of this idea and it closed negative.

### 6.3 Thermal / non-equilibrium

Dead at nm gaps by seven hundred orders of Boltzmann suppression: at 5 nm
ξ_c = 19.7 eV vs k_BT = 0.026 eV → e^(−760); at the 0.7 nm floor
ξ_c = **140.9 eV** [calc], deader still. Non-equilibrium Casimir physics
(Antezza–Pitaevskii–Stringari) is real, lives at μm gaps, and adds
*positive*-energy thermal photons. One finite-T Lifshitz run would pin the
<1e-6 correction if anyone ever wants it on file [2026-08-05, est].
**Critical Casimir forces** (Fisher–de Gennes, binary-liquid near T_c) deserve
a one-line disposal since they are frequently mistaken for a lever: their
scale is k_BT/ξ³ ≈ 4.1e3 J/m³ at ξ = 10 nm [calc] — comparable to the QED
Casimir number — but it is a *classical fluid free energy*, not a vacuum
energy deficit, and the fluid's own rest mass (~1e3 kg/m³, positive)
dominates T₀₀ by ~16 orders. Wrong quantity entirely.

**(b) Testable?** Nothing to test; the closures are analytic.
**(c) Cost.** Zero.
**(d) Upside.** **0 orders.**

**Verdict: CLOSE.**

### 6.4 The one formally open door, priced

FHR 2002 (PRD 66, 124012): **no lower bound exists on the energy density
averaged over a spatial region at one instant in 4-D.** So "arbitrarily deep,
arbitrarily brief" is not forbidden. §2 prices exactly what that permits:
ρ = −700 kg/m³ is QI-legal for **τ ≤ 4.93e-21 s**, whose light-crossing
distance is **1.48 pm** — smaller than an atom — and the pulse must be repaid
with quantum interest within a bounded delay. To be useful, a transport event
would need the exotic region to persist over its own worldtube (≳ ns for a
metre-scale pocket), where the QI ceiling is 47.3 orders below target.
**Formally open, physically unusable at any scale the mission cares about.**
Recorded so nobody reopens it from the wrong side.

---

## §7 Lever 5 — Exotic / unknown physics

### 7.1 New materials beyond the palette

The figure of merit is exactly ε(iξ) at ξ_c = c/2s — polarizable electron
density with binding ≲ ħξ_c. The Q-2 screen ran nine candidates through the
Task-A KK pipeline: **Ir wins** at 5–25 nm (×1.044 over corrected Au), Al
above ~30 nm; W −7 %, Rh −6 %, Pt −12 %, Be −23 %, TiN −25 %, diamond −35 %.
Ir was then promoted to audit grade (two independent spines, Drude+4-osc fit,
max err 0.48 %).

**The ceiling, and the reason it is a wall** [calc]:

| gap s | ξ_c | |E_flat,Ir| / |E_PEC| | headroom to PEC |
|---|---|---|---|---|
| 5.0 nm | 19.7 eV | 0.1191 | ×8.4 |
| 1.0 nm | 98.7 eV | 0.0307 | ×32.6 |
| **0.7 nm** | **140.9 eV** | **0.0220** (0.0210 with tunneling) | **×45.5** |

**The material lever and the gap lever anti-correlate.** As s falls, ξ_c
rises and every real material becomes *more transparent*; the best material we
have goes from 11.9 % of a perfect mirror at 5 nm to 2.2 % at the floor. (N8's
×403 is already net of this.) Saturating the PEC limit at 0.7 nm would be
worth ×45.5 per area / ×71 volumetrically = **1.85 orders** — the single
largest theorem-permitted number on this entire board — and it requires
ε(iξ) → ∞ at 141 eV, i.e. an effective plasma frequency ≫141 eV, i.e.
**n_e ≳ 1.44e31 m⁻³ = 24× solid-state electron density** [calc]. Real solids
top out around ω_p ~ 35 eV (n_e ≈ 1.5× the 6e29 m⁻³ reference), and deeper
electrons are bound at keV where they cannot respond. **This is closed by
atomic physics, not by a lack of imagination.**

**Realistic upside: ≤ tens of percent = ≤0.1 orders** [N1 verdict, confirmed
by Q-2's spread]. **Testable:** yes, ~1 day/material on CPU via
`t1_kk_core.py` + Henke files. **Cost:** trivial. **Worth doing?** Only
opportunistically — see the literature watch (P3): the one measurement that
would tighten our band is a **modern bulk-density Ir ε₂ over 10–25 eV**,
which does not exist anywhere [Ir audit].

### 7.2 Non-Casimir negative-energy sources

| source | status |
|---|---|
| Squeezed light / optical parametric | same class as §6, QI-bounded, τ⁻⁴ |
| Moving mirrors / Hawking–Unruh | radiative, transient, QI-bounded; no sustained density |
| Cosmological constant | ρ_Λ ~ 1e-9 J/m³ and it is a negative *pressure*, not a negative energy density; not engineerable (F1 adjacent) |
| False-vacuum / Boulware-type states | require horizons or metastable field sectors; no laboratory preparation exists |
| Topological insulators / θ-terms | Grushin & Cortijo, PRL 106, 020403 (2011): repulsion-side (wrong sign), O(αθ/π) ~ 1e-2, and gaps ~0.3 eV ≪ ξ_c |

None is an engineerable laboratory source. And **topological censorship**
(Friedman, Schleich & Witt 1993; Olum 1998) removes the escape route from the
demand side: wormholes and FTL *require* NEC violation; no topology trick
deletes the requirement.

### 7.3 Modified gravity — a demand-side lever, already closed

The VC's list includes modified gravity. It is not a supply lever: it changes
the field equations, hence the T_μν a given metric demands. The repo swept it:
`docs/s1-modified-gravity.md` — **no candidate survives both tests** (theory
observationally alive AND the total stress-energy not merely relabeled). The
one structurally plausible survivor (EiBI's NCC≠NEC split) was priced in
`docs/s1-eibi-ncc.md`: at the current best bound (Delhom, Olmo & Ronco, PLB
780 (2018) 294, from LEP Bhabha scattering, κ ≲ 6.7e-13 m⁵ kg⁻¹ s⁻²) the
fractional relief is **4.2e-43 at lab Casimir densities**. O(1) relief needs
T ≳ 2.4e46 J/m³. Closed.

### 7.4 Unknown unknowns — the honest entry

The certified wall is a supremum over an explicitly stated class: **static,
T = 0, passive, local, μ = 1, linear**, built from a palette whose best member
is now Ir, at a gap bounded below by granularity/adhesion. Anything that
closes ~12 orders must break one of exactly four hypotheses:

1. **Passivity** → gain media → not a ground state → **F1 wall**.
2. **Staticity** → dynamics → **QI wall, quantified in §2 at −34.7 orders**.
3. **Linearity / locality of the medium** → no known material; the nonlocal
   channel we *can* compute has the wrong sign and is shrinking (§5).
4. **The demand side** (Einstein's equations, or what the metric actually
   needs) → **the only door with orders-scale room** → §8.

I can name no fifth door. That is not a claim that none exists; it is a claim
that after the N-series none is *identified*, and that a roadmap which
promises orders from an unidentified door is marketing. **Prior, stated
explicitly for the record:** I would put low single-digit percent on a
supply-side mechanism worth ≥1 order emerging from doors 1–3 within a year,
and I would not fund against it.

**Verdict: OPEN, UNFINANCED.** Recommended posture: a cheap standing
literature watch (P3), not a workstream.

---

## §8 Lever the roadmap actually recommends — demand-side alignment (the only unrun item)

This is the one entry on the board that has never been computed, is cheap, and
can change the *mission arithmetic* rather than a prefactor. It is the merger
of two proposed-but-unrun items: **N7** (T1 optimizes ⟨T₀₀⟩, but T2 metrics
buy NEC-violating *combinations* ρ + p_i) and the **original N6** (what
sampling does the T2 demand curve actually correspond to?).

**(a) Viable?** Unknown, which is exactly why it is worth one session. Two
concrete open questions:

1. **Component mismatch.** The Casimir slab is strongly anisotropic — for PEC
   plates the stress tensor is diag(ρ, p_∥, p_∥, p_z) with p_z = 3ρ. **No repo
   document has ever written down the champion's or the stack's p_z and
   p_∥** — only their energy. T2 families starve for specific components. If
   Casimir supplies the component T2 needs *worst*, that is a mission-level
   negative worth knowing loudly; if it supplies the one T2 needs *most*, the
   effective gap shrinks by whatever the component ratio is (a factor, not
   orders — but it is a factor nobody has measured).
2. **Sampling mismatch.** Einstein's equations are instantaneous; QIs
   constrain worldline averages. If a T2 pocket needs its exotic component
   only within a thin worldtube for a bounded lab-frame time, the operative
   constraint is the QI along that tube's generators — a different, and
   possibly far weaker, constraint than "hold −ρ statically forever." §2 says
   what the τ⁻⁴ scaling costs; the demand curve says what τ is actually
   needed. Nobody has plotted the two together for the *positive-energy
   soliton* families (Lentz 2021; Bobrick & Martire 2021), only for the
   Alcubierre/Lentz-smoothed optima (which came back 68–75 orders forbidden).

**(b) Testable?** Yes, CPU-only, no Docker, no new solver:
* **Test 1 (~1 session).** Full T_μν table for the flat Ir pair and the N8
  stack: ρ, p_∥, p_z at 5 / 2.5 / 1 / 0.7 nm. The Lifshitz *pressure* is
  already computable in `lifshitz_ref`-class code and is better-converged than
  the energy. Deliverable: the anisotropy ratios and the NEC-combination
  ρ + p_i for the number of record.
* **Test 2 (~1 session).** Demand-vs-QI plot: for each T2 family in the repo
  (S1-B vdb_pocket, lentz_smoothed, gen_alcubierre, and the positive-energy
  soliton families) tabulate the demand triple (ρ_req, worldtube duration τ,
  wall thickness Δ) and place it against both (i) the Ford–Roman ceiling
  A/τ⁴ and (ii) the N8 supply floor. `docs/qi-analysis.md` already has the
  machinery for two of them.

**(c) Cost.** ~2 sessions, CPU-only. No container, no new dependency.

**(d) Upside, stated honestly.** **0 orders of supply.** What it can deliver
is (i) the answer to whether T1's product is even the right quantity, (ii) the
first demand-side number of record for the positive-energy branch, and (iii)
the decision input for VC COMMAND 3 (2026-09-02) and M-04 (2026-09-30). If
Test 2 shows every family's demand sitting ≥30 orders above the QI ceiling at
its own τ, then **dynamism buys nothing at the mission level and the static
number is the honest one** — which is a publishable, project-defining ruling
either way.

**Verdict: PURSUE — single priority.**

---

## §9 Ranked priority list

| rank | lever | verdict | next action / closing theorem |
|---|---|---|---|
| **P1** | **Demand-side alignment (N7 + original N6)** | **PURSUE** | Test 1: full T_μν (ρ, p_∥, p_z) for the Ir pair + N8 stack via Lifshitz pressure, ~1 session CPU. Test 2: demand-triple vs Ford–Roman ceiling vs N8 supply, all T2 families incl. positive-energy solitons, ~1 session CPU |
| **P2** | **Reflection-plane metrology + sub-0.7 nm bracket** | **PURSUE (bounded, ≤0.4 orders)** | Replace the rigid ±0.1 nm convention with Feibelman d-parameters for Ir (lit + CPU, ~1 session). This is ±0.4 orders on the *headline*, the largest single uncertainty in the number of record. Separately: M-03's 3-D SCUFF verification of the floor geometry (2026-09-15) |
| **P3** | **Standing literature watch** | **PURSUE (cheap)** | ~1 h/month: modern bulk-density Ir ε₂ over 10–25 eV (the one missing measurement); ε(iξ) of 2–4 ML metal films (the biggest un-modelled systematic at the floor, one-sided down); any QEI result that changes the τ⁻⁴ scaling; positive-energy-soliton literature |
| P4 | Driven / dynamic Casimir | **CLOSE** | N5 §4.2 (600–2400× weaker than static), N6 §0 (t_hold ~1e-18 s at nm gaps), §2 here (−34.7 orders at transport durations) |
| P5 | Metamaterial stacks (vertical / lateral / μ≠1 / N-body) | **CLOSE** | T1-28 (supremum = bulk); 2026-08-05 lateral closure (envelope corollary is arrangement-agnostic); 2026-08-03 μ≠1 (constituents, not effective medium); N4 §2 grouping argument |
| P6 | Nonlocal / resonant / many-body | **CLOSE** | N3 (recession ⇒ penalty, shrinking with realistic ε); G-CA theorem (Kenneth–Klich Lemma B.1 + Weyl); N4 §3 (screening-type, helpful term ≤0.11 %) |
| P7 | Vacuum-engineered states | **CLOSE** | N5 T1 (any state, static) + N5 T2 upgraded to global optimality by the covariance corollary §6.1; thermal e^(−760); gain = F1 |
| P8 | Exotic / unknown | **OPEN, UNFINANCED** | Four named doors (§7.4); none identified; PEC ceiling ×45.5 at the floor needs 24× solid electron density |

**Why P1 over P2.** P2 is worth at most ±0.4 orders and is a *systematic*, not
a lever — it changes our error bar, not the physics. P1 is worth 0 orders of
supply but is the only computation left that can change what the mission is
*asking for*. When the supply side is a measured wall, the next honest move is
to audit the demand.

**What would overturn this roadmap** (falsifiers, stated in advance):
* A published, reproducible material with ε(iξ) ≫ Ir above 100 eV — would
  need n_e ≳ 24× solid; would re-open §7.1 with up to 1.85 orders.
* A QEI construction (or a proof of its failure) that changes the τ⁻⁴
  scaling of §2 — would re-open the entire dynamic class.
* A T2 family whose demand triple lands within ~12 orders of the N8 supply
  floor at its own sampling time — would make P1 a supply-side lever after
  all.
* A meshable realization of the N4 §2b interdigitated topology — would
  re-open the only formal void in the static bound structure.

---

## §10 Reproduce the new arithmetic

Every `[calc]` number in this report is closed-form. No solver, no run ID; the
formulas are here so each one is independently checkable in under a minute.

```python
hbar=1.054571817e-34; c=2.99792458e8; kB=1.380649e-23
eps0=8.8541878128e-12; me=9.1093837015e-31; e=1.602176634e-19
target = 700*c**2                       # 6.291e19 J/m^3
A      = 3*hbar/(32*pi**2*c**3)         # 3.718e-62  (Ford-Roman, Lorentzian)
rho_QI = lambda tau: A/tau**4
tau_at_target = (A/target)**0.25        # 4.93e-21 s ; c*tau = 1.48 pm
rho_QI(1/c)                             # 3.00e-28 J/m^3 -> 47.3 orders below target
E_PEC  = lambda s: pi**2*hbar*c/(720*s**3)
E_PEC(0.7e-9)                           # 1.2635 J/m^2 ; Ir/PEC = 2.778e-2/1.2635 = 0.0220
c/(2*0.7e-9)*hbar/e                     # xi_c = 140.9 eV
n_e    = lambda wp_eV: eps0*me*(wp_eV*e/hbar)**2/e**2   # 141 eV -> 1.44e31 m^-3
E_PEC(0.7e-9)/1.22e-9/1.456e7           # PEC volumetric headroom = x71 (1.85 orders)
log10(2.2105e40/1.456e7)                # 33.2 orders: floor -> lentz_smoothed demand
kB*300/(10e-9)**3                       # 4.1e3 J/m^3 critical-Casimir scale
```

Inputs taken from logged runs, not recomputed here: 1.456e7 / 3.615e4 J/m³ and
all order counts [N8, `data/artifacts/n8/t1_floor_volumetric.json`]; 2.778e-2
and 2.649e-2 J/m² at 0.7 nm [N8 §6]; 4.129e-4 J/m² at 5 nm [Ir audit];
2.2105e40 J/m³ and the 68–75-order violation table [docs/qi-analysis.md];
r = 0.0107 and the hold law [N6, `data/artifacts/n6/`]; the 600–2400× static
ratio [N5, `data/artifacts/n5/`].

---

## §11 Discrepancies found against the frozen record

1. **The VC update's static-lever arithmetic is superseded by N8, in our
   favour.** `data/vc/2026-08-19-update.md` states "all static levers stacked
   optimistically → **13.7 orders** from ship" and "unfinanced gap ~14
   orders." N8 (same day, later) certifies the physics floor at **12.64**
   orders (band 12.15–13.00). The correct VC numbers are **12.6 orders
   certified floor, 15.2 buildable, ~12.6 unfinanced.** The update should be
   corrected upward, not down.
2. **"Remaining static headroom ≈ 1.3 orders (~20×)" does not survive N8
   either.** Post-N8 the correct decomposition is: **2.6 orders already
   banked** in the buildable → floor move (×403, N8's headline), and
   **remaining** headroom of **~0.4 orders realistic** (gap 0.7 → 0.45 nm,
   uncertified, below 2 atomic diameters, and exposed to a −46 %
   image-force risk) against a **~1.85-order theorem cap** (PEC at the floor)
   that requires 24× solid electron density. The "1.3 orders" figure appears
   to be a pre-N8 blend and should not be re-quoted.
3. **The "30 orders" portal figure now has a traceable anchor.** N8 flagged
   that CLAUDE.md's 30 orders does not follow from its own anchor pair (which
   gives 15.2). It does follow from the *demand* side: N8's certified floor is
   **33.2 orders** below the repo's own computed metric-wall demand
   (2.2105e40 J/m³, `docs/qi-analysis.md`). Recommend the ceiling-table owner
   re-source "30 orders" to that pair rather than to the Casimir-vs-700 kg/m³
   pair. (Consistent with Filip's 2026-08-19 ruling; this supplies the
   missing derivation, and is a recommendation, not an edit.)
4. **N5 Theorem T2 is stronger than stated** (§6.1): it holds over all states,
   not only Gaussian ones, because ⟨:T₀₀:⟩ depends on the state only through
   its first and second moments. Recommend recording as an upgrade to N5,
   supersede-don't-edit.
5. **The VC's own deliverable is a different file.**
   `data/vc/commands/2026-08-19-roadmap.md` asks for
   `data/vc/2026-08-26-roadmap.md` — one page, no jargon, business-plan
   numbering. This report is its technical basis, not its replacement; the
   one-pager is still owed by 2026-08-26.

---

## §12 Bottom line (single paragraph, for the VC brief)

We can now say precisely where the remaining orders come from: they do not.
The static Casimir supply side has been measured to a wall — 15.2 orders below
the ship target at what we can build today, 12.6 orders at the physics floor
set by atomic granularity, with an error bar of ±0.4 orders dominated by not
knowing where a metal surface's reflecting plane actually sits — and every
remaining lever has now been priced. Better materials are worth tenths of an
order and are capped at 1.85 orders by the perfect-mirror limit, which would
require a solid with twenty-four times the electron density of iridium;
metamaterials, lateral patterning, magnetic response, resonant shapes and
many-body non-additivity are closed by four independent theorems and are worth
at most three percent on our best material; nonlocality and tunneling turn out
to be small penalties rather than levers; and prepared or squeezed quantum
states are closed by a theorem that we can now strengthen to cover every state
in the theory, not just the Gaussian ones. The dynamic route deserves a
sharper statement than "dead end": because quantum inequalities punish
duration as the fourth power, a driven scheme asked to hold negative energy
for the time a transport event would actually take is roughly thirty-five
orders of magnitude *worse* than simply leaving the material sitting there —
static Casimir already presses against the Ford–Roman ceiling for its own
light-crossing time, so there was never a hidden factor in "make it dynamic."
That leaves one honest recommendation and one honest admission. The
recommendation: the only unrun computation that can still change the mission
arithmetic is on the demand side — nobody has written down what our stack's
full stress tensor supplies (we optimize energy density; warp metrics buy
pressure combinations), and nobody has plotted the positive-energy soliton
families' demand against the quantum-inequality ceiling at their own sampling
time; that is two CPU-sessions and it is what we will do first. The admission:
if that audit comes back negative, then no known physics closes the remaining
twelve orders, the correct reading of this project is a world-class ceiling
measurement plus a nanofabrication capability rather than a step toward a
ship, and the funding decision should be made on that basis and not on ours.

---

## §13 References

Repo (frozen, traceable): `STATE.md` · N2 `2026-08-06-volumetric-stack.md` ·
N3 `2026-08-06-nonlocal-floor.md` · N3b `2026-08-06-tunneling-floor.md` ·
N4 `2026-08-06-three-body.md` · N5 `2026-08-06-driven-redistribution.md` ·
N6 `2026-08-06-coherence-budget.md` · N8 `2026-08-06-floor-volumetric.md` ·
`2026-08-05-new-physics.md` · `2026-08-03-mu-neq1.md` ·
`literature_miner/2026-08-06-materials-screen.md` ·
`literature_miner/2026-08-06-ir-promotion-audit.md` ·
`docs/qi-analysis.md` · `docs/s1-modified-gravity.md` ·
`docs/s1-eibi-ncc.md` · `docs/t1-lateral-contrast-design.md`.

Literature: Ford & Roman, PRD 51, 4277 (1995) and PRD 55, 2082 (1997)
(quantum inequalities; Pfenning–Ford warp application) · Ford & Roman, PRD 60,
104018 (1999) (quantum interest) · Ford, Helfer & Roman, PRD 66, 124012 (2002)
(no spatially-averaged QI in 4-D) · Fewster & Eveson, PRD 58, 084010 (1998)
(general sampling functions) · Fewster, *Lectures on quantum energy
inequalities*, arXiv:1208.5399 [lit, review-grade] · Kenneth & Klich, PRB 78,
014103 (2008) (G-CA Lemma B.1) · Emig et al. 2003 (corrugation asymptotics) ·
Wilson et al., Nature 479, 376 (2011) (DCE demonstration) · Rodriguez et al.,
PRL 99, 080401 (2007) (three-body non-additivity) · Grushin & Cortijo, PRL
106, 020403 (2011) (TI Casimir) · Antezza, Pitaevskii & Stringari, PRL 95,
113202 (2005) (non-equilibrium) · Esteban et al. 2012 (QCM tunneling) ·
Michaelson, J. Appl. Phys. 48, 4729 (1977) (work functions) · Delhom, Olmo &
Ronco, PLB 780, 294 (2018) (EiBI bound) · Friedman, Schleich & Witt, PRL 71,
1486 (1993) and Olum, PRL 81, 3567 (1998) (topological censorship) · Lentz
2021; Bobrick & Martire, CQG 38, 105009 (2021) (positive-energy solitons,
contested) · Santiago, Schuster & Visser, PRD 105, 064038 (2022) (generic warp
drives violate the NEC) [lit, cited from the literature record; not
independently re-derived here].

**F1–F4 statement.** No vacuum-energy extraction is proposed or implied (F1);
no reactionless thrust (F2); no result in this document violates a quantum
inequality, and §2 is an application of the QI as a *constraint*, never as a
target to beat (F3); no timeline to a portal or any other capability is stated
or implied — the dates in §9 are internal test schedules against the existing
deadline board (F4).
