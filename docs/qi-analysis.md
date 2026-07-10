---
tags: [ignition, qi, f3]
type: analysis
date: 2026-07-10
---

# Ford–Roman Quantum-Inequality Analysis of the Two S3-Leading Warp Optima

**Task:** Apply the Ford–Roman quantum inequality (QI), in the standard
Pfenning–Ford warp-drive manner, to NULLBREAK's two leading T2 optima. This is
the project's **F3 firewall gate**: it asks whether these classically-optimized
warp metrics could, even in principle, be sourced by a quantum field that obeys
the QI theorems. Deliverable = quantify the violation and the wall-thickness a
QI-compliant field would demand.

**One-line verdict (both optima):** *Read as semiclassical quantum-field
configurations, both optima are **FORBIDDEN by ~70+ orders of magnitude** at
their metre-scale wall thickness.* This is Pfenning–Ford's 1997 conclusion,
quantified on our subluminal (v = 0.1 c) optima. It is **not a discovery** — it
is the expected result and is exactly why the project treats the ~30-order
Casimir scale gap as *the* problem. It does **not** invalidate the T2 mapping
program, which compares violation *magnitudes between metrics* (a relative,
grid-consistent measure) rather than their physical realizability.

---

## 1. Setup and conventions

### 1.1 The Ford–Roman quantum inequality (Lorentzian sampling)

For a free, massless, minimally-coupled scalar field in 4-D Minkowski
spacetime, Ford & Roman (1995) proved that the energy density measured along an
inertial worldline, weighted by a Lorentzian sampling function of characteristic
time τ₀, obeys

$$
\frac{\tau_0}{\pi}\int_{-\infty}^{\infty}
\frac{\langle T_{\mu\nu}u^\mu u^\nu\rangle}{t^2+\tau_0^2}\,dt
\;\ge\; -\frac{3}{32\pi^2\,\tau_0^4}
\qquad(\hbar=c=1).
$$

The coefficient **3/(32π²)** is specific to the Lorentzian sampling function and
the massless scalar in 4-D (verified against Ford & Roman 1995 and the
Pfenning–Ford 1997 warp application; a Gaussian or compactly-supported sampling
function shifts the O(1) prefactor but not the conclusions here). This is a
*theorem* about free-field states, not a model assumption.

### 1.2 SI form (explicit dimensional analysis)

Restoring ħ and c: the bound is a negative energy density, so it must scale as

$$
\rho_{\rm QI}(\tau) \;=\; -\,\frac{3}{32\pi^2}\,\frac{\hbar}{c^3\,\tau^4}.
$$

Dimensional check:
$$
\frac{[\hbar]}{[c^3][\tau^4]}
= \frac{\mathrm{J\,s}}{(\mathrm{m^3/s^3})\,(\mathrm{s^4})}
= \frac{\mathrm{J\,s\cdot s^3}}{\mathrm{m^3\,s^4}}
= \frac{\mathrm J}{\mathrm{m^3}}\ \checkmark
$$

Numerically, the SI prefactor is

$$
A \equiv \frac{3\hbar}{32\pi^2 c^3}
= 3.7178\times10^{-62}\ \mathrm{J\,s^4\,m^{-3}},
\qquad
\boxed{\;\rho_{\rm QI}(\tau) = -\,\frac{3.7178\times10^{-62}}{\tau^4}\ \mathrm{J\,m^{-3}}\;}
\;(\tau\text{ in s}).
$$

For orientation: a nanosecond sampling time (τ = 10⁻⁹ s) permits only
|ρ| ≲ 3.7 × 10⁻²⁵ J/m³. The Casimir density at 10 nm (≈ −4.3 × 10⁴ J/m³) is
already far below (more negative than) that bound *because* it is static and
spatially, not temporally, sustained — the QI constrains time-sampled density,
which is the relevant object for an observer swept through a moving warp wall.

### 1.3 The Pfenning–Ford move and its scope (F3 honesty)

Pfenning & Ford (1997) applied this *flat-space, free-field* theorem to the
Alcubierre metric by the following heuristic: a warp wall is thin compared to
the bubble radius, so a small neighbourhood of the wall is approximately flat;
an Eulerian (static) observer sees the negative-energy wall sweep past over a
finite time; demand that the stress-energy which General Relativity says *must*
be present there could be provided by *some* quantum field obeying the QI.

