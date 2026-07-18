---
tags: [ignition, t2, modified-gravity, literature, s1-c]
type: reference
status: active
date: 2026-07-18
---

# S1-C literature sweep: does any observationally-viable modified-gravity theory reduce or eliminate the exotic-matter requirement for warp-type solitons?

**Hard question:** every mechanism in this literature works the same way — it
adds a new field or geometric degree of freedom (torsion, an extra scalar, a
bulk dimension, a nonlinear curvature term, a graviton mass) whose
contribution to the *effective* stress-energy tensor can, for a chosen
theory-parameter and shape function, cancel the negative piece that GR
would otherwise demand from ordinary matter. The question that actually
matters is never "can you write down field equations where this happens" —
it almost always can be arranged by construction. It is: **(1) is the theory
itself still standing after GW170817/PPN/cosmology, and (2) when you total
up ALL the stress-energy sourcing the geometry — matter plus the new field —
does the total still violate the null energy condition, just relabeled?**

**Short answer: no candidate survives both tests.** Every mechanism found is
in one of three buckets: (a) theory is dead or on life support
observationally (Mannheim conformal gravity, DGP self-accelerating branch);
(b) theory is alive but the "no exotic matter" claim is explicit bookkeeping
— the violation moves to a bulk dimension, a curvature-fluid, or a graviton
mass term that is itself either negative-energy-like or bounded by existing
data to be too small to matter; (c) theory is alive, the mechanism is
structurally distinct from ordinary NEC violation (Einstein-Cartan torsion,
Eddington-inspired Born-Infeld's Palatini connection), but the physical
resource it demands instead (macroscopic aligned nuclear spin density; a
curvature-coupling parameter already constrained 7+ orders of magnitude
below where it would matter) is its own engineering-forbidding wall, not a
solved problem. No case found where a *currently viable* theory eliminates
the NEC-violation requirement without either dying on observational bounds
or reintroducing an equivalent-difficulty resource elsewhere. This is
consistent with the T1-WEYL sweep's finding for materials
(docs/t1-weyl-casimir-literature.md): every "beats the naive floor" claim in
the literature turns out to require physics that is either excluded by the
tool/theory's own domain of validity, or doesn't actually deliver the claimed
magnitude once checked end to end.

FIREWALL note applied throughout: any source using "warp drive" language
implying achievability by a date, or claiming superluminal transport is
"solved," is flagged explicitly as marketing/hype below — this is standard
in this sub-literature (arXiv listings routinely oversell in the abstract
what the body actually shows).

---

## Rubric (applied to every candidate)
1. **Mechanism** — what replaces the negative energy?
2. **Observational viability today** — PPN/solar system, GW170817 speed-of-gravity, cosmology.
3. **Does "no exotic matter" survive scrutiny, or is it relabeling?**
4. **Falsifiable prediction / experimental handle.**
5. **Representability** — one sentence on what our pure-GR Warp Factory pipeline could test.

---

## 1. f(R) gravity

**Mechanism.** Field equations rearrange to an effective Einstein equation
G_μν = 8πG T^eff_μν where T^eff_μν packages the higher-derivative curvature
terms (f'(R), f''(R)∇∇R, etc.) as a "gravitational fluid." Wormhole/warp
papers impose that the *ordinary matter* threading the geometry satisfies
NEC/WEC, while the curvature-fluid absorbs the violation — e.g. rotating
"Casimir wormholes" in f(R)=R+αR² (2025, *EPJC*), and the broader review
"A Review of Stable, Traversable Wormholes in f(R) Gravity Theories" (MDPI
*Symmetry* 16, 1007, 2024).

**Observational viability today.** Metric f(R) gravity is equivalent to a
Brans-Dicke scalar-tensor theory with ω=0; the tensor sector still
propagates at c, so it is not directly killed by the GW170817 speed bound
the way general Horndeski is. Viable subclasses (Hu-Sawicki, Starobinsky)
pass solar-system PPN tests via the chameleon screening mechanism and fit
late-time cosmology. So: **alive, but only in the screened corner of
parameter space** — and screening is precisely a mechanism that *suppresses*
the extra scalar degree of freedom in high-curvature/high-density regions
(i.e., near a spacecraft-scale structure), which cuts directly against using
it as an engineering lever there.

**Does it survive scrutiny?** No — this is the textbook relabeling case.
Lobo and collaborators' own program (the source of most of these papers)
is explicit that *matter* can be made to satisfy the energy conditions, but
the *total effective* stress-energy (matter + curvature-fluid) that
actually sources the wormhole/warp geometry via the modified field equations
is what violates NEC — it has just been moved from the matter sector into
the "R,R²,∇∇R" sector. Multiple independent reviews (arXiv:2412.09228,
arXiv:2605.18376) frame this as reducing/mitigating the *amount* of exotic
matter in special parameter windows, never eliminating the requirement on
the total.

**Falsifiable prediction.** Screened f(R) theories predict specific
deviations in torsion-balance/Eöt-Wash tests and in cosmological structure
growth (fσ8) at the level current surveys are only now starting to
constrain — no unique warp-relevant signature.

**Representability.** WF already computes the pure-GR Einstein tensor for
any candidate metric; the f(R) "test" is just checking what fraction of
that requirement could plausibly be supplied by α·R² at solar-system
curvature scales — trivially small, one line of arithmetic, not worth a
solver run.

---

## 2. Horndeski / scalar-tensor gravity (general)

**Mechanism.** A non-minimally coupled scalar field's kinetic/derivative
terms contribute an effective stress-energy that can be negative in the
Einstein frame, absorbing part of the NEC violation. "Stealth" solutions
(e.g. "Stealth Ellis Wormholes in Horndeski Theories," arXiv:2306.16768)
go further: the scalar is tuned so its *own* stress-energy exactly
cancels, leaving the Ellis-wormhole *metric* as a technically-vacuum
solution of the modified field equations — the exoticness is hidden in the
degenerate scalar profile rather than removed.

**Observational viability today.** GW170817 (GW speed = c to ~10⁻¹⁵) is the
decisive constraint: it kills essentially all of "beyond Horndeski"/quartic
and quintic Galileon dark-energy model space (Ezquiaga & Zumalacárregui,
arXiv:1710.05901; Creminelli & Vernizzi, arXiv:1710.05877 — foundational
papers; review arXiv:1809.08735). **The only Horndeski subclass to survive
is Kinetic Gravity Braiding / the cubic Galileon** (terms of the form
G(φ,X)□φ). This is a severe, quantitative pruning — most of the
"Horndeski wormhole" literature predates or ignores this constraint and
should be read as exploring a parameter space already excluded.

**Does it survive scrutiny?** No independent evidence found that it does;
the cubic-Galileon-only surviving subclass has not, in the literature
surveyed here, been shown to support a wormhole/warp geometry with the full
effective EMT satisfying NEC — every "stealth" or "hidden" construction
found relies on the pre-GW170817 general Horndeski action.

**Falsifiable prediction.** Kinetic Gravity Braiding predicts specific
modified structure-growth and CMB-lensing signatures already being tested by
DESI/Euclid-era surveys; no warp-specific signature found in this pass.

**Representability.** Not worth a WF run — the surviving theory subspace is
too narrow (single free function of a scalar with no established
wormhole/warp solution) to define a concrete metric to test.

---

## 3. Braneworld (Randall-Sundrum / DGP)

**Mechanism.** Our 4D universe is a brane in a higher-dimensional bulk.
Two flavors of claim: (i) *bulk-stress relief* — "on-brane energy
violations can be diminished by routing most of the drive through the extra
dimension, at the expense of bulk stress-energy" (Alias & Jalar,
"Superluminal Geometrodynamics of Braneworld Hyperdrive via Brane-Bulk
Interaction," arXiv:2203.05989 — note the title's "Superluminal
Geometrodynamics" framing is marketing language, flagged); (ii)
*genuinely-vacuum* constructions — a DGP-brane wormhole embedded in a
"bubble of nothing" with **no matter fields at all**, so energy conditions
on matter are trivially satisfied (Tomikawa, "Wormhole on DGP brane,"
arXiv:1409.6816); and the Kim–Lee mechanism, where NEC violation is
attributed to a background/noncommutative-geometry term rather than
physical matter.

**Observational viability today.** RS-type warped extra dimensions are
constrained by sub-mm torsion-balance gravity tests (no deviation from
Newtonian 1/r² down to ~µm–mm scales) — the bulk curvature radius must be
tiny, which caps how much "room" the mechanism has to work with at any
macroscopic engineering scale. DGP's self-accelerating (late-time
cosmic-acceleration) branch is in strong tension with combined
ISW+CMB+growth data and is considered effectively excluded by most current
analyses; the "normal branch" survives but does not do the cosmological job
DGP was built for, and has no independent warp-drive literature.

**Does it survive scrutiny?** Mixed, and instructive. Case (ii) — literally
matter-free brane geometries — technically satisfies "no exotic matter"
because there is no matter, full stop; but these are toy vacuum solutions
with no engineered payload compartment, not a warp-drive-with-cargo
construction, so the claim is true and irrelevant to the mission. Case (i)
is explicit relabeling by the authors' own description: the violation is
"routed" into the bulk, not removed — bulk stress-energy still has to come
from somewhere, and no source found addresses whether the bulk
requirement is itself smaller in any meaningful sense.

**Falsifiable prediction.** Sub-mm deviations from Newtonian gravity
(already null out to the µm scale in the best torsion-balance experiments);
DGP-specific: distinct ISW cross-correlation signature (already
disfavored).

**Representability.** Not meaningfully representable by WF — WF is a 4D
metric evaluator; any real test requires a 5D bulk solver we do not have and
is not on the roadmap. Zero solver value.

---

## 4. Einstein-Cartan gravity (torsion)

**Mechanism.** Einstein-Cartan extends GR from Riemannian to
Riemann-Cartan geometry, coupling spacetime torsion algebraically to
intrinsic spin density (a Weyssenhoff spin fluid). DeBenedictis & Ilijić,
**"Energy condition respecting warp drives: the role of spin in
Einstein-Cartan theory,"** *Class. Quantum Grav.* 35, 215001 (2018),
arXiv:1807.09745 — peer-reviewed, checked directly — show that adding spin
introduces quadratic-spin torsion contributions to the effective
stress-energy that modify the focusing (Raychaudhuri) behavior; for both
the Alcubierre and Van Den Broeck warp metrics they derive closed-form
minimum spin-density thresholds above which the *ordinary matter* (not the
spin-torsion sector) can be made to respect WEC/NEC. Key structural point:
their construction places the ship in an effectively-vacuum region — torsion
is confined to the matter, so the ship's own worldline (a geodesic) is
unaffected by it.

**Observational viability today.** Minimal Einstein-Cartan torsion is
*non-propagating* (it is an algebraic, not a dynamical, field, sourced only
where spin density is nonzero) — this is precisely why it remains
observationally indistinguishable from GR everywhere torsion-sourcing spin
density is negligible (essentially everywhere tested to date: solar system,
binary pulsars, cosmology). MICROSCOPE-level equivalence-principle tests
and LIGO/Virgo GW-propagation bounds (|α_torsion| ≲ 1.2×10⁻⁷ from recent GW
population analyses) constrain possible torsion-matter couplings but do not
exclude minimal Einstein-Cartan, which is why it is usually described as "a
viable completion of GR" rather than "confirmed" — it is currently
*unfalsified because untested where it would matter*, which is a different
and weaker status than "confirmed viable."

**Does it survive scrutiny?** Partially, and this is the most interesting
candidate in this sweep on mechanism grounds — but the resource it demands
instead of negative energy is not free. The paper's own analysis (and a
distinct number surfaced during this search, see caveat below) requires a
**macroscopic, coherently aligned intrinsic spin density**, sustained over
the bubble-wall volume. This is not "negative energy by another name" in
the literal sense — spin density can in principle be positive-definite
matter with aligned fermion spins — but achieving and sustaining
laboratory-to-macroscopic coherent nuclear/electron spin polarization at
the densities required is its own frontier engineering problem (best
dynamic-nuclear-polarization systems today reach full polarization only in
mK cryogenic samples of modest size; scaling to a warp-bubble-wall volume
of aligned spins with the required density and coherence has no existing
engineering path). **Verdict: this is a genuine mechanism swap, not
bookkeeping — but "spin density too small to source torsion at
warp-bubble scale" replaces "negative energy too hard to source," it does
not remove the difficulty.**

