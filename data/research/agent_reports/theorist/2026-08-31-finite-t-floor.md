---
tags: [t1, theorist, casimir, lifshitz, iridium, finite-temperature, matsubara,
       wiedemann-franz, transport, drude, cryogenic, floor]
type: agent-report
date: 2026-08-31
task: finite-temperature Casimir floor for Ir — gamma(T) from published transport data
      (Wiedemann–Franz) + Matsubara sum, at s = 0.7 and 5 nm, T = 4 / 77 / 300 K
script: scripts/finite_t_floor.py (--check = 9 gates P0–P8, PASS, ~4.5 s; full run ~40 min)
core: scripts/lifshitz_ref.py (lifshitz_E_per_A, lifshitz_E_per_A_T,
      lifshitz_E_per_A_T0_matsubara) — reused unmodified, nothing re-implemented
artifact: data/artifacts/finite_t/finite_t_floor.json + run.log
inputs: N8 (2026-08-06-floor-volumetric.md), finite-temp Lifshitz (2026-08-26),
        Q-68 cryogenic-Ir (2026-08-29), Ir promotion audit (2026-08-06)
status: delivered — no frozen doc edited, no number of record moved
---

# Finite-temperature Ir floor — the damping channel is 30–1400× the thermal-photon channel, and both are < 0.006 orders

## §0 Verdict in six lines

1. **The T = 0 number of record survives as a realistic upper bound.** Over
   the full 4 → 300 K range, over the full sample-quality bracket (sputtered
   nm film → RRR = 1000 single crystal), and with the thermal-photon channel
   included, `|E_flat,Ir|` moves by at most **+1.65e-3 orders at 0.7 nm**
   (+2.23e-3 at 5 nm). Cryogenic operation cannot exceed N8's
   u\* = 1.456e7 J/m³ by more than **+0.38 %**.
2. **Floor bracket at 0.7 nm** (`|F|`, J/m²): **2.777452e-2** (nm film, 300 K)
   → **2.780095e-2** (nm film, 4 K) → **2.788080e-2** (RRR = 1000 bulk, 4 K)
   → **2.788083e-2** (γ = 0, the absolute ceiling). At 5 nm:
   4.129094e-4 → 4.134231e-4 → 4.150470e-4 → 4.150483e-4.
3. **Orders of loss, 4 K → 300 K.** Realistic (film-quality Ir at both ends):
   **−4.131e-4 orders at 0.7 nm, −5.400e-4 at 5 nm.** Worst case (perfect
   RRR = 1000 crystal at 4 K vs the real film at 300 K):
   **−1.659e-3 / −2.243e-3 orders.**
4. **Damping dominates thermal photons by 30–1400×.** The Matsubara
   (thermal-photon) channel is |Δ| ≤ **1.20e-6 orders at 0.7 nm** and
   ≤ **1.76e-5 at 5 nm**; the ε-damping channel is 4.1e-4 to 2.2e-3. Ratio
   344× (0.7 nm, realistic) / 1382× (0.7 nm, worst case) / 31× / 128× (5 nm).
   **λ_T/s = 1.1e4 (0.7 nm) to 1.5e3 (5 nm) at 300 K** — T1 works 3–4 decades
   inside the zero-temperature regime, and the n = 0 term is handled by the
   frozen Drude prescription (§4.3).
5. **The physically important point for a real 0.7–5 nm Ir stack:
   Matthiessen residual resistivity dominates at every temperature.** The
   audit-grade Drude γ corresponds to ρ = **20.67 μΩ·cm**, i.e. 3.97× bulk Ir
   — film-like, which is the *right* choice for a nm stack. Cooling that film
   to 4 K removes only the 5.2 μΩ·cm phonon term from a ~20.7 μΩ·cm total, so
   γ falls by just **25 %** (3.424e14 → 2.544e14 rad/s) and the energy moves
   4.1e-4 orders. The "RRR 10–1000 bulk crystal" limb is a *counterfactual*
   for this device: a 0.52 nm-thick Ir plate is 2 atomic layers.
6. **F1–F4 clean.** Every number is a static equilibrium free energy; no
   sampling time, no QI engaged, all energies finite and negative (gate P8).
   No lever: this is a **bound**, and it runs the wrong way for T1 anyway
   (§7).

---

## §1 Relationship to the two frozen reports on this axis

This is the third pass on temperature and it exists because the first two each
priced **half** of the problem:

| report | channel priced | Ir @ 0.7 nm |
|---|---|---|
| 2026-08-26 finite-temp Lifshitz | Matsubara spacing ξ₁(T), ε **frozen at the audit γ** | 1.0000028 |
| 2026-08-29 Q-68 cryogenic Ir | ε(iξ,T) via γ→0 / ω_p contraction, **T = 0 energies** | +1.649e-3 orders |
| **this report** | **both, jointly, with γ(T) from measured transport** | **+4.05e-4 (real film) … +1.65e-3 (ceiling)** |

Two independent reproductions fell out and both landed on the digit:

* the audit-γ thermal ratios reproduce 2026-08-26 exactly — 1.000002739 at
  0.7 nm/300 K (frozen: 1.0000028) and 0.999988959 at 5 nm/300 K (frozen:
  0.9999886), including the **sign flip between 2.5 and 3 nm**;
* the γ = 0 ceiling reproduces Q-68 to 4 s.f. — **+1.6488e-03 orders** at
  0.7 nm (Q-68: +1.649e-03) and **+2.2241e-03** at 5 nm (Q-68: +2.224e-03).
  This is gate **P6** and it is a hard CI pin, not a coincidence: the two
  scripts share only `lifshitz_ref`, not the γ model.

The new content is §2–§3: γ(T) is no longer a free knob (RRR ∈ {2.62, 3, 10,
100, 1000} in Q-68) but is **derived from published Ir transport data**, which
is what makes the "how much does cooling actually buy a real stack" question
answerable rather than bracketable.

---

## §2 κ(T) data and sources — and an honest note on the direction of the chain