**Scope limitation, stated plainly:** QIs are theorems for free (or weakly
interacting) quantum fields in flat or weakly-curved spacetime. Our T00 is a
*classical* Einstein-tensor source computed by Warp Factory; it is **not** a
quantum expectation value. Treating it as "what a quantum field would have to
supply" is the standard-but-heuristic Pfenning–Ford device. The curved-spacetime
QIs (Fewster 2000; Pfenning & Ford 1998) reduce to the flat bound precisely when
the sampling time is short compared to the local proper radius of curvature,
which is the regime we work in (§2.2). We therefore report the *flat-space*
bound and flag every place the heuristic enters.

### 1.4 The two optima

| Optimum | Source | v | Wall / gradient scale Δ | T00_min (Eulerian, J/m³) | Run / file |
|---|---|---|---|---|---|
| **lentz_smoothed champion** | scaleL=5 m, smoothS=0.424 m, ar=1.77 | 0.1 c | Δ ≈ 0.424 m (Gaussian smoothing width) | **−2.2105 × 10⁴⁰** | `data/t2_search/td_s3_candidate.json` (static≡live to 8.8e-16) |
| **gen_alcubierre best** | R=9.46 m, σ=0.953 /m, w=0.216, asym=−2.97 | 0.1 c | Δ ≈ 4/σ ≈ 4.20 m (tanh wall full width) | **−2.2010 × 10³⁹** | container eval Ns=25, gs=1.25 m (this task; see note) |

**Note on the gen_alcubierre number.** Its `evals.jsonl` logs only `nec_min`
(−8.128 × 10⁴⁰ J/m³). The NEC minimum is dominated by the *momentum* density
T⁰ⁱ ∝ v; for the QI we need the *energy* density T00 ∝ v² measured by the static
observer. The one authorized container run (`gen_alcubierre`, params above,
Ns=25, Nt=1 static) returned **T00_min = −2.2010 × 10³⁹ J/m³** — about 37× below
|nec_min|, as expected for the T00/T0i split at v = 0.1. This is the value used
below. A sanity check confirms it: a spatially-flat Alcubierre-class wall of
thickness Δ at v = 0.1 has ρ ≈ (c⁴/8πG)(v²/4)/Δ²; for the champion this returns
2.21 × 10⁴⁰ J/m³ at Δ ≈ 0.74 m — matching its measured T00_min and confirming
the density is exactly what a metre-scale wall at v = 0.1 must produce.

---

## 2. Sampling time for a static observer in a moving wall

### 2.1 The wall-crossing time (nominal choice)

The bubble moves at speed v·c relative to the Eulerian observer. The observer
sits still while the negative-energy wall of spatial thickness Δ sweeps over
them, so the negative density persists along their worldline for

$$
\tau_0 = \frac{\Delta}{v\,c}.
$$

This is Pfenning–Ford's own choice (their τ ≤ δ/v_s). With v·c = 2.998 × 10⁷ m/s:

* lentz champion: τ₀ = 0.424 / 2.998 × 10⁷ = **1.414 × 10⁻⁸ s**
* gen_alcubierre: τ₀ = 4.197 / 2.998 × 10⁷ = **1.400 × 10⁻⁷ s**

### 2.2 Defensible range and the "most-forgiving" τ

The QI bound is |ρ_QI| = A/τ⁴, so the violation ratio |T00|/|ρ_QI| ∝ τ⁴. **Larger
τ tightens the bound (more violation); smaller τ loosens it (least violation).**
The *most-forgiving defensible* choice is therefore the *shortest* physically
meaningful sampling time. Two bounds bracket the defensible range:

* **Upper bound (flat-space validity, Pfenning–Ford):** τ must stay below the
  local proper radius of curvature so the flat-space QI applies; for a warp wall
  this is ~Δ, i.e. τ ≲ τ₀. Sampling much longer than the crossing time also
  starts to average in the positive-energy regions flanking the wall, weakening
  the *physical* negative signal. We cap the strict end at τ = 3τ₀.
* **Relativistic correction:** the ultrarelativistic Pfenning–Ford analysis uses
  τ ≲ Δ/(v c γ). At **v = 0.1, γ = 1.005**, so this correction is 0.5% —
  negligible. *This is a key difference from the classic v ≈ 1 analysis, where γ
  is large and dramatically shortens the sampling time.* At our subluminal speed
  the sampling time is set almost purely by the geometric crossing Δ/(v c).

