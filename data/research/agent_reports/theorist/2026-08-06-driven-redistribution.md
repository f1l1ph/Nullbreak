# N5 — Driven-cavity local redistribution (QuTiP/Gaussian), 2026-08-06

Task: Q-3 (`.claude/TASK_QUEUE.md`), spec §N5 of
`data/research/agent_reports/theorist/2026-08-05-new-physics.md` + §1 of the
2026-08-05 dynamic/non-equilibrium literature scan. CPU-only, no Docker.
Engine: `scripts/t1_driven_redistribution.py`; tests:
`surrogate/tests/test_n5_driven_redistribution.py` (11 green); artifacts:
`data/artifacts/n5/`.

## 0. Verdict

**The structural answer to N5 is YES — but only for a lossless cavity, and
the magnitude verdict kills it as a T1 lever.** Point by point:

1. **Undriven, any state (theorem, proved + verified): NO.** For free
   evolution in a static cavity the infinite-time-averaged local excess
   density is `rho_bar(x0) = sum_n N_n w_n(x0)` with strictly positive
   weights `w_n(x0) = (omega_n f_n(x0)^2 + f_n'(x0)^2/omega_n)/2`. No
   prepared squeezed/Gaussian/any state holds time-averaged local density
   below the static Casimir baseline. Squeezing buys transient dips only,
   repaid within ~one fundamental period (measured: the optimal 6-mode
   squeezed preparation reaches −2.17 (units hbar*c/L^2) averaged over a
   window T = L/4c, ~64% of the Flanagan bound for that window; by T = L/c
   the optimum is 0 to machine precision).

2. **Driven, lossless: YES — sustained, converged, physical.** A cavity with
   a dielectric slab modulated at a frequency BELOW the fundamental
   (quasi-static regime, no DCE resonance involved) settles into a Floquet
   vacuum whose period-averaged local density sits BELOW the static-cavity
   baseline in the entire region outside the slab, indefinitely:
   sustained `rho_bar(x0) < 0` for all t, with the exact invariant
   `Int rho_bar dx = <:H0:> > 0` (global energy UP — pure redistribution,
   exactly the FHR-permitted structure N5 predicted). Best measured
   sustained dip: **−6.8e-4 hbar*c/L^2** (delta0 = 0.2, narrow slab
   w = 0.05L), i.e. **0.5% of the static Casimir baseline** |rho_cas| =
   pi/24 = 0.131 in these units. Far from the slab the depression is
   uniform: −5.2e-5 across half the cavity at the default geometry.

3. **The Floquet vacuum is the exact optimum over Gaussian states.** The
   free theorem generalizes: any excitation on top of the Floquet vacuum
   adds positively-weighted Floquet-mode occupation to the time average
   (verified: 0/6 random squeezed perturbations beat it; each raised the
   average by orders of magnitude). "Optimize drive + squeezing" therefore
   reduces to "optimize the drive and prepare the Floquet vacuum" — the
   squeezing axis is closed analytically, not just empirically.

4. **Any steady loss kills the sustained hold.** For every kappa > 0 tested
   (down to Q = omega_1/kappa ≈ 1600), the t → infinity steady state is
   drive-heated (E_total ≈ 2× the Floquet-vacuum value, kappa-independent)
   and the dip is buried under incoherent occupation (+6.9e-3 at the
   champion). The kappa → 0 limit of damped steady states is NOT the
   lossless Floquet vacuum (non-commuting limits t → inf vs kappa → 0).
   Physical reading: a real cavity holds the sub-baseline density for its
   coherence time ~1/kappa (~Q drive cycles), not forever. "Sustained"
   survives only as "as long as the state stays coherent."

5. **Magnitude: driving is a catastrophically weak way to redistribute.**
   A STATIC dielectric bump of the same contrast holds −1.1e-2 at the same
   observation point (delta = 0.05: static −0.0112 vs driven −4.6e-6 —
   **~2400× deeper**; static scales O(delta), driven dressing O(delta0^2)
   with a small prefactor). Anything a drive can do here, a material does
   three orders of magnitude better — consistent with the 2026-08-05
   theorist prior ("no factor-of-1000 sitting in driven") and with STATE's
   material-over-shape hierarchy. **No T1 lever.**

6. **F3 status: CLEAN.** No worldline-QI violation anywhere it applies (see
   §5). Two numerical pathologies were caught by the hard gates and
   excluded (§4.3) — the gates did their job; neither was physics.

## 1. Model