### 2.1 What was obtainable

| quantity | value | source | uncertainty |
|---|---|---|---|
| κ_Ir(300 K) | **147 W/(m·K)** | CRC Handbook of Chemistry and Physics, 84th ed., *Thermal Conductivity of Metals* (values at 27 °C); corroborated by the AIST TPDS metal thermal-conductivity table (147, record range 1–1500 K) and WebElements (147) | ±5 % |
| ρ_Ir(295 K), single-crystal bulk | **5.2 μΩ·cm** | A. Jog & D. Gall, *Resistivity size effect in epitaxial iridium layers*, J. Appl. Phys. **130**, 115103 (2021), doi:10.1063/5.0060845 — Fuchs–Sondheimer fit to Ir(001)/MgO(001) | brief's band 4.7–5.3 |
| λ_eff(295 K), ρ₀λ_eff | 7.4 ± 1.2 nm, (3.8 ± 0.6)e-16 Ω·m², **T-independent** | *ibid.* | as quoted |
| Δρ_gb (grain boundaries) | **0.86 ± 0.19 μΩ·cm (295 K), 0.84 ± 0.12 μΩ·cm (77 K)** | *ibid.* | as quoted |
| Θ_D(Ir) | 420 K | Kittel, *Introduction to Solid State Physics*, low-T heat-capacity Θ_D table | shape parameter only |

### 2.2 What was NOT obtainable, and what I did instead — read this before quoting §3

The brief asks for tabulated κ(T) at 4, 77 and 300 K. **A citable κ_Ir(4 K) or
κ_Ir(77 K) could not be obtained from this box.** The three authoritative
sources all 403'd or are paywalled:

* Ho, Powell & Liley, *Thermal Conductivity of the Elements*, J. Phys. Chem.
  Ref. Data **1**, 279 (1972) / **3**, Suppl. 1 (1974) — the recommended-values
  compilation;
* Touloukian *et al.*, TPRC Data Series Vol. 1, *Thermal Conductivity —
  Metallic Elements and Alloys* (DTIC ADA951935 → 403);
* White & Woods, Can. J. Phys. **35**, 248 (1957) and Phil. Trans. R. Soc. A
  **251**, 273 (1959) — the primary 2–300 K κ and ρ measurement on high-purity
  Ir (cdnsciencepub 403; Johnson Matthey / IngentaConnect mirrors 403).

I did **not** invent numbers for them. Instead the chain is run in the
physically equivalent direction below 300 K:

```
briefed :  kappa(T)  --WF-->  sigma(T)  -->  gamma(T)
here    :  rho(T)  =  rho_res  +  rho_ideal(T)   -->  gamma(T)
           kappa(T) = L0 T / rho(T)   reported as the WF OUTPUT
```

This is legitimate because **Wiedemann–Franz at fixed Lorenz number is a
one-to-one map**: κ and σ carry identical information, so nothing is gained or
lost by choosing which end to anchor. It is also *better conditioned* at low
T, because the Lorenz ratio is not 1 everywhere (§2.4). The 300 K row is run
**both** ways as a cross-check and they agree (§3.2).

`rho_ideal(T)` uses the Bloch–Grüneisen form (Ziman, *Electrons and Phonons*,
ch. 9), `ρ ∝ 4(T/Θ)⁵∫₀^{Θ/T} t⁵ dt /[(eᵗ−1)(1−e⁻ᵗ)]`, anchored at
ρ_ideal(293 K) = 5.2 μΩ·cm. It gives ρ_ideal(77 K) = **0.414 μΩ·cm** and
ρ_ideal(4 K) = 3.3e-7 μΩ·cm ≈ 0. **Θ_D sensitivity is nil**: Θ_D = 350 / 420 /
500 K shifts the 0.7 nm film gain at 77 K by +3.588e-4 / +3.704e-4 /
+3.802e-4 orders — a ±3 % change in a number that is itself 4e-4 orders.

### 2.3 κ(T) as this model reports it — and the 4 K RRR bracket

| variant | κ_WF(4 K) | κ_WF(77 K) | κ_WF(300 K) |
|---|---|---|---|
| audit-γ (optical fit, = "nm film incl. non-transport broadening") | 0.47 | 9.1 | 35.4 |
| Matthiessen film (residual 15.47 μΩ·cm) | 0.63 | 11.8 | 35.2 |
| bulk RRR = 10 | 18.8 | 201 | 125 |
| bulk RRR = 100 | 188 | 404 | 136 |
| bulk RRR = 1000 | 1877 | 449 | 137 |

W/(m·K). **This is exactly the brief's point about 4 K being purity-dominated,
quantified: κ(4 K) spans 0.47 → 1877 W/(m·K), a factor of 4000, across the
sample-quality bracket, while κ(300 K) spans only 35 → 137.** At 4 K the
phonon term is gone and κ = L₀T/ρ_res is *nothing but* a readout of sample
purity. The `bulk RRR = 1000` κ(4 K) = 1877 W/(m·K) is the classic pure-metal
low-T conductivity peak; the audit-γ κ(4 K) = 0.47 W/(m·K) is the same formula
told that the material is a dirty 20 μΩ·cm film.

**Caveat, stated loudly:** the `audit-γ` row of that table is a *diagnostic,
not a prediction of a real film's heat transport.* The optical Drude γ absorbs
low-energy interband weight that carries no DC current (§3.2), so L₀T/ρ_optical
understates the true κ. Do not quote κ_WF(audit, 300 K) = 35 W/(m·K) as
"iridium's thermal conductivity".

### 2.4 The Lorenz-number caveat at 77 K

