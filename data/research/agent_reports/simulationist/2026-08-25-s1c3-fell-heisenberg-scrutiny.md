---
tags: [simulationist, t2, s1-c3, fell-heisenberg, qi, f3]
type: report
date: 2026-08-25
task: S1-C3
status: final
---

# S1-C3: Fell & Heisenberg 2021 "positive energy warp drive" — Warp Factory scrutiny artifact

**Verdict (CPU-only, pre-registered): the irrotational flat-slice ansatz behind the
claim CANNOT produce positive semi-definite Eulerian energy, and the paper's own
transcription (Eq. 11, m=n=1) has sign-changing ρ_E. Container run pending; see the
pre-registered verdict criteria (§6).** No Docker/Octave was launched (the single
container is busy with S1-A). All results below are from direct inspection of the
paper's equations + a pure-Python reference, or from the fast test suite.

- **Target:** "Positive Energy Warp Drive from Hidden Geometric Structures", S. D. B.
  Fell & L. Heisenberg, Class. Quantum Grav. 38 (2021) 155020, arXiv:2104.06488 v4.
- **Counter-claim:** J. Santiago, S. Schuster, M. Visser, "Generic warp drives violate
  the null energy condition", arXiv:2105.03079 (PRD 105, 064038 (2022)).
- **Steering note referenced by the queue:** arXiv:2606.22531 (not read here; see
  `.claude/TASK_QUEUE.md` lines 215–221).
- **Files:** see §9.

## 1. The paper's exact claim (with equation numbers)

1. **Ansatz (§3.1):** lapse `N = 1`, spatial metric `γ_ij = δ_ij`, and a shift vector
   field `N⃗` that fully describes the spacetime. The shift is decomposed by Helmholtz
   (Eq. 6): `N⃗ = ∂⃗φ + ω⃗`, `∇·ω⃗ = 0`. The line element (Eq. 7) is
   `ds² = −dt² + (dx + (∂_x φ + ω_x)dt)² + (dy + (∂_y φ + ω_y)dt)² + (dz + (∂_z φ + ω_z)dt)²`.
2. **Irrotational sector (Eq. 9):** for `N⃗ = ∂⃗φ` (ω⃗ = 0) the Hamiltonian constraint
   reduces to `8πρ = h₁ + h₂ + h₃` (c=1), with `h₁,h₂,h₃` the three 2×2 principal
   minors of the Hessian `H = ∂ᵢ∂ⱼφ`. In SI (§ "Numerics"): `ρ = c⁴/(8πG)(h₁+h₂+h₃)`.
   The claim: "the WEC ... implies the Eulerian energy density ... must be positive
   semi-definite" (§2.2) and the constructed solitons "possess positive semi-definite
   energy" (abstract).
3. **The piecewise configuration (Eq. 10):** the paper's first "purely positive
   energy" superluminal soliton (Fig. 1), central shift magnitude **1.3** (superluminal),
   travel in −z, *not C¹-differentiable* (the paper's own note — negative energy is
   "hidden" in the discontinuities/corners).
4. **The smooth C² configuration (Eq. 11):** the tuneable "physically interesting"
   soliton (Fig. 2), shift-vector potential φ with parameters `(Π, r, V, σ)`, the
   paper's stated anchor `(Π, r, V, σ) = (1/4, 6, 10, 1)` (Eq. 11 text), central shift
   magnitude ~1.26 (superluminal), exterior "Schwarzschild-like".