**Caveat — literature quality control.** A second document surfaced in this
search, "Spin–Torsion Compensation in Alcubierre Warp-Drive Spacetimes
within Einstein–Cartan Gravity..." (ScienceOpen-hosted, DOI
10.14293/PR2199.003732.v2), closely mirrors DeBenedictis & Ilijić's title
and topic but is **not peer-reviewed** (ScienceOpen Preprints is a
self-publishing platform, not a journal) and could not be independently
verified against the original in this pass — treat any numbers attributed
to it (e.g. a specific "4.0×10³⁵ kg m⁻¹ s⁻¹" or "7.6×10⁶ aligned ħ/2 per m³"
threshold) as **UNVERIFIED and possibly not sourced from the real
peer-reviewed paper** until read directly. This is the same
red-flag pattern the T1-WEYL sweep and sweep-002 work has already flagged
elsewhere in this project: check absolute numbers, don't trust a
plausible-sounding preprint riding a real paper's title.

**Falsifiable prediction.** None specific to warp applications; general
Einstein-Cartan effects (equivalence-principle violations, torsion-induced
GW dispersion) are being probed by ongoing precision tests but a null
result there does not distinguish "no torsion" from "torsion present but
too weakly sourced to matter," so this is a weak experimental handle for
our purposes specifically.