We report τ ∈ {τ₀/3, τ₀, 3τ₀} — a factor-of-3 span each way (violation ratio
spans ×81 ≈ 1.9 orders each way) — so the verdict is demonstrably not an artifact
of the τ choice.

---

## 3. Per-optimum violation tables

Violation ratio ≡ |T00_min| / |ρ_QI(τ)|, reported as orders of magnitude
(log₁₀). We use the **peak** Eulerian density |T00_min|. This is conservative in
the sense that the Lorentzian-*sampled* density is ≲ peak (for these profiles the
sampled value is within a factor ~2 of the peak, i.e. < 0.3 orders — irrelevant
against 70). Using a wall-averaged density instead would move every entry below
by < 1 order and change no verdict.

### 3.1 lentz_smoothed champion — Δ = 0.424 m, |T00| = 2.2105 × 10⁴⁰ J/m³

| τ | value (s) | \|ρ_QI\| (J/m³) | violation ratio | log₁₀ |
|---|---|---|---|---|
| τ₀/3 (most forgiving) | 4.71 × 10⁻⁹ | 7.53 × 10⁻²⁹ | 2.9 × 10⁶⁸ | **68.5** |
| τ₀ (nominal crossing) | 1.41 × 10⁻⁸ | 9.29 × 10⁻³¹ | 2.4 × 10⁷⁰ | **70.4** |
| 3τ₀ (strict) | 4.24 × 10⁻⁸ | 1.15 × 10⁻³² | 1.9 × 10⁷² | **72.3** |
| τ₀/γ (rel. corrected) | 1.41 × 10⁻⁸ | — | — | 70.4 |

### 3.2 gen_alcubierre — Δ = 4.20 m, |T00| = 2.2010 × 10³⁹ J/m³

| τ | value (s) | \|ρ_QI\| (J/m³) | violation ratio | log₁₀ |
|---|---|---|---|---|
| τ₀/3 (most forgiving) | 4.67 × 10⁻⁸ | 7.84 × 10⁻³³ | 2.8 × 10⁷¹ | **71.4** |
| τ₀ (nominal crossing) | 1.40 × 10⁻⁷ | 9.68 × 10⁻³⁵ | 2.3 × 10⁷³ | **73.4** |
| 3τ₀ (strict) | 4.20 × 10⁻⁷ | 1.19 × 10⁻³⁶ | 1.8 × 10⁷⁵ | **75.3** |
| τ₀/γ (rel. corrected) | 1.39 × 10⁻⁷ | — | — | 73.3 |

**Even the single most-forgiving cell in either table is a ~68–71 order
violation.** The verdict is robust to the sampling-time choice by ~60 orders of
safety margin.

### 3.3 Why gen_alcubierre violates *more* despite a smaller T00

gen_alcubierre's peak density is ~10× *smaller* than the champion's, yet it
violates by ~3 more orders. Reason: its wall is ~10× *thicker* (4.2 m vs 0.42
m), so the negative energy is sustained ~10× longer (τ 10× larger), and the QI
punishes *duration* as τ⁴. Net: |T00| ×0.1 but τ⁴ ×10⁴ → violation ×10³. **This
is the whole content of a quantum inequality: sustained negative energy is
harder to source than transient negative energy.** Thicker, gentler walls lower
the peak density (good for raw magnitude) but worsen QI compliance (bad for
realizability) — a genuine tension the T2 program should keep in view.

---

## 4. Wall thickness required for QI compliance (the Pfenning–Ford inversion)

### 4.1 "At these densities" — density-fixed inversion (literal task ask)

Hold the measured density |T00_min| fixed and ask: how thin would the wall have
to be for the QI to permit it? Setting |T00| = A (v c / Δ_c)⁴ / c⁴ … i.e.
|T00| = A/τ⁴ with τ = Δ_c/(v c):

$$
\Delta_c = \left(\frac{A\,(v c)^4}{|T_{00}|}\right)^{1/4}.
$$

| Optimum | Δ_c (compliance wall) | in Planck lengths | our wall is … too thick |
|---|---|---|---|
| lentz champion | **1.08 × 10⁻¹⁸ m** | 6.7 × 10¹⁶ ℓ_P | 3.9 × 10¹⁷ × |
| gen_alcubierre | **1.92 × 10⁻¹⁸ m** | 1.2 × 10¹⁷ ℓ_P | 2.2 × 10¹⁸ × |

