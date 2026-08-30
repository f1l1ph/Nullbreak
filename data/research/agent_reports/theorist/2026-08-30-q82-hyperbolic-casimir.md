# Q-82 — Hyperbolic-dispersion optical engineering vs the iridium Casimir floor

**Verdict: FALSIFIED — the whole anisotropic/hyperbolic axis is CLOSED BY A BOUND.**

| | |
|---|---|
| Task | Q-82 (drops the "isotropic optical response" assumption) |
| Author | @nullbreak-physicist (Opus), CPU-only, no Docker, no SCUFF |
| Work date | **2026-08-30** — the brief's filename placeholder `2026-09-XX` is resolved to the work date, per Q-52 precedent (a future-dated filename is not a schedule) |
| Script | `scripts/t1_hyperbolic_screen.py` (`--check` = **28 gates, all PASS**, ~90 s) |
| Artifact | `data/artifacts/q82/hyperbolic_screen.json`, log `data/artifacts/q82/hyperbolic_screen.log` |
| Brief used | the **FALSIFIER RESTATED 2026-08-30** version in `.claude/TASK_QUEUE.md`, not the raw dispatch (see §1) |
| Firewall | F1/F3 clean by construction: passive anisotropic dielectric response, static T = 0 Lifshitz, no extraction, no QI claim. One F1-rejected preprint re-encountered and re-rejected (§2). |

---

## 0. Headline

| gap | best REAL candidate (exact TMM) | rigorous bound on **every** arrangement |
|---|---|---|
| s = 5 nm | `IrHMM 5/5 Si ×8 on Ir \| Ir` = **−0.0096 orders** | **+0.00014 orders** |
| s = 0.7 nm (LOCAL) | `IrHMM 5/5 Si ×8 on Ir \| Ir` = **−0.0009 orders** | **+0.00004 orders** |

Best *genuinely hyperbolic* design (Au/SiO₂ plasmonic multilayer at the 5 nm
feature floor): **−0.1914 orders** at 5 nm, **−0.2542 orders** at 0.7 nm.
hBN, taken at a *rigorous upper bound* on its own permittivity:
**−0.1092 / −0.1150 orders**.

Everything loses. Nothing is within 0.5 orders of the gate, and — more
importantly — **no arrangement can win**, because the bound in §4 caps the
entire design space at +1.4 × 10⁻⁴ orders. The gain is signed **negative**
for every buildable candidate and **+0.0001 orders** for the unbuildable
supremum.

The Ir record `|E_flat,Ir(5 nm)| = 4.12925e-4 J/m²`, the certified nonlocal
floor `u* = 1.4559003e7 J/m³ = 12.6356 orders`, and the `15.24` buildable
number are **untouched**. No escalation.

---

## 1. Two corrections carried into this task (verify-briefs)

The raw dispatch prompt contained the same two artifacts Q-80 and Q-81 carried.
Both were pre-corrected in the queue's restated falsifier; this report follows
the restated version.

1. **"Focus 50–200 eV, tune to ξ_c = 141 eV" is the wrong yardstick.** I
   re-derived the band weighting *from scratch* in this script (a different
   code path from the Q-36/Q-80 forensics) and it reproduces the frozen
   numbers exactly:

   | s | median ξ | 90 % below | 1–35 eV share | > 141 eV share |
   |---|---|---|---|---|
   | 0.7 nm | **7.58 eV** | **31.22 eV** | **83.0 %** | **0.24 %** |
   | 5 nm | 5.43 eV | 19.09 eV | 86.4 % | 0.00 % |

   (frozen: median 7.58 eV, 90 % below 31.2 eV, 83 %, 0.24 %. Gates G18a–c.)
   The 5 nm row is new and is offered as a by-product. A 141 eV footnote row
   is given in §3; it decides nothing, and — Q-81 precedent again — the wrong
   yardstick returns the same sign.

2. **`4.12925e-4 J/m²` is the s = 5 nm record, not a 0.7 nm number.** The
   0.7 nm floor of record is the SRM + tunneling **NONLOCAL** result
   `u* = 1.4559003e7 J/m³`. **Every 0.7 nm energy in this report is LOCAL and
   is not comparable to `u*`.** Local 0.7 nm numbers are comparable to *each
   other*, which is exactly and only what a same-machinery candidate-vs-Ir
   screen requires. All rows are computed with the identical quadrature and
   the identical audited Ir model; gate G1 pins `Ir|Ir(5 nm)` to the frozen
   record at −1.5 × 10⁻⁸ relative deviation.

---

## 2. Literature survey (proportionate — this is a bound-check, not a review)