5. **The paper's own admission (§3.2, right after Fig. 2):** analyzing the
   Lorentz-invariant eigenvalues, **"the WEC is violated in compact regions within the
   energy distribution"** via the principal momenta, `ρ + p_i^p < 0` for some i, and
   **"no amount of modification to the configuration could get rid of these
   WEC-violating regions."** So the authors' claim is only about the *Eulerian*
   (co-moving Eulerian observer's) density, not the full WEC. The SEC and DEC are also
   stated to be violated (§3.2).
6. **Numerics (§ "Numerics"):** for the Fig. 2 configuration (their m,n), `ρ_max ≈
   3.2×10²⁶ kg/m³`, `E_total ≈ 9.25×10⁴³ J`, vs `E_☉ ≈ 1.78×10⁴⁷ J` ("four orders of
   magnitude smaller than the solar mass" — actually ~3.3 orders).

## 2. The transcribed metric (exact, from arXiv:2104.06488 v4)

The full metric is described by the shift-vector potential alone: **lapse α = 1,
spatial metric γ_ij = δ_ij, covariant shift β_i = ∂_i φ** (the paper's Eq. 7 with
ω⃗ = 0). The smooth potential (Eq. 11), verified against both the TeX source
(`PaperFINAL.tex` lines 385–391) and the arXiv HTML MathML:

```
φ(x,y,z) = V/(m+n) · { σ·[ m·n·e^{−((r − ρ^{2Π}/m)²/σ)} + m·n·e^{−((r + ρ^{2Π}/n)²/σ)} − (m+n)·e^{−r²/σ} ]
            + √(σπ)·[ −(m+n)·r·Erf(r/√σ)
                      + n·(m·r − ρ^{2Π})·Erf((r − ρ^{2Π}/m)/√σ)
                      + m·(n·r − ρ^{2Π})·Erf((r + ρ^{2Π}/n)/√σ) ] },   ρ² = x²+y²+z²,
```

with `(Π, r, V, σ) = (1/4, 6, 10, 1)` and **m(x,y,z), n(x,y,z) = free functions the
paper never specifies numerically** ("spatial functions used to set the central
gradient"). The paper's headline numbers come from their (unspecified) m,n.

**Reproducibility finding:** the paper does NOT fully specify the smooth metric. We
implement the fully-determined spherical limit **m = n = 1** (exact transcription at
the stated parameters) — this is a faithful sub-case, and the CPU results below hold
*independently of m,n* via the integral identity (§3). The paper's specific m,n (and
thus ρ_max ≈ 3.2e26, E_total ≈ 9.25e43, central shift 1.26) are **not reproducible
from the paper text**.

## 3. The falsification — provable CPU-only, no container

**(a) The integral identity (the crux).** For ANY smooth irrotational shift field
N⃗ = ∇φ on flat slices, `ρ_E = c⁴/(16πG)[(∇²φ)² − tr(H²)]`, and integration by parts
gives `∫dV[(∇²φ)² − tr(H²)] = 0` exactly (boundary terms vanish for fields whose shift
decays at infinity). Hence the **total Eulerian energy is exactly zero**, so a
positive-semi-definite ρ_E everywhere is impossible for any non-trivial smooth
irrotational warp field. Verified numerically on smooth test fields (gaussian, sech):
`∫ρ_E ≈ 0` at relative precision ~1e-7 (fast test `test_fh_integral_identity_smooth_fields`).

**(b) The m=n=1 transcription has sign-changing ρ_E.** Using the fully analytic
radial profile (no fragile finite differences near the origin cusp):
`ρ_E < 0` for ρ ≲ 1.05 (the `|∇φ| ~ ρ^{−1/2}` origin cusp of the m=n=1 choice; e.g.
−1.9e47 kg/m³ at ρ=0.2) and `ρ_E > 0` in the shell (ρ ≈ 1.5–40+; e.g. +3.7e43 at
ρ=1.5, +2.4e42 at ρ=5). So the m=n=1 realization is **not** positive semi-definite.
(Fast test `test_fh_eulerian_density_not_positive_semidefinite`.)

**(c) The paper's own escape hatches close.** The piecewise config (Eq. 10) avoids the
identity only by being non-smooth: it is asymptotically flat and irrotational, so
∫ρ_E = 0 still holds distributionally, and the claimed "purely positive" bulk must be
cancelled by **negative-energy contributions concentrated at the non-C¹ seams** — the
paper's own "hide the saddle points in the discontinuities" (the exact Lentz R3
mechanism). The smooth config (Eq. 11) is smooth, so (a) forbids positive
semi-definite ρ_E for it directly.

**(d) The paper concedes the EC verdict.** Full WEC is violated in compact regions
(`ρ + p_i^p < 0`), SEC and DEC violated — so even the authors do not claim a
WEC-clean soliton.

**Net:** the positive-semi-definite-Eulerian-energy claim does not survive the
ansatz's own field equations. This is the Lentz R3 pattern: a published
positive-energy claim that the full stress-energy falsifies. WF is expected to confirm
(§6).

## 4. Implementation

New family `fell_heisenberg` in `ignition/metrics/families.py` (repo pattern, exact):

- **Params + bounds** (all bracket the paper's anchor): `Pi_fh ∈ (0.2, 0.5)` (anchor
  1/4), `r_fh ∈ (4, 8)` (anchor 6), `V_fh ∈ (5, 15)` (anchor 10),
  `sig_fh ∈ (0.5, 2)` (anchor 1).
- **Octave snippet** builds `metric` via `threePlusOneBuilder(alpha, beta, gamma)`
  with α=1, γ=δ, β_i = analytic gradient of Eq. (11). The gradient is computed from
  the closed-form `dφ/du = −(V/2)[4u·e^{−((r+u)/√σ)²} + √(σπ)(Erf((r−u)/√σ)+Erf((r+u)/√σ))]`,
  `u = ρ^{2Π}`, `du/dρ = 2Πρ^{2Π−1}` — validated to ~1e-8 against the literal
  transcription and byte-exact against a verbatim Python transliteration of the
  snippet (dry-run, no container). Origin cell clamped (single measure-zero cusp
  point, documented in the snippet).
- `time_dependent=True` (superluminal soliton; snippet fills every time slice with the
  static shift), `template="legacy"` (no payload/demand outputs needed).
- **Reference grid:** `Ns=41, domain=30, v=1.0` (dx=0.75 m) — resolves the negative
  cusp region (ρ<1.05). The outer superluminal shell (`|N|>1` out to ρ~33) extends
  past the box; boundary contamination is documented, interior features dominate the
  EC verdict. `v` is bookkeeping only (the paper's "speed" is geometric: |N|~1.3).
- **Registration:** `EXPECTED_FAMILIES` in `test_families.py` updated.

## 5. Fast tests (CPU-only, all passing)

`ignition/tests/test_fell_heisenberg.py` — **11 passed** (plus the whole ignition fast
suite: **128 passed, 22 slow deselected**; no Docker touched):

| Test | Pins |
|---|---|
| `test_fh_registered_contract` | params/bounds bracket the paper anchor, time_dependent, legacy template |
| `test_fh_anchor_reachable_via_to_physical` | normalized→physical mapping |
| `test_fh_dispatches_to_legacy_template` | fake `_run_octave` script capture; params emitted, no S1 markers |
| `test_fh_snippet_contains_paper_metric_terms` | erf / rho^(2*Pi_fh) / threePlusOneBuilder / beta fills / cusp clamp |
| `test_fh_transcription_phi_zero_at_origin` | φ(0)=0 ("approaches zero as x→0") |
| `test_fh_transcription_spherical_symmetry` | m=n=1 ⇒ φ = φ(ρ) |
| `test_fh_analytic_gradient_matches_literal` | analytic grad == literal Eq. (11) to <1e-6 |
| `test_fh_superluminal_shift_exists` | \|N\| > 1 (superluminal soliton feature) |
| `test_fh_eulerian_density_not_positive_semidefinite` | ρ_E < 0 at ρ=0.3, > 0 at ρ=3.0 |
| `test_fh_integral_identity_smooth_fields` | ∫ρ_E = 0 for smooth irrotational fields ⇒ PSD impossible |
| `test_fh_paper_admits_wec_violation` | family doc matches the paper's own WEC admission |

Slow counterpart `ignition/tests/test_r3_fell_heisenberg.py` (1 test, `@pytest.mark.slow`,
`_octave_available` skip) — **collects cleanly, NOT run** (container busy with S1-A).

## 6. Pre-registered container verdict criteria (S1-C3)

When the container frees up, run `test_r3_fell_heisenberg.py` (Ns=41 & Ns=61, domain
30, paper anchor). The verdict is assigned as follows:

- **FALSIFICATION** (expected, the Lentz R3 pattern): WF reports `t00_min < 0`
  (Eulerian density negative — the m=n=1 realization is not positive semi-definite)
  **and** `nec_min`, `wec_min` < −1e40 at both resolutions, with the violation not
  shrinking toward zero under refinement. This confirms §3 and is consistent with
  Santiago–Schuster–Visser (2105.03079) and the paper's own WEC admission. **The
  positive-energy claim is then closed for this family**, matching how R3 closed
  Lentz.
- **VERIFY-REQUIRED** (would overturn §3 — not expected): WF reports `t00_min ≥ 0`
  **and** NEC/WEC satisfied at both resolutions. This would mean the smooth
  irrotational flat-slice ansatz evades the integral identity numerically; before any
  positive claim could be considered, it must be independently confirmed and checked
  against the identity (firewall F3: a QI/EC anomaly is a bug, not a discovery).
- **INCONCLUSIVE** (resolution-sensitive, e.g. t00_min sign flips between Ns=41/61):
  the m=n=1 cusp is sub-grid or boundary contamination dominates → report
  explicitly, do not count either way.

**Honesty rules (firewall F3/F4):** the paper's headline numbers (ρ_max ~3.2e26,
E_total ~9.25e43, central shift 1.26) depend on its unspecified m,n and are **not**
verifiable against WF; the box clips the outer superluminal shell, so absolute totals
carry boundary contamination — reported, never presented as matching the paper. **No
FTL claim is endorsed** (the metric is superluminal by construction as a *target to
test*; F4). If the reproduction shows energy-condition violations, that is the honest
result — the pipeline's job is to independently check a published positive-energy
claim, and a negative result is the deliverable, not spin.

## 7. Firewall compliance (F3/F4)

- **F3 (QI/EC anomalies are bugs, not discoveries):** the family is a *scrutiny
  target*. Its expected outcome (EC violation) is recorded as falsification of a
  published claim, identical to the Lentz R3 disposition. Nothing here is presented as
  a breakthrough; `VERIFY-REQUIRED` is the only path to a positive reading and is not
  expected.
- **F4 (no FTL/free-energy promises):** superluminality is a property of the metric
  being *tested* (the paper's own construction), not an endorsed capability. No free
  energy, no reactionless thrust, no portal claim. The report states plainly that the
  positive-energy claim fails.
- **QI framing:** the T2 theorem (~1e70 QI gap) is unchanged; this scrutiny only
  addresses whether the *classical* positive-energy claim reproduces, which it does
  not.

## 8. Counter-literature

- **Santiago, Schuster & Visser, arXiv:2105.03079 (PRD 105, 064038 (2022)):**
  "Generic warp drives violate the null energy condition" — directly addresses the
  F&H-style claim: the "positive energy" arguments "only demonstrate the existence of
  one set of timelike observers, the co-moving Eulerian observers, who see 'nice'
  physics", while the WEC requires *all* timelike observers; physically reasonable
  warp drives violate the NEC (and hence WEC/SEC/DEC). Our §3(a) integral identity is a
  stronger, container-free statement: even the Eulerian density cannot be
  positive-semi-definite everywhere for the smooth irrotational flat-slice ansatz.
- **Olum (PRL 81, 3567 (1998)):** "Superluminal Travel Requires Negative Energies" —
  the repo's ground-truth theorem that any FTL requires negative energy; consistent
  with our result.
- **Repo precedent:** Lentz (R3) — same pattern: a published positive-energy soliton
  falsified by the full stress-energy solve in Warp Factory. The F&H piecewise config
  (Eq. 10) hides its negative contribution in non-C¹ seams, the *same* FD-spike
  mechanism that dominates the Lentz violation.
- **Queue steering note arXiv:2606.22531:** noted as context in
  `.claude/TASK_QUEUE.md` (lines 215–221); not read for this artifact.

## 9. Files created / changed

- **Added:** `ignition/metrics/families.py` — `FELL_HEISENBERG` family (§4).
- **Added:** `ignition/tests/test_fell_heisenberg.py` — 11 fast (CPU-only) tests (§5).
- **Added:** `ignition/tests/test_r3_fell_heisenberg.py` — 1 slow container test, the
  pre-registered run (§6); **not run** (container busy with S1-A).
- **Changed:** `ignition/tests/test_families.py` — `EXPECTED_FAMILIES` +=
  `fell_heisenberg`.
- **Added:** this report.
- **Not committed** — coordinator (Mike) reviews and commits.
- **Pending container verification:** all WF numbers (t00_min/nec/wec at Ns 41/61,
  transport cells, totals) — the entire §6 verdict run.

*CPU validation scripts (scratch, not committed): `/tmp/fh_paper/` (transcription,
integral-theorem, and snippet dry-run checks).*