WF is exact only when scattering is elastic. That is true at 4 K (impurity /
boundary scattering) and approximately true at 300 K (large-angle phonon
scattering, T ≫ Θ_D/3). At **77 K = Θ_D/5.5** small-angle inelastic phonon
scattering degrades the thermal current more than the charge current, so
L/L₀ < 1 — for transition metals typically 0.6–0.9. Consequence: a κ(77 K)
converted with L₀ would **underestimate** σ(77 K) by 10–40 %, i.e.
**overestimate** γ(77 K) by the same factor. Because the report anchors on
ρ(T) rather than κ(T) at 77 K, this error does not enter §3–§5 at all — and
even if it did in full, a 40 % γ error at 77 K would move the 0.7 nm energy
by ≲ 1e-4 orders (read off the γ-ladder in §6).

---

## §3 γ(T): derivation and cross-checks

### 3.1 The formula

At fixed ω_p, γ = ε₀ω_p²/σ = ε₀ω_p²ρ. With ω_p = **1.36301e16 rad/s** (audit
fit, held fixed — see §3.4), ε₀ω_p² = 1.64494e21, so

```
gamma [rad/s]  =  1.64494e21 * rho [ohm m]
rho = 1 uohm cm  <->  gamma = 1.645e13 rad/s
```

### 3.2 Cross-check A — γ(300 K) from κ vs from ρ vs from the audit fit

| route | input | γ(300 K) | implied ρ |
|---|---|---|---|
| briefed: κ_CRC(300 K) = 147 W/(m·K), WF | σ = 2.008e7 S/m | **8.191e13 rad/s** | 4.98 μΩ·cm |
| direct: ρ(295 K) = 5.2 μΩ·cm (Jog & Gall) | σ = 1.923e7 S/m | **8.554e13 rad/s** | 5.20 μΩ·cm |
| **audit-grade optical fit (`lifshitz_ref.IR_G`)** | — | **3.39944e14 rad/s** | **20.67 μΩ·cm** |

The two transport routes agree to **4.4 %**, which is the Lorenz ratio
L/L₀ = 147/140.8 = **1.044** at 300 K (gate P4). WF holds for Ir at room
temperature to better than 5 %, and the ±5 % κ uncertainty maps to
γ ∈ [7.80e13, 8.62e13] — inside the spread between the two routes. **The
briefed κ→σ→γ path is validated at 300 K.**

**The discrepancy that matters: the audit-grade optical γ is 3.97× the bulk
transport γ.** Two contributions, both real:

1. **The optical Drude term absorbs low-energy interband weight.** The audit
   fit's lowest oscillator sits at ω₁ = 1.03892e15 rad/s = **0.684 eV**, deep
   in the near-IR, so the Drude and first-interband terms overlap; a fit that
   reproduces ε(iξ) faithfully need not — and here does not — reproduce σ_DC.
   The pair (ω_p, γ) is an *effective* pair.
2. **The source data are films, not crystals.** The audit fit is built on
   Hass 1967 (evaporated), Windt 1988 (sputtered), Schmitt 2022 and Henke
   1993. For a 5 nm Ir layer, Jog & Gall's own Fuchs–Sondheimer parameters
   give ρ = 5.2 × (1 + ⅜ · 7.4/5) = **8.09 μΩ·cm** (specular parameter p = 0,
   epitaxial), plus Δρ_gb = 0.86 μΩ·cm for a polycrystal, plus roughness — so
   a real sputtered nm Ir film is comfortably in the 10–20 μΩ·cm range. The
   audit γ's 20.67 μΩ·cm is *film-like, not anomalous.*

**Which do I adopt?** The **audit γ, unchanged, as the 293 K anchor** — for
three reasons: (i) it is the frozen model of record and the pin
|E_flat,Ir(5 nm)| = 4.12925e-4 J/m² is defined on it (gate P1, reproduced to
1.5e-8 relative); (ii) it is film-like, and T1's object is a nm-scale film
stack, not a single crystal; (iii) it is the *conservative* choice — it makes
cooling buy less, so it cannot manufacture a cryogenic lever. The bulk-crystal
γ's are carried as the explicit optimistic limb.

### 3.3 The variants, and why the film variant is the physical one

```
audit        gamma = 3.39944e14, T-independent (reference; defines E_ref)
film         gamma(T) = eps0 wp^2 [ rho_res_film + rho_ideal(T) ],
             rho_res_film = rho_audit_equiv - rho_ideal(293 K) = 15.47 uohm cm
             (Matthiessen; pinned so gamma(293 K) == gamma_audit exactly, gate P2)
bulk_rrrN    gamma(T) = eps0 wp^2 [ rho_ideal(293)/N + rho_ideal(T) ],  N = 10/100/1000
zero         gamma = 0 -- the T=0 two-fluid / plasma ceiling (Q-68 P4)
```

| variant | γ(4 K) | γ(77 K) | γ(300 K) | ρ_equiv(4 K) |
|---|---|---|---|---|
| audit | 3.3994e14 | 3.3994e14 | 3.3994e14 | 20.67 μΩ·cm |
| **film** | **2.5441e14** | **2.6121e14** | **3.4243e14** | **15.47 μΩ·cm** |
| bulk RRR = 10 | 8.5536e12 | 1.5356e13 | 9.6578e13 | 0.520 μΩ·cm |
| bulk RRR = 100 | 8.5537e11 | 7.6577e12 | 8.8880e13 | 0.052 μΩ·cm |
| bulk RRR = 1000 | 8.5542e10 | 6.8879e12 | 8.8110e13 | 0.0052 μΩ·cm |
| zero | 0 | 0 | 0 | 0 |

**This table is the physics answer to the brief's key question.** For the
film, γ falls by only **25.7 %** from 300 K to 4 K, because 15.47 of the
20.67 μΩ·cm is *residual* — surface scattering (λ_eff = 7.4 nm ≫ a 0.52–5 nm
plate), grain boundaries (Δρ_gb ≈ 0.86 μΩ·cm, measured **T-independent** by
Jog & Gall: 0.86 at 295 K vs 0.84 at 77 K), and the non-transport optical
broadening of §3.2. For the RRR = 1000 crystal γ falls by **1030×**. **Yes,
Matthiessen residual resistivity dominates at 4 K for a real Ir stack — and it
dominates at 300 K too.** A 0.52 nm plate (the N8 record thickness) is 2
atomic layers; the diffusive-transport picture that produces an RRR at all is
already strained there.