**Representability.** Directly representable as a *bound check*, not a
metric search: take our existing Alcubierre/Lentz/warp_shell metric
families, compute the standard GR-required T^eff via WF (already done for
these families), and compare against the DeBenedictis-Ilijić closed-form
threshold spin density — this is pure post-processing of numbers we
already have (their formulas), no new Docker/Octave run required for a
first pass.

---

## 5. Eddington-inspired Born-Infeld (EiBI) gravity

**Mechanism.** EiBI is a Palatini theory (metric and connection are
independent fields related through a Born-Infeld-like nonlinear structure
in the Ricci tensor). The key structural claim, made explicitly in this
literature (e.g. arXiv:1807.07941, "Wormholes with nonexotic matter in
Born-Infeld gravity"; CQG 32, 235028, 2015): because the connection sourcing
the *focusing* (null convergence condition, NCC) is not the Levi-Civita
connection of the physical metric, **a violation of the NCC — required for
any wormhole throat — does not automatically imply a violation of the NEC
of the matter stress-energy tensor**, unlike in standard GR where NCC
violation and NEC violation for the matter are the same statement. This is
a structurally different loophole from f(R)'s "curvature fluid" (item 1) —
it is not obviously the same relabeling, because the auxiliary connection
is not itself a matter or fluid contribution in the same accounting.

**Observational viability today.** EiBI's single free parameter κ is
tightly bounded: neutron-star structure gives κ ≲ 10⁻² m⁵ kg⁻¹ s⁻² (the
strongest bound found, ~10 orders of magnitude tighter than Big Bang
nucleosynthesis, ~7 orders tighter than solar constraints — arXiv:1201.2544
and follow-ups); more recent generalized-parton-distribution bounds give
|κ| ≲ 0.3 m⁵ kg⁻¹ s⁻² (arXiv:2505.09291), consistent with but not
improving on the neutron-star bound. A separate constraint from GW170817's
speed-of-gravity measurement applies specifically to Born-Infeld-type
gravity (title found: "Constraints on Born-Infeld gravity from the speed of
gravitational waves after GW170817 and GRB 170817A" — content not read in
full this pass, flagged as needing a direct check before any quantitative
claim). **Net: EiBI is alive but only in a regime where κ is small enough
that deviations from GR are, by construction, tiny almost everywhere** —
the same screening-type tension as f(R): the parameter window that keeps
the theory observationally safe is the same one that limits how much
"NCC≠NEC" room there is to exploit at any accessible curvature scale.

**Does it survive scrutiny?** This is the one candidate in this sweep where
the "no exotic matter" claim is not obviously just bookkeeping — the
NCC/NEC decoupling is a real structural feature of Palatini gravity, not a
relabeling of a curvature fluid into the matter sector. That said, no
source in this pass computed what wormhole/warp *throat radius or wall
thickness* is achievable at the observationally-allowed κ bound — this is
the concrete, checkable gap. Absent that calculation, treat the claim as
"structurally plausible, quantitatively unverified at the allowed κ."

**Falsifiable prediction.** κ produces specific deviations in neutron-star
mass-radius relations and (per the GW170817-adjacent paper) a small speed-
of-gravity shift — both already actively constrained, room for a tighter
bound is shrinking, not growing.

**Representability.** This is the one candidate worth actual arithmetic
work beyond a bound check: WF gives the pure-GR required T^eff for a
candidate wormhole/warp metric; the EiBI test is deriving (from the papers'
own field equations) the NCC-relief term as a function of κ and the
metric's curvature scale, evaluating it at the neutron-star-bound κ, and
comparing magnitudes. This is a half-day analytic/numeric task, not a
Docker run — flagged as the one item in this sweep that could plausibly
justify near-term non-solver work if Filip wants a genuine number instead
of a qualitative verdict.

---

## 6. Conformal (Weyl) gravity — Varieschi's Alcubierre analysis

**Mechanism.** Varieschi & Burstein, **"Conformal Gravity and the
Alcubierre Warp Drive Metric,"** *ISRN Astronomy and Astrophysics* 2013,
482734, arXiv:1208.3706 (checked directly) — re-derive the Alcubierre
metric's energy requirement using Mannheim-Kazanas conformal (Weyl) gravity
instead of GR's field equations. Conformal gravity's vacuum solution
carries an extra linear potential term (beyond Newtonian 1/r); the paper
finds that **for particular choices of the warp shape function**, the
resulting energy density does not violate the weak energy condition.

**Observational viability today — this is the load-bearing problem.**
Mannheim's conformal gravity program (the theory this paper depends on
entirely) has been challenged on multiple independent fronts
(arXiv:1305.0163, "Problems with Mannheim's conformal gravity program," and
its citation trail): (i) it does not reduce to Newtonian gravity at short
distance without positing an unphysical singular structure for the proton's
mass density; (ii) it appears to conflict directly with laboratory
Cavendish-type experiments; (iii) it predicts gravitational **repulsion**
in some regimes, in tension with solar-system observations; (iv) the
theory's extra field content raises a ghost concern that Mannheim disputes
via a PT-symmetry argument that is itself contested in the literature
(unresolved dispute, not a settled defense). No GW170817-type direct
constraint was found in this pass (conformal/Weyl gravity is fourth-order
with different propagating degrees of freedom than standard Horndeski, so
the usual GW-speed argument doesn't transfer cleanly — flagged as an open
check, not a clean pass). **Bottom line: this is a theory under serious,
long-standing challenge on ordinary solar-system/laboratory grounds, well
before any exotic-physics test is needed.** The paper's own framing is
explicit and honest about this: "if conformal gravity is a correct
extension of general relativity, superluminal motion via an Alcubierre
metric might be a realistic solution" — a large, openly stated conditional.