| ref | what it actually says | baseline | usable here? |
|---|---|---|---|
| **Hu, Wu, Ge & Huang**, *J. Appl. Phys.* **134**, 093102 (2023), DOI `10.1063/5.0168064` | EMT is accurate for the Casimir force **only when gap ≳ 100 × unit-cell period**; error concentrates in the hyperbolic band; exact method is TMM | n/a (method paper) | **Yes — binding.** Access re-verified: still closed, `is_oa:false`, `oa_locations:[]` on Unpaywall/OpenAlex, no arXiv preprint, no repository copy. Abstract-level quoting only, as frozen 2026-08-03. |
| **Hu, Wu, Liu & Huang**, *Nanophotonics* **13**(16), 2983 (2024), DOI `10.1515/nanoph-2024-0065`, **gold OA (CC-BY), PMC11501208** | Casimir interaction between **hBN** slabs driven by volume- and surface-confined hyperbolic polaritons. "Remarkably enhanced" attraction; repulsive contributions when the optic axis is in-plane | **hBN vs itself, in-band vs out-of-band** ("close to zero beyond the HBs") — and vs different optic-axis orientations. **No metal baseline anywhere.** | **New find, and it confirms the frozen negative.** Full text read (§2a). |
| **Song, Xu, Zhu, He, Yang & Zhu**, *Phys. Rev. A* **95**, 023814 (2017); *Opt. Express* **26**, 34461 (2018) | HMM Casimir force "significant[ly larger] than that between **ordinary dielectrics**"; repulsive HMM–HMM configurations | **ordinary dielectrics** | Mismatched baseline. Not quotable as a vs-metal multiple. |
| **Nefedov & Rubi**, *Sci. Rep.* **10**, 16831 (2020) | Casimir forces from epsilon-near-zero hyperbolic materials | ENZ vs non-ENZ | Mismatched baseline. |
| **Rodriguez-López, Le, Bondarev, Antezza & Woods**, *Phys. Rev. B* **109**, 035422 (2024), OA | "Giant anisotropy and Casimir phenomena": CNT metasurfaces. Casimir **torque** is the anisotropy-driven observable; the **force** at sub-micron separations is thermally dominated | dilute CNT-in-dielectric films | Confirms: anisotropy buys **torque**, not force magnitude. |
| **Hu, Gao, Ge, Niu, Sun, Cui, Zhang & Wu**, *J. Appl. Phys.* **138**, 213103 (2025), OA | graphene-SPP / SiC-SPhP coupling *modulates* the Casimir force; at d = 10 nm "the Casimir force is dominated by the **ultraviolet** range, while its modulation is primarily determined by the **infrared**" | single SiC | **Independent external confirmation of our band weighting** and of the core objection: polaritonic engineering acts in the IR, the magnitude lives in the UV. |
| **Esquivel-Sirvent, Gusso, Castillo-López & Sánchez-Ochoa**, *Riv. Nuovo Cim.* (2026), DOI `10.1007/s40766-026-00079-6`, OA | review, "Casimir forces: from Au to time crystals", covers metamaterials | — | No vs-bulk-metal HMM enhancement number reported. |
| TechRxiv preprint (Nov 2025), `10.36227/techrxiv.176287934.48316354/v1`, "Metamaterial-Enhanced Casimir Effect Enables …" | claims 10–100× plasmonic Casimir enhancement | — | **F1-rejected 2026-07-23; re-encountered in this search and re-rejected.** Not peer-reviewed, energy-extraction framing. Not used. |

**The frozen negative survives and is now stronger.** Sweeps of arXiv
(full-text, 2023–2026) and OpenAlex (106 + 113 + 42 hits post-2023) return
**no paper reporting a quantitative HMM/multilayer Casimir enhancement versus
a same-gap bulk-metal baseline.** Every enhancement number in the literature
uses a different baseline: ordinary dielectric, bare hBN, non-ENZ, or
in-band-vs-out-of-band. No mismatched-baseline multiple is quoted anywhere in
this report.

### 2a. What the one on-topic hBN Casimir paper actually does

Hu *et al.* 2024 fix **d = 50 nm** and compute on the **real** frequency axis
(their Eqs. 2–3), explicitly because "calculation in imaginary frequency is
mathematically convenient, but the physical interpretation of the role of the
electromagnetic modes is pretty elusive." Their hyperbolic bands are
**1.47–1.56 × 10¹⁴ rad/s (type I) and 2.58–3.03 × 10¹⁴ rad/s (type II)** —
i.e. **0.097–0.103 eV and 0.170–0.200 eV**. That is a good cross-check on the
Geick constants used here (§3), and it is the whole point:

> **their "remarkable enhancement" is a spectral feature confined to the
> mid-IR phonon-polariton bands, at 0.1–0.2 eV, in a system where 83 % of the
> Casimir energy at our gaps lives between 1 and 35 eV.**

Two further cautions, both structural:

- Their repulsive contributions are **real-axis spectral density**, not a
  repulsive total. A real-frequency decomposition routinely shows sign
  structure that cancels; the physical energy is the imaginary-axis integral,
  where (see §4) every passive ε(iξ) is real, ≥ 1 and monotone decreasing and
  the integrand has a fixed sign. A repulsive *spectral* lobe is not a
  repulsive force and, for T1 purposes, would be the wrong direction anyway.
- **There is no hyperbolic band on the imaginary axis at all.** Hyperbolicity
  is defined by opposite signs of Re ε_∥ and Re ε_⊥ on the *real* axis.
  ε(iξ) is a Herglotz-class object: real, ≥ 1, monotone decreasing. The
  hyperboloid isofrequency surface — the entire mechanism the hypothesis
  rests on — simply does not exist in the Lifshitz integrand.

---