1D massless scalar, Dirichlet on [0, L], hbar = c = L = 1; static modes
f_n = sqrt(2) sin(n pi x), omega_n = n pi. Drive: modulated dielectric slab
(Lähteenmäki-class hardware), eps(x,t) = 1 + delta0 g(x) sin(w_d t), g a
Gaussian bump (center x_c, width w), giving the quadratic Hamiltonian
H(t) = 1/2 [x^T diag(omega) x + p^T (diag(omega) − delta0 sin(w_d t) K) p],
K_jk = sqrt(omega_j omega_k) (Int g f_j f_k) c_j c_k. The rolloff
c_j = exp(−(omega_j/Omega_c)^2), Omega_c = 10 omega_1, models finite
modulation bandwidth (a nondispersive eps(t) quench pumps every mode and
the point-density mode sum becomes cutoff-dominated — unphysical; results
depend on Omega_c at the ±10% level, an honest physical parameter, not a
convergence knob: N-refinement at fixed Omega_c is converged to 0.1%).

Observable: `rho(x,t) = <:T00(x):>` normal-ordered against the STATIC
cavity vacuum — exactly the excess over the static Casimir baseline; the
observation point sits OUTSIDE the modulated region (g(x0) ≤ 1%), where
the T00 of the bare field is unambiguous. rho is linear in the covariance
matrix, so time averages of rho = rho of the time-averaged covariance.

Dynamics: exact symplectic covariance evolution (Gaussian states are closed
under quadratic H(t) + linear loss). One-period propagator (Phi, C) by
DOP853 at rtol 1e-12; long-time behaviour from the period map. kappa = 0:
invariant Gaussian state ("Floquet vacuum") from the symplectic
eigenstructure of Phi; kappa > 0: unique periodic steady state by discrete
Lyapunov solve. QuTiP's role: independent Fock-space cross-check of the
identical driven 2-mode Hamiltonian (sesolve; agreement 5e-10 — the R2
stack validating the engine that then runs at N = 40 modes, far beyond
Fock reach).

## 2. Theorems (paper-grade, short proofs)

