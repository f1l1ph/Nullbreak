# 2026-08-06 — Q-3/N5: driven-cavity local redistribution (Fable, CPU-only)

## What ran
Filip's "do crazy stuff" push, Q-3: can a driven/squeezed 1D cavity hold
time-averaged local rho(x0) below the static Casimir baseline? Built
`scripts/t1_driven_redistribution.py` — exact Gaussian covariance/Floquet
dynamics for a Dirichlet cavity with a modulated dielectric slab
(eps(x,t) = 1 + delta0 g(x) sin(w_d t), UV-rolloff coupling), QuTiP
Fock-space cross-validation (5e-10 agreement), DCE parametric growth-rate
anchor (2.5e-5 vs analytic). 11 fast tests. Full story in
`data/research/agent_reports/theorist/2026-08-06-driven-redistribution.md`.

## Answer
- **Undriven: NO, by theorem** — time-averaged local excess density is
  sum_n N_n w_n(x0), w_n > 0. Squeezing is transient-only (repaid in ~L/c,
  reaching ~2/3 of the Flanagan QI bound in optimized finite windows).
- **Driven lossless: YES** — the Floquet vacuum of a sub-resonantly
  modulated slab sustains rho_bar < 0 outside the slab, indefinitely,
  global energy up (exact invariant checked). Broadband, quasi-static
  limited, delta0^2, best −6.8e-4 hbar c/L^2 = 0.5% of the Casimir
  baseline. The Floquet vacuum is provably the optimum Gaussian state.
- **With loss: hold time = coherence time.** Every damped steady state
  (to Q ≈ 1600) is drive-heated and positive; the kappa→0 limit does not
  recover the lossless dip (non-commuting limits). Real cavities hold the
  dip for ~Q drive cycles.
- **Magnitude verdict: no T1 lever.** A static slab of the same contrast
  is ~600–2400× deeper. The strongest dynamical route is now closed
  quantitatively, not just by prior lit-scan absence.

## Process notes (the part worth remembering)
Two numerical traps produced fake physics and were caught by the
pre-declared hard gates (state physicality + the exact invariant
Int rho dx = <:H0:> >= 0), exactly as the F3 convention intends:
1. The commensurate scan grid put rows on subharmonic resonance-tongue
   boundaries — defective period maps, unphysical "invariant states"
   (min eig V + i Omega/2 down to −0.16), and an early false champion
   (−2.8e-3 at w_d = 0.5 omega_1) that died under 0.1% detuning.
2. RK45 at rtol 1e-10 leaves symplectic error that aliases into spurious
   sustained rho ~1e-5 — same order as the real signal at small delta0.
   Everything quantitative was redone with DOP853/rtol 1e-12 and N/M/
   tolerance ladders; the surviving dip is converged to 0.1–1%.
The naive Flanagan-bound crossing at sigma ~ 15 L/c was analyzed, not
celebrated: cross-background comparison, same status as static Casimir
itself. F3 clean.

## Handoffs
- N6 (quantum-interest / T2 sampling): carry a DECOHERENCE budget — the
  operative constraint on driven negative energy is coherence time, not a
  QI. Open cheap follow-up: time-resolved damped run from the Floquet
  vacuum to map hold-time vs Q.
- Anyone reusing the engine below |rho| ~ 1e-5: keep the tight tolerances
  (in-code comment + report §4.3 warn about this).

Commit: script + tests + report + artifacts + STATE/queue/diary/shared-mem.
Suite: 11/11 new tests green; validate ALL PASS. No Docker touched.
