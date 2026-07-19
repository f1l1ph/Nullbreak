---
tags: [ignition, s1-c2, eibi, modified-gravity, analytic]
type: analysis
status: complete
date: 2026-07-19
---

# S1-C2 — EiBI NCC−NEC split: magnitude at the observationally allowed κ

Follow-up to `docs/s1-modified-gravity.md` item 5 (the one "structurally
plausible, quantitatively unverified" loophole from the S1-C sweep). Pure
analytic derivation + arithmetic; no solver runs. Numerical verification of
the tensor algebra in the Appendix (reproducible, no Docker).

## VERDICT

**NEGATIVE — the EiBI NCC≠NEC split cannot substitute for exotic matter at
any bound consistent with current data. Closed, publishable-either-way.**
Three findings, in decreasing order of importance:

1. **The task's premise — "the best bound is the neutron-star κ ≲ 10⁻²
   m⁵ kg⁻¹ s⁻²" — is out of date.** The current best bound is
   **laboratory particle physics**: Delhom, Olmo & Ronco, *Phys. Lett. B*
   780 (2018) 294 (arXiv:1709.04249) constrain the EiBI length to
   λ_BI ≲ 2 cm from LEP Bhabha-scattering data (non-metricity sourced by
   ∇T generates 4-fermion contact operators). That translates to
   **κ ≲ 6.7×10⁻¹³ m⁵ kg⁻¹ s⁻² — ~11 orders below the NS bound.**
   At this κ the fractional NCC relief is:
   - **4.2×10⁻⁷ at T = 10⁴⁰ J/m³** (warp/wormhole-throat scale from our WF runs),
   - **4.2×10⁻⁴³ at T = 10⁴ J/m³** (lab Casimir scale).
   Negligible at both benchmarks. O(1) relief would require
   **T ≳ 2c⁴/κ = 2.4×10⁴⁶ J/m³** (≈10¹² × nuclear saturation) — 42 orders
   above the lab Casimir supply and 6 orders above even the throat demand
   scale itself.

2. **Honesty flag: at the older NS-only bound the answer would NOT have
   been "negligible."** At κ = 10⁻², the dimensionless split at
   T = 10⁴⁰ J/m³ is κT/2c⁴ ≈ 6×10³ ≫ 1. This is *not* usable relief:
   (a) that κ range is excluded by the 2018 particle bound; (b) κT/c⁴ ≫ 1
   means the configuration is beyond the Born-Infeld density scale — the
   leading-order expansion derived here is invalid, and the full theory in
   that regime is known-pathological (curvature singularities at matter
   surfaces, Pani & Sotiriou PRL 109, 251102 (2012)); (c) reaching even
   the perturbative O(1) threshold at that κ takes T ≈ 1.6×10³⁶ J/m³ ≈
   67× nuclear-saturation density sustained over throat-wall volumes — an
   Einstein-Cartan-spin-class resource wall (S1-C bucket (c): equally
   forbidding resource swap). Not flagged VERIFY-REQUIRED because the
   "O(1) relief" occurs only at excluded κ AND outside the validity of the
   expansion — there is no verifiable claim to verify.

3. **The loophole self-destructs structurally.** The same κ∇∇T term that
   would supply gradient-channel NCC relief is exactly the non-metricity
   term that generates observable 4-fermion contact interactions in
   colliders. Any κ large enough to matter at laboratory stress-energies
   and gradients is large enough to have already appeared at LEP. The
   allowed window shrinks as experiments improve; the relief threshold
   2c⁴/κ *rises* correspondingly. At the current bound the "EiBI escape"
   gap (42 orders at Casimir supply) is wider than the straight-GR
   exotic-matter gap it was meant to bypass (~30 orders, CLAUDE.md ground
   truth). The loophole is strictly worse than the problem.

---

## 1. Conventions

- Signature (−,+,+,+); Ricci R_μν = ∂_α Γ^α_μν − ∂_ν Γ^α_μα + ΓΓ.
- SI throughout. T_μν in J/m³; define the geometrized source
  **𝒯_μν ≡ (8πG/c⁴) T_μν** (units m⁻²). 8πG/c⁴ = 2.076×10⁻⁴³ m⁻²/(J/m³).
- EiBI parameter: two conventions in the literature, related by
  **κ = 8πG κ_g**, with
  - κ_g [m²]: the parameter multiplying the Ricci tensor inside the
    determinant (q_μν = g_μν + κ_g R_μν(Γ)); λ_BI ≡ √κ_g is the BI length.
  - κ [m⁵ kg⁻¹ s⁻²]: the Bañados–Ferreira/Avelino convention appearing in
    the non-relativistic limit ∇²Φ = 4πGρ + (κ/4)∇²ρ.
  The map is fixed below by recovering exactly that Poisson equation
  (§2.4); it is also consistent with Avelino's "fundamental length
  R* = (κ/G)^½" (R* = √(8π) λ_BI).
- Cosmological constant set to zero (λ_BF = 1): asymptotically flat,
  the relevant case for local engineering questions.
- Matter couples minimally to the physical metric g; null rays and the
  wormhole/warp flare-out arguments (Raychaudhuri, topological censorship)
  live on g. The auxiliary connection Γ is the Levi-Civita connection of
  the auxiliary metric q (Palatini structure of the theory).

## 2. Field equations and leading-order expansion

EiBI field equations (Bañados & Ferreira, PRL 105, 011101 (2010)):

  (i)  q_μν = g_μν + κ_g R_μν(Γ)
  (ii) Γ = Levi-Civita connection of q
  (iii) √(−q) q^{μν} = √(−g) ( g^{μν} − κ_g 𝒯^{μν} )

Vacuum (𝒯 = 0) gives q = g and exactly GR — all deviations live inside
matter. Expand the exact algebraic relation (iii) in powers of κ_g:
q_μν = g_μν + κ_g h⁽¹⁾_μν + κ_g² h⁽²⁾_μν + O(κ³). Matching orders (matrix
expansion of √det(1+K)·(1+K)⁻¹; verified numerically in the Appendix):

  h⁽¹⁾_μν = 𝒮_μν ≡ 𝒯_μν − ½ 𝒯 g_μν            (𝒯 ≡ g^{μν}𝒯_μν)

  h⁽²⁾_μν = (𝒯²)_μν − ½ 𝒯 𝒯_μν + ⅛ 𝒯² g_μν − ¼ tr(𝒯²) g_μν

with (𝒯²)_μν ≡ 𝒯_μα g^{αβ} 𝒯_βν, tr(𝒯²) ≡ 𝒯^{μν}𝒯_μν. (h⁽²⁾ is
trace-free — its trace cancels identically, a useful check.)

From (i): R_μν(Γ) = h⁽¹⁾_μν + κ_g h⁽²⁾_μν + O(κ²). Since Γ = LC(q) and
q = g + κ_g h⁽¹⁾ + …, the Ricci of Γ relates to the Ricci of g by the
standard linear-perturbation (Lichnerowicz) operator:

  R_μν(Γ) = R_μν(g) + κ_g δR_μν[h⁽¹⁾] + O(κ²),
  δR_μν[h] = ½( ∇_α∇_μ h^α_ν + ∇_α∇_ν h^α_μ − ∇²h_μν − ∇_μ∇_ν h )

(∇ = LC(g) covariant derivative). Solving for the physical-metric Ricci:

  **R_μν(g) = 𝒮_μν + κ_g ( h⁽²⁾_μν − δR_μν[𝒮] ) + O(κ_g²)**   (★)

Zeroth order is GR in Ricci form. The O(κ) correction has an **algebraic
part** (h⁽²⁾, quadratic in 𝒯, includes the pressure/trace pieces
explicitly) and a **derivative part** (δR[𝒮], two derivatives of 𝒯).

### 2.4 Poisson-limit anchor (fixes signs and the unit map)

Static weak field, dust: 𝒯_00 = 8πGρ/c², 𝒮_00 = 4πGρ/c²,
δR_00[𝒮] = −½∇²𝒮_00. Then (★) gives
∇²Φ = 4πGρ + 2πG κ_g ∇²ρ. Matching the known EiBI result
∇²Φ = 4πGρ + (κ/4)∇²ρ (Bañados & Ferreira 2010; Pani, Cardoso & Delsate
PRL 107, 031101 (2011)) fixes **κ = 8πG κ_g** and confirms the sign of the
derivative term.

## 3. The null convergence condition in EiBI

Contract (★) with a null vector k of g (g_μν k^μk^ν = 0; all g_μν terms
drop). Flare-out/censorship theorems need R_kk ≡ R_μν(g)k^μk^ν < 0
(pointwise or averaged) at a throat; in GR this is exactly matter-NEC
violation. In EiBI:

  **R_kk = (8πG/c⁴) T_kk
         + κ_g [ (𝒯²)_kk − ½ 𝒯 𝒯_kk ]                (algebraic)
         − κ_g δR_kk[𝒮]                                (derivative)
         + O(κ_g²)**                                     (★★)

with δR_kk[𝒮] = ½(2∇_α∇_{(μ}𝒮^α_{ν)} − ∇²𝒮_μν − ∇_μ∇_ν s)k^μk^ν,
s = tr 𝒮 = −𝒯. Using matter conservation ∇_α𝒯^α_ν = 0 (valid at this
order), the ∇∇𝒯-trace pieces cancel and the derivative part reduces to
½(∇²𝒮_μν)k^μk^ν plus Riemann×𝒮 commutator terms that are O(𝒯²) and fold
into the algebraic budget with O(1) coefficients.

**Perfect fluid** (energy density ρ_e = T [J/m³], pressure p, 4-velocity u):
the algebraic part collapses to a clean closed form (verified numerically,
Appendix):

  (𝒯²)_kk − ½𝒯𝒯_kk = −½ (8πG/c⁴)² (ρ_e + p)² (u·k)²

so, since the GR term is (8πG/c⁴)(ρ_e+p)(u·k)²:

  **R_kk = (8πG/c⁴)(ρ_e + p)(u·k)² [ 1 − (κ/2c⁴)(ρ_e + p) ]
         + (derivative terms) + O(κ²)**

Two dimensionless split measures follow:

- **Algebraic relief:  ε_alg = (κ/2c⁴)(ρ_e + p) ≈ κT/(2c⁴).**
  Sign-definite for a perfect fluid with ρ_e+p > 0: genuine NCC relief for
  κ > 0 (the branch with bouncing cosmologies/maximum density), anti-relief
  for κ < 0. This is the channel that survives averaging along a null ray —
  the real ANEC-relevant loophole channel.
- **Gradient relief:  ε_grad = κ_g/L² = κ/(8πG L²)** for stress-energy
  varying on length L (from κ_g∇²𝒮/𝒮 ~ κ_g/L²). Independent of |T|, but
  **sign-indefinite** (depends on profile curvature; largely cancels when
  integrated through a localized wall) and it is exactly the non-metricity
  term Q ~ −κ_g∇𝒮 that colliders constrain (§6).

For anisotropic stress (our warp shells are momentum-flux-dominated,
T_0i ∝ v), (𝒯²)_kk = |𝒯·k|² is a Lorentzian norm and can take either
sign — the perfect-fluid relief sign is not generic. This only strengthens
the negative verdict (relief is not even guaranteed in sign for the
configurations we actually compute).

## 4. Magnitudes at the bounds

Constants: c⁴ = 8.078×10³³ m⁴s⁻⁴, 8πG = 1.677×10⁻⁹ m³kg⁻¹s⁻².
Benchmarks: T = 10⁴⁰ J/m³ (WF throat scale), T = 10⁴ J/m³ (lab Casimir,
|u| ~ 10³–10⁴ J/m³ from our sweeps).

| Quantity | NS bound κ=10⁻² (superseded) | LEP bound κ=6.7×10⁻¹³ (current best) |
|---|---|---|
| κ_g = κ/8πG | 5.96×10⁶ m² | 4.0×10⁻⁴ m² |
| λ_BI = √κ_g | 2.44 km | 2 cm |
| ε_alg @ T=10⁴⁰ J/m³ | 6.2×10³ (‼ nonperturbative, invalid — §5) | **4.2×10⁻⁷** |
| ε_alg @ T=10⁴ J/m³ | 6.2×10⁻³³ | **4.2×10⁻⁴³** |
| ε_grad @ L=1 m | 6.0×10⁶ (‼ same caveat) | 4.0×10⁻⁴ |
| ε_grad @ L=10 nm | 6.0×10²² (‼) | 4.0×10¹² (fractional only — see below) |
| T for O(1) relief, 2c⁴/κ | 1.6×10³⁶ J/m³ (67× n_sat) | **2.4×10⁴⁶ J/m³ (~10¹² n_sat)** |

The large ε_grad entries are fractional corrections to a *negligible* GR
term, not usable relief. The absolute test is what matters: to open a
throat of radius r the correction must reach |ΔR_kk| ~ 1/r². The gradient
channel supplies ~ κ_g 𝒯/L², so with nanostructured stress (L = 10 nm,
the optimistic case) and r = 1 m:

  T_needed = (c⁴/8πG)·L²/(κ_g r²) = **1.2×10³⁰ J/m³** at the LEP bound
  (8.1×10¹⁹ J/m³ even at the excluded NS bound)

— 26 (16) orders above the Casimir supply, before the sign-cancellation
problem of the gradient channel is even addressed. For comparison, the GR
demand at r = 1 m is c⁴/(8πG r²) = 4.8×10⁴² J/m³ (consistent with our WF
throat numbers ~10⁴⁰–10⁴² — a useful cross-check of the whole unit chain).

## 5. Could the split ever substitute for exotic matter?

**No, on three independent grounds:**

1. **Magnitude at the allowed κ.** O(1) relief needs T ≳ 2c⁴/κ. At the
   current best bound that is 2.4×10⁴⁶ J/m³ — 42 orders above lab Casimir
   supply, 6 orders above the throat demand scale itself, and ~10¹²×
   nuclear-saturation density as a *sustained classical fluid* filling the
   throat wall. Even at the long-superseded NS bound it is 67× nuclear
   saturation over metre volumes — a resource of the same forbidding class
   as the Einstein-Cartan macroscopic-aligned-spin wall (S1-C bucket (c)).
2. **Validity.** Wherever ε ≳ 1 the perturbative split formula (★★) is
   meaningless and the full theory must be used; the full theory in that
   regime develops curvature singularities at matter surfaces
   (Pani & Sotiriou 2012) and tensor instabilities near the BI density
   scale (Beltrán Jiménez, Heisenberg, Olmo & Rubiera-Garcia, *Phys.
   Rept.* 727 (2018), arXiv:1704.03351, review). The EiBI wormhole
   literature ("wormholes with nonexotic matter," arXiv:1807.07941 etc.)
   operates precisely in this κ𝒯 ~ 1 regime with κ treated as free — at
   the bounded κ their throat scale collapses to λ_BI ≲ 2 cm worth of
   curvature radius sourced only at ≥10¹²× nuclear density.
3. **Structural self-destruction.** The relief terms and the laboratory
   constraints are the *same operator*. Non-metricity Q_αμν ≈
   −κ_g∇_α𝒮_μν sources 4-fermion contact interactions; LEP data bound it
   today, and any future collider/precision improvement tightens κ and
   raises the relief threshold 2c⁴/κ in lockstep. There is no parameter
   window where the split matters at engineering stress-energies but is
   invisible to particle physics.

Sign caveats stack on top: relief needs κ > 0 specifically, and for the
momentum-dominated anisotropic stresses of actual warp-shell configs the
algebraic term is not even sign-guaranteed (§3).

## 6. κ-bound provenance

- **Current best (used for the verdict): |κ| ≲ 6.7×10⁻¹³ m⁵ kg⁻¹ s⁻²**
  (λ_BI ≲ 2 cm). Delhom, Olmo & Ronco, "Observable traces of
  non-metricity: new constraints on metric-affine gravity," *Phys. Lett.
  B* 780 (2018) 294, arXiv:1709.04249. Derivation read directly from the
  paper (pypdf extraction): their eq. (11)–(14) give Λ_Q ≳ 0.6 β^{1/4} TeV
  from LEP e⁺e⁻→e⁺e⁻ (σ_exp = 256.9 ± 1.4 ± 1.3 pb at √s = 207 GeV),
  translating for the BI Lagrangian (their n = 1/2 EiBI case, β_BI = 1) to
  **λ_BI ≲ 2 cm, Λ_BI ≳ 0.06 meV** — stated by the authors as >7 orders
  improvement in λ_BI over prior limits. Conversion used here:
  κ_g = λ_BI² = 4×10⁻⁴ m², κ = 8πG κ_g = 6.7×10⁻¹³ m⁵ kg⁻¹ s⁻².
  Model-dependence caveat: the bound scales as β^{−1/2} with β = O(1).
- **NS bound (the task's premise): κ ≲ 10⁻² m⁵ kg⁻¹ s⁻².** Avelino,
  "Eddington-inspired Born-Infeld gravity: astrophysical and cosmological
  constraints," *PRD* 85, 104053 (2012), arXiv:1201.2544. From the
  existence of gravitationally bound compact stars (κ < G R²); ~10 orders
  tighter than BBN, ~7 tighter than solar. Verified verbatim from the
  abstract. Still the strongest *purely astrophysical* bound; superseded
  as the overall best by the 2018 laboratory bound.
- **Nuclear-physics bound:** Avelino, arXiv:1207.4730 (JCAP) — strong
  bounds from nuclear densities, with the author's own caveat that the
  continuous-fluid approximation needs quantum-level validation at those
  scales (number not re-verified this pass; not load-bearing here).
- **GW170817:** Jana, Chakravarty & Mohanty, *PRD* 97, 084011 (2018),
  arXiv:1711.04137: |κ_g| ≲ 10²¹ m² — ~14 orders *weaker* than the NS
  bound in κ terms; confirms the S1-C sweep note that GW speed does not
  improve the constraint.
- **GPD bound:** arXiv:2505.09291, |κ| ≲ 0.3 m⁵ kg⁻¹ s⁻² — weaker than
  NS; listed for completeness (was cited in S1-C).

## 7. Limits of validity / caveats

1. **Leading-order truncation.** (★★) is O(κ_g²)-accurate only where
   ε_alg, ε_grad ≪ 1. All *verdict-bearing* numbers (the 4.2×10⁻⁷ and
   4.2×10⁻⁴³ reliefs at the current bound) are deep inside validity. The
   NS-bound row at 10⁴⁰ J/m³ is outside validity and is reported only to
   show the expansion breaks there — not as a physical relief factor.
2. **Palatini vs metric formulation.** All of this is the standard
   Palatini EiBI (BF 2010). A metric-formulation Born-Infeld theory has
   ghosts and different (generally worse) phenomenology; the NCC≠NEC
   decoupling argued in the wormhole literature is specifically Palatini.
   Torsion set to zero / projective invariance assumed (standard; the
   Delhom bound applies to exactly this class of Ricci-based theories).
3. **Matter coupling.** Assumes matter minimally coupled to g and
   ∇·T = 0 at leading order (both standard EiBI). Null geodesics and the
   censorship/flare-out arguments therefore live on g, which is what (★★)
   computes.
4. **Anisotropic stress.** Perfect-fluid closed form used for the
   headline ε_alg; general stress changes the O(1) coefficient and can
   flip the sign of the algebraic term (Lorentzian norm, §3). Does not
   change any order-of-magnitude conclusion.
5. **Averaged conditions.** Topological censorship (Friedman–Schleich–
   Witt) uses averaged conditions along complete null geodesics. The
   algebraic channel keeps its sign under averaging (for perfect fluid);
   the gradient channel largely integrates away over localized walls.
   Treated qualitatively here; irrelevant given the magnitudes.
6. **Cosmological constant** set to zero (λ_BF = 1); a nonzero Λ adds a
   uniform term orders of magnitude below everything above.
7. **β-model dependence** of the LEP bound is O(1) (β_BI = 1 exactly for
   n = 1/2 EiBI per the paper), i.e. no escape hatch by O(1) rescaling:
   even relaxing the bound by 10³ leaves the O(1)-relief threshold at
   ~10⁴³ J/m³.

## Appendix — numerical verification of the tensor algebra

Random symmetric 𝒯 on Minkowski background, exact nonlinear solve of the
algebraic field equation (iii) via `scipy.optimize.fsolve` at κ_g = 10⁻⁵,
compared against the closed forms above. Results (seed 7):
residual of exact solve 2.2×10⁻¹⁶; |h⁽¹⁾_num − 𝒮| = 8.5×10⁻⁶ = O(κ_g) ✓;
|h⁽²⁾_num − h⁽²⁾_formula| = 5.6×10⁻⁶ = O(κ_g) against h⁽²⁾ scale 0.85 ✓;
perfect-fluid null contraction: −3.0452301119915620 vs closed form
−3.0452301119915623 ✓ (machine precision).

```python
import numpy as np
from scipy.optimize import fsolve
rng = np.random.default_rng(7)
g = np.diag([-1.,1.,1.,1.]); ginv = np.linalg.inv(g)
T = rng.normal(size=(4,4)); T = .5*(T+T.T); kap = 1e-5
Tup = ginv@T@ginv; RHS = ginv - kap*Tup
iu = np.triu_indices(4)
def unpack(v):
    M = np.zeros((4,4)); M[iu]=v; return M+M.T-np.diag(np.diag(M))
def eqs(v):
    q = unpack(v); s = np.sqrt(np.linalg.det(q)/np.linalg.det(g))
    return (s*np.linalg.inv(q) - RHS)[iu]
q = unpack(fsolve(eqs, g[iu], xtol=1e-14))
trT = np.einsum('ab,ab->', ginv, T); S = T - .5*trT*g
h2 = (T@ginv@T - .5*trT*T + .125*trT**2*g
      - .25*np.einsum('ab,ab->',Tup,T)*g)
assert np.max(np.abs((q-g)/kap - S)) < 1e-4          # h1 = S
assert np.max(np.abs((q-g-kap*S)/kap**2 - h2)) < 1e-4  # h2 closed form
rho,p = .83,.21; ul = g@np.array([1.,0,0,0])
Tf = (rho+p)*np.outer(ul,ul) + p*g
k3 = rng.normal(size=3); k = np.concatenate([[np.linalg.norm(k3)],k3])
alg = Tf@ginv@Tf - .5*np.einsum('ab,ab->',ginv,Tf)*Tf
assert np.isclose(k@alg@k, -.5*(rho+p)**2*(ul@k)**2)   # fluid contraction
```

Numbers table generated by the same session (constants: CODATA G, exact c);
every entry above reproduces from
ε_alg = κT/2c⁴, ε_grad = κ/(8πG L²), T_O(1) = 2c⁴/κ,
T_needed = (c⁴/8πG)L²/(κ_g r²).