**T1 (static).** In the static cavity, for ANY state,
lim_{T→inf} (1/T) Int_0^T rho(x0,t) dt = sum_n N_n w_n(x0), with
w_n(x0) > 0 everywhere. Proof: expand <:T00:> in mode quadratures; free
evolution rotates mode n at omega_n; every anomalous term <a_m a_n>
oscillates at omega_m + omega_n > 0 and every coherence at
omega_m − omega_n ≠ 0 (nondegenerate spectrum), so the time average keeps
only the diagonal occupations N_n with weight w_n = (omega_n f_n^2 +
f_n'^2/omega_n)/2, which is positive since f_n and f_n' cannot vanish
together. QED. (Verified numerically to 3e-5 relative at T = 71.9.)
Corollary: sustained sub-baseline local density REQUIRES time-dependent
external dynamics — a drive; no state preparation suffices.

**T2 (driven, lossless).** For a stable Floquet system, the sustained
average from any Gaussian state is rho_bar(x0) = rho_bar_vacF(x0) +
sum_k N_k^F wtilde_k(x0), where N_k^F ≥ 0 are Floquet-mode occupations and
wtilde_k(x0) ≥ 0 are period-averaged positive forms evaluated on the
Floquet modes (same argument as T1 in the Floquet basis; cross terms
average out for quasi-energies incommensurate with w_d). Hence the Floquet
vacuum minimizes the sustained average, and the only route to
rho_bar(x0) < 0 is **rho_bar_vacF(x0) < 0: the dressed vacuum itself must
carry the dip.** It does (§4).

## 3. Engine validation (all PASS, `validate.json`)

- Symplectic error of Phi_T: 5e-9 (RK45 diagnostics) → 2e-10 (DOP853);
  vacuum rho noise floor 1e-10.
- T1 theorem: relative error 3e-5 at T = 71.9, ~1/T convergence.
- DCE anchor: single-mode parametric growth rate at w_d = 2 omega_1
  matches lambda = delta0 K_11 / 4 to 2.5e-5.
- Parametric instability zones appear exactly at k w_d = omega_m + omega_n
  (subharmonic DCE tongues at w_d/omega_1 = 1.0, 1.5, 2.0, …), as they must.
- QuTiP Fock cross-check (2 modes, identical H(t)): max second-moment
  deviation 4.8e-10.
- Hard validity gates on every reported row: state physicality
  (min eig(V + i Omega/2) ≥ −1e-6) AND the exact invariant
  Int rho dx = <:H0:> ≥ 0.

## 4. Results

### 4.1 The sustained dip (kappa = 0)

Accurate rescan (`rescan_accurate.jsonl`, irrational-offset frequency grid,
109/111 valid): sustained negativity outside the slab is a SMOOTH,
BROADBAND function of drive frequency — maximal in the quasi-static limit
(saturates below w_d ≈ 0.3 omega_1: −7.59/−7.50/−7.36e-5 at w_d/omega_1 =
0.107/0.207/0.307, delta0 = 0.2), decaying monotonically with w_d, gone
above w_d ≈ omega_1. No resonance tuning involved. Scalings, all at the
champion frequency w_d = 0.3074 omega_1 (N = 40; N = 56 agrees to 0.1%):

| delta0 | rho_bar min outside | E_total | note |
|---|---|---|---|
| 0.05 | −4.6e-6 | +4.3e-4 | ratios 3.98, 4.01 → clean delta0^2 |
| 0.1  | −1.8e-5 | +1.7e-3 | |
| 0.2  | −7.4e-5 | +7.0e-3 | default geometry (x_c 0.2, w 0.08) |
| 0.3  | −1.7e-4 | +1.6e-2 | |
| 0.4  | −3.0e-4 | +2.9e-2 | slightly sub-quadratic onset |

Geometry (delta0 = 0.2, w_d = 0.3074 omega_1): narrower slab w = 0.05 →
**−6.8e-4** (9× default; sharper modulation gradient = deeper skirt);
centered slab x_c = 0.5 → −4.9e-4; wide slab w = 0.12 → −9.0e-5. The dip
peaks in the slab's near-field skirt and the depression extends UNIFORMLY
over the whole far field (−5.2e-5 flat across x = 0.6–0.9 at default) —
the dressed vacuum redistributes globally, positive excess concentrating
in/near the modulated region (E_total > 0 always; checked exactly).

Mechanism [est]: quasi-static rectification — the drive dresses the vacuum
like an effective static dielectric of strength O(delta0^2) (measured
delta_eff ≈ delta0^2/120 at w_d = 0.31 omega_1); sign and spatial shape
match the static-slab ground state, magnitude ~3 orders weaker (§4.2).

### 4.2 Static comparison (the magnitude verdict)

Ground state of the SAME coupling inserted statically
(eps = 1 + delta g(x)), same observation point x = 0.443
(`static_ladder.json`): −2.8e-3 / −5.6e-3 / −1.12e-2 / −2.24e-2 / −4.49e-2
at delta = 0.0125/0.025/0.05/0.1/0.2 — clean O(delta), 34% of the Casimir
baseline at delta = 0.2. Driven-to-static ratio at matched depth 0.05:
**4e-4**. Even the best driven configuration (−6.8e-4) is 1.5% of the
matched static dip. Conclusion: as a way to push local density below the
baseline, modulating a material is ~3 orders of magnitude worse than
just placing the material — the drive's only unique product is (a) the
time-dependence itself and (b) sub-baseline density in a region with NO
material present (the far-field depression), at the −5e-5 scale.

### 4.3 Two numerical pathologies caught by the gates (methods warning)

1. **Marginal Floquet points.** On the commensurate scan grid
   (w_d = k·0.05·omega_1), exact subharmonic points (0.40, 0.45, 0.50,
   0.75 omega_1 …) sit on resonance-tongue boundaries: defective period
   maps, invariant states unphysical (min eig V + i Omega/2 down to
   −0.16), vacuum-start power iterations violating E ≥ 0 (E to −2e-2,
   growing ~linearly). All such rows are EXCLUDED by the gates. The
   original scan's apparent deep far-field dips at those points (−5e-4
   class, x = 0.75–0.91) are resonance-locked: 0.1% detuning kills them,
   any loss kills them — physically empty, and partially integrator noise
   besides (next item). By the F3 convention these were treated as bug
   candidates and dissected before any claim: correct outcome, the gates
   held.
2. **Integrator noise floor.** RK45 at rtol 1e-10 leaves symplectic error
   ~4e-8 in Phi_T which aliases into spurious sustained rho ~1e-5 — the
   same order as the real signal at delta0 = 0.05. All quantitative claims
   here use DOP853/rtol 1e-12 (floor ~1e-10) and are tolerance-, N-, and
   M-converged (0.1–1%). Any future reuse of this engine below |rho| ~
   1e-5 must keep the tight tolerances.

## 5. QI / F3 analysis

- **Hard gate (undriven)**: strongly-squeezed free states, Gaussian
  sampling sigma = 0.05–4.0: every smeared value obeys the optimal 1+1D
  Flanagan bound <rho>_f ≥ −1/(24 pi sigma^2). PASS (`qi_gate.json`).
