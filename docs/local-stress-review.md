# Nullbreak theory review

30 December 2026 · [Nullbreak 027b70c](https://github.com/f1l1ph/Nullbreak/tree/027b70c0eab6f4b7033c2a67f1cc4ce16ed74ae3) · [nullbreak-docs c735d47](https://github.com/f1l1ph/nullbreak-docs/tree/c735d4730af9e34611b90888abc4583637ec8b06)

**Recommendation.** Keep the Casimir solver and the numerical relativity benchmarks. Retire the ship progress metric. Reopen the link between the two tracks only when a calculation supplies an actual conserved source, including matter and supports, for a specified spacetime. The most useful current experiment is a comparison of interaction energy, local stress and force under the same material model.

## 1. A sign reversal hidden by the choice of observable

In [the Q-76 calculation](https://github.com/f1l1ph/Nullbreak/blob/027b70c/scripts/t1_q76_stress_tensor.py), the authors explicitly acknowledge assigning the entire interaction energy to the gap. That definition is useful for comparing designs. Downstream, however, they use the assigned density in a local electromagnetic trace relation, compute null-energy combinations and compare stress tensors with gravity sources. The trace residual is zero by construction. It cannot validate the original density assignment.

Let d be the vacuum separation. The following three quantities are distinct.

1. The binding energy per area divided by d, measured relative to infinite separation.
2. The renormalized electromagnetic energy density at a point in the gap, with the empty-space vacuum subtracted.
3. The part of that local density left after also subtracting the two isolated interfaces at the same distances.

The calculation uses the [repo's iridium fit](https://github.com/f1l1ph/Nullbreak/blob/027b70c/scripts/lifshitz_ref.py) and [Sopova and Ford, equations 6–9](https://arxiv.org/pdf/quant-ph/0504143). The following are numerical results at zero temperature for two homogeneous half-spaces. No claim is made for actual atomically thin films.

| Gap | Binding per gap volume | Midpoint field | Midpoint after subtracting isolated surfaces | Normal pressure | Midpoint field + pressure |
|---:|---:|---:|---:|---:|---:|
| 0.7 nm | −3.968e7 | +1.487e9 | +1.666e7 | −8.129e7 | +1.405e9 |
| 5 nm | −8.258e4 | +2.648e6 | +2.263e4 | −1.873e5 | +2.461e6 |
| 50 nm | −30.19 | +530.5 | −11.33 | −78.16 | +452.3 |
| 1 µm | −3.740e−4 | +8.660e−4 | −3.391e−4 | −1.089e−3 | −2.234e−4 |

All columns after gap are in J/m³, numerically equivalent to Pa for pressure. The last column contracts the static field stress with a normal null direction normalized to unit time component. The 1 µm row illustrates why positive local energy alone does not settle the null energy condition (NEC). At 0.7 nm the [archived Q-76 result](https://github.com/f1l1ph/Nullbreak/blob/027b70c/data/artifacts/q76/t1_stress_tensor_q76.json) instead yields −1.210e8 J/m³ for its normal combination.

### How to check the calculation

Introduce dimensionless variables $x=κd$, $μ=ξ/(cκ)$ and $q_p=r_p^2 e^{-2x}$. The reflection amplitudes are evaluated at imaginary frequency. For equal half-spaces the midpoint expression is

$$
U_m=\frac{ℏc}{2π^2d^4}\int_0^∞dx\,x^3\int_0^1dμ
\sum_{p=TE,TM}\frac{-μ^2q_p+(1-μ^2)r_p e^{-x}}{1-q_p}.
$$

In the same integral replace the fraction by $-q_p/(1-q_p)$ for the pressure or by $\log(1-q_p)/(2x)$ for the assigned binding density. Away from the midpoint the term linear in reflection gains a hyperbolic cosine. It cancels between polarizations for ideal conductors and generally survives for dispersive mirrors. This is the mechanism behind the discrepancy. Removing both isolated interfaces additionally subtracts the single-reflection contribution without the multiple-reflection denominator.

The script reproduces the ideal-conductor energy density and factor of three for normal pressure. The dimensionless lossless plasma midpoint zero is 96.6, consistent with the paper's approximate 100. A second integral with frequency as the outer variable and the same optical fit agrees within 0.0003% for the five tested gaps from 0.7 nm to 8.4 µm. Agreement tests numerical implementation. It supplies no bound on model error. A local continuum dielectric with sharp interfaces has unphysical near-surface divergences. At 0.7 nm the lack of microscopic surface response is especially important.

### The experiment changes when the target changes

The example [damping study](https://github.com/f1l1ph/Nullbreak/blob/027b70c/decisions/2026-08-31-q97-au-eps-model-ruling.md) addresses short-gap binding. Its conclusion should stay scoped to that observable. I rescaled the Drude damping of the **iridium** fit, holding other coefficients fixed. This is a sensitivity test, with no assertion that all these materials can be fabricated.

| Damping relative to repo | Midpoint U zero | Midpoint U + normal pressure zero |
|---:|---:|---:|
| 0.01 | 2.18 µm | 0.481 µm |
| 0.1 | 2.69 µm | 0.514 µm |
| 1 | 8.37 µm | 0.769 µm |
| 3 | 23.1 µm | 1.38 µm |

These are bracketed roots at zero temperature. With the original fit, at 1 µm the midpoint normal combination changes from −2.23e−4 at zero temperature to +8.80e−4 J/m³ at 300 K. This finite-temperature check uses the Drude zero mode and includes thermal radiation. It freezes the optical response. Realistic predictions require temperature-dependent optical data, and comparing to a thermal bath instead of vacuum changes the subtraction.

The supplementary multilayer experiment in nullbreak_local.py uses a vacuum gap, a 0.5203 nm film and the same bulk response. [Q-18](https://github.com/f1l1ph/Nullbreak/blob/027b70c/scripts/t1_stress_tensor.py) differentiates the separation between a single film and a stack. I obtain −65.9 MPa for that edge gap and −66.9 MPa deep inside a symmetric stack, checked by changing every period together. Keep these geometries separate. The result does not transfer directly to the tunnelling model, whose junction medium changes the constitutive equations in the gap.

## 2. What Lean establishes

Nullbreak.lean checks the following facts over the real numbers with Lean 4.19.0 and Mathlib v4.19.0. All displayed axiom dependencies are standard. No admitted steps or numerical oracles are used.

- Under the stated passive half-space assumptions the TM amplitude is at least the magnitude of the TE amplitude. With positive denominators the polarization sum multiplying the hyperbolic cosine is nonnegative.
- Each mode is minimized at the midpoint. The ordering survives a finite sum of contributions. Passing to the continuum requires convergent integrals. The script does not formally prove that passage.
- For a static diagonal traceless field with equal transverse pressures and attractive normal pressure, a nonnegative midpoint density and normal null combination plus the midpoint lower bound imply nonnegative null contraction in every direction.
- With ideal parallel plates, if integrated longitudinal force balance requires support stress of 3 times the magnitude of the negative field energy, and the supports' energy is at least that stress, total energy is at least twice the binding magnitude. The theorem assumes the balance and energy inequality. See [the full physical argument](https://doi.org/10.1103/PhysRevD.105.085016).

The next formal target is a **verified numerical enclosure** at a fixed separation. Bound the low- and high-frequency tails and enclose a partition of the remaining domain by rational intervals. Only after enclosing the sign can a theorem replace the numerical midpoint premise. This still leaves the dielectric model as a physical assumption.

## 3. Other readings of the archived evidence

- **Good numerical diagnosis.** For flat Ir at 0.7 nm I recover 62.921% of the converged binding magnitude with the original 10-point frequency rule, 100.332% at 32 nodes and 100.0003% at 96. The [Q-67 diagnosis](https://github.com/f1l1ph/Nullbreak/blob/027b70c/decisions/2026-08-29-q67-scuff-xi-rule-ruling.md) holds up. The corrected [preflight](https://github.com/f1l1ph/Nullbreak/tree/027b70c/data/artifacts/m03_scuff_v4) does not show a completed 3D solve.
- **Geometry.** The [gold trapezoid](https://github.com/f1l1ph/Nullbreak/blob/027b70c/data/t1_cmaes/run-001/winner_g8.json) has a nominal mid-height gap of 50 nm, a mean of 58.31 nm and a closest point of 5.146 nm in the ideal profile. Its provisional 84.54 times enhancement is roughly 53.4% of flat gold at that closest spacing under the same Drude model. The mesh shift exceeded the 10% tolerance. The ratio is conditional on the archived corrugated solve. Geometry control remains interesting for tuning force, including suppression.
- **Material learning.** [Sweep 008](https://github.com/f1l1ph/Nullbreak/blob/027b70c/data/t1_surrogate/sweep-008.jsonl) gives 15.16% median relative error across three preregistered predictions against a 7% threshold. Use held-out materials and entire shape families. Compare against direct integration and simple approximations before training a larger network. A [December 2026 preprint](https://arxiv.org/abs/2612.43301) suggests a low-dimensional representation for parallel-plate forces. Its applicability to local energy is untested.
- **General relativity.** I refit [16 offset rows](https://github.com/f1l1ph/nullbreak-docs/tree/c735d47/backup/data/t2_search/box45). The continuum intercept is +0.000380 with nominal interval [−0.00758,+0.00834]. Dropping the finest resolution changes the estimate to −0.00312. The reduced chi-square is 55 and the boundary ratio is 1.976 versus a 0.001 limit. The safe conclusion is unresolved ranking. The margin has no interpretation as a fraction of physical energy saved. [The driver](https://github.com/f1l1ph/Nullbreak/blob/027b70c/ignition/driver.py) counts a one-sided shift threshold in its legacy path. It admits overshoot. Audit connected interior volume, tidal loads and observer coverage separately. [WarpAX](https://github.com/anindex/warpax) is a useful independent comparison.
- **A result worth testing again.** The paired [shell data](https://github.com/f1l1ph/nullbreak-docs/blob/c735d47/backup/data/t2_search/eos_ns41_check.json) give 38.2%, 42.0% and 38.3% reductions of the magnitude of the sampled peak null violation. Every minimum remains negative. Evaluate a matched geometry with an independent tensor calculation before claiming a continuum effect. The [Ford–Roman style argument](https://arxiv.org/abs/gr-qc/9702026) relies on a field, state, observer and sampling regime. Treat the order-of-magnitude screens in the repo as conditional.
- **Mass accounting.** The periodic record gives a mass-equivalent reduction of 1.62e−10 kg per m³, against roughly 9,619 kg of Ir at bulk density. The [repo's net-energy audit](https://github.com/f1l1ph/Nullbreak/blob/027b70c/data/artifacts/n8_qi_audit/qi_volumetric_audit.json) already finds no net weak energy condition violation in its 87 cells. A scalar energy ratio cannot demonstrate transport or a net force.

## 4. Next experiment and stopping rule

First match the pressure and its gradient to an independent experiment such as [on-chip silicon measurements](https://doi.org/10.1038/ncomms2842) or [metallic gratings](https://doi.org/10.1038/ncomms3515), using the experimental geometry and material data. Freeze the scoring metric, closest gap and uncertainty budget before fitting. Reserve one dataset for a blind check. A force measurement tests the pressure model. It does not by itself verify the local energy density.

Then compute the actual local tensor for the same geometry with a second implementation. Distinguish electromagnetic and material contributions and verify stress conservation. Keep a negative result if the predicted sign changes across defensible response models. No further automated shape search for gravitational applications is warranted while the optimized scalar cannot predict the sign of the desired local source.

## Reproduction

Run from the root of Nullbreak. The local stress integration is self-contained. Only the archived-data audit needs a sibling checkout of [nullbreak-docs at c735d47](https://github.com/f1l1ph/nullbreak-docs/tree/c735d4730af9e34611b90888abc4583637ec8b06).

```sh
python -m pip install numpy scipy pytest
python scripts/nullbreak_local.py
python scripts/nullbreak_audit.py . ../nullbreak-docs
python -m pytest foundry/tests/test_local_stress.py
```

With a matching Lean toolchain and Mathlib v4.19.0 available in a Lake project, run `lake env lean /absolute/path/to/Nullbreak/formal/Nullbreak.lean` from that project. See [the proof file](../formal/Nullbreak.lean) for the assumptions.

At baseline 027b70c, 374 Python tests passed and 23 Docker-dependent cases skipped. I reran the periodic calculation and scored archived outputs. I did not rerun SCUFF-EM or Warp Factory, validate laboratory hardware or prove the numerical signs in Lean. The scripts leave the archived data unchanged.
