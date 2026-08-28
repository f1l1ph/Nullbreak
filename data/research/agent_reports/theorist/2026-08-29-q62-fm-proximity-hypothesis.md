---
tags: [research, t1, theorist, casimir, magnetic, ferromagnet, iron, null-result, q-62]
type: agent-report
date: 2026-08-29
task: Q-62
---

# Theorist Report — 2026-08-29 — Q-62, the FM-proximity hypothesis

**Question.** Can a ferromagnetic Fe layer proximate to the Ir spine, operated
near its Curie point `T_C = 1043 K`, enhance `|E_Casimir|` at the `s = 0.7 nm`
floor gap by more than **+0.05 orders (log10)** over the pure-Ir baseline?

**Answer: NO. Clean null, and the sign is wrong at every step.**
The most generous defensible accounting is **−0.131 orders** (a *loss* of 26 %);
including an explicitly f-sum-violating bracket it is **−0.108 orders**. The
gate did not fire. **No SCUFF-EM verification point is designed** — §7 explains
why that is the correct outcome and not a deferral.

CPU-only, no Docker. Everything traces to `scripts/t1_q62_fm_proximity.py`
(11 gates, all PASS) and artifact `data/artifacts/q62/fm_proximity.json`.

---

## 0. Pre-registered falsifier logic

**Written before any number in §3–§6 was computed.** The gate and the model
list below were fixed in the script's docstring at first commit of the file.

| | statement |
|---|---|
| **H1 (the hypothesis)** | Some Ir/Fe bilayer, at some `T ≤ T_C`, gives `log10\|E\| − log10\|E_flat,Ir\| > +0.05` at `s = 0.7 nm`. |
| **CONFIRM** | Any bilayer thickness `t` and any temperature model produces `> +0.05` orders with an f-sum-conserving, passivity-respecting `ε(iξ)` and a `μ(iξ)` consistent with measured magnetic spectra. → design a SCUFF-EM point. |
| **NULL** | The best row over all channels and all `t` is `≤ +0.05` orders. → no container time, Q-62 closed. |
| **BUG (F3)** | Any row exceeding `\|E_PEC(0.7 nm)\|` (Proposition M1) is a solver bug, never a result. Enforced as gate **G6**. |
| **BUG (f-sum)** | Any `ε₂` perturbation that changes `∫ ω ε₂ dω` while claiming to model a *redistribution* is a bug. Enforced as gates **G8/G9**. This gate fired on the first draft and caught a real error (§8). |

Threshold `+0.05` orders = ×1.122 in `|E|`, fixed by the dispatch brief.

**Pre-registered decomposition.** The hypothesis was split into four channels
*before* evaluation, so that no channel could be quietly re-scoped after the
fact:

- **A** `μ(iξ)` — the magnetic permeability at optical/UV frequencies.
- **A0** the `n = 0` classical Matsubara term — the only place `μ(0)` enters
  Lifshitz theory at full strength.
- **B** geometry — the cost of putting Fe where the Casimir integral looks.
- **C** `ε(iξ)` — the *legitimate* `T_C`-adjacent electric effects.
- **D** sensitivity — what `Δε` would be *required* to clear the gate.

---

## 1. Correcting the brief: χ_mag does not enter ε, and "Lorentz mixing" is
   the wrong tool

The dispatch brief said: *"estimate ε_eff for Ir/Fe at T_C using published
χ(T) data and the Lorentz mixing rule."* That instruction routes a **magnetic**
susceptibility into an **electric** permittivity. It is not physically
justified and the report does not do it. Three reasons, any one sufficient:

1. **Different constitutive relations.** `χ_mag` is defined by `M = χ_mag H`
   and appears in `μ = 1 + χ_mag`. `ε` is defined by `P = ε₀ χ_e E`. In a
   local isotropic medium these are independent response functions; there is
   no identity, mixing rule or limit that converts one into the other.
   Landau & Lifshitz *ECM* §79, §80.
2. **The Lorentz–Lorenz / Clausius–Mossotti "mixing rule" is a
   *composite* rule, not a *cross-response* rule.** It homogenises the
   *dielectric* functions of two constituents (`ε_A`, `ε_B`, volume fractions)
   into an `ε_eff`. Feeding `χ_mag` into it is a category error. The correct
   magnetic analogue mixes `μ_A, μ_B → μ_eff`, and that lands back in
   channel A, which is closed.