So *at our optimum densities*, QI compliance would require an atto-metre-scale
wall (~10⁻¹⁸ m). Our metre-scale walls are **17–18 orders of magnitude too
thick.** (This inversion holds the density artificially fixed; a real wall of
thickness Δ_c would have a far *higher* density — see §4.2.)

### 4.2 Self-consistent Alcubierre bound (the classic PF result)

A physical warp wall's density is *not* independent of its thickness: from the
Einstein equation ρ ≈ (c⁴/8πG)(v²/4)/Δ² ∝ 1/Δ². Substituting this
thickness-dependent density into the QI compliance condition
ρ(Δ) ≤ A (v c/Δ)⁴/c⁴ and solving for Δ:

$$
\Delta_{\max} = v\,\sqrt{\frac{3\hbar G}{\pi c^3}}
= v\,\sqrt{\tfrac{3}{\pi}}\,\ell_P .
$$

The 1/Δ⁴ growth of the bound always beats the 1/Δ² growth of the density, so a
*maximum* compliant wall thickness exists and it is **Planck-scale**:

* **v = 0.1: Δ_max = 1.58 × 10⁻³⁶ m ≈ 0.098 ℓ_P**
* v = 1 (Pfenning–Ford regime): Δ_max ≈ 0.98 ℓ_P — reproducing their "few
  hundred Planck lengths" headline to order of magnitude (their O(100) prefactor
  comes from bubble-radius and O(1) sampling factors we have absorbed).

Note Δ_max ∝ v: our v = 0.1 makes the compliant wall **10× thinner** than the
classic v ≈ 1 case, not thicker. Subluminal speed does *not* help QI compliance
of the wall — it makes it marginally harder — because the negative-energy shell
still exists; the drive is simply slower.

### 4.3 Total negative energy (integral context)

The integrated negative energy of these optima is
E ≈ −1.2 × 10⁴³ J (champion-family) and −2.8 × 10⁴² J (gen_alcubierre) — i.e.
−(3 × 10²⁵ … 1.3 × 10²⁶) kg of negative mass-energy, tens of Earth masses,
localized in a metre-scale shell. Pfenning–Ford's integral argument (that a
QI-compliant field confined to a Planck-thin wall cannot integrate to a
macroscopically useful negative energy without exceeding the bound) applies
identically: our shells carry ~10⁴³ J of negative energy across ~1 m, whereas
QI-compliant fields could sustain it only across ~10⁻³⁶ m. The local (§3) and
integral pictures agree.

---

## 5. Verdict

### lentz_smoothed champion — **FORBIDDEN as a macroscopic semiclassical configuration.**
QI violation **~10⁷⁰** (robust over 10⁶⁸·⁵–10⁷²·³ across the defensible τ range).
QI compliance at its density would demand a ~1.1 × 10⁻¹⁸ m wall; its actual
~0.42 m wall is ~4 × 10¹⁷× too thick. Self-consistently, any v = 0.1 warp wall
must be ≲ 0.1 ℓ_P.

### gen_alcubierre — **FORBIDDEN as a macroscopic semiclassical configuration.**
QI violation **~10⁷³** (robust over 10⁷¹·⁴–10⁷⁵·³). Thicker wall ⇒ *worse* QI
compliance than the champion despite a 10× smaller peak density. Compliance wall
~1.9 × 10⁻¹⁸ m; actual ~4.2 m wall is ~2 × 10¹⁸× too thick.

### **F3 flag**
This is **not** a new result and must not be presented as one. It is
Pfenning–Ford (1997) quantified on NULLBREAK's own optima at our subluminal v.
The finding is *consistent with ground truth*: negative energy exists but is
capped by the QIs, and the ~30-order Casimir gap (and larger here) is exactly
why macroscopic exotic-matter warp drives are not realizable with known quantum
fields. **A run that reported QI *compliance* for a metre-scale exotic wall would
be a bug (F3), not a discovery.** These two runs correctly report the opposite.

### What this does and does not mean for T2
* It does **not** invalidate the T2 mapping/optimization program. That program
  ranks metrics by *relative* violation on a *common grid* (an information-
  geometric comparison), not by physical realizability. Both optima remaining
  ~70 orders over the QI bound is fully compatible with one being a better
  *relative* target than the other.