**Does it survive scrutiny?** The WEC result is real *within the theory*
but is (a) conditional on shape-function choices, not generic, and (b)
built on a foundation ((i)-(iii) above) that a substantial fraction of the
GR community considers falsified or at minimum unresolved against basic
terrestrial gravity experiments. This is the weakest candidate in the
sweep on the "is the underlying theory alive" axis, regardless of the
mechanism's internal cleverness.

**Falsifiable prediction.** The theory's own signature predictions (galaxy
rotation curves without dark matter via the linear potential term) are
themselves disputed against modern rotation-curve and lensing data by the
critique literature above — this is not a clean, currently-open
falsification test, it is a live dispute about whether the theory has
already failed.

**Representability.** Not worth solver time — the underlying theory's
observational status is the blocker, not the metric mechanics; no amount of
WF work resolves whether conformal gravity is correct.

---

## 7. Massive gravity (dRGT / bimetric)

**Mechanism.** A massive graviton's field equations contain, per the
literature (arXiv:2410.04533, arXiv:2306.06911, arXiv:2408.02717 on
massive-gravity wormholes), an effective stress-energy term with an
intrinsically anisotropic, "dark-energy-like" structure from the graviton
mass term; wormhole papers use this term to reduce the matter-sector NEC
violation required.

**Observational viability today.** Graviton mass is bounded extremely
tightly by direct GW dispersion measurements: m_g ≲ 7.7×10⁻²³ eV/c² from
GW170104-class events (Compton wavelength ≳ 1.6×10¹⁶ m), with GW170817
providing an independent, competitive bound via the same
speed-of-gravity-vs-light argument used for scalar-tensor theories, and
binary-pulsar timing giving additional bounds in a different regime
(arXiv:2007.04531). dRGT-type massive gravity in its self-accelerating
branches also faces the Boulware-Deser ghost in generic backgrounds,
requiring Vainshtein screening to recover GR locally (same screening
tension as items 1 and 5: the safe corner is where the extra field is
suppressed).