3. **The divergence is in the wrong frequency decade.** `χ_mag(q, ω)`
   diverges at `T → T_C` only in the limit `q → 0, ω → 0`. Critical slowing
   down means the diverging fluctuations are also the *slowest* ones. Fe's
   entire magnetic spectral weight sits below the FMR/magnon scale; the
   Casimir integral at 0.7 nm has its **median at 7.58 eV**
   (STATE.md, M-03 forensics) — nine to eleven decades above.

So the hypothesis, if it has any life, has it **only through
`ε(iξ)`**: does the magnetic phase transition measurably change Fe's
*electronic/optical* properties in the 1–200 eV window? §5 answers that.

---

## 2. Frozen precedent, engaged and re-anchored at 0.7 nm (channel A)

STATE.md, *"The μ≠1 escape hatch is CLOSED (2026-08-03)"*, report
`data/research/agent_reports/theorist/2026-08-03-mu-neq1.md`. Q-62 does not
re-litigate it; it re-anchors it at the floor gap and adds two things the
frozen report did not have: an FMR **sum-rule** bound (which does not depend
on choosing a Lorentz form), and the **critical-slowing-down sign argument**
(which is specific to the "operate at `T_C`" framing).

### 2.1 The FMR sum-rule bound [computed]

A ferromagnet's magnetic spectral weight is bounded by its magnetisation:
all of it sits below `ω_M = γ · 4πM_s`. For Fe, `4πM_s = 21.5 kG` and
`γ/2π = 2.8 MHz/Oe`, so `f_M = 60.2 GHz`, `ω_M = 3.78e11 rad/s`.
Any KK-admissible `μ` with all its weight below `ω_M` obeys
`μ(iξ) − 1 ≤ (ω_M/ξ)²`:

| probe | `ħξ` | bound on `μ(iξ) − 1` |
|---|---|---|
| median of the 0.7 nm integral | 7.58 eV | **1.08e−09** |
| naive `ξ_c = c/2s` | 141 eV | **3.12e−12** |

This is **two orders tighter** than the frozen report's 5 nm number
(`1.1e−7`) and does not rely on a fitted oscillator.

### 2.2 Direct Lifshitz rows at 0.7 nm [computed]

Magnetodielectric Lifshitz, Ir `ε(iξ)` of record, both plates identical
(mirror-symmetric, so Boyer repulsion is excluded by Kenneth–Klich 2006):

| row | `μ(iξ_med) − 1` | ratio | orders |
|---|---|---|---|
| Fe FMR (`μ₀ = 1e5`, 1.6 GHz) | 7.5e−08 | 1.000000295 | **+1.3e−07** |
| Fe at `T_C`, `χ×100` **with** critical slowing (`ω₀ → 1e8`) | 7.5e−10 | 1.000000000 | **−9.0e−11** |
| Fe at `T_C`, `χ×100` at **fixed** `ω₀` (unphysical) | 7.5e−06 | 1.000770931 | +3.3e−04 |
| best demonstrated THz metamaterial (`μ₀ = 2`) | 7.5e−07 | 1.000018254 | +7.9e−06 |

**The critical-slowing-down argument (new).** The high-`ξ` KK tail of a
magnetic resonance is `μ(iξ) − 1 → F ω₀²/ξ²`, so the invariant that matters is
**`F ω₀²`**, not `F`. Near `T_C`, `χ ~ F` diverges *and* the characteristic
frequency `ω₀` collapses (critical slowing down); in every dynamic
universality class `ω₀` falls at least as fast as `χ` rises. Therefore
**approaching `T_C` makes the μ channel weaker, not stronger** — row 2 above
is *smaller* than row 1. The "sweet spot at `T_C`" intuition is inverted for
this channel.

### 2.3 Independent confirmation from the Casimir experimental literature

Banishev, Klimchitskaya, Mostepanenko & Mohideen, **PRL 110, 137401 (2013)**
(arXiv:1211.1470, OA green) measured the Casimir force between a **Ni-coated
sphere and a Ni-coated plate** — a direct two-ferromagnet Casimir experiment.
Verbatim from §II:

> "As μ(iξ) can be large only at ξ < 10⁵ − 10⁹ Hz, its entire contribution to
> the Lifshitz formula is through the zero Matsubara frequency."

and, in their computation:

> "At l = 0 the magnetic properties of Ni were described by the static
> magnetic permeability μ₀ = 110. For all l ≥ 1 at T = 300 K, μ_l = 1
> because μ(ω) rapidly falls to unity with increasing ω."

This is the frozen verdict, stated by the group that actually did the
ferromagnetic Casimir measurement, and it is *stricter* than ours: they put
the magnetic cut-off at `10⁹ Hz`, below even the `ω_M` used in §2.1. (Their
companion papers: Banishev et al., **PRB 88, 155410 (2013)**, two magnetic
metals vs nonmagnetic test bodies; Banishev et al., **PRB 85, 195422 (2012)**,
arXiv:1205.0872, the asymmetric Au-sphere/Ni-plate gradient measurement.)

Note the sign they report: for two magnetic metals the Lifshitz theory gives
`F'_D > F'_p`, *opposite* to two nonmagnetic metals. Magnetism there is a
**diagnostic of the Drude/plasma puzzle**, not a magnitude lever.

---

## 3. Channel A0 — the one place μ(0) legitimately enters, priced [computed]

Because `μ_l = 1` for all `l ≥ 1`, the *entire* magnetic contribution is the
`n = 0` classical Matsubara term, where `μ(0) ~ 10²–10⁵` turns the TE
reflection on. At Banishev's separations (220–550 nm) that term is a
substantial fraction of the total. **At 0.7 nm it is not.**

Ideal-metal weight of the `n = 0` term relative to `|E_PEC|`:

```
[k_B T ζ(3) / (16π s²)] / [π²ħc / (720 s³)]  =  1.600e-04   at s = 0.7 nm, T = 300 K
```

and the full finite-`T` Lifshitz pipeline on Ir gives
`|E(300 K)| / |E(T=0)| = 1.000009`.

**Upper bound on any `μ(0)` effect whatsoever** — turn the `n = 0` TE term
fully on, i.e. double the classical term, which is more than `μ(0) = ∞` can do:

> **`≤ +6.95e−05` orders.** Four orders below the gate.

This closes channel A **including** the `T_C` divergence of `χ`, because
`μ(0) → ∞` is already priced. Raising the operating temperature to 1043 K
also *shrinks* this term's relative importance further in the direction that
matters (it grows `∝ T` but so does the thermal correction to everything
else; at `s/λ_T ≈ 1e−4` the whole classical sector is irrelevant).

---

## 4. Channel B — the geometry tax: Fe is a *worse* Casimir material than Ir

This is the channel the hypothesis never priced, and it is the largest number
in the report.

**Any FM-proximity effect requires Fe at the gap-facing surface.** At
`s = 0.7 nm` the Casimir integral is a surface probe: the reflection
coefficients are evaluated at the vacuum interface, and the `e^{−2κ_c t}`
factor buries a subsurface layer within a fraction of a nanometre. So the
hypothesis necessarily *replaces Ir with Fe* at the one place that matters.

### 4.1 A new Fe ε(iξ) reference, screen-grade [computed]

The repo had no Fe. Built with the **identical recipe already committed for
W**: Ordal 1988 far-IR (Drude tail + 0.05–1.86 eV) + Werner 2009 REELS
(1.86–70.5 eV) + Henke Fe (70.5 eV–30 keV). Files in `data/materials/fe/`.
Gates:

| gate | result |
|---|---|
| G1 f-sum `n_eff(30 keV)+tail = 25.51` vs `Z = 26` | ratio **0.981** PASS (better closure than Ir's 0.87) |
| G2 `ε(i 1e20) − 1 = 6.50e−05` | PASS |
| G3 seams ordal/werner 0.863, werner/henke 1.260 | PASS |
| G0 interpolant vs direct KK at `ξ_med`: 0.0000 % | PASS |
| **G4 independent spine**: Johnson & Christy 1974 (PRB 9, 5056), 1–6 eV, median `ε₂` ratio | **0.948** PASS |

Far-IR Drude tail fit (Ordal points below 0.04 eV): `ω_p = 3.556 eV`,
`γ = 0.0204 eV`. This `ω_p` is the *tail-extrapolation* parameter, not Fe's
full optical plasma frequency (usually quoted ≈4.1–4.5 eV; cf. Banishev's Ni
values 4.89 / 0.0436 eV); it governs only `ξ` below the lowest measured
branch and is bounded by the f-sum gate above, which closes at 0.981.

### 4.2 The swap penalty [computed]

`s = 0.700 nm`, T = 0 Lifshitz, flat symmetric pairs:

| pair | `ε(i·7.58 eV)` | `\|E\|` (J/m²) | % of PEC | vs Ir |
|---|---|---|---|---|
| **Ir \| Ir** (record fit `t1_ir_eps_ixi`) | 6.579 | **2.7775e−02** | 2.20 % | — |
| Ir \| Ir (screen-grade rebuild, consistency check) | — | 2.7764e−02 | 2.20 % | ratio 0.9996 |
| **Fe \| Fe** (this work, screen-grade) | 4.293 | **2.0093e−02** | 1.59 % | **−0.1406 orders** |

Like-for-like (both screen-grade) the swap is **−0.1404 orders**, so the
penalty is physics, not a model mismatch. Fe's f-sum closes *better* than
Ir's; it loses anyway, because Ir's 5d/4f oscillator strength sits in the
10–35 eV band that carries the largest sensitivity (§6), while Fe's 3d weight
sits at 0–8 eV where the Casimir kernel is comparatively insensitive at this
gap.

### 4.3 Bilayer thickness scan, Fe(t) on Ir [computed]

| `t` (nm) | `\|E\|` (J/m²) | orders vs flat Ir |
|---|---|---|
| 0.0 (= pure Ir) | 2.77752e−02 | **+0.0000** |
| 0.1 | 2.68468e−02 | −0.0148 |
| 0.2 | 2.61841e−02 | −0.0256 |
| 0.3 | 2.56977e−02 | −0.0338 |
| 0.5 | 2.50486e−02 | −0.0449 |
| 1.0 | 2.42846e−02 | −0.0583 |
| 2.0 | 2.38124e−02 | −0.0669 |
| 5.0 | 2.35721e−02 | −0.0713 |

**Monotone decreasing. The optimal Fe thickness is zero.** "Optimize the Fe
thickness" (subtask 3) has the answer *remove the Fe*. Even a single
0.1 nm-scale Fe monolayer costs −0.015 orders — 30 % of the entire gate
budget — before any magnetism is discussed.

Two consequences worth recording:

- Sub-monolayer Fe (`t ≲ 0.2 nm`) is the only thickness range whose penalty
  is smaller than the gate, and it is precisely the range in which Fe has
  **no bulk `T_C`** (2D Fe films on Cu(001) have thickness-dependent, strongly
  reduced `T_C`), so the hypothesis's own premise fails there.
- The scan is a *lower bound* on the penalty: it assumes an ideal abrupt
  Fe/Ir interface. Real Fe on Ir interdiffuses and Fe oxidises readily —
  and the repo already carries an Ir-oxidation floor
  (`scripts/t1_ir_oxidation_floor.py`) showing what a surface oxide costs.

---

## 5. Channel C — the legitimate T_C-adjacent electric effects [computed]

Three mechanisms can, in principle, change Fe's `ε` through the magnetic
transition. All three are evaluated on the Fe `ε(iξ)` of §4.1 and quoted as
`Δlog10|E|` for the **flat Fe pair at 0.7 nm** (i.e. *on top of* the −0.1406
swap penalty).

### C1 — spin-disorder resistivity (de Gennes–Friedel) → Drude damping

Fe's resistivity rises from `≈9.9 μΩcm` (300 K) to `≈100 μΩcm` near `T_C`,
the spin-disorder part saturating above it. At fixed `ω_p` this is `γ × ~10`.

| `γ` multiplier | `γ` (eV) | orders |
|---|---|---|
| ×2 | 0.041 | **−0.00367** |
| ×5 | 0.102 | **−0.00927** |
| ×10 | 0.204 | **−0.01221** |
| ×20 | 0.407 | **−0.01389** |

**Negative.** Raising the damping lowers `ε_D(iξ) = ω_p²/(ξ(ξ+γ))` and
therefore `|E|`. The one mechanism that genuinely *peaks* at `T_C` moves the
answer the **wrong way**, and at the realistic ×10 it costs −0.012 orders.

### C2 — exchange-splitting redistribution, f-sum conserving

The physically correct model of a Stoner-type FM→PM change is a
**redistribution** of `3d` oscillator strength, not a creation of it. Writing
the KK integral with the f-sum density `g(ω) = ω ε₂(ω)` (which is *even* under
`ω → −ω`), splitting a band by `±a` is the convolution
`G → ½[G(·−a) + G(·+a)]`; substituting moves the split onto the **kernel**:

```
1/(ω²+ξ²)  ->  ½ [ 1/((ω+a)²+ξ²) + 1/((ω−a)²+ξ²) ]      for ω in the d-band window
```

This conserves `∫ g dω` **identically** (gate G8: deviation `0.00e+00` at
100 keV) and moves only the second moment, by `a²·(window weight)`
(gate G9: measured/predicted `0.9824`).

| `Δ_ex` change | window | orders |
|---|---|---|
| 1.0 eV | 0–10 eV | **+0.00022** |
| 2.0 eV (the full Fe splitting) | 0–10 eV | **+0.00081** |
| 2.0 eV | 0–35 eV | +0.00058 |
| 4.0 eV (2× the real splitting) | 0–35 eV | **+0.00205** |

**Three thousandths of an order for a full Stoner collapse.** The reason is a
theorem, not an accident:

> **Second-moment suppression.** Expanding
> `ε(iξ) − 1 = (2/π)∫ g/(ω²+ξ²) dω = (2/π)[M₀/ξ² − M₂/ξ⁴ + …]`, the f-sum
> rule fixes `M₀`. Any redistribution of spectral weight within a band of
> width `W` centred well below `ξ` therefore changes `ε(iξ)` only at relative
> order `ΔM₂/M₀ξ² ~ (a/ξ)²`. At `a = 1 eV`, `ξ_med = 7.58 eV`, that is
> **1.7 %** of the *window's own* contribution — and the window is a fraction
> of `ε−1`.

This is the **same `(ω₀/ξ)²` structure that killed the μ channel**, now
appearing on the electric side. It is the deep reason the FM-proximity idea
cannot work at sub-nm gaps: the Casimir integral at 0.7 nm is a *moment*
probe, and magnetic ordering conserves the moment it would need to move.

### C3 — the measured optical anomaly at T_C

There **is** a real, measured optical signature of `T_C` in FM metals:
- **Ni, bulk**: an anomaly in the optical constants at **1.96 eV** near `T_C`,
  attributed to the on-diagonal Drude–Lorentz part of the dielectric tensor
  (Applied Surface Science **389**, 1114 (2016),
  doi:10.1016/j.apsusc.2016.07.140 — OpenAlex `closed`, checked, genuinely
  paywalled; magnitudes taken from the abstract, hence **[est]**).
- **Ni(100), single crystal, 77–770 K**: a small absorption peak at **1.5 eV**
  present only in the FM phase and nearly gone in the PM phase; the 4.8 eV
  interband peak's `T`-dependence is magnon scattering with an effective
  energy `≈53 meV` (JVST A **40**, 033202 (2022), doi:10.1116/6.0001763 —
  OpenAlex `closed`, checked).

Modelled **deliberately generously and *non*-conservingly** (weight is
*added*, violating the f-sum in the favourable direction) as a Lorentzian
`Δε₂` on top of Fe:

| feature | orders |
|---|---|
| `ω₀ = 1.96 eV`, FWHM 0.5 eV, peak `Δε₂ = 0.5` | +0.00058 |
| `ω₀ = 1.96 eV`, FWHM 0.5 eV, peak `Δε₂ = 2.0` | +0.00231 |
| `ω₀ = 1.50 eV`, FWHM 1.0 eV, peak `Δε₂ = 5.0` (≈40 % of `ε₂` there) | **+0.00934** |

**Best defensible eps-channel row in the whole report: +0.0093 orders**,
and it already assumes a feature ~5× larger than anything reported.

**And the literature says Fe does not even do this.** Pickel, Schmidt,
Weinelt & Donath, **PRL 104, 237204 (2010)**, *"Magnetic Exchange Splitting in
Fe above the Curie Temperature"*:

> "At the Curie temperature, the long-range magnetic order breaks down as
> reflected by a vanishing spin splitting and vanishing spin polarization.
> The exchange splitting, in contrast, does not change abruptly at the Curie
> temperature but persists up to 1.2 times the Curie temperature. Equally,
> **the spin-integrated linewidth shows no signature of the magnetic phase
> transition** but smoothly decreases with increasing temperature."

Fe is a local-moment ferromagnet: short-range order and the exchange splitting
survive `T_C` (also Kisker, Schröder, Campagna & Gudat, **PRL 52, 2285
(1984)**). The *spin-integrated* electronic structure — which is exactly what
`ε_xx` and hence Lifshitz theory sees — has **no discontinuity at `T_C`**.
So C2's "full Stoner collapse" is not merely generous, it is the wrong
physics for Fe; the real number is smaller still.

### C4 — blunt bracket (f-sum VIOLATED, not defensible)

Uniform `ε₂ × (1+q)` over 1–10 eV, kept only as an upper bracket and excluded
from the verdict: `q = 5 % → +0.0068`; `q = 10 % → +0.0133`;
`q = 25 % → +0.0319` orders.

---

## 6. Channel D — what it would actually take [computed]

Band-resolved logarithmic sensitivity `S = ∂ln|E| / ∂ln(ε−1)`, flat Fe pair,
0.7 nm:

| band (eV) | `S` |
|---|---|
| 0–1 | 0.0059 |
| 1–5 | 0.1137 |
| 5–10 | 0.1684 |
| **10–35** | **0.3518** |
| 35–10⁵ | 0.1222 |
| **total** | **0.7624** |

Two things follow.

1. **To clear the gate from the ε channel alone**, ignoring the swap penalty,
   needs a **uniform +15.1 %** lift of `(ε−1)` at *every* frequency.
   Including the Fe-for-Ir penalty it needs **+57.6 %**.
   The largest defensible `T_C`-driven number in §5 is **+0.9 %** worth
   (`+0.0093` orders → `≈1.2 %` equivalent uniform lift). The hypothesis is
   short by **1.5–2 orders of magnitude in its own currency.**
2. The sensitivity peak is at **10–35 eV**, not at the 1.5–2 eV where the
   magnetic transition leaves its optical fingerprint. `S(1–5 eV) = 0.114`
   versus `S(10–35 eV) = 0.352`. The magnetic signal and the Casimir
   sensitivity live in different parts of the spectrum. (This is consistent
   with STATE.md's independently measured band weights at 0.7 nm: median
   `ξ = 7.58 eV`, 1–35 eV carrying 83 %.)

---

## 7. Verdict and the gate

| channel | best row | orders |
|---|---|---|
| A — `μ(iξ)` | `χ×100` at fixed `ω₀` (unphysical; physical row is −9e−11) | +0.000335 |
| A0 — `n=0` classical term, `μ(0)` | upper bound, TE fully on | +0.000069 |
| C — `ε(iξ)` at `T_C`, **defensible** (C1–C3) | C3 generous Ni-scale feature | **+0.009343** |
| C4 — blunt, f-sum-violating bracket | `q = 25 %` | (+0.031924) |
| B — Fe-for-Ir surface swap | forced by the hypothesis | **−0.140607** |
| B — best bilayer thickness | `t = 0` → pure Ir | +0.000000 |
| | | |
| **MOST GENEROUS DEFENSIBLE TOTAL** | | **−0.130860** |
| ... including the C4 bracket | | **−0.108279** |

> **Gate `> +0.05` orders: NOT FIRED.**
> The Ir/Fe bilayer at any temperature `T ≤ T_C` is worse than flat Ir by
> **0.11–0.13 orders (a 22–26 % loss)**, and the best achievable Fe thickness
> is zero.
>
> **Per the pre-registered logic in §0, subtask 3 is skipped: no SCUFF-EM
> verification point is designed.** Designing one would spend container time
> on a configuration whose *best case* is 0.18 orders below the gate.

**Sensitivity to `|T − T_C|` (the brief's explicit ask).** Any magnetic
contribution to the **diagonal** `ε_xx` must be **even in `M`** (time-reversal:
the linear-in-`M` term is the *off-diagonal* `ε_xy`, the MOKE/Faraday
response, which does not enter an unmagnetised-average Lifshitz calculation).
So `Δε_xx ∝ M(T)² = M₀²(1 − T/T_C)^{2β}` with `β = 0.365` (3D Heisenberg):

| `1 − T/T_C` | `T` (K) | `Δε_xx / Δε_xx(T=0)` |
|---|---|---|
| 0.5 | 521.5 | 0.603 |
| 0.2 | 834.4 | 0.309 |
| 0.1 | 938.7 | 0.186 |
| 0.01 | 1032.6 | 0.035 |
| 0.001 | 1042.0 | 0.0065 |
| 0.0001 | 1042.9 | 0.0012 |

> **The temperature dependence is inverted relative to the hypothesis.**
> The `ε_xx` magnetic term is *maximal at `T = 0`* and *vanishes at `T_C`*.
> Operating near `T_C` monotonically **destroys** the only electric handle the
> hypothesis has. The quantity that diverges at `T_C` (`χ_mag`) lives in `μ`,
> which §2–§3 price at `≤ 7e−05` orders; the quantity that peaks at `T_C`
> (spin-disorder resistivity) has the **wrong sign** (§5 C1). There is no
> temperature at which the hypothesis is better off than at `T = 0`, and at
> `T = 0` it is still −0.13 orders.

---

## 8. Bug found and fixed during the work (recorded, per house style)

The first implementation of C2 resampled `ε₂(ω ± Δ/2)` on the energy grid and
substituted it inside a window. For a **Drude metal** that pulls the
`ε₂ ~ ω⁻³` far-IR divergence into the window: the f-sum ratio came out at
**2.67** (weight inflated ×2.7) and C2 reported **+0.19 orders** — which would
have fired the gate on a pure artefact. Gates **G8** (f-sum conservation) and
**G9** (the `a²·M₀` second-moment law) were added, the kernel form of §5 C2
replaced the resampling, and the number fell to **+0.0008**.

**Lesson (same species as P1's and P2's):** *a perturbation that claims to
model a redistribution must be tested against the conservation law it claims
to respect, in the code, not in the prose.* G8/G9 are that test. Note the
failure direction — the bug was **favourable** to the hypothesis, which is
exactly the class of bug a pre-registered gate exists to catch.

---

## 9. Firewall

- **F1 (vacuum energy extraction): clean.** Every number is a static `T = 0`
  (or 300 K equilibrium) interaction energy. No cycle, no work extraction, no
  net energy claim. The `T_C` operating point is discussed only as a material
  parameter, never as an energy source.
- **F2 (reactionless thrust): not implicated.** Boyer repulsion is excluded by
  construction (mirror-symmetric pairs throughout, Kenneth & Klich PRL 97,
  160401 (2006)); no propulsive reading is offered.
- **F3 (QI-violating results): clean, and exercised.** All configurations are
  static; Ford–Roman inequalities do not bound static configurations (standing
  repo convention, `docs/qi-analysis.md`). **No QI was computed and none is
  claimed.** Proposition M1 is enforced as the CI gate: gate **G6** asserts
  every magnetodielectric row satisfies `|E| ≤ |E_PEC(0.7 nm)|` — max observed
  ratio **0.0220**, PASS. A row above 1.0 would be reported as a solver bug.
- **F4: no timeline or capability claim.** This report kills a hypothesis.

---

## 10. What this changes, and what it does not

- **Central 12.64 / buildable 15.24 UNTOUCHED.** No frozen document edited.
  The Ir spine, the 0.7 nm floor and the N8 stack are unaffected.
- **The frozen μ≠1 verdict is strengthened, not amended.** Q-62 adds the FMR
  sum-rule bound (`≤1.08e−09` at `ξ_med`, two orders tighter than the 5 nm
  number), the `n = 0` pricing (`≤+7e−05` orders — the frozen report did not
  quantify the classical-term route), the critical-slowing-down sign argument,
  and the experimental confirmation from Banishev et al. (2013).
- **New repo asset:** an Fe `ε(iξ)` reference, screen-grade, 5 gates PASS,
  independently cross-checked against Johnson & Christy 1974. It slots into
  the existing screen recipe. Fe was **not** previously screened; it is now
  measured at **−0.14 orders vs Ir at 0.7 nm** and can be quoted as such.
- **A transferable structural result.** The second-moment suppression of §5 C2
  applies to *any* proposal that "changes the electronic structure at a scale
  `W` well below `ξ_med`" — phase transitions, doping, strain, ordering.
  Under the f-sum rule such a proposal buys at most `~(W/ξ_med)²` of the
  affected band's contribution. At 0.7 nm, `ξ_med = 7.58 eV`, so a 1 eV-scale
  rearrangement is capped near 1.7 %. **This should be the first check on the
  next "exotic material state" hypothesis**, exactly as `√3/2` is now the
  first check on the next "better tensor match" hypothesis (P1).

**Recommendation: close Q-62 as a null. No container time on ferromagnets.**

---

## Sources

**Casimir / magnetic**
- Banishev, Klimchitskaya, Mostepanenko & Mohideen, *PRL* **110**, 137401
  (2013), arXiv:1211.1470 — Ni-sphere/Ni-plate Casimir measurement; `μ_l = 1`
  for all `l ≥ 1`; magnetism enters only the `n = 0` term. (OA green.)
- Banishev, Klimchitskaya, Mostepanenko & Mohideen, *PRB* **88**, 155410
  (2013) — two magnetic metals vs nonmagnetic test bodies.
- Banishev, Wagner, Emig, Castillo-Garza & Mohideen, *PRB* **85**, 195422
  (2012), arXiv:1205.0872 — Au sphere / Ni plate gradient.
- Kenneth & Klich, *PRL* **97**, 160401 (2006) — attraction for
  mirror-symmetric pairs, arbitrary `ε` and `μ`.
- Kenneth & Klich, *PRB* **78**, 014103 (2008) — T-operator positivity.
- Boyer, *PRA* **9**, 2078 (1974) — electric/magnetic repulsion.
- Landau & Lifshitz, *ECM* §79 (`μ → 1` at optical frequencies), §80
  (`Im μ ≥ 0`), §123 (KK form of `ε(iξ)`).

**Magnetism / electronic structure at T_C**
- Pickel, Schmidt, Weinelt & Donath, *PRL* **104**, 237204 (2010) —
  exchange splitting in Fe persists to `1.2 T_C`; spin-integrated linewidth
  shows **no** signature of the transition.
- Kisker, Schröder, Campagna & Gudat, *PRL* **52**, 2285 (1984) —
  `T`-dependence of Fe exchange splitting, spin-resolved photoemission.
- *Applied Surface Science* **389**, 1114 (2016),
  doi:10.1016/j.apsusc.2016.07.140 — temperature-dependent dielectric
  function of Ni; anomaly at 1.96 eV near `T_C`, on-diagonal Drude–Lorentz.
  (OpenAlex `closed`, checked 2026-08-29 — genuinely paywalled; used at
  abstract level, magnitudes flagged **[est]**.)
- *JVST A* **40**, 033202 (2022), doi:10.1116/6.0001763 — Ni(100)
  ellipsometry 77–770 K; 1.5 eV FM-only absorption peak; 53 meV magnon
  scattering. (OpenAlex `closed`, checked 2026-08-29.)

**Optical data (Fe, new to the repo)**
- Ordal, Bell, Alexander, Newquist & Querry, *Appl. Opt.* **27**, 1203 (1988).
- Werner, Glantschnig & Ambrosch-Draxl, *J. Phys. Chem. Ref. Data* **38**,
  1013 (2009) — REELS optical constants, 17 elemental metals.
- Johnson & Christy, *PRB* **9**, 5056 (1974) — transition metals
  (independent cross-check spine).
- Henke, Gullikson & Davis, *At. Data Nucl. Data Tables* **54**, 181 (1993),
  via CXRO `sf/fe.nff`.

**Repo**
- `data/research/agent_reports/theorist/2026-08-03-mu-neq1.md` (frozen μ≠1
  verdict; Proposition M1).
- STATE.md: "The μ≠1 escape hatch is CLOSED"; M-03 floor forensics
  (median `ξ = 7.58 eV` at 0.7 nm, 1–35 eV carries 83 %).
- `scripts/t1_q62_fm_proximity.py` (this work, 11 gates),
  `scripts/t1_material_screen.py`, `scripts/t1_kk_core.py`,
  `scripts/t1_ir_eps_ixi.py`, `scripts/lifshitz_ref.py`,
  `scripts/lifshitz_multilayer.py`.
- Artifact: `data/artifacts/q62/fm_proximity.json`.

---

## Appendix — reproduction

```
source .venv/bin/activate
python scripts/t1_q62_fm_proximity.py --validate    # 11 gates, ~40 s
python scripts/t1_q62_fm_proximity.py --all --json  # full run, ~4 min
```

Gate battery: G0 interpolant/direct-KK, G1 f-sum, G2 high-`ξ` limit,
G3 branch seams, G4 independent Fe spine (Johnson & Christy),
G5 `E_md(μ=1)` vs `lifshitz_ref`, **G6 Proposition M1 / F3 CI gate**,
G7 bilayer `t→0` reduction, **G8 C2 f-sum conservation**,
**G9 C2 second-moment law**. All PASS.