## 3. Arm 1 — constituent ε(iξ) over the load-bearing band

Ir is the audited repo model (Drude + 4 oscillators, Schmitt 2022 + Hass 1967
+ Windt 1988 + Henke 1993, 19/19 gates). Au/Si/SiO₂ are the repo models of
record. **hBN has no audited ε(iξ) in this repo and none was invented**: it
enters through a rigorous two-constraint kill bound (§3a).

ε(iξ), with the ratio to Ir in parentheses:

| ξ [eV] | Ir | Au | Si | SiO₂ | hBN_ord (bound) | hBN_ext (bound) |
|---:|---:|---:|---:|---:|---:|---:|
| 1.00 | 101.822 | 79.564 (0.781) | 11.096 (0.109) | 2.118 (0.021) | 6.976 (0.069) | 5.061 (0.050) |
| 2.00 | 38.266 | 20.979 (0.548) | 9.701 (0.254) | 2.081 (0.054) | 6.791 (0.177) | 4.974 (0.130) |
| 3.00 | 21.989 | 9.931 (0.452) | 8.131 (0.370) | 2.048 (0.093) | 6.507 (0.296) | 4.839 (0.220) |
| 5.00 | 11.067 | 4.230 (0.382) | 5.633 (0.509) | 1.965 (0.178) | 5.761 (0.521) | 4.461 (0.403) |
| **7.58** (median) | **6.579** | 2.409 (0.366) | 3.789 (0.576) | 1.832 (0.278) | 4.734 (**0.720**) | 3.884 (0.590) |
| 10.00 | 4.809 | 1.810 (0.376) | 2.865 (0.596) | 1.705 (0.354) | 3.912 (0.813) | 3.367 (0.700) |
| 15.00 | 3.185 | 1.361 (0.427) | 1.972 (0.619) | 1.487 (0.467) | 2.767 (0.869) | 2.551 (0.801) |
| 20.00 | 2.458 | 1.203 (0.489) | 1.595 (0.649) | 1.340 (0.545) | 2.140 (**0.871**) | 2.046 (0.832) |
| 25.00 | 2.059 | 1.130 (0.549) | 1.403 (0.681) | 1.245 (0.605) | 1.783 (0.866) | 1.737 (0.844) |
| 31.20 (q90) | 1.769 | 1.083 (0.612) | 1.273 (0.719) | 1.171 (0.662) | 1.527 (0.863) | 1.506 (0.851) |
| 35.00 | 1.652 | 1.066 (0.645) | 1.223 (0.740) | 1.140 (0.690) | 1.427 (0.863) | 1.413 (0.855) |

**Dense pointwise scan (4000 log-spaced ξ from 1 meV to 10 keV):**

| material | beats Ir in 1–35 eV? | max in-band ratio | beat window |
|---|---|---:|---|
| Au | **no** | 0.7812 | only ξ < **0.602 eV** |
| Si | **no** | 0.7392 | nowhere at any ξ |
| SiO₂ | **no** | 0.6891 | nowhere at any ξ |
| hBN_ord (bound) | **no** | 0.8719 | nowhere at any ξ |
| hBN_ext (bound) | **no** | 0.8549 | nowhere at any ξ |

**141 eV footnote row** (0.24 % of the energy; decides nothing, included per
brief): Ir **1.0781**, Au 1.0041, Si 1.0232, SiO₂ 1.0098, hBN bound 1.0281.
Ir still on top. Wrong yardstick, same sign — Q-81 precedent holds again.

**The one honest exception, quantified.** Au beats Ir below 0.602 eV, because
Au's Drude damping is 6.4× smaller (γ_Au = 5.32e13 vs γ_Ir = 3.40e14 rad/s)
and the Drude pole ω_p²/[ξ(ξ+γ)] diverges faster. That window is **not**
energetically negligible: it carries 5.34 % (0.7 nm) / 7.06 % (5 nm) of the
Lifshitz integral. It buys nothing anyway, because **both metals are already
near-perfect mirrors there**: max(r_TM,env − r_TM,Ir) over the whole window
and the energy-dominant k range is **2.1 × 10⁻³** (gate G18d). That single
number is why the §4 bound collapses to +0.0001 orders rather than to
something interesting.

### 3a. The hBN kill bound (no fitted model, no invented data)

With S(ω) = ω ε₂(ω) ≥ 0, two exact sum rules hold:

```
f-sum :  (2/π) ∫ S(ω) dω        = ω_p²
static:  (2/π) ∫ S(ω)/ω² dω     = ε(0) − 1
```

and ε(iξ) − 1 = (2/π) ∫ S(ω)/(ω² + ξ²) dω. Substituting u = 1/ω², the kernel
becomes u/(1 + ξ²u), which is **concave in u**. With total mass ω_p² and mean
E[u] = (ε(0)−1)/ω_p² both fixed, **Jensen** gives

```
ε(iξ) − 1  ≤  ω_p² / (ξ² + ω_eff²),      ω_eff² = ω_p² / (ε(0) − 1)
```

with equality **iff** S is a single point mass. So the bound is tight and
attained by the single-oscillator (Ninham–Parsegian) material with the same
two moments. No spectrum is assumed. (Gate G11 pins both moments.)

