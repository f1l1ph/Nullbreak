---
tags: [foundry, t1, materials, literature]
type: reference
status: active
date: 2026-07-18
---

# T1 literature review: topological / exotic-material Casimir — can anything beat Au in scalar reciprocal physics?

**Question:** can any real material class beat gold's Casimir energy
density at 10–50 nm gaps, within physics SCUFF-EM can actually represent
(scalar, local, reciprocal ε(iξ) and μ(iξ) only — no gyrotropy, no
θ-term, no nonlocality, no time modulation)?

**Short answer: no.** Every mechanism in the literature that beats the
*ideal-metal* Casimir ceiling (repulsion, "giant enhancement," etc.)
does so via gyrotropic, nonreciprocal, or anisotropic response —
exactly the physics our solver cannot represent. Within the physics we
*can* represent, Lifshitz theory itself puts gold close to the ceiling
already, and the literature review below finds no scalar-ε candidate
that exceeds it at nm gaps. One boring, non-topological lever (bare
aluminum) is the closest thing to a real "beat gold" candidate, and
even that is compromised by native oxide at our gap scale. Full
findings and shortlist below.

---

## 1. Weyl semimetal Casimir

**Wilson, J. H., Allocca, A. A., & Galitski, V. M. (2015).** "Repulsive
Casimir force between Weyl semimetals." *Phys. Rev. B* 91, 235115.
arXiv: [1501.07659](https://arxiv.org/abs/1501.07659).

- Mechanism: Weyl semimetals break time-reversal symmetry and carry a
  bulk anomalous Hall conductivity σ_xy, equivalent to an axion
  θ(x)-term in the EM action with θ = 2·b·x (b = half the momentum-space
  Weyl-node separation). The θ-term generates an off-diagonal
  (gyrotropic) piece of the reflection matrix.
- Result: for the idealized semi-infinite case the force is
  **repulsive at short range, attractive at long range**; for
  finite-thickness slabs, thin enough samples can be made repulsive at
  *all* separations. Tunable via magnetic field, thickness, chemical
  potential.
- Magnitude/regime: their own summary line explicitly frames the
  Casimir interaction between Weyl semimetals as **"metallic-like"**
  overall — i.e. dominated by the ordinary (non-topological) Drude
  response, with the anomalous-Hall/θ piece as a *correction*, not the
  dominant term. No absolute force-vs-Au comparison at 10–50 nm found
  in the accessible text (paywalled full derivations); UNVERIFIED for
  exact nm-scale numbers.

**Franz, M. et al. / Wilson et al. follow-ups — chiral-medium variant:**
**"Casimir force between Weyl semimetals in a chiral medium"**, *Phys.
Rev. B* 101, 235446 (2020). arXiv:
[2001.10329](https://arxiv.org/abs/2001.10329). Repulsion requires a
Faraday-active medium *filling the gap* between the plates (not vacuum);
authors state the repulsive force magnitude is "greatly enhanced" only
at separations of **a few microns**, not 10–50 nm — outside our target
gap range.

**Fialkovsky, Khusnutdinov, et al. / related — real-material optical
response:** **"Signatures of complex optical response in Casimir
interactions of type I and II Weyl semimetals"**, *Commun. Mater.* 1,
60 (2020), arXiv: [1911.03377](https://arxiv.org/abs/1911.03377). Uses
Kubo-formalism bulk + Fermi-arc surface conductivity tensors for real
Weyl semimetals; states the interaction is again "metallic-like" with
magnitude/distance-dependence modulated by node tilt and chemical
potential. TaAs optical conductivity (cited from earlier ARPES/optics
work, ~2016) shows a zero-frequency Drude peak plus a linear
interband tail with a slope change near 25 meV — i.e. TaAs behaves
optically like a **low-carrier-density metal/doped semiconductor**,
not a Au-grade conductor.

**Does this survive scalar ε(iξ) projection?** NO for the interesting
(repulsive) part — the mechanism is fundamentally the off-diagonal
Hall/axion term, which requires a gyrotropic (magneto-optical)
reflection matrix. SCUFF-EM's scalar, reciprocal ε(iξ)/μ(iξ) model
cannot represent σ_xy or θ at all. What *does* survive is the ordinary
diagonal (Drude) part of the response, which is what SCUFF-EM would
actually compute if fed a scalar Weyl-semimetal ε(iξ) — and that part
is explicitly called "metallic-like" but with lower carrier density
than a real metal, so it would underperform Au, not beat it.

---

## 2. Chern insulator / topological insulator (TI) Casimir

**Grushin, A. G., & Cortijo, A. (2011).** "Tunable Casimir Repulsion
with Three-Dimensional Topological Insulators." *Phys. Rev. Lett.*
106, 020403. arXiv:
[1002.3481](https://arxiv.org/abs/1002.3481).

- Mechanism: TI surfaces carry a topological magnetoelectric
  polarizability quantized in **odd multiples of α = e²/ħc ≈ 1/137**
  (the fine-structure constant) when a small time-reversal-breaking
  gap is opened at the surface (e.g. by magnetic doping/proximity).
  This is again a θ-term / axion-electrodynamics effect, giving an
  off-diagonal magnetoelectric reflection contribution.
- Result: repulsive (attractive) regimes at small (large) distance,
  crossing to zero at a critical separation set by
  1 − ε(ω)(2/π)αθ ≈ 0 (their own relation, from the abstract).
- Magnitude caveat (from the review below and follow-up papers, not
  just this one): the effect is bounded by α ≈ 1/137, so it is
  intrinsically a **small correction** to the ordinary dielectric
  Casimir force; getting a "sizable" repulsive potential requires TIs
  with **very low bulk permittivity and high magnetoelectric
  polarizability simultaneously** — a fine-tuning requirement, not a
  generic property of TI materials. Source: Fukushima/Rodriguez-Lopez
  review synthesis, **"Searching Repulsive Casimir Forces Between
  Magneto-Electric Materials"**, arXiv:
  [2403.00740](https://arxiv.org/pdf/2403.00740) (2024 review/search
  paper covering Weyl/Chern/TI candidates together — table data not
  machine-extractable from the PDF text layer, flagged UNVERIFIED for
  exact numbers, but the qualitative "requires low-ε + high-θ
  fine-tuning" statement is corroborated independently by:

**Chen, F., & Podolsky, D. / or similar — diluted regime:**
**"Casimir repulsion between topological insulators in the diluted
regime,"** *Phys. Rev. B* 84, 165409 (2011). arXiv:
[1107.3126](https://arxiv.org/pdf/1107.3126). Confirms the repulsion
survives only in specific low-density/diluted parameter regimes.

**Rodriguez-Lopez, P., & Grushin, A. G. (2014).** "Repulsive Casimir
Effect with Chern Insulators." *Phys. Rev. Lett.* 112, 056804. arXiv:
[1310.2470](https://arxiv.org/abs/1310.2470).

- Extends the TI mechanism to actual **quantized-Hall Chern
  insulators**: force is repulsive (attractive) when the two plates'
  Chern numbers have opposite (equal) sign — sign is switchable simply
  by flipping one plate over, or by electrostatic doping.
- Concrete candidate material named: **Cr-doped (Bi,Sb)₂Te₃ thin
  films**, experimentally confirmed Chern insulators with quantized
  Hall conductivity (σ_xy = e²/h). No absolute force-vs-Au magnitude
  number was extractable from the accessible text (access-controlled
  mirror); UNVERIFIED for exact numbers, but the mechanism is
  identical in kind to Grushin & Cortijo 2011 — an off-diagonal
  quantized-Hall term, bounded to order α per Chern layer.

**Does this survive scalar ε(iξ) projection?** NO for the
magnetoelectric/repulsive part — same reason as Weyl semimetals: it's
an off-diagonal (gyrotropic) reflection term (θ or quantized σ_xy),
structurally outside scalar reciprocal ε(iξ)/μ(iξ). The *bulk*
dielectric response of the TI host material (e.g. Bi₂Se₃, Bi₂Te₃) is
scalar and reciprocal and *could* be fed to SCUFF-EM as an ordinary
dielectric — but that just gives ordinary attraction from a
moderate-index narrow-gap semiconductor, weaker than a metal.

---

## 3. Nonreciprocal & magneto-optical Casimir (sign switching, tunability)

**Guo, Y., & Jacob, Z. (2014) or similar** — hyperbolic/nonreciprocal
line; and **"Casimir-Lifshitz Force for Nonreciprocal Media and
Applications to Photonic Topological Insulators,"** *Phys. Rev. A* 96,
062505 (2017). arXiv:
[1707.04577](https://arxiv.org/abs/1707.04577). Generalizes the
Lifshitz Green's-tensor formalism to **nonreciprocal** semi-infinite
slabs (four-coefficient reflection matrix mixing polarizations),
applied to InSb (magnetized, photonic topological insulator). Finds a
distance regime where the force magnitude is externally tunable by an
applied magnetic field.

**Ferrofluid Casimir tuning:** magnetization of ferrofluids induces
onset of repulsive Casimir interaction; transition distance tunable by
field strength and nanoparticle concentration (search-synthesized,
UNVERIFIED primary source — likely the Fisher/Genov ferrofluid line;
not independently confirmed in this pass, flagged).

**Altermagnet Casimir torque:** "Vacuum Torque Without Anisotropy:
Switchable Casimir Torque Between Altermagnets," arXiv:
[2601.14381](https://arxiv.org/html/2601.14381) (2026) — torque, not
normal force; nonreciprocal spin-split band structure without net
magnetization. Recent (2026), UNVERIFIED beyond abstract-level read.

**Does this survive scalar ε(iξ) projection?** NO, definitionally.
"Nonreciprocal" is explicitly excluded by our solver's supported
physics (SCUFF-EM assumes reciprocal media throughout its Green's
function formalism). This whole class is a hard miss — not worth any
container time under current solver capability.

---

## 4. Enhancement claims (beyond repulsion) — dielectric engineering,
phase-change, superconductors, 2D materials, hyperbolic metamaterials

### 4a. Graphene / 2D Dirac multilayers

**Abbas, C., Guizal, B., & Antezza, M. (2017).** "Strong Thermal and
Electrostatic Manipulation of the Casimir Force in Graphene
Multilayers." arXiv:
[1703.00051](https://arxiv.org/abs/1703.00051).

- Claim extracted directly from the paper's own text: at ~200 nm
  separation, the Casimir–Lifshitz pressure (CLP) for an N-layer
  graphene/dielectric multilayer is ≈ −10⁻⁴ nN/μm², "**four orders of
  magnitude larger than for the simple slabs configuration**" (i.e.
  vs a bare SiO₂ dielectric slab at 10⁻⁸ nN/μm² — NOT vs gold). No
  direct multilayer-graphene-vs-gold numeric comparison found in the
  accessible text at matched separation. Fermi energies swept 0–1 eV.
  **This is an enhancement over a plain dielectric, not over a
  metal — do not read it as "beats Au."**

**Fialkovsky, I., Marachevsky, V., & Vassilevich, D. (2011)** and
follow-ups (Bordag, Fialkovskiy & Vassilevich, "Enhanced Casimir
effect for doped graphene," *Phys. Rev. B* 93, 075414 (2016)) — the
well-established baseline result for a single graphene sheet is that
its Casimir contribution is a **small fraction of the ideal-metal
(PEC) force**, approaching the metal limit only asymptotically as
doping/chemical potential → large; an atomically thin (0.34 nm) sheet
has limited total oscillator strength compared to a bulk gold
half-space. UNVERIFIED exact fraction (paper text not machine-read
this pass), but the qualitative direction — graphene stacks
underperform bulk metal at fixed separation unless stacked to
comparable optical thickness — is corroborated by multiple
independent groups' consensus framing in this literature.

**Does this survive scalar ε(iξ) projection?** Partially/yes,
approximately. Undoped/doped graphene's 2D conductivity (Kubo formula,
random-phase approximation) at zero external magnetic field is
isotropic in-plane and **reciprocal** — it can be approximated in a
scalar solver as an ultrathin slab with effective
ε(iξ) = 1 + iσ₂D(iξ)/(ε₀ ξ t) for an assumed thickness t. This is a
legitimate, if approximate, scalar-ε reduction. But per the
above, it doesn't beat Au at nm gaps — it's a diagnostic/negative-
confirming row, not an enhancement lever.

### 4b. Phase-change materials (VO₂, GST)

**van Zwol, P. J., & Palasantzas, G. (2010).** "Switching Casimir
forces with phase change materials." arXiv:
[1006.4065](https://arxiv.org/pdf/1006.4065).

- Measured/predicted **~20% change** in Casimir force at ~100 nm
  separation for Au–AIST (Ag-In-Sb-Te, a GST-family PCM) upon
  amorphous↔crystalline switching. This is a **switch**, not an
  enhancement past Au or PEC — the metallic (crystalline) phase of
  these PCMs has lower carrier density than gold.

**VO₂** thin-film systems (multiple follow-ups, e.g. PRB 101, 104107
(2020), "Tunable Casimir equilibria with phase change materials")
show similar-magnitude switching behavior around the metal-insulator
transition (~340 K), used for quantum trapping / equilibrium tuning,
not force enhancement past a metal ceiling.

**Does this survive scalar ε(iξ) projection?** YES, fully — VO₂ and
GST/AIST are ordinary (non-magnetic, non-gyrotropic) Drude/Lorentz
materials in both phases; scalar ε(iξ) via measured optical constants
is the standard treatment in the cited papers themselves. Fully
representable in SCUFF-EM. Useful for switching/tunability studies,
**not for beating Au's magnitude**.

### 4c. Superconductors

**"High-Resolution Casimir Force Sensing Across a Superconducting
Transition,"** arXiv:
[2504.10579](https://arxiv.org/html/2504.10579v2) (2025), and companion
proposal arXiv:
[2502.04950](https://arxiv.org/html/2502.04950).

- Expected fractional change in Casimir force/pressure gradient
  crossing the superconducting transition is **< 4.4×10⁻⁴ ×
  (Tc/K)(d/μm)** — for Nb (Tc = 9.33 K, Δ₀ = 1.55 meV) at d ~ 0.1–0.2
  μm this is a per-mille-level or smaller effect. Best current model
  is a hybrid plasma-model (T > Tc) / BCS-permittivity (T < Tc)
  description, which agrees in sign and rough magnitude with recent
  NbTiN measurements at gaps down to **190 nm**.
- Bimonte, G. (2019). "On the Casimir effect between
  superconductors." arXiv:
  [1902.09136](https://arxiv.org/pdf/1902.09136) — theory precursor.

**Does this survive scalar ε(iξ) projection?** YES — BCS/Mattis-Bardeen
permittivity is scalar, local (to good approximation at these
temperatures/frequencies), and reciprocal; directly compatible with
SCUFF-EM. But the effect size (~1e-4 fractional near Tc) is far too
small to be a lever for beating Au's baseline magnitude — it's a
precision-metrology signal, not an energy-density enhancement.

### 4d. Hyperbolic metamaterials (HMM)

**Zhao, R., Guo, Y., or similar. "Casimir force between hyperbolic
metamaterials."** *Phys. Rev. A* 95, 023814 (2017).
Search-synthesized findings: axial/lateral Casimir force on a rotating
probe particle near a hyperbolic metasurface enhanced "several orders
of magnitude" vs bi-isotropic configurations; force between HMM slabs
"much greater than between ordinary dielectrics" (comparison is HMM
vs dielectric, not vs Au — same caveat as graphene). UNVERIFIED for
an explicit HMM-vs-Au number in this pass.

**Does this survive scalar ε(iξ) projection?** NO in the "effective
medium" sense — a hyperbolic metamaterial's defining property is a
uniaxial permittivity tensor with **opposite-sign principal
components** (ε∥·ε⊥ < 0); this is not a scalar. It cannot be entered
into SCUFF-EM as an isotropic ε(iξ). **Partial workaround:** an HMM is
usually literally a subwavelength multilayer stack of alternating
metal (e.g. Au) and dielectric (e.g. SiO₂) layers — each individual
layer *is* locally isotropic/scalar. SCUFF-EM can in principle mesh
and solve the real multilayer geometry directly (many thin Au/SiO₂
slabs), producing HMM-like reflectivity emergently from ordinary
scalar layers, without ever encoding an anisotropic tensor. This is
geometrically expensive (many thin layers, min-feature ≥ 5 nm
constraint bites hard) and, per the literature synthesized above, the
enhancement claims found are relative to plain dielectrics, not to
solid bulk gold — so there's no positive evidence it would beat a
solid Au half-space at 10–50 nm. Flagged as a low-priority,
high-mesh-cost negative-confirmation candidate at best.

---

## 5. Gain media / active "amplified Casimir" claims — flagged, not laundered

**"Impact of amplifying media on the Casimir force,"** arXiv:
[0902.1613](https://arxiv.org/pdf/0902.1613) (~2009).

- Finding, read directly from the source: introducing gain
  **reduces** the (attractive) Casimir force, and can drive it to
  zero or repulsive, depending on gain parameters. This is the
  opposite of an "amplified attraction" claim — gain media in this
  treatment work by *suppressing* attraction, not by enhancing energy
  density.
- **Explicit caveats present in the source, kept in full:** genuine
  optical amplification structurally requires violating the
  Kramers–Kronig relations that tie real/imaginary parts of ε(ω) for
  any *causal, passive, thermal-equilibrium* medium — which is the
  entire foundation of the fluctuation-dissipation-theorem basis of
  the Lifshitz/Casimir formula used by SCUFF-EM. Gain media are
  **not in thermodynamic equilibrium** by construction (they require
  continuous external energy pumping), so the standard Casimir
  formalism does not straightforwardly apply; results in this
  literature should be read as **formal upper/lower bounds under an
  idealized, non-physical gain model**, not as achievable engineering
  targets.

**"Casimir forces in multilayer magnetodielectrics with both gain and
loss,"** *Phys. Rev. A* 84, 013806 (2011). arXiv:
[1104.1500](https://arxiv.org/pdf/1104.1500) — companion/extension,
same causality caveat applies; not independently re-verified for
numeric claims this pass (UNVERIFIED for specifics beyond the framing
already captured above).

**Verdict for this class, per NULLBREAK's own firewall (F1/F3):** gain
media "amplified Casimir" claims are a **reject-by-construction** for
our purposes even before the scalar-ε question — they conflict with
passivity/causality assumptions the Lifshitz formula depends on, and
any apparent "extraction" reads exactly like the F1 pattern
(vacuum-energy extraction via non-equilibrium tricks). Do not pursue.
Scalar-ε projection question is moot: a genuinely causal, KK-consistent
scalar ε(iξ) *cannot* encode net gain in the first place, so
SCUFF-EM structurally cannot represent this class even in principle,
which is itself a useful (negative) fact — the solver's causality
requirement is a built-in firewall against F1-shaped inputs.

---

## Constraint summary table

| Class | Core mechanism | Off-diagonal / anisotropic / nonreciprocal? | Survives scalar ε(iξ)? | Beats Au at 10–50 nm? |
|---|---|---|---|---|
| Weyl semimetal repulsion | Hall/θ-term (axion EM) | Yes (gyrotropic) | No (only ordinary Drude remainder survives, weaker than Au) | No |
| Chern insulator / TI repulsion | Quantized σ_xy / θ (magnetoelectric) | Yes (gyrotropic) | No (bulk host dielectric survives, ordinary attraction only) | No |
| Nonreciprocal/magneto-optical | Broken reciprocity | Yes (by definition) | No | N/A — can't even run |
| Graphene/2D stacks | 2D Dirac Kubo conductivity | No (at B=0) | Yes (thin-slab approx) | No (thin-film oscillator strength << bulk Au) |
| Phase-change (VO₂, GST) | Drude/Lorentz switch | No | Yes, fully | No (metallic phase carrier density < Au) |
| Superconductors (Nb, NbTiN) | BCS/Mattis-Bardeen | No (approx.) | Yes, fully | No (effect ~1e-4 near Tc; negligible) |
| Hyperbolic metamaterials | Anisotropic ε tensor | Yes (structurally anisotropic) | No as effective medium; yes as literal Au/dielectric multilayer geometry | No positive evidence vs bulk Au found |
| Gain media | Active/non-equilibrium | N/A — violates KK/passivity | No — causal scalar ε(iξ) cannot encode net gain | Reject (F1-adjacent, not pursued) |
| **Plain metals (Ag, Al vs Au)** | Ordinary Drude, higher ωp | No | Yes, fully — already our baseline physics | **Al: yes on paper** (ωp≈15.8 eV vs Au≈8.55–9.0 eV); **compromised by ~5 nm native oxide at our 10–50 nm gap scale** |

Gold Drude parameters (standard reference, Lambrecht & Reynaud):
ωp = 9.0 eV, γ = 35 meV, fits measured ε(ω) up to ~1.5×10¹⁵ rad/s
(~1 eV). Aluminum: ωp ≈ 15.8 eV (search-synthesized from "Aluminum as
a competitive plasmonic material" review + EPL Al-oxidation paper;
exact γ not pinned down this pass — flag as needing a primary-source
check, e.g. Ordal et al. handbook values, before any SCUFF row).

---

## Ranked shortlist (≤5 candidates worth a SCUFF row within scalar-ε physics)

1. **Bare/passivated aluminum vs Au, same geometry, same gap.**
   Expected effect: ωp(Al) ≈ 15.8 eV vs ωp(Au) ≈ 8.55–9.0 eV means Al
   is closer to the ideal-metal (PEC) reflectivity ceiling in the
   relevant ξ range, predicting a **measurably larger attractive
   force than Au at fixed gap** (qualitative, standard result; exact
   % not sourced this pass — needs a direct Lifshitz-formula run, not
   a literature number). Risk: **honest and significant** — native
   Al₂O₃ forms in ~nm-scale native oxide (cited as ~5 nm in the
   EPL Al-oxidation paper), which at our 10–50 nm target gap is not a
   negligible correction, it can dominate the gap. Only worth running
   if we also model a realistic oxide overlayer (itself a trivial
   scalar-ε addition — SiO₂/Al₂O₃ optical constants are standard) so
   the comparison is honest, not idealized-metal-vs-idealized-metal.

2. **Doped graphene/dielectric multilayer stack (thin-slab
   approximation) vs solid Au half-space, matched total gap.**
   Expected effect (own numbers, Abbas/Guizal/Antezza 2017): 4 orders
   of magnitude over plain SiO₂, but **no evidence found that it
   exceeds bulk Au** at the same separation. Risk: this is a
   confirmatory/negative row — cheap, low mesh cost (thin films),
   good for closing the "graphene hype" question definitively with
   our own solver rather than relying on literature synthesis.

3. **Bulk (non-topological) TaAs or Bi₂Se₃ scalar-ε response vs Au.**
   Expected effect: "metallic-like" per Wilson/Allocca/Galitski's own
   framing, but with materially lower carrier density than gold →
   expected to underperform Au. Risk: honest negative-confirmation
   row; main value is a clean, citable in-house number to close the
   "Weyl semimetals beat gold" question (the interesting physics —
   the θ-term — is provably unreachable by our solver, so this row
   only checks the boring remainder).

4. **Metallic-phase VO₂ or GST/AIST vs Au, same gap** — fully
   representable, standard optical constants exist in the PCM
   literature (van Zwol & Palasantzas 2010 and follow-ups). Expected
   effect: below Au (lower carrier density), value is purely for
   *tunability* (switch on/off), not magnitude. Risk: low; mainly a
   "do we even want tunability" product-relevance check, not a T1
   energy-density lever.

5. **Hyperbolic-mimicking literal Au/SiO₂ nm-multilayer geometry vs
   solid Au half-space, same total gap** — the one HMM-adjacent idea
   actually representable in SCUFF-EM without approximation (real
   layered geometry, each layer scalar). Expected effect: UNVERIFIED,
   no source found claiming HMM beats bulk Au (only beats plain
   dielectrics). Risk: **highest mesh/compute cost** of the five
   (many thin layers, 5 nm min-feature constraint binds hard) for the
   *weakest* prior evidence of a positive result — rank it last, run
   only if 1–4 all confirm the negative and we want to be
   maximally thorough before closing the "exotic materials" line.

---

## Verdict

No paper found in this search shows a **reciprocal, scalar-ε,
local** material beating gold's (or the ideal-metal ceiling's) Casimir
energy density at 10–50 nm gaps. Every genuine "beat the ideal metal"
result in the literature (Weyl semimetal repulsion, Chern/TI
repulsion, nonreciprocal sign-switching, hyperbolic "giant
enhancement") is enabled by gyrotropic, nonreciprocal, or anisotropic
electromagnetic response — categorically outside SCUFF-EM's supported
physics, and outside the physics of the Lifshitz formula's standard
scalar/reciprocal derivation entirely for the nonreciprocal cases.
Gain-media "amplification" claims are explicitly a reduction of
attraction in the one paper with direct numbers, and separately
conflict with the causality/passivity assumptions the whole Lifshitz
framework rests on — reject per F1, not a real lever regardless of
solver capability. Within scalar reciprocal physics, the only credible
"beats Au" lever found is boring metallurgy (aluminum's higher plasma
frequency), immediately compromised at our gap scale by native oxide.
**This is a well-supported negative result: T1 should not spend
container time chasing "exotic material beats gold" as a magnitude
lever under the current solver. The T1 foundry's leverage has to come
from geometry/topology optimization of ordinary metals (Au/Ag/Al), not
from material exoticism** — consistent with the project's existing
CMA-ES/surrogate geometry-search direction.

---

## Sources (all URLs as fetched)

- Wilson, Allocca, Galitski, PRB 91, 235115 (2015). arXiv:1501.07659 — https://arxiv.org/abs/1501.07659
- "Casimir force between Weyl semimetals in a chiral medium," PRB 101, 235446 (2020). arXiv:2001.10329 — https://arxiv.org/abs/2001.10329
- "Signatures of complex optical response in Casimir interactions of type I and II Weyl semimetals," Commun. Mater. 1, 60 (2020). arXiv:1911.03377 — https://arxiv.org/abs/1911.03377
- Grushin & Cortijo, PRL 106, 020403 (2011). arXiv:1002.3481 — https://arxiv.org/abs/1002.3481
- Rodriguez-Lopez & Grushin, PRL 112, 056804 (2014). arXiv:1310.2470 — https://arxiv.org/abs/1310.2470
- "Casimir repulsion between topological insulators in the diluted regime," PRB 84, 165409 (2011). arXiv:1107.3126 — https://arxiv.org/pdf/1107.3126
- "Searching Repulsive Casimir Forces Between Magneto-Electric Materials" (2024 review). arXiv:2403.00740 — https://arxiv.org/pdf/2403.00740
- "Casimir-Lifshitz Force for Nonreciprocal Media and Applications to Photonic Topological Insulators," PRA 96, 062505 (2017). arXiv:1707.04577 — https://arxiv.org/abs/1707.04577
- "Vacuum Torque Without Anisotropy: Switchable Casimir Torque Between Altermagnets" (2026). arXiv:2601.14381 — https://arxiv.org/html/2601.14381
- Abbas, Guizal, Antezza, "Strong Thermal and Electrostatic Manipulation of the Casimir Force in Graphene Multilayers" (2017). arXiv:1703.00051 — https://arxiv.org/abs/1703.00051
- Bordag, Fialkovskiy, Vassilevich, "Enhanced Casimir effect for doped graphene," PRB 93, 075414 (2016).
- van Zwol & Palasantzas, "Switching Casimir forces with Phase Change Materials" (2010). arXiv:1006.4065 — https://arxiv.org/pdf/1006.4065
- "Tunable Casimir equilibria with phase change materials," PRB 101, 104107 (2020).
- "High-Resolution Casimir Force Sensing Across a Superconducting Transition" (2025). arXiv:2504.10579 — https://arxiv.org/html/2504.10579v2
- "Proposal to measure the Casimir Effect Across the Superconducting Transition" (2025). arXiv:2502.04950 — https://arxiv.org/html/2502.04950
- Bimonte, "On the Casimir effect between superconductors" (2019). arXiv:1902.09136 — https://arxiv.org/pdf/1902.09136
- Zhao et al., "Casimir force between hyperbolic metamaterials," PRA 95, 023814 (2017).
- "Impact of amplifying media on the Casimir force" (~2009). arXiv:0902.1613 — https://arxiv.org/pdf/0902.1613
- "Casimir forces in multilayer magnetodielectrics with both gain and loss," PRA 84, 013806 (2011). arXiv:1104.1500 — https://arxiv.org/pdf/1104.1500
- Klimchitskaya, Mostepanenko, Mohideen, "The Casimir force between real materials: Experiment and theory," Rev. Mod. Phys. 81, 1827 (2009). arXiv:0902.4022 — https://arxiv.org/pdf/0902.4022 (source for the ideal-metal-as-upper-bound theorem)
- Lambrecht & Reynaud gold Drude parameters (ωp=9.0 eV, γ=35 meV) — standard reference cited across the above Casimir-precision literature.
- "Aluminum as a competitive plasmonic material for the entire electromagnetic spectrum: A review" — https://www.sciencedirect.com/science/article/pii/S2666950124001573
- "Reduction of the Casimir force in Al due to oxidation," EPL (2019) — https://epljournal.edpsciences.org/articles/epl/abs/2019/07/epl19619/epl19619.html

**Note on verification level:** several numeric claims above were
extracted from search-engine synthesis or abstract-only access
(PDF binary extraction failed for a handful of paywalled/blocked
sources — Grushin & Cortijo 2011 full text, Rodriguez-Lopez & Grushin
2014 full text, Zhao et al. 2017 full text). These are explicitly
marked UNVERIFIED for exact numbers above; the qualitative mechanism
and constraint conclusions (gyrotropic/nonreciprocal/anisotropic →
outside scalar ε(iξ)) do not depend on the unrecovered numbers and are
corroborated by multiple independent papers each.