Note also γ_film(300 K) = 3.4243e14 > γ_audit = 3.39944e14: the anchor is at
293 K and ρ_ideal(300) > ρ_ideal(293). That is why the 300 K film rows in §5
come out very slightly **below** the reference (−1.2e-5 orders). Kept, not
smoothed.

### 3.4 Why the interband oscillators are held T-independent

Held fixed, on three grounds, and this is the standard treatment:

1. **Literature.** The in-window ab-initio + ellipsometry study of Au/Ag/Cu
   (PRB **96**, 115154 (2017)) states it directly: *"the electron–phonon
   coupling is key to determining the temperature dependence of electron
   lifetime and intraband dielectric function … the temperature dependence of
   the interband dielectric function is mainly determined by the thermal
   expansion effect."* Interband T-dependence is a lattice-constant effect,
   not a scattering effect.
2. **Magnitude.** For Ir, ΔL/L(293→4 K) = 1.4e-3 (Q-68 M2, scaled by
   α_Ir/α_Au). That is a 0.21 % shift in ω_p and an O(10⁻³) shift in oscillator
   positions/strengths. **Q-68 already priced exactly this channel at
   +2.106e-04 orders for Ir at 0.7 nm.** Moving the oscillators here as well
   would **double-count** it; the two reports are additive and the total stays
   under 2e-3 orders.
3. **Fermi smearing is irrelevant.** k_BT = 25.9 meV at 300 K against the
   0.684 eV first-interband onset — a factor 26. Thermal broadening of an
   interband edge is a percent-level effect on ε₂ in a narrow real-frequency
   window; after the Kramers–Kronig transform to the imaginary axis, which
   integrates over all frequencies, it is far below the 1e-3-orders class this
   whole report lives in.

---

## §4 What was computed, and the n = 0 handling

### 4.1 Two channels, deliberately separated

For each (gap, T, γ-variant):

* **(i) damping only** — `lifshitz_ref.lifshitz_E_per_A(d, eps_ir_gamma(γ(T)))`.
  The committed **T = 0** integral, evaluated with the temperature-dependent
  ε. Any change here is purely a material effect.
* **(ii) damping + thermal photons** — `lifshitz_E_per_A_T(d, eps, T)`, the
  physical Matsubara sum at ξ_n = 2πn k_BT/ħ, at the **same** γ(T).
* **baseline for the thermal ratio** — `lifshitz_E_per_A_T0_matsubara(d, eps)`,
  the T → 0 limit of the *same* pipeline (Richardson in the step size). Using
  this rather than the direct integral makes `F(T)/E₀` a pure step-size
  (= temperature) effect: k-grid error, cutoff error and Fresnel evaluation
  are common-mode and cancel. Fitted Richardson exponent p = **1.90–2.02**
  (Euler–Maclaurin h², as it must be); residual 3e-8 (0.7 nm) to 3.5e-7 (5 nm).

Everything else is `lifshitz_ref` verbatim: same Fresnel algebra, same log-k
trapezoid (1e4→1e12 m⁻¹, 400 pts), same ξ cutoff 22.5 c/d. **Gate P0: the ε
closure at the audit γ is bit-identical (deviation exactly 0.0) to
`lifshitz_ref.EPS["Ir"]`.**

### 4.2 The regime — quantitatively

| T | ξ₁ = 2πk_BT/ħ | λ_T = ħc/k_BT | λ_T/s (0.7 nm) | λ_T/s (5 nm) |
|---|---|---|---|---|
| 4 K | 3.2903e12 rad/s | 572.5 μm | 8.18e5 | 1.15e5 |
| 77 K | 6.3338e13 | 29.74 μm | 4.25e4 | 5.95e3 |
| 300 K | 2.4677e14 | 7.633 μm | 1.09e4 | 1.53e3 |

λ_T ≫ s by **3–6 decades** everywhere in this study (gate P7 asserts
λ_T/s > 1e3 in the worst corner, 5 nm / 300 K). The Matsubara sum is
therefore an extremely fine trapezoid on the T = 0 integral, and §5 confirms
the correction is 1e-6–1e-5 orders. **Thermal photons are not a T1 effect at
these gaps; the thermal-Casimir literature's regime of interest (d ≳ λ_T/2π =
1.21 μm) is 3–4 decades away.**

### 4.3 n = 0 sanity

Handled by the frozen, tested machinery (`n0_mode="analytic"`), not
re-derived: vacuum k₀ = 0 exactly so κ = k, with the *material* product
ε k₀² evaluated at a probe ξ = 1 rad/s so the limit is correct for Drude
(→ 0), dielectrics (→ 0) and plasma (→ ω_p²/c²) alike. For our Drude Ir this
gives r_TM(0) = 1, r_TE(0) = 0 — the **Drude prescription**, the repo's model
of record, kept. The 2026-08-26 report pins the resulting n = 0 term against
the closed form ∫k dk ln(1−e^{−2kd}) = −ζ(3)/(4d²) to 4.0e-8 and shows it
carries 0.73 % (0.7 nm) / 0.96 % (5 nm) of the total. Two consistency signs
that the n = 0 term is behaving here: (a) the **γ = 0** rows have thermal
ratio 1.000000000 (0.7 nm) / 0.999999999 (5 nm) — as they must, since a
plasma ε makes the integrand analytic through ξ = 0 and the Euler–Maclaurin
defect collapses; (b) the audit rows reproduce the frozen 2026-08-26 numbers
including the **sign flip** between 2.5 and 3 nm, which is a *diagnostic of
the n = 0 Drude TE turn-on* and would not survive a mishandled n = 0 term.

---

## §5 Results

### 5.1 Full table (actual `scripts/finite_t_floor.py` output, verbatim)