Inputs, all measured, all primary:
- ω_p from the valence-electron density: ρ = 2.10 g/cm³, M(BN) = 24.818
  g/mol, Z_val = 8 (B 3 + N 5) ⇒ **ω_p = 3.602 × 10¹⁶ rad/s = 23.71 eV**,
  inside the measured 23–27 eV hBN π+σ plasmon window (gate G9).
- **Geick, Perry & Rupprecht**, *Phys. Rev.* **146**, 543 (1966) — the source
  of record for both hBN axes: E⊥c (in-plane, ordinary) ε₀ = 7.04,
  ε_∞ = 4.95, ω_TO = 1367 cm⁻¹, ω_LO = 1610 cm⁻¹; E∥c (extraordinary)
  ε₀ = 5.09, ε_∞ = 4.10, ω_TO = 746 cm⁻¹, ω_LO = 819 cm⁻¹.

⇒ ω_eff,ord = 9.64 eV, ω_eff,ext = 11.72 eV. Using the **total** static ε
(phonons included) against the **electronic** f-sum is deliberately generous
to hBN — it lets electronic oscillator strength sit at a lower effective
frequency than physically possible. Real hBN is strictly weaker than these
rows.

**Where hBN's hyperbolicity actually lives:** type I 0.0925–0.1016 eV
(746–819 cm⁻¹), type II 0.1695–0.1996 eV (1367–1610 cm⁻¹) — Hu 2024
independently gives 0.097–0.103 and 0.170–0.200 eV. Both bands sit **below
the 1 eV lower edge of the load-bearing band** (gate G10), in a region where
Ir's Drude response is ε ≈ 2.5 × 10³ against hBN's ≤ 7.04 static ceiling —
Ir wins there by **~350×**. The hyperbolic bands are not merely at the low
edge of the band; they are two decades below its energy centroid, and they
are exactly where a metal is at its most overwhelming.

---

## 4. Arm 2 — the bound that closes the axis

This is the load-bearing argument. It requires no EMT, no optimization, and
no candidate enumeration; it holds with retardation and for arbitrary
anisotropy, layer count, thickness and ordering.

**Step 1 — no hyperbolicity on the imaginary axis.** For a passive medium
ε(iξ) is real, ≥ 1, and monotone decreasing in ξ (Herglotz/Kramers–Kronig).
Opposite signs of ε_∥ and ε_⊥ — the *definition* of a hyperbolic band —
cannot occur. What survives is ordinary uniaxial anisotropy, ε_o ≠ ε_e, both
positive.

**Step 2 — uniaxial admittances.** For a uniaxial medium with optic axis
along the surface normal, at imaginary frequency (a ≡ ξ²/c²):

```
TE  (ordinary only):   κ_TE = sqrt(k² + ε_o a),                Y_TE = κ_TE
TM  (extraordinary):   κ_TM = sqrt(ε_o a + (ε_o/ε_e) k²),      Y_TM = ε_o/κ_TM
                            = sqrt(ε_o/ε_e) · sqrt(ε_e a + k²)
so                     Y_TM = sqrt(ε_o ε_e) / sqrt(ε_e a + k²)
```

with r_TM = (Y_TM − Y_vac)/(Y_TM + Y_vac), Y_vac = 1/κ_vac, and the standard
TE counterpart. ε_o = ε_e collapses these to the isotropic Fresnel
coefficients **exactly** (gate G2: relative deviation 0.00e+00 against
`lifshitz_ref.lifshitz_E_per_A`).

**Step 3 — monotonicity.** Y_TM is increasing in ε_o at fixed ε_e (obvious),
and d/dε_e [ε_e/(ε_e a + k²)] = k²/(ε_e a + k²)² > 0, so it is increasing in
ε_e too. Y_TE = sqrt(k² + ε_o a) is increasing in ε_o. Hence **for any
uniaxial medium with ε_o, ε_e ≤ E**,

```
Y_TM ≤ E / sqrt(E a + k²) = Y_TM(isotropic half-space, ε = E)
Y_TE ≤ sqrt(k² + E a)     = Y_TE(isotropic half-space, ε = E)
```