- **Transient side**: optimal finite-window preparations reach ~2/3 of the
  Flanagan bound and collapse to zero by T ≈ L/c — the known "burst"
  headroom, nothing sustained. Matches the 2026-08-05 scout arithmetic
  qualitatively (transients confined to ~a light-crossing).
- **Driven, sustained**: the champion's smeared density crosses the
  Minkowski-FORM Flanagan bound at sigma* ≈ 15.4 L/c (measured crossing
  between sigma 5 and 20; smeared value → −5.6e-5 as sigma → inf while
  the bound → 0). **This is NOT an F3 violation**: the Minkowski/static
  worldline QI constrains states of the STATIC theory against its own
  vacuum; with the drive on, the background is time-dependent and the
  correct difference-QI reference is the driven system's own Floquet
  vacuum (relative to which all excess is positive — T2 above). The
  crossing has exactly the same status as the static Casimir/dielectric
  effect itself, whose sustained negative density also "crosses" the
  sigma → inf Minkowski bound: a cross-background comparison the QI does
  not govern. (Fewster–Davies mirror QIs are the established precedent
  that boundaries/backgrounds modify the bound.) All within-applicability
  checks pass; nothing here touches Ford–Roman ground truth.
- The loss result (§0.4) is the physical enforcement mechanism: with any
  decoherence the sustained hold degrades to a coherence-time hold — the
  universe does collect.

## 6. What this changes for the program

- **T1: nothing.** The driven route to deeper local negative energy at nm
  gaps is now closed QUANTITATIVELY in its strongest (redistribution)
  form: O(delta0^2) dressing, prefactor ~1e-2, vs O(delta) for materials —
  and eps-modulation depths delta0 ~ 0.2 at optical/UV frequencies are
  themselves science fiction (real electro-optic delta_eps ~ 1e-3 at MHz–
  GHz ≪ omega_1 of a nm gap). The G-CA/material ceiling hierarchy stands
  untouched; N1 (material screen) remains the only live magnitude lever.
- **New physics answer (the reason N5 ran):** the FHR redistribution
  loophole is REAL — a driven vacuum can hold time-averaged local energy
  density below the static Casimir baseline of the same geometry, in a
  material-free region, indefinitely if lossless, for ~Q drive cycles if
  not. To my knowledge no prior computation of this quantity exists
  (2026-08-05 lit scan: "redistribution question open; nobody has computed
  it"). Publishable as a small clean result either way it's used.
- **N6 hook (T1→T2 interface):** the operative constraint discovered here
  is not a QI but a COHERENCE budget: sustained sub-baseline density is a
  property of a pure dressed state and dies with the cavity's Q. Any T2
  mission arithmetic that wants driven negative energy must carry a
  decoherence term. Recommend adding this to the N6 sampling-function
  analysis as a hard input.
- **Recorded kill:** "squeeze harder / optimize the state" is dead as a
  sustained-density strategy in ANY cavity, driven or not (T1 + T2
  optimality). Transient bursts remain QI-shaped as known.

## 7. Reproduce

```
python scripts/t1_driven_redistribution.py validate      # ~3 min, all gates
python scripts/t1_driven_redistribution.py deep --delta0 0.2 --wd-over-w1 0.3074
python scripts/t1_driven_redistribution.py qi --delta0 0.2 --wd-over-w1 0.3074
python scripts/t1_driven_redistribution.py freewindow
python -m pytest surrogate/tests/test_n5_driven_redistribution.py  # 11 fast
```
Artifacts: `data/artifacts/n5/` (validate.json, scan_kappa0.jsonl [RK45-era,
superseded for |rho|<3e-5 rows], rescan_accurate.jsonl [authoritative],
detuned_battery.json, robustness.json, static_ladder.json,
final_probes.json, kappa_qi_final.json, freewindow.json, qi_gate.json).

## 8. Open questions (not run)

- Crossover Q at which the coherent dip survives contact with the bath for
  n drive periods (needs a time-resolved damped run from the Floquet
  vacuum, cheap, ~1 session) — quantifies the coherence budget for N6.
- Two-tone / shaped drives: the quasi-static rectification prefactor
  (~1/120) looked frequency-limited; a shaped g(x,t) could plausibly buy
  the skirt another order [est] — pointless for T1 magnitudes, relevant
  only if the N6 sampling analysis ever wants engineered rho(x,t).
- 3+1D scaling of the skirt depth (this is a 1+1D toy; the FHR
  no-spatial-bound theorem that motivates redistribution is a 4D
  statement, so the structural YES should transfer, magnitudes need not).