```
==============================================================================
FINITE-TEMPERATURE Ir CASIMIR FLOOR -- gamma(T) from transport data
==============================================================================
wp = 1.363010e+16 rad/s (fixed)   gamma_audit = 3.399440e+14 rad/s
rho implied by audit gamma  = 20.67 uohm cm
rho_ideal(293 K) [bulk]     = 5.20 uohm cm   (Jog & Gall 2021)
film residual (Matthiessen) = 15.47 uohm cm
gamma_DC(bulk, 293 K)       = 8.5536e+13 rad/s   (3.97x below the audit gamma)
gamma from kappa_CRC(300 K) = 8.1911e+13 rad/s

--- gamma(T) and the WF thermal conductivity it implies ---
variant         T(K)   gamma(rad/s)  rho(uOhm cm)  kappa_WF(W/mK)
audit              4     3.3994e+14       20.6662          0.4723
audit             77     3.3994e+14       20.6662           9.091
audit            300     3.3994e+14       20.6662           35.42
film               4     2.5441e+14       15.4662          0.6311
film              77     2.6121e+14       15.8797           11.83
film             300     3.4243e+14       20.8175           35.16
bulk_rrr10         4     8.5536e+12        0.5200           18.77
bulk_rrr10        77     1.5356e+13        0.9335           201.3
bulk_rrr10       300     9.6578e+13        5.8713           124.7
bulk_rrr100        4     8.5537e+11        0.0520           187.7
bulk_rrr100       77     7.6577e+12        0.4655           403.6
bulk_rrr100      300     8.8880e+13        5.4033           135.5
bulk_rrr1000       4     8.5542e+10        0.0052            1877
bulk_rrr1000      77     6.8879e+12        0.4187           448.7
bulk_rrr1000     300     8.8110e+13        5.3565           136.7
zero               4     0.0000e+00        0.0000             inf
zero              77     0.0000e+00        0.0000             inf
zero             300     0.0000e+00        0.0000             inf

--- thermal regime ---
  T =     4 K : xi_1 = 3.2903e+12 rad/s, lambda_T =   572.501 um, lambda_T/s = 8.18e+05 (0.7 nm) / 1.15e+05 (5 nm)
  T =    77 K : xi_1 = 6.3338e+13 rad/s, lambda_T =    29.740 um, lambda_T/s = 4.25e+04 (0.7 nm) / 5.95e+03 (5 nm)
  T =   300 K : xi_1 = 2.4677e+14 rad/s, lambda_T =     7.633 um, lambda_T/s = 1.09e+04 (0.7 nm) / 1.53e+03 (5 nm)

=== s = 0.7 nm   reference |E_flat,Ir| (T=0, audit gamma) = 2.777502e-02 J/m^2 ===
variant         T(K)   |E| T=0 w/ g(T)   |F| Matsubara  thermal ratio  d_orders(eps)  d_orders(tot)
audit              4      2.777502e-02    2.777518e-02    0.999999915    +0.0000e+00    +2.5623e-06
audit             77      2.777502e-02    2.777519e-02    1.000000096    +0.0000e+00    +2.6411e-06
audit            300      2.777502e-02    2.777526e-02    1.000002739    +0.0000e+00    +3.7890e-06
film               4      2.780079e-02    2.780095e-02    0.999999941    +4.0274e-04    +4.0530e-04
film              77      2.779872e-02    2.779889e-02    1.000000069    +3.7043e-04    +3.7304e-04
film             300      2.777428e-02    2.777452e-02    1.000002763    -1.1603e-05    -7.8039e-06
bulk_rrr10         4      2.787788e-02    2.787805e-02    1.000000262    +1.6055e-03    +1.6080e-03
bulk_rrr10        77      2.787568e-02    2.787584e-02    0.999999940    +1.5712e-03    +1.5736e-03
bulk_rrr10       300      2.784973e-02    2.784990e-02    1.000000178    +1.1666e-03    +1.1693e-03
bulk_rrr100        4      2.788038e-02    2.788055e-02    1.000000484    +1.6444e-03    +1.6469e-03
bulk_rrr100       77      2.787818e-02    2.787833e-02    0.999999946    +1.6100e-03    +1.6124e-03
bulk_rrr100      300      2.785217e-02    2.785233e-02    1.000000086    +1.2046e-03    +1.2072e-03
bulk_rrr1000       4      2.788064e-02    2.788080e-02    1.000000527    +1.6483e-03    +1.6509e-03
bulk_rrr1000      77      2.787842e-02    2.787858e-02    0.999999947    +1.6139e-03    +1.6163e-03
bulk_rrr1000     300      2.785241e-02    2.785258e-02    1.000000073    +1.2084e-03    +1.2110e-03
zero               4      2.788066e-02    2.788083e-02    1.000000000    +1.6488e-03    +1.6513e-03

=== s = 5.0 nm   reference |E_flat,Ir| (T=0, audit gamma) = 4.129250e-04 J/m^2 ===
variant         T(K)   |E| T=0 w/ g(T)   |F| Matsubara  thermal ratio  d_orders(eps)  d_orders(tot)
audit              4      4.129250e-04    4.129282e-04    1.000000451    +0.0000e+00    +3.3767e-06
audit             77      4.129250e-04    4.129278e-04    0.999999553    +0.0000e+00    +2.9865e-06
audit            300      4.129250e-04    4.129235e-04    0.999988959    +0.0000e+00    -1.6145e-06
film               4      4.134198e-04    4.134231e-04    1.000000678    +5.2015e-04    +5.2352e-04
film              77      4.133799e-04    4.133825e-04    0.999999351    +4.7814e-04    +4.8094e-04
film             300      4.129108e-04    4.129094e-04    0.999989088    -1.4882e-05    -1.6438e-05
bulk_rrr10         4      4.149792e-04    4.149823e-04    1.000014582    +2.1551e-03    +2.1585e-03
bulk_rrr10        77      4.149299e-04    4.149273e-04    0.999996539    +2.1036e-03    +2.1009e-03
bulk_rrr10       300      4.143864e-04    4.143729e-04    0.999961804    +1.5343e-03    +1.5202e-03
bulk_rrr100        4      4.150378e-04    4.150408e-04    1.000025299    +2.2165e-03    +2.2196e-03
bulk_rrr100       77      4.149858e-04    4.149813e-04    0.999997016    +2.1621e-03    +2.1574e-03
bulk_rrr100      300      4.144359e-04    4.144215e-04    0.999959762    +1.5862e-03    +1.5711e-03
bulk_rrr1000       4      4.150443e-04    4.150470e-04    1.000027335    +2.2233e-03    +2.2261e-03
bulk_rrr1000      77      4.149915e-04    4.149868e-04    0.999997124    +2.1680e-03    +2.1631e-03
bulk_rrr1000     300      4.144409e-04    4.144264e-04    0.999959547    +1.5914e-03    +1.5762e-03
zero               4      4.150451e-04    4.150483e-04    0.999999999    +2.2241e-03    +2.2275e-03

==============================================================================
FLOOR BRACKET  (film = the physically right variant for a nm Ir stack)
==============================================================================
  s = 0.7 nm
    |F| film   4 K : 2.780095e-02 J/m^2  (+4.0530e-04 orders)
    |F| film 300 K : 2.777452e-02 J/m^2  (-7.8039e-06 orders)
    |F| bulk RRR1000, 4 K : 2.788080e-02  (+1.6509e-03 orders)
    |F| gamma = 0 CEILING : 2.788083e-02  (+1.6513e-03 orders)
    ORDERS OF LOSS 4 K -> 300 K, film : -4.1310e-04
    ORDERS OF LOSS 4 K -> 300 K, bulk : -1.6587e-03  (worst-case, film@300 vs bulk@4)
  s = 5.0 nm
    |F| film   4 K : 4.134231e-04 J/m^2  (+5.2352e-04 orders)
    |F| film 300 K : 4.129094e-04 J/m^2  (-1.6438e-05 orders)
    |F| bulk RRR1000, 4 K : 4.150470e-04  (+2.2261e-03 orders)
    |F| gamma = 0 CEILING : 4.150483e-04  (+2.2275e-03 orders)
    ORDERS OF LOSS 4 K -> 300 K, film : -5.3996e-04
    ORDERS OF LOSS 4 K -> 300 K, bulk : -2.2425e-03  (worst-case, film@300 vs bulk@4)

u* PROPORTIONAL SCALING (NOT a re-run of the N8 periodic stack):
  N8 u*(T=0, audit gamma) = 1.4560e+07 J/m^3
  u* x |E|/|E_ref| (film, 4 K           ) = 1.457359e+07 J/m^3   (+4.0530e-04 orders)
  u* x |E|/|E_ref| (film, 300 K         ) = 1.455974e+07 J/m^3   (-7.8039e-06 orders)
  u* x |E|/|E_ref| (bulk RRR=1000, 4 K  ) = 1.461545e+07 J/m^3   (+1.6509e-03 orders)
  u* x |E|/|E_ref| (gamma = 0 ceiling   ) = 1.461547e+07 J/m^3   (+1.6513e-03 orders)

artifact -> data/artifacts/finite_t/finite_t_floor.json
```