*This is the sentence that kills the hypothesis.* Making ε_∥ ≫ ε_⊥ does not
help: at fixed component ceiling, the admittance is **maximized at
ε_o = ε_e = E**, i.e. by the **isotropic** material. Anisotropy is a strict
loss, not a gain. (In the non-retarded limit this reduces to the familiar
statement that r_TM depends on the uniaxial medium only through the geometric
mean sqrt(ε_o ε_e) ≤ max(ε_o, ε_e) — the brief's "sqrt(ε_∥ε_⊥)-type
combination". Gate G14 spot-checks it.)

**Step 4 — the multilayer squeeze.** For a flat 1-D stack the surface
admittance obeys the transmission-line (Riccati) recursion, bottom-up:

```
Y  ←  Y_j (Y + Y_j T) / (Y_j + Y T),        T = tanh(κ_j t_j) ∈ (0,1)
```

which for positive admittances always returns a value **between Y_j and Y**.
By induction the stack's surface admittance lies between the minimum and the
maximum layer admittance — **the substrate, the layer count, the thicknesses
and the ordering cannot push it outside that interval.**

**Step 5 — the envelope.** Define the pointwise envelope
ε_env(ξ) = max over {Ir, Au, Si, SiO₂, hBN_ord bound, hBN_ext bound}. By
steps 3–4, every multilayer/uniaxial arrangement of the palette has
r_TM ≤ r_TM(ε_env) and |r_TE| ≤ |r_TE(ε_env)| pointwise in (ξ, k). Since
−log(1 − r_A r_B e^{−2κd}) is increasing in each reflection amplitude and the
integrand is sign-definite, the Lifshitz energy is bounded:

**Numerically verified**, not just asserted: gates G12/G13 check the envelope
against nine trial stacks (Au/SiO₂, hBN/Au, Si; on Ir, Au and SiO₂
substrates) over a 60 × 60 (ξ, k) grid — max pointwise excess **0.00e+00**
(TM) and **7.6 × 10⁻¹⁷** (TE).

**The bound:**

| s | \|E_Ir\|Ir\| [J/m²] | envelope bound \|E_env\|env\| [J/m²] | **gain** |
|---|---:|---:|---:|
| 5 nm | 4.129250e−4 | 4.130611e−4 | **+0.00014 orders** |
| 0.7 nm (LOCAL) | 2.777502e−2 | 2.777773e−2 | **+0.00004 orders** |

Ancillary rows: env\|Ir gives +0.0001 / +0.0000 orders. The envelope *with Ir
excluded* (i.e. an HMM that does not contain the incumbent metal at all)
gives **−0.0513 / −0.0648 orders** — strictly worse than bare Ir even at its
own supremum. The hardest possible (non-retarded, r_TM = (ε−1)/(ε+1))
envelope gives 4.1298549e−4 J/m² at 5 nm = +0.00006 orders, confirming that
retardation is not the binding constraint.

**+0.00014 orders is the ceiling on the entire hyperbolic-metamaterial axis.**
The falsifier's 0.5-order gate is missed by a factor of 3600.

### 4a. Magnetic metamaterials — the third leg of the original hypothesis

The dispatch also named "magnetic metamaterials". This closes on a separate,
older argument and needs no computation. Casimir repulsion from μ ≠ 1 (Boyer
1974) requires a magnetic response *at the frequencies that carry the energy*.
Above roughly the THz range the distinction between the magnetization current
and the ordinary conduction/polarization current loses physical meaning and
μ(ω) → 1 exactly (Landau & Lifshitz, *ECM* §79; re-derived for metamaterials
specifically by Merlin, *PNAS* **106**, 1693 (2009), which shows the
metamaterial μ_eff is a finite-wavelength artifact that vanishes as the
unit cell shrinks relative to the wavelength). Our band is 1–35 eV —
**four to six decades above any magnetic response.** Setting μ = 1 in the
band is exact, not an approximation. And in any case a repulsive contribution
*reduces* |E|: it is the wrong direction for T1 supply.

---

## 5. Arm 3 — exact layer-resolved Lifshitz TMM (the required method)

EMT is not used to decide anything (§6). These are exact multilayer Fresnel
calculations, same quadrature and same audited Ir model as the record path.
Every stack honours the **5 nm minimum feature** (gate G18).

### s = 5 nm

| configuration | \|E\| [J/m²] | ×Ir | orders |
|---|---:|---:|---:|
| **Ir\|Ir (record path)** | **4.12925e−4** | 1.0000 | +0.0000 |
| Au\|Au (matched baseline) | 2.07293e−4 | 0.5020 | −0.2993 |
| Au\|Ir | 2.67000e−4 | 0.6466 | −0.1894 |
| Si\|Ir | 3.07551e−4 | 0.7448 | −0.1280 |
| SiO₂\|Ir | 1.47075e−4 | 0.3562 | −0.4483 |
| hBN (bound, uniaxial)\|Ir | 3.21157e−4 | 0.7778 | −0.1092 |
| hBN (bound, uniaxial)\|hBN | 2.54320e−4 | 0.6159 | −0.2105 |
| Au/SiO₂ 5/5 ×1 on Ir \| Ir | 2.65128e−4 | 0.6421 | −0.1924 |
| Au/SiO₂ 5/5 ×2 on Ir \| Ir | 2.58424e−4 | 0.6258 | −0.2035 |
| Au/SiO₂ 5/5 ×4 on Ir \| Ir | 2.57093e−4 | 0.6226 | −0.2058 |
| Au/SiO₂ 5/5 ×8 on Ir \| Ir | 2.56978e−4 | 0.6223 | −0.2060 |
| Au/SiO₂ 5/5 ×16 on Ir \| Ir | 2.56975e−4 | 0.6223 | −0.2060 |
| Au/SiO₂ 5/5 ×16 on Au \| Ir | 2.56975e−4 | 0.6223 | −0.2060 |
| Au/SiO₂ 10/5 ×8 on Ir \| Ir | 2.63869e−4 | 0.6390 | −0.1945 |
| Au/SiO₂ 15/5 ×8 on Ir \| Ir | **2.65754e−4** | **0.6436** | **−0.1914** ← best HMM |
| Au/SiO₂ 5/10 ×8 on Ir \| Ir | 2.54728e−4 | 0.6169 | −0.2098 |
| Au/SiO₂ 5/15 ×8 on Ir \| Ir | 2.53819e−4 | 0.6147 | −0.2113 |
| Au/SiO₂ 5/5 ×16 on Au \| **same** (symmetric HMM) | 1.91393e−4 | 0.4635 | −0.3339 |
| Ir/SiO₂ 5/5 ×8 on Ir \| Ir | 3.95664e−4 | 0.9582 | −0.0185 |
| Ir/Au 5/5 ×8 on Ir \| Ir | 4.01134e−4 | 0.9714 | −0.0126 |
| **Ir/Si 5/5 ×8 on Ir \| Ir** | **4.03941e−4** | **0.9782** | **−0.0096** ← best overall |
| *[EMT-invalid]* Au/SiO₂ f = 0.25 uniaxial \| Ir | 2.08227e−4 | 0.5043 | −0.2973 |
| *[EMT-invalid]* Au/SiO₂ f = 0.50 uniaxial \| Ir | 2.31030e−4 | 0.5595 | −0.2522 |
| *[EMT-invalid]* Au/SiO₂ f = 0.75 uniaxial \| Ir | 2.48955e−4 | 0.6029 | −0.2198 |

### s = 0.7 nm — **LOCAL, not comparable to the nonlocal certified floor u\***

| configuration | \|E\| [J/m²] | ×Ir | orders |
|---|---:|---:|---:|
| **Ir\|Ir (record path, LOCAL)** | **2.77750e−2** | 1.0000 | +0.0000 |
| Au\|Au (matched baseline) | 1.14061e−2 | 0.4107 | −0.3865 |
| Au\|Ir | 1.54719e−2 | 0.5570 | −0.2541 |
| Si\|Ir | 1.93602e−2 | 0.6970 | −0.1567 |
| SiO₂\|Ir | 9.51732e−3 | 0.3427 | −0.4651 |
| hBN (bound, uniaxial)\|Ir | 2.13123e−2 | 0.7673 | −0.1150 |
| hBN (bound, uniaxial)\|hBN | 1.67017e−2 | 0.6013 | −0.2209 |
| Au/SiO₂ 5/5 ×8 on Ir \| Ir | 1.54182e−2 | 0.5551 | −0.2556 |
| Au/SiO₂ 15/5 ×8 on Ir \| Ir | **1.54679e−2** | **0.5569** | **−0.2542** ← best HMM |
| Au/SiO₂ 5/5 ×16 on Au \| **same** | 1.13229e−2 | 0.4077 | −0.3897 |
| Ir/SiO₂ 5/5 ×8 on Ir \| Ir | 2.76704e−2 | 0.9962 | −0.0016 |
| Ir/Au 5/5 ×8 on Ir \| Ir | 2.77007e−2 | 0.9973 | −0.0012 |
| **Ir/Si 5/5 ×8 on Ir \| Ir** | **2.77178e−2** | **0.9979** | **−0.0009** ← best overall |
| *[EMT-invalid]* Au/SiO₂ f = 0.50 uniaxial \| Ir | 1.36817e−2 | 0.4926 | −0.3075 |

### What the numbers say

1. **The best "HMM" is the one that is most nearly bulk Ir.** The Ir/X stacks
   asymptote to bulk Ir *from below* (−0.0009 orders at 0.7 nm), and they do
   so because at s ≤ 5 nm the evanescent field barely penetrates past the
   first 5 nm layer — the "metamaterial" is invisible. Adding a hyperbolic
   substructure can only insert something weaker than Ir into the region the
   field samples. This is the coating-shallows-the-floor result of Q-51/Q-52
   reappearing in a different geometry.
2. **The Au/SiO₂ multilayer saturates at N = 4–8 periods** (−0.2058 →
   −0.2060 orders): everything below ~40 nm of stack is optically dead at
   these gaps. Period count, the standard HMM design knob, has **no lever
   at all** — the range from N = 1 to N = 16 is 0.014 orders.
3. **Fill ratio is worth 0.020 orders** across the whole in-scope range
   (15/5 → 5/15). More metal is better, which is just "be more like bulk Au",
   which is 0.30 orders *worse* than bulk Ir. The design axis points
   backwards.
4. **The substrate is irrelevant** (Ir vs Au under an 8-period stack differ
   by 2 × 10⁻⁵ orders) — Step 4's squeeze, visible in the data.

---

## 6. EMT validity — the method constraint, honoured and quantified

- Fab: **min feature ≥ 5 nm** ⇒ bilayer period ≥ **10 nm**.
- Hu, Wu, Ge & Huang (2023): EMT valid for Casimir only when
  **gap ≳ 100 × period** ⇒ required gap ≳ **1000 nm = 1 µm**.
- Actual gaps: 5 nm and 0.7 nm ⇒ short of the criterion by **2.30 and 3.15
  orders of magnitude** (gate G19). **EMT is invalid here by ~3 orders**, as
  the restated brief states.

Every EMT row above is therefore flagged `[EMT-invalid]` and is a heuristic
footnote only. It is nonetheless useful to have measured the error against
the exact TMM for the *same* structure (50 % Au, 5/5 nm):

| s | EMT f = 0.5 | exact TMM 5/5 ×16 | EMT error |
|---|---:|---:|---:|
| 5 nm | ×0.5595 | ×0.6223 | **−10.1 %** (−0.046 orders) |
| 0.7 nm | ×0.4926 | ×0.5551 | **−11.3 %** (−0.052 orders) |

EMT **understates** |E| by ~10 % at both gaps. The mechanism is exactly the
one in §5.1: the real structure presents a 5 nm slab of *pure Au* to the gap,
which the near field cannot see past, so it behaves like bulk Au (×0.6466)
rather than like a homogenized mixture. This is a directional result the Hu
2023 abstract does not give, and it is a small independent contribution — but
note that it changes nothing, because both EMT and exact TMM lose to Ir by
0.20–0.31 orders and both sit far under the §4 bound (gate G17).

Also worth recording: EMT's ε_∥ (arithmetic) and ε_⊥ (harmonic) are precisely
the **Wiener upper and lower bounds** on any two-phase mixture. Both lie
between the constituent min and max at every ξ — which is the same fact the
§4 bound uses, arrived at from the mixing-rule side. There is no Rayleigh /
Bergman / Hashin–Shtrikman refinement that escapes it, because the binding
constraint is not the mixing rule; it is that **no mixture of materials can
exceed the best material.**

---

## 7. Verification and gates

`python scripts/t1_hyperbolic_screen.py --check` — **28 gates, 28 PASS,
0 FAIL**, ~90 s, CPU-only, no Docker.

| group | gates |
|---|---|
| machinery | **G1** `Ir\|Ir(5 nm)` = 4.129250e−4 J/m², dev **−1.5e−8** vs the frozen record · **G2** uniaxial routine ≡ `lifshitz_ref` isotropic at ε_o = ε_e, dev **0.00e+00** · **G3** empty stack ≡ bare half-space · **G4** homogeneous multilayer ≡ bulk, dev 0.00e+00 · **G5** admittance TMM ≡ repo Airy-form TMM `lifshitz_multilayer.lifshitz_nlayer_E_per_A` on an independent quadrature, dev **−1.6e−5** |
| Arm 1 | **G6** no dielectric beats Ir anywhere · **G7** Au beats Ir only below 0.602 eV · **G8** 141 eV footnote, Ir on top · **G9** hBN ω_p = 23.71 eV in the measured window · **G10** hBN hyperbolic bands below 1 eV · **G11** two-constraint bound reproduces both of its own moments |
| Arm 2 | **G12/G13** envelope dominates 9 trial stacks pointwise on a 60×60 grid (excess 0.00e+00 / 7.6e−17) · **G14** uniaxial Y_TM ≤ isotropic Y_TM · **G15** bound gain < 0.5 orders at both gaps |
| Arm 3 | **G16** no real stack beats Ir · **G17** every real stack under the bound |
| forensics | **G18a–c** band weighting reproduces the frozen 7.58 eV / 83 % / 0.24 % · **G18d** the Au > Ir window is reflection-saturated, max(r_env − r_Ir) = 2.1e−3 |
| discipline | **G18** min feature ≥ 5 nm · **G19** EMT invalid by ≥ 2 orders · **G20** u* / 12.6356 untouched · **G21** verdict FALSIFIED |

**No number in this report exceeds the record by more than +0.00014 orders**,
so the >0.5-order bug-first protocol in the brief was never triggered.
Quadrature, units (J/m² throughout; no J/m³ conversion is performed anywhere)
and gap attribution (5 nm vs 0.7 nm kept in separate labelled blocks) were
checked regardless — G1 and G5 are the two pins that would catch either
class of error.

---

## 8. Verdict

**FALSIFIED. The hyperbolic/anisotropic optical-engineering axis is CLOSED BY
A BOUND, not by enumeration.**

- **Which branch closed it:** the **constituent + admittance-monotonicity
  bound** (§4), not the stack calculation. The stack calculation agrees and
  is 0.19–0.26 orders *below* the bound, but it is confirmatory. The closure
  does not depend on which stacks I happened to try.
- **Signed gain, best real candidate:** **−0.0096 orders at s = 5 nm**,
  **−0.0009 orders at s = 0.7 nm (LOCAL)** — and those two are the
  degenerate "HMM that is really just bulk Ir" designs. The best *genuinely
  hyperbolic* structure is **−0.1914 / −0.2542 orders**.
- **Signed gain, supremum over the entire design space:** **+0.00014 orders
  at 5 nm, +0.00004 at 0.7 nm.** Gate 0.5 orders. Missed by ×3600.
- **Records untouched:** `4.12925e-4 J/m²`, `u* = 1.4559003e7 J/m³`,
  `12.6356`, `±0.1411`, `15.24`. No escalation, no re-pin.

### The physics in one paragraph

Hyperbolic dispersion is a property of the **real** frequency axis: it means
Re ε_∥ and Re ε_⊥ have opposite signs, which opens a hyperboloid isofrequency
surface and an unbounded density of large-wavevector modes. The Casimir
energy is not an integral over that axis. After the Wick rotation, every
passive permittivity becomes real, ≥ 1, and monotone decreasing, and the
hyperbolic band **ceases to exist**. What is left of the anisotropy is
ε_o ≠ ε_e entering r_TM through sqrt(ε_o ε_e) — a geometric mean, which for a
fixed component ceiling is *maximized when the material is isotropic*.
Anisotropy is therefore a strictly losing move, and layering is a squeeze
that cannot exceed its best constituent. hBN's hyperbolic bands compound the
problem by sitting at 0.1–0.2 eV, two decades below the energy centroid of
the band, in the one region where a Drude metal is at its most dominant.
**A hyperbolic metamaterial made of {Au, Si, SiO₂, hBN} cannot beat a slab of
iridium, and no amount of design freedom changes that.**

### Corollary for the wall proof (Q-83 / M-04)

This is a *general* closure, not another material screen. It bounds the whole
class "flat 1-D structuring of the gap-facing surface", which subsumes:
periodic multilayers, aperiodic/graded stacks, arbitrary coatings (Q-51,
Q-52, Q-70 re-derived as special cases), hyperbolic metamaterials, and any
uniaxial natural crystal. The bound is: **|E| ≤ |E| of the pointwise-best
constituent**, i.e. the T1 supply lever is a *material* problem, not a
*structuring* problem — for flat geometries. The remaining structural degrees
of freedom are lateral (gratings, corrugation, 3-D), which Q-66/Q-78 already
cover, and which are bounded separately. Recommend Q-83 cite §4 as a named
lemma; it is the strongest form yet of the "no structuring lever" leg.

### What is NOT closed by this

- Lateral (2-D/3-D) structuring — different bound, different track (Q-66/Q-78).
- Materials outside the palette. This bounds mixtures of {Au, Si, SiO₂, hBN,
  Ir}; a hypothetical constituent with ε(iξ) > ε_Ir across 1–35 eV would move
  the envelope. Q-9 (palette), Q-51/Q-52 (2-D), Q-81 (lanthanides) have
  progressively closed that search; the *envelope machinery here is the right
  tool to reuse* for any future candidate — one ε(iξ) curve in, one bound out.
- Nonlocal/spatial-dispersion effects in the layers. The certified floor is
  nonlocal; these rows are local. Since nonlocal corrections are strictly
  suppressive (Q-4/N3), local candidate ≥ nonlocal candidate, so the negative
  verdict is one-sidedly safe — a suppression cannot rescue a loser.

---

## 9. Sources

- Hu, Wu, Ge & Huang, *J. Appl. Phys.* **134**, 093102 (2023). DOI [10.1063/5.0168064](https://doi.org/10.1063/5.0168064). Closed access (re-verified 2026-08-30).
- Hu, Wu, Liu & Huang, "Casimir interaction driven by hyperbolic polaritons", *Nanophotonics* **13**(16), 2983 (2024). DOI [10.1515/nanoph-2024-0065](https://doi.org/10.1515/nanoph-2024-0065). Gold OA, CC-BY; full text [PMC11501208](https://pmc.ncbi.nlm.nih.gov/articles/PMC11501208/).
- Song, Xu, Zhu, He, Yang & Zhu, *Phys. Rev. A* **95**, 023814 (2017). DOI [10.1103/PhysRevA.95.023814](https://doi.org/10.1103/physreva.95.023814).
- Song *et al.*, *Opt. Express* **26**, 34461 (2018). DOI [10.1364/OE.26.034461](https://doi.org/10.1364/oe.26.034461).
- Nefedov & Rubi, *Sci. Rep.* **10**, 16831 (2020). DOI [10.1038/s41598-020-73995-0](https://doi.org/10.1038/s41598-020-73995-0).
- Rodriguez-López, Le, Bondarev, Antezza & Woods, *Phys. Rev. B* **109**, 035422 (2024). DOI [10.1103/PhysRevB.109.035422](https://doi.org/10.1103/physrevb.109.035422).
- Hu, Gao, Ge, Niu, Sun, Cui, Zhang & Wu, *J. Appl. Phys.* **138**, 213103 (2025). DOI [10.1063/5.0299622](https://doi.org/10.1063/5.0299622).
- Esquivel-Sirvent, Gusso, Castillo-López & Sánchez-Ochoa, *Riv. Nuovo Cim.* (2026). DOI [10.1007/s40766-026-00079-6](https://doi.org/10.1007/s40766-026-00079-6).
- Geick, Perry & Rupprecht, *Phys. Rev.* **146**, 543 (1966) — hBN ε constants, both axes.
- Landau & Lifshitz, *Electrodynamics of Continuous Media*, §79; Merlin, *PNAS* **106**, 1693 (2009). DOI [10.1073/pnas.0808478106](https://doi.org/10.1073/pnas.0808478106) — μ → 1 above THz.
- Repo, frozen: Q-9 (Ir palette + 5 nm record), Q-4/N3 + Q-7/N3b (`scripts/t1_nonlocal_floor.py`, u*), Q-36/Q-80 (band weighting), Q-51/Q-52 (coatings shallow the floor), 2026-08-03 HMM/EMT hunt (frozen negative).
