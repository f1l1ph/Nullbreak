---
tags: [ignition, s1-c1, einstein-cartan, modified-gravity, f3]
type: analysis
status: done
date: 2026-07-19
---

# S1-C1 — Einstein-Cartan spin-density threshold vs NULLBREAK warp configurations

**Task:** Evaluate the DeBenedictis & Ilijić (CQG 2018) closed-form Einstein-Cartan
(EC) spin-density threshold against our measured Warp Factory energy-condition
numbers, and compare the required spin density to the best documented coherent
spin-polarization densities in real materials. Pure post-processing — no solver
runs. Spawned by the S1-C modified-gravity sweep (docs/s1-modified-gravity.md, §4).

## Verdict

**Well-supported NEGATIVE — the EC spin-torsion route is closed by ~38 orders of
magnitude in spin density (~76 orders in effective energy density, since the
torsion term is quadratic in spin).**

- Required spin density for our measured v = 0.1 configs:
  **s_min ≈ 1×10³³ – 6×10³³ kg m⁻¹ s⁻¹** ≈ **2×10⁶⁷ – 1×10⁶⁸ (ħ/2)-spins per m³**
  (strict *lower* bounds; DI's all-observer condition demands ~4× more in s).
- Best documented laboratory coherent spin density (fully saturated iron):
  **s ≈ 1×10⁻⁵ kg m⁻¹ s⁻¹** ≈ 1.8×10²⁹ (ħ/2)/m³.
- **Gap: ~1.1×10³⁸ in s (38.0 orders); 76 orders in the effective energy density
  the torsion term can supply** (available: ~2×10⁻³⁶ J/m³ vs required ~2×10⁴⁰ J/m³).
- Even *fully spin-polarized nuclear matter* (n₀ = 0.16 fm⁻³, every nucleon
  aligned — no known object, magnetar cores included, achieves this) is
  **23 orders short in s** (46 in energy density).
- The mechanism is additionally **self-defeating**: carrying the required spin
  with ħ/2 fermions needs n ≈ 2×10⁶⁷ m⁻³; as nucleons that is a *positive* mass
  density ~3.5×10⁴⁰ kg/m³ — 23 orders above neutron-star density — whose own
  stress-energy dwarfs the ~10⁴⁰ J/m³ violation it was recruited to cancel by
  ~17 orders. DI's own illustrative photon field has mass-equivalent density
  4×10²⁶ kg/m³ (9 orders above neutron-star density), and they state plainly:
  *"it is difficult to imagine how such spin densities may be achieved."*

This is the expected outcome pre-registered in the S1-C sweep ("most likely a
clean, quotable N-orders bound"). It is a genuine mechanism swap, not relabeling
— and the swapped-in resource is as unreachable as the negative energy it
replaces. **No VERIFY-REQUIRED flag: the gap is astronomical, consistent with
ground truth (F3 posture intact). No solver work is justified on this line.**

---

## 1. The mechanism and the threshold formula

DeBenedictis & Ilijić, *"Energy condition respecting warp drives: the role of
spin in Einstein-Cartan theory,"* CQG **35**, 215001 (2018), arXiv:1807.09745
(peer-reviewed; full text read for this task — 18 pp. PDF extracted and quoted
below. The ScienceOpen document DOI 10.14293/PR2199.003732.v2 that mimics this
paper's title is NOT peer-reviewed and is NOT used here, per the S1-C caution).

For a Weyssenhoff spin fluid (spin tensor τ^γ_{αβ} = τ_{αβ}u^γ, Frenkel
condition τ_{αβ}u^β = 0), the EC field equations reduce to an effective
Einstein equation for the Christoffel connection — their eq. (12):

    G^{µν}({}) − κ²s²(−2u^µu^ν − g^{µν}) = κ T^{µν},   s² := τ_{αβ}τ^{αβ}

equivalently  G^{µν}({}) = κ T^{µν} − κ²s² χ^{µν},  χ^{µν} := 2u^µu^ν + g^{µν}.

Their Lemma proves χ_{µν}v^µv^ν ≥ 1 for any timelike v isochronous with u
(with equality when v = u, the Eulerian/comoving case), so *any* GR WEC/NEC
violation can formally be cancelled by sufficiently large s². The matter
T^{µν} is left free ("it is whatever is required in order to create the warp
drive"). Torsion is algebraic — confined to the matter; the ship sits in
vacuum on an ordinary geodesic. Contracting with v and requiring
T_{µν}v^µv^ν ≥ 0 where GR demands G_{vv} < 0 gives the minimum spin:

    κ²s² ≥ −G_{vv}/χ_{vv},  with the worst case over boosted observers given
    by their eq. (32):  κ²s²|_{β→±∞} = (v_s²/2)[(∂_xf)² + (∂_yf)²]² ∓ (v_s/2)(∂²_xf + ∂²_yf).

**Unit convention (pinned against the paper's own numbers).** κ = 8πG/c⁴.
In SI, spin density s carries kg m⁻¹ s⁻¹ (= J·s/m³), and the geometric
curvature-unit combination is κ²s²|_geo = (κ c s_SI)². Check: their Alcubierre
example (v_s = 1.2, σ = 5 m⁻¹) peaks at κ²s² ≈ 5 m⁻², which they convert to
ℒ ≈ 3.6×10³⁴ kg/(m·s) ≈ 3.5×10⁶⁸ ħ/m³; our conversion reproduces
3.592×10³⁴ kg/(m·s) = 3.41×10⁶⁸ ħ/m³ (0.2% off — exact match).
*(Footnote: the paper's companion energy-density conversion, ρ₀ ≈ 0.3 m⁻² →
3.64×10⁴³ J/m³, implies a c⁴/G conversion — an internal ×8π ≈ ×25
inconsistency with their spin conversion. Irrelevant at these magnitudes;
noted for anyone re-deriving.)*

**Threshold used here (Eulerian χ = 1, strict lower bound).** The torsion
term supplies an effective energy density u_tor = (κ c s)²/κ = (8πG/c²)s².
Setting u_tor = |ρ_viol|:

    s_min = sqrt(|ρ_viol| · c²/(8πG)) = sqrt(|ρ_viol| × 5.358×10²⁵)  kg m⁻¹ s⁻¹
    (ρ_viol in J/m³)

This *understates* the true DI requirement: their all-observer condition (32)
needs ~17× more in κ²s² (≈ 4.1× in s) than naive Eulerian cancellation in
their own example. Every gap below is therefore conservative — the real wall
is higher.

## 2. Demand side — our measured configurations

All values from logged Warp Factory runs (WF Eulerian T⁰⁰ and NEC contraction
minima, SI J/m³; v = 0.1c, box 30 m):

| Config | Source (run provenance) | |T00_min| (J/m³) | |NEC_min| (J/m³) |
|---|---|---|---|
| Alcubierre family best (`gen_alcubierre`) | docs/qi-analysis.md §1.4 authorized container eval (Ns=25) + evals.jsonl | 2.201×10³⁹ | 8.128×10⁴⁰ |
| `lentz_smoothed` champion | data/t2_search/td_s3_candidate.json (champ_static) | 2.210×10⁴⁰ | 5.990×10⁴¹ |
| Best TOV/poly shell (Γ=1.7, rsf=0.88) | data/t2_search/poly_gamma_rsf/ (Ns=21→33) | 8.93×10⁴⁰ → 3.06×10⁴¹ | 3.67×10⁴⁰ → 5.10×10⁴⁰ |

(The shell's T00 magnitude drifts with resolution — known FD flavor for this
family; quoted as a range. Every value in the table lands in the same
10³⁹–10⁴² decade band, and the conclusion moves by < 0.7 orders across it.)

Required minimum spin density, s_min = sqrt(|ρ|·c²/8πG):

| Config | basis | s_min (kg m⁻¹ s⁻¹) | in (ħ/2)/m³ |
|---|---|---|---|
| gen_alcubierre | T00 | 3.4×10³² | 6.5×10⁶⁶ |
| gen_alcubierre | NEC | 2.1×10³³ | 4.0×10⁶⁷ |
| lentz_smoothed champion | T00 | 1.1×10³³ | 2.1×10⁶⁷ |
| lentz_smoothed champion | NEC | 5.7×10³³ | 1.1×10⁶⁸ |
| poly shell (Γ=1.7, rsf=0.88) | T00 (Ns range) | 2.2–4.1×10³³ | 4.2–7.7×10⁶⁷ |
| poly shell (Γ=1.7, rsf=0.88) | NEC (Ns range) | 1.4–1.7×10³³ | 2.7–3.1×10⁶⁷ |

Cross-check: DI's own full-speed Alcubierre (v_s = 1.2, metre-scale wall)
needs 3.4×10⁶⁸ ħ/m³ — our v = 0.1 configs (T00 ∝ v²) land a factor of a few
to ~30 below that, exactly as the v-scaling predicts. Consistent.

## 3. Supply side — best documented coherent spin densities

| System | Polarization / state | n_eff (aligned ħ/2 per m³) | s (kg m⁻¹ s⁻¹) |
|---|---|---|---|
| **Saturated Fe ferromagnet** (electron spins; M_s = 1.71×10⁶ A/m at 0 K, s = M_s/γ_e) | ~100% of 2.2 µ_B/atom | 1.8×10²⁹ | **9.7×10⁻⁶** |
| Frozen NH₃ DNP proton target (Crabb & Meyer; up to 91–96% proton pol.) | 91% of 8.7×10²⁸ H/m³ | 7.9×10²⁸ | 4.2×10⁻⁶ |
| Hyperpolarized ³He gas (MEOP; ~80% at mbar, ~70% compressed to ~3 bar) | 70% at 3 bar, 300 K | 5.1×10²⁵ | 2.7×10⁻⁹ |
| *Ceiling: fully polarized nuclear matter* (n₀ = 0.16 fm⁻³, hypothetical — no known object) | 100% | 1.6×10⁴⁴ | 8.4×10⁹ |

The lab frontier is ~10⁻⁵ kg m⁻¹ s⁻¹ regardless of technology: saturated
ferromagnets and best DNP solids agree within a factor ~2 because both are
"ħ/2 per atom at solid density" — that product is the hard ceiling for
condensed matter.

## 4. The gap

Against the lentz_smoothed champion (T00 basis, s_min = 1.1×10³³ — the
*most favorable* mainline entry):

| Supply | Gap in s | Orders in s | Orders in u_tor (∝ s²) |
|---|---|---|---|
| Saturated Fe | 1.1×10³⁸ | **38.0** | **76.1** |
| NH₃ DNP protons | 2.6×10³⁸ | 38.4 | 76.8 |
| Hyperpolarized ³He (3 bar) | 4.1×10⁴¹ | 41.6 | 83.2 |
| Fully polarized nuclear matter | 1.3×10²³ | 23.1 | 46.2 |

Equivalent statement: the effective exotic energy density the torsion term can
supply from the best lab spin source is u_tor = (8πG/c²)s² ≈ **1.8×10⁻³⁶ J/m³**
— versus the ~2×10⁴⁰ J/m³ our mildest config demands. Even the nuclear-matter
ceiling supplies only ~1.3×10⁻⁶ J/m³.

For scale: this 76-order energy-density gap is *larger* than the project's
headline ~30-order Casimir gap and comparable to the ~70-order Ford–Roman QI
violation of the same configs (docs/qi-analysis.md). The EC route does not
shorten the road; it is a longer road.

## 5. The self-defeating-carrier problem (why the gap can't be engineered away)

The threshold is on *spin* density, but spin comes attached to stress-energy:

- ħ/2 carriers at n = 2.1×10⁶⁷ m⁻³: as nucleons, positive mass density
  3.5×10⁴⁰ kg/m³ — **23 orders above neutron-star density** (~5×10¹⁷ kg/m³),
  i.e. ~10⁵⁷ J/m³ of positive energy recruited to cancel ~10⁴⁰ J/m³ of
  violation: the cure's own gravitation exceeds the disease by ~17 orders,
  and the configuration is inside its own Schwarzschild radius at any
  macroscopic size.
- DI's massless alternative (their §: monochromatic photon field, 3.5×10⁶⁸
  photons/m³ at λ ≈ 1.8 m) carries u ≈ 3.9×10⁴³ J/m³ ≈ 4.3×10²⁶ kg/m³
  mass-equivalent — 9 orders above neutron-star density, and costs U(1)
  gauge invariance to couple photons to torsion at all (their footnote 2).
- DI note that s² should physically scale with particle content, so demanding
  s² without the accompanying T^{µν} is not an available loophole in their
  own construction ("reasonable physics dictates that the larger the particle
  content, the larger the s² contribution").

## 6. Limits of validity

1. **Lower-bound character.** Our s_min uses Eulerian cancellation (χ = 1).
   DI's condition must hold for *all* observers; their eq. (32) boundary
   extremum exceeds the Eulerian estimate by ~17× in κ²s² (~4× in s) in
   their example. True requirements are HIGHER than our table.
2. **Polarized vs unpolarized.** DI's Weyssenhoff averaging keeps s² ≠ 0 even
   for randomly oriented spins (⟨τ_{αβ}⟩ = 0 but ⟨τ_{αβ}τ^{αβ}⟩ ≠ 0, their
   refs [31,32] — a debated averaging prescription in the EC literature). We
   compared against *coherently aligned* lab spins, the engineering-optimal
   reading; the randomly-oriented reading changes nothing at 38 orders (bulk
   iron's unpolarized spins would supply u_tor ~ 10⁻³⁶ J/m³ either way,
   which is also why EC torsion is observationally invisible everywhere).
3. **Cross-theory bookkeeping.** Our |T00|/|NEC| numbers are pure-GR WF
   solves; DI leave T^{µν} free, so equating "torsion supply" to "GR-measured
   violation" is the correct first-order magnitude comparison, but the exact
   EC solution would redistribute O(1) factors. Irrelevant at 38 orders.
4. **NEC normalization.** WF NEC minima use the project's standard
   coordinate-null normalization; T00 rows are normalization-free. Both
   bases agree to < 1 order.
5. **Grid flavor.** Shell-family magnitudes drift with Ns (§2); all
   conclusions are stated as ranges and survive the full drift band.
6. **Firewalls.** F1/F2 untouched (no energy extraction, no thrust claims).
   F3: this is a *negative* closure result quantifying a published
   mechanism's cost — the expected outcome, not a discovery. F4: no
   timeline claims; DI themselves flag unattainability.

## Citations

- A. DeBenedictis & S. Ilijić, "Energy condition respecting warp drives: the
  role of spin in Einstein-Cartan theory," *Class. Quantum Grav.* **35**,
  215001 (2018); arXiv:1807.09745. Eqs. (12), (19), lemma, (31)–(32);
  numerical anchors κ²s² ≈ 5 m⁻² ↔ 3.5×10⁶⁸ ħ/m³ (Alcubierre, v_s = 1.2) and
  κ²s² ≈ 150 (fm units) ↔ 1.87×10³⁹ ħ/fm³ ≈ 10⁸⁴ particles/m³ (Van Den
  Broeck). [NOT the ScienceOpen look-alike DOI 10.14293/PR2199.003732.v2 —
  not peer-reviewed, not used.]
- D. G. Crabb & W. Meyer, "Solid polarized targets for nuclear and particle
  physics experiments," *Annu. Rev. Nucl. Part. Sci.* **47**, 67 (1997) —
  DNP maxima: 94% (butanol), 91% (NH₃) proton polarization; later NH₃
  operation up to ~96%.
- T. R. Gentile, P. J. Nacher, B. Saam & T. G. Walker, "Optically polarized
  ³He," *Rev. Mod. Phys.* **89**, 045004 (2017) — MEOP ~80% at mbar
  pressures, ~70% at bar-scale after compression; SEOP amagat-scale.
- C. Kittel, *Introduction to Solid State Physics* — Fe saturation
  magnetization M_s = 1.71×10⁶ A/m (T→0), 2.2 µ_B/atom.
- Project inputs: docs/qi-analysis.md (gen_alcubierre T00 run, QI context);
  data/t2_search/td_s3_candidate.json; data/t2_search/poly_gamma_rsf/;
  ignition/LEADERBOARD.md; docs/s1-modified-gravity.md (parent sweep).

---

*Pure post-processing (numpy-scale arithmetic only; zero Docker/solver runs;
L1a CMA-ES container untouched). Every demand-side number traces to a logged
run listed in §2. Conversion convention verified against the paper's own SI
anchor to 0.2%. Not committed — orchestrator reviews and commits.*