### 5.2 The pin

`--check` P1: `|E_flat,Ir(5 nm)|` at the audit γ, T = 0 = **4.129250e-04 J/m²**,
relative deviation from the N8 / promotion-audit pin **1.47e-08** (tolerance
1e-4). Nothing downstream was looked at before this passed.

Full gate battery, all PASS in 4.5 s:

```
  [PASS] P0 eps closure == lifshitz_ref.EPS['Ir']  dev=0.0e+00
  [PASS] P1 |E_flat,Ir(5 nm)| == 4.12925e-4 J/m^2  got 4.129250e-04, rel=1.47e-08
  [PASS] P2 gamma_film(293 K) == gamma_audit  rel=0.0e+00
  [PASS] P3 gamma(4) < gamma(77) < gamma(300)
  [PASS] P4 Lorenz ratio L/L0 at 300 K within 15 % of 1  kappa_WF=140.8 vs CRC 147.0 -> L/L0=1.044, gamma_kappa=8.1911e+13
  [PASS] P5 |E| monotone increasing as gamma -> 0  2.777502e-02 < 2.784865e-02 < 2.787742e-02 < 2.788066e-02
  [PASS] P6 gamma=0 gain at 0.7 nm == Q-68's +1.649e-3 orders  got +1.6488e-03 orders
  [PASS] P7 lambda_T / s >> 1 at every T, both gaps  min lambda_T/s = 1.53e+03 (5 nm, 300 K)
  [PASS] P8 F3 energies finite and negative
CHECK PASS
```

---

## §6 Orders of loss, and which channel dominates

### 6.1 The two channels, isolated

| gap | thermal-photon channel, max &#124;Δ&#124; (orders) | damping channel, realistic swing 4→300 K | ratio | damping channel, worst case | ratio |
|---|---|---|---|---|---|
| 0.7 nm | **1.20e-6** | **4.131e-4** | **344×** | **1.659e-3** | **1382×** |
| 5 nm | **1.76e-5** | **5.400e-4** | **31×** | **2.243e-3** | **128×** |

**Damping wins, by 1.5–3.1 decades.** The thermal-photon channel per variant
(log₁₀ F(T)/E₀ from the same pipeline):

| gap | T | audit γ | film γ |
|---|---|---|---|
| 0.7 nm | 4 K | −3.70e-8 | −2.54e-8 |
| 0.7 nm | 77 K | +4.18e-8 | +3.00e-8 |
| 0.7 nm | 300 K | +1.190e-6 | +1.200e-6 |
| 5 nm | 4 K | +1.96e-7 | +2.95e-7 |
| 5 nm | 77 K | −1.94e-7 | −2.82e-7 |
| 5 nm | 300 K | −4.795e-6 | −4.739e-6 |