**Does it survive scrutiny?** No — this is the cleanest quantitative kill
in the sweep. A graviton mass this small produces a Compton wavelength
measured in **light-years**; any effective stress-energy contribution
from the mass term at spacecraft/laboratory length scales (meters to tens
of meters) is utterly negligible relative to the magnitudes needed to
offset a warp-bubble-wall NEC violation. The mechanism is real in the
theory but numerically irrelevant at any engineering-relevant scale given
current bounds — this is not a relabeling dispute, it is a magnitude
failure.

**Falsifiable prediction.** Tighter graviton-mass bounds from future GW
catalogs (LISA, next-gen ground detectors) will only shrink the available
room further, not open it up.

**Representability.** Not worth solver time — the bound alone (a
back-of-envelope Compton-wavelength argument) settles the question without
any metric evaluation.

---

## Adjacent non-modified-gravity claims found (flagged, out of scope but relevant)

- **"Steering a warp drive without exotic matter,"** An T. Le, arXiv:2606.22531
  (June 2026) — **pure GR**, not modified gravity. Uses photon-rocket
  recoil / Bondi mass-loss (a reaction-drive mechanism) to solve the
  *acceleration/steering* problem for an already-static positive-energy
  drive without exotic matter; explicitly does **not** address whether the
  static bubble wall itself is exotic-matter-free (out of this paper's
  scope by its own framing). Directly relevant to the project's own T2
  positive-energy-soliton line, not to this modified-gravity sweep — noting
  it here so it isn't independently rediscovered as a "modified gravity"
  hit later.