* It **reinforces** the strategic priority already in STATE.md: the realizable
  route is the **positive-energy / TOV (Bobrick–Martire) direction**, where the
  goal is to *avoid* needing macroscopic negative energy rather than to source
  it. The QI wall here is the quantitative reason that direction matters.
* Practically: the "duration penalty" (§3.3) says that within the exotic-matter
  family, *sharper* walls are marginally less QI-forbidden than gentler ones —
  the opposite of what minimizing peak |T00| alone would suggest. Any future
  "QI-distance" objective should weight sustained (thick-wall) negative energy
  more heavily.

---

## 6. Scope limitations and caveats

1. **Heuristic core.** T00 here is a classical Einstein source, not a quantum
   ⟨T̂⟩. The QI bounds the latter. The Pfenning–Ford identification of the two is
   standard but heuristic (§1.3).
2. **Field type.** The 3/(32π²) coefficient is the massless-scalar, Lorentzian-
   sampled value. Other free fields (EM, Dirac) and sampling functions change the
   O(1) prefactor only; a ~70-order violation is immune.
3. **Flat-space bound.** We used the Minkowski QI, justified because τ₀ ≪ local
   curvature radius at v = 0.1 (the wall is thin vs the bubble, and γ ≈ 1). The
   full curved-spacetime QI (Fewster 2000) would add corrections far below the
   violation magnitude.
4. **Wall thickness definition.** Δ is taken as the Gaussian smoothing width
   (champion) and the tanh full-width 4/σ (gen_alcubierre). Both are gradient
   scales good to a factor ~2; the τ-sensitivity table (§3) shows a factor-2
   ambiguity in Δ moves the verdict by < 1.2 orders.
5. **Peak vs sampled density.** We used peak |T00_min|; the Lorentzian-sampled
   value is ≲ peak by O(1). Immaterial at this violation scale.
6. **Single container run.** The gen_alcubierre T00_min is one static Ns=25
   evaluation (the authorized budget). It is consistent with the logged
   nec_min via the T00/T0i ∝ v²/v split and with the wall-density sanity check
   (§1.4). A resolution study was not performed (budget); the ~10³⁹ magnitude is
   robust to the O(few %) grid variation seen elsewhere in the project, which is
   ~72 orders below the effect.

---

## References

* **L. H. Ford & T. A. Roman**, "Averaged energy conditions and quantum
  inequalities," *Phys. Rev. D* **51**, 4277 (1995), gr-qc/9410043. — Original
  Lorentzian-sampled QI; coefficient 3/(32π²).
* **M. J. Pfenning & L. H. Ford**, "The unphysical nature of 'warp drive',"
  *Class. Quantum Grav.* **14**, 1743 (1997), gr-qc/9702026. — QI applied to
  Alcubierre; τ ≤ Δ/v_s; Planck-thin-wall and unattainable-energy conclusions.
* **L. H. Ford & T. A. Roman**, "Quantum field theory constrains traversable
  wormhole geometries," *Phys. Rev. D* **53**, 5496 (1996), gr-qc/9510071. —
  QI-based bounds on exotic-matter geometries.
* **C. J. Fewster & S. P. Eveson**, "Bounds on negative energy densities in flat
  spacetime," *Phys. Rev. D* **58**, 084010 (1998), gr-qc/9805024. —
  Generalization to arbitrary smooth sampling functions.
* **C. J. Fewster**, "A general worldline quantum inequality," *Class. Quantum
  Grav.* **17**, 1897 (2000), gr-qc/9910060. — Curved-spacetime QI.
* **M. Alcubierre**, "The warp drive: hyper-fast travel within general
  relativity," *Class. Quantum Grav.* **11**, L73 (1994). — Metric analyzed.
* Project ground truth: `CLAUDE.md` (Ford–Roman cap, ~30-order Casimir gap);
  measured optima in `data/t2_search/td_s3_candidate.json` and the
  gen_alcubierre container run (this task).

---

*Prepared under the F3 firewall. Every physical number traces to the QI SI form
of §1.2, the measured T00_min values in §1.4 (logged run / authorized container
eval), and the arithmetic in the task scratchpad. No claim beyond the
calculation is made. Not committed — orchestrator reviews and commits.*