Two honest numerical notes. (a) The 4 K entries at 0.7 nm (~3e-8) are *at or
below* the Richardson residual of the T = 0 baseline (2.9e-8–4.3e-8) — read
them as "≲1e-7, indistinguishable from zero", not as measured values. Every
other entry has 20–30× headroom over its residual. (b) The largest thermal
deviation anywhere in the run is **−1.757e-5 orders** (5 nm, 300 K, bulk
RRR = 1000): a *cleaner* metal has a *larger* thermal correction, because the
Drude TE turn-on that generates the Euler–Maclaurin defect sharpens as γ falls.
Still 1e-5.

### 6.2 Why: the Casimir integrand at nm gaps is UV-dominated

γ is a **low-frequency** parameter and a 0.7 nm gap is a **high-frequency**
problem. Two frequency scales, kept distinct — the repo's frozen forensics
give the **band-weighted median ξ = 7.58 eV** for the Ir floor, which is the
weight centroid; c/2s = 141 eV (0.7 nm) / 19.7 eV (5 nm) is the *exponential
cutoff* scale, not the centroid, and no claim here rests on it.

Evaluated at the frozen 7.58 eV median (`ξ = 1.1516e16 rad/s`), audit γ vs
γ = 0:

| quantity | audit γ | γ = 0 | fractional change |
|---|---|---|---|
| γ/ξ | 2.952e-2 | 0 | — |
| ε_Ir(iξ) | 6.579152 | 6.619318 | **+6.11e-3** |
| r² (normal-incidence proxy) | 0.192710 | 0.193790 | **+5.60e-3** |

So a 3 % change in γ/ξ at the band centre becomes a **0.56 % change in
reflectivity**, which integrates down to the **0.38 %** (= +1.649e-3 orders)
γ = 0 ceiling in the energy — a consistent chain, and the damping suppression
in ε is *already* only sub-percent where the weight is. At c/2s = 141 eV the
same comparison gives δr²/r² = +1.58e-4 on an r² of 3.5e-4: the deep-UV tail
contributes essentially nothing either way.

Three consequences: the γ = 0 ceiling **saturates by RRR ≈ 100** (the ladder
runs +1.6444e-3 → +1.6483e-3 → +1.6488e-3 orders for RRR = 100 → 1000 → ∞;
the last decade of purity buys 3.9e-6 orders and perfection buys a further
5e-7); the lever *grows* with s (2.22e-3 at 5 nm vs 1.65e-3 at 0.7 nm, since
lower ξ_c slides toward γ); and therefore **the T1 programme's direction —
smaller s — is the direction that makes cooling matter less.**

### 6.3 The asymmetry: a dirtier film costs more than a cleaner one gains

Because γ enters through γ/ξ_c, the response is one-sided-ish but not
symmetric. Raising γ above the audit value:

| γ | ρ_equiv | Δ orders @0.7 nm | Δ orders @5 nm |
|---|---|---|---|
| ×1 (audit) | 20.7 μΩ·cm | 0 | 0 |
| ×2 | 41.3 | **−1.529e-3** | −1.925e-3 |
| ×4 | 82.7 | −4.294e-3 | −5.288e-3 |
| ×10 | 206.7 | −1.090e-2 | −1.299e-2 |

So a film **twice as resistive** as the audit model costs about as much as the
entire γ → 0 ceiling gains. Even a 10× dirtier film costs only −0.011 orders.
**In both directions this axis is small** — which is the real content of the
result, and it is why the frozen ±0.1411-orders ε-source band (a *different*
uncertainty: the shape of ε across all of frequency space, not just γ) remains
the dominant material systematic by two decades.

---

## §7 Verdict

> **The N8 T = 0 number, u\* = 1.456e7 J/m³, is a realistic upper bound.
> Cryogenic operation cannot exceed it by more than +1.65e-3 orders
> (+0.38 %), for any temperature and any achievable sample purity, because
> the γ = 0 two-fluid/plasma limit is a strict ceiling and it is already
> reached by RRR ≈ 100. For a physically realistic nm-scale Ir film the gain
> from 300 K → 4 K is +4.13e-4 orders (+0.095 %). Temperature is neither a
> lever nor a threat for T1.**

Finite-T u\* bracket, **by proportional scaling of the N8 headline by the flat
|E_flat,Ir| ratio** — this is *not* a re-run of the N8 periodic-stack
calculation (see §8):

| case | u\* (J/m³) | Δ orders vs N8 | orders below 700 kg/m³ |
|---|---|---|---|
| nm Ir film, **300 K** (the buildable case) | **1.455974e7** | −7.80e-6 | 12.63561 |
| nm Ir film, **4 K** | **1.457359e7** | +4.05e-4 | 12.63519 |
| bulk RRR = 1000 crystal, 4 K (counterfactual) | 1.461545e7 | +1.65e-3 | 12.63395 |
| **γ = 0, absolute ceiling (any T, any purity)** | **1.461547e7** | +1.65e-3 | **12.63395** |
| *N8 number of record* | *1.456e7* | *0* | *12.63560* |

The floor of record, **12.6356 orders below 700 kg/m³, moves by at most
0.0017 orders** across the entire 4–300 K × sample-quality space. That is
**83× smaller than the smallest systematic already carried** on the record
(±0.1411 orders, ε-source band) and does not appear at the quoted precision.
No frozen invariant is touched.

Directional consequence, unchanged from Q-68 and now supported by transport
data rather than an RRR knob: **cryogenics is cost-only for T1.** A dilution
refrigerator buys +0.0004 orders on a 12.6-order gap. If cooling is required
for some *other* reason (adhesion, contamination, mechanical stability of a
0.7 nm gap), it costs nothing in Casimir energy — but it must be justified on
those grounds, never on supply.

---

## §8 Limitations — read before quoting