- **"Positive Energy Warp Drive from Hidden Geometric Structures,"** Fell &
  Heisenberg, *CQG* 38, 155020 (2021), arXiv:2104.06488 — also **pure GR**.
  Reinterprets the Eulerian energy decomposition to construct a
  superluminal soliton sourced by purely positive energy density (claimed
  total mass ~4 orders of magnitude below solar mass). This is squarely in
  the same family as Lentz/Bobrick-Martire (already in GROUND TRUTH) and
  should be checked by the T2 track directly with Warp Factory, not here —
  flagging the "superluminal" framing explicitly as requiring the same
  scrutiny (F4: is it actually superluminal-capable, or subluminal-only
  once fully checked, per the Lentz precedent where our own R3 test found
  NEC/WEC violated contra the paper's claim).
- **"General formalism, classification, and demystification of the current
  warp-drive spacetimes,"** Barzegar, Buchert & Vigneron, arXiv:2602.16495
  (Feb 2026) — a general skeptical GR-only classification/review paper;
  useful as a companion reference for the T2 track's own metric-family
  work but not itself a modified-gravity candidate. Worth a read by
  whoever next touches ignition/metrics/families.py for classification
  language, not fetched in full detail this pass (budget).

---

## Constraint summary table

| Theory | Mechanism | Alive today? | No-exotic-matter claim survives? | Magnitude at engineering scale |
|---|---|---|---|---|
| f(R) | curvature "fluid" in effective EMT | Yes, screened corner only | No — Lobo et al.'s own framing: total effective EMT still violates NEC | Screening suppresses the extra term exactly where you'd want it |
| Horndeski (general) | non-minimal scalar EMT / stealth cancellation | Mostly dead (GW170817); only cubic Galileon/KGB survives | Unverified for the surviving subclass; "stealth" hides rather than removes | No wormhole/warp solution shown in the surviving subclass |
| Braneworld (RS/DGP) | bulk stress-energy or matter-free brane geometry | RS: sub-mm bounds tight; DGP self-accel branch largely excluded | Relabeling (bulk) or true-but-irrelevant (matter-free, no cargo) | Extra-dimension size too small for macroscopic engineering |
| Einstein-Cartan | spin-torsion sources effective EMT | Alive (torsion non-propagating, untested where it'd matter) | Genuine mechanism swap, not relabeling — but demands unattainable coherent spin density | Requires macroscopic aligned spin polarization — no engineering path |
| EiBI | Palatini NCC≠NEC decoupling | Alive, κ tightly bounded (neutron stars) | Best candidate for a real (non-relabeled) loophole; magnitude unquantified | κ bound leaves an unquantified but likely small window — the one open numeric question |
| Conformal (Weyl) gravity | linear-potential vacuum term | Seriously challenged (solar system/Cavendish) | Conditional on shape function; foundation disputed | Moot — theory viability itself is the blocker |
| Massive gravity | graviton-mass anisotropic EMT | Alive, but m_g ≲ 7.7e-23 eV (Compton λ ≳ light-years) | No — magnitude failure, not a relabeling dispute | Utterly negligible at meter/spacecraft scales |

---

## Ranked shortlist (candidates worth any non-literature effort)

1. **Einstein-Cartan spin-torsion bound check** (item 4). First test: pure
   post-processing, no new solver run — take the DeBenedictis-Ilijić 2018
   closed-form threshold spin-density formula and evaluate it against our
   existing WF-computed T^eff for the Alcubierre/Lentz/warp_shell families
   already in ignition/metrics/families.py, then compare the required spin
   density to the best documented laboratory coherent nuclear/electron spin
   polarization densities. Expected outcome per the honest odds framing:
   most likely a clean, quotable "N orders of magnitude beyond any known
   spin-polarization technology" bound — itself a useful, citable negative
   result in the same style as the QI/Ford-Roman analysis already on file
   (docs/qi-analysis.md).
2. **EiBI NCC-relief magnitude at the neutron-star κ bound** (item 5). First
   test: half-day analytic derivation (not a Docker run) of the NCC-relief
   term as a function of κ, evaluated at κ ≈ 10⁻² m⁵ kg⁻¹ s⁻², compared
   against the WF-computed GR-required T^eff for a representative wormhole
   or warp-shell metric at laboratory-to-spacecraft curvature scale. This is
   the one theory in the sweep where the "not relabeling" claim is
   structurally plausible and the arithmetic to check magnitude has not yet
   been done by anyone found in this search — genuine open question, cheap
   to close.
3. *(No third entry.)* Every other candidate (f(R), general Horndeski,
   braneworld, conformal gravity, massive gravity) fails either the
   observational-viability test or the magnitude test decisively enough
   that no solver or derivation time is justified — see per-candidate
   verdicts above.

## Verdict

**The well-supported negative result, stated plainly:** no observationally
viable modified-gravity theory found in this sweep eliminates the
exotic-matter (NEC-violation) requirement for warp-type solitons without
either (a) failing basic solar-system/GW/cosmology tests itself, or (b)
moving the violation into a different field or dimension that is either
still negative-energy-like in aggregate, or bounded by existing data to be
numerically irrelevant at any engineering-relevant scale. Two candidates
(Einstein-Cartan torsion, EiBI's Palatini NCC/NEC split) are structurally
distinct enough from ordinary relabeling to be worth a cheap, non-solver
sanity check (above); neither has, in the literature surveyed here, been
shown to close the ~30-orders-of-magnitude scale gap that is this project's
central problem (per CLAUDE.md GROUND TRUTH) — they would, at absolute
best, buy a modest, quantified factor, not a mechanism-level escape. This is
consistent with — not contradicted by — the project's existing T2 finding
that every *structural-realism* lever tried in pure GR (TOV mass,
polytropic EOS, compactness coupling) also only ever reduced violation
magnitude, never zeroed it out. **No solver work (Warp Factory or
otherwise) is recommended on modified gravity beyond the two cheap
post-processing checks above** — this sweep does not surface a concrete
representable candidate meeting ADR-004 S1-C's bar ("no solver work unless
a concrete representable candidate survives review").

---

## Sources (arXiv IDs / DOIs as found)

- DeBenedictis, A. & Ilijić, S., "Energy condition respecting warp drives:
  the role of spin in Einstein-Cartan theory," *CQG* 35, 215001 (2018).
  arXiv:1807.09745 — https://arxiv.org/abs/1807.09745 (checked directly)
- ScienceOpen-hosted document, DOI 10.14293/PR2199.003732.v2 — **not
  peer-reviewed, numbers UNVERIFIED**, flagged as a possible
  title-riding derivative of the above — https://www.scienceopen.com/hosted-document?doi=10.14293%2FPR2199.003732.v2
- Varieschi, G. U. & Burstein, Z., "Conformal Gravity and the Alcubierre
  Warp Drive Metric," *ISRN Astron. Astrophys.* 2013, 482734. arXiv:1208.3706
  — https://arxiv.org/abs/1208.3706 (checked directly)
- "Problems with Mannheim's conformal gravity program." arXiv:1305.0163 —
  https://ar5iv.labs.arxiv.org/html/1305.0163
- Alias, A. & Jalar, A., "Superluminal Geometrodynamics of Braneworld
  Hyperdrive via Brane-Bulk Interaction" (2022). arXiv:2203.05989 —
  https://arxiv.org/abs/2203.05989 (FTL framing in title flagged as marketing)
- Tomikawa, Y., "Wormhole on DGP brane" (2014). arXiv:1409.6816 —
  https://arxiv.org/pdf/1409.6816
- "Wormhole on the Brane with Ordinary Matter: The Broader View" (2021).
  arXiv:2105.11785 — https://arxiv.org/pdf/2105.11785
- Ezquiaga, J. M. & Zumalacárregui, M., "Dark Energy After GW170817:
  Dead Ends and the Road Ahead." arXiv:1710.05901
- Creminelli, P. & Vernizzi, F., "Dark Energy after GW170817."
  arXiv:1710.05877
- Kase, R. & Tsujikawa, S., "Dark energy in Horndeski theories after
  GW170817: A review." arXiv:1809.08735 — https://arxiv.org/pdf/1809.08735
- "Stealth Ellis Wormholes In Horndeski theories" (2023). arXiv:2306.16768
  — https://arxiv.org/pdf/2306.16768
- "On the generalized wormhole in the Eddington-inspired Born-Infeld
  gravity," *CQG* 32, 235028 (2015).
- "Wormholes with nonexotic matter in Born-Infeld gravity." arXiv:1807.07941
  — https://arxiv.org/pdf/1807.07941
- "Eddington-inspired Born-Infeld gravity: astrophysical and cosmological
  constraints." arXiv:1201.2544 — https://arxiv.org/abs/1201.2544
- "Eddington-inspired Born-Infeld gravity: Constraints from the
  generalized parton distributions (GPDs)." arXiv:2505.09291 —
  https://arxiv.org/html/2505.09291
- "Constraints on Born-Infeld gravity from the speed of gravitational
  waves after GW170817 and GRB 170817A" (title found; not read in full
  this pass — flagged as needing direct verification before quoting a
  number).
- "A Review of Stable, Traversable Wormholes in f(R) Gravity Theories,"
  MDPI *Symmetry* 16, 1007 (2024). https://www.mdpi.com/2073-8994/16/8/1007
- "Traversable Wormholes with Non-Exotic Matter: The Role of Higher
  Curvature Corrections." arXiv:2605.18376 — https://arxiv.org/html/2605.18376v1
- "Wormhole geometries in modified gravity" (2024). arXiv:2412.09228 —
  https://arxiv.org/pdf/2412.09228
- "Rotating Casimir wormholes in f(R) gravity," *EPJC* (2025).
  https://link.springer.com/article/10.1140/epjc/s10052-025-14833-3
- "Evolving wormhole formation in dRGT massive gravity." arXiv:2410.04533
- "Wormhole formation in massive gravity: An analytic description."
  arXiv:2306.06911
- "Properties of wormhole model in de Rham-Gabadadze-Tolley like massive
  gravity with specific matter density." arXiv:2408.02717
- "New Graviton Mass Bound from Binary Pulsars." arXiv:2007.04531
- GW170104 graviton mass bound (LIGO/Virgo), m_g ≲ 7.7×10⁻²³ eV/c² —
  https://en.wikipedia.org/wiki/GW170104
- Le, An T., "Steering a warp drive without exotic matter" (2026).
  arXiv:2606.22531 — https://arxiv.org/abs/2606.22531 (pure GR, out of
  modified-gravity scope, flagged for T2 track)
- Fell, S. D. B. & Heisenberg, L., "Positive Energy Warp Drive from Hidden
  Geometric Structures," *CQG* 38, 155020 (2021). arXiv:2104.06488 —
  https://arxiv.org/abs/2104.06488 (pure GR, "superluminal" claim flagged
  for independent T2-track scrutiny per the Lentz precedent)
- Barzegar, H., Buchert, T. & Vigneron, Q., "General formalism,
  classification, and demystification of the current warp-drive
  spacetimes" (2026). arXiv:2602.16495 — https://arxiv.org/pdf/2602.16495