1. **The u\* bracket is a proportional scaling, not a stack re-run.** N8's
   u\* comes from a two-sided layered TMM on the infinite [Ir(t)|vac(s)]
   periodic stack with N3 (nonlocal) and N3b (tunneling) corrections charged.
   I scaled its headline by the **flat half-space** |E_flat,Ir(0.7 nm)| ratio.
   That is defensible because γ enters every interface of the stack the same
   way and the stack's φ = E_add/E_flat is a ratio of nearly identical
   integrals — but it is an assumption, not a computation. A genuine finite-T
   stack number would require re-running `scripts/t1_floor_volumetric.py` with
   γ(T); given the effect is 4e-4 orders, that is not worth the compute.
2. **No κ_Ir(4 K) or κ_Ir(77 K) from a primary compilation.** §2.2 states
   which sources were tried and failed. The 77 K and 4 K rows rest on
   Bloch–Grüneisen + Jog & Gall's 295 K anchor, not on a measured κ. Θ_D
   sensitivity is nil (±3 % of a 4e-4-orders number), but a real
   White & Woods table would be a better input and should be pulled if
   anyone gets library access.
3. **The Lorenz number is assumed = L₀ where WF is used.** Exact at 4 K
   (elastic), 4.4 % off at 300 K (measured, gate P4), unmeasured and probably
   0.6–0.9 L₀ at 77 K. Because the 77 K row is anchored on ρ, not κ, this
   does not propagate — but if anyone re-derives γ(77 K) *from* a κ table
   they must not use L₀ blindly.
4. **The audit γ is not a transport γ.** ρ_equiv = 20.67 μΩ·cm is 3.97× bulk
   Ir. Part of that is genuine nm-film disorder (Jog & Gall's own FS
   parameters put a 5 nm epitaxial layer at 8.1 μΩ·cm, a sputtered polycrystal
   higher) and part is low-energy interband weight absorbed into the Drude
   term. I did not separate the two, and I did not need to: the film variant
   is *pinned* to the audit γ at 293 K, so the reference is exact and only
   the *increment* from cooling uses the transport model.
5. **Thin-film / 2-atomic-layer transport is outside the model's validity.**
   The N8 record plate is t = 0.52 nm ≈ 2 Ir atomic diameters. Boltzmann
   transport with a mean free path (λ_eff = 7.4 nm) is not the right physics
   there. This is one of several reasons the plate-thickness axis is priced
   through the ε-source band and the nonlocal/tunneling corrections (N3/N3b),
   not through γ.
6. **Drude n = 0 prescription, not plasma.** Kept as the model of record. The
   2026-08-26 report bounds the entire Drude-vs-plasma controversy at
   3.1e-8 (0.7 nm) / 3.2e-7 (5 nm) — inside the 1e-5 class this report's
   thermal channel already lives in.
7. **F3 / firewall.** Every quantity here is a static equilibrium Casimir free
   energy. No sampling time, no Ford–Roman inequality engaged, none claimed
   violated. Gate P8 asserts all energies finite and negative. Nothing here
   is an energy source: the stack's positive plate rest-mass density still
   exceeds |ρ\*| by 13.8 orders (N8 §9).

---

## §9 Reproduction

```bash
cd /home/filip/nullbreak && source .venv/bin/activate

# pin battery — 9 gates, ~4.5 s, asserts the 5 nm pin before anything else
python scripts/finite_t_floor.py --check

# full table + artifact — ~40 min on 1 core (the 4 K / 0.7 nm Matsubara sums
# are 2.9e6 terms each); writes data/artifacts/finite_t/finite_t_floor.json
python scripts/finite_t_floor.py

# 5 nm only, ~2 min
python scripts/finite_t_floor.py --quick
```

Run of record: `data/artifacts/finite_t/run.log` (2026-08-31), artifact
`data/artifacts/finite_t/finite_t_floor.json`. CPU-only, no Docker, no
container touched.

## §10 References

* CRC Handbook of Chemistry and Physics, 84th ed., *Thermal Conductivity of
  Metals* — κ_Ir = 147 W/(m·K) at 27 °C. Corroborated: AIST TPDS metal
  thermal-conductivity table; WebElements.
* A. Jog and D. Gall, *Resistivity size effect in epitaxial iridium layers*,
  **J. Appl. Phys. 130, 115103 (2021)**, doi:10.1063/5.0060845 —
  ρ₀(295 K) = 5.2 μΩ·cm, λ_eff = 7.4 ± 1.2 nm, ρ₀λ_eff = (3.8 ± 0.6)e-16 Ω·m²
  (T-independent), Δρ_gb = 0.86 ± 0.19 / 0.84 ± 0.12 μΩ·cm at 295 / 77 K.
* J. M. Ziman, *Electrons and Phonons* (OUP 1960), ch. 9 — Bloch–Grüneisen.
* C. Kittel, *Introduction to Solid State Physics* — Θ_D(Ir) = 420 K.
* C. Y. Ho, R. W. Powell, P. E. Liley, *Thermal Conductivity of the
  Elements*, J. Phys. Chem. Ref. Data **1**, 279 (1972); **3**, Suppl. 1
  (1974) — **cited as the authoritative κ(T) compilation; NOT accessible from
  this box.**
* Y. S. Touloukian *et al.*, TPRC Data Series Vol. 1, *Thermal Conductivity —
  Metallic Elements and Alloys* (Plenum, 1970) — **not accessible (DTIC 403).**
* G. K. White and S. B. Woods, Can. J. Phys. **35**, 248 (1957); Phil. Trans.
  R. Soc. A **251**, 273 (1959) — primary 2–300 K κ and ρ for high-purity Ir;
  **not accessible (publisher 403).**
* PRB **96**, 115154 (2017) — ab-initio + ellipsometry Au/Ag/Cu; the
  intraband-vs-interband temperature-dependence decomposition used in §3.4.
* G. Bimonte, PRA **99**, 052507 (2019) — γ = γ₀/RRR convention; ΔP/|P| = 8e-5
  across a superconducting transition at 100 nm.
* Internal: N8 volumetric floor (2026-08-06), finite-temperature Lifshitz
  (2026-08-26), Q-68 cryogenic Ir (2026-08-29), Ir promotion audit
  (2026-08-06).
