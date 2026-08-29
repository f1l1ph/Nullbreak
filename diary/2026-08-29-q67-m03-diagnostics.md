---
tags: [t1, casimir, q-67, m-03, lifshitz, iridium, scuff-em, quadrature, diary]
type: diary
date: 2026-08-29
task: Q-67 / M-03 — sub-nm Lifshitz forensics and the class of the SCUFF failure
---

# Q-67: the solver was right, the reference was right, and the rule between them was wrong

The brief handed me four questions and an implied fifth. The four: does the
sub-nm iridium Lifshitz curve soften below 0.7 nm; does the tunneling stall
line up with it; how much room does the ε input have at ξ_c = 141 eV; and is
the M-03 SCUFF miss a material-path bug, a mesh problem, or a sign that
Lifshitz has been extrapolated past where it means anything. The implied
fifth, which is the one that mattered: *should we still believe the floor?*

Answer to the fifth: yes, and for a better reason than "we re-ran it".

## The structural realisation

I spent the first twenty minutes doing arithmetic and then stopped, because
something was off about the question itself.

For a flat parallel pair, `scuff-cas3D` and our Lifshitz/TMM reference are not
two models. They are two *numerical methods for the same equation* —
macroscopic Maxwell at imaginary frequency, sharp interfaces, local isotropic
ε(iξ), T = 0 — and the TMM expression is the exact closed-form solution of it.
Worse (better): they are fed the *identical* ε. `MATERIAL_BLOCKS['Ir']` is
pinned to `lifshitz_ref.EPS['Ir']` to better than 1e-4 by a test that lives in
`foundry/tests/test_ir_dielectric.py`.

So an error in the physics — film quality, nonlocality, the fit, the spine,
anything — moves *both* numbers and cancels in the ratio. Hypothesis (c),
"Lifshitz extrapolates too far below bulk film quality", is not merely
unsupported by the M-03 ratio. **It is unfalsifiable by it.** The ratio can
report a discretisation, a quadrature, a formulation or a reference-state
error, and nothing else.

That reframed the job from "adjudicate three hypotheses" to "find which
numerical channel ate a factor 0.62", which is a much easier job.

## Where it went

The M-03 forensics report had already named the suspect in August
(ξ-quadrature, factor 0.6292) and I could reproduce that in one line. What I
wanted was *why*, in a form that generalises — because "the quadrature was
off" is a fact, and "here is the property of the material that makes the rule
fail" is a rule.

The runner integrates ξ with GL-10 on [0, 6c/s]. At 0.7 nm that interval is
[0, 1691 eV] and Gauss-Legendre's lowest node lands at **22.07 eV**. So I
asked the only question that matters: how much of the energy is below the
lowest node?

- **PEC: 8.6 %.** Quadrature factor 1.0001. Five significant figures, free.
- **Iridium: 82.9 %.** Quadrature factor 0.6292.

Iridium's energy median at 0.7 nm sits at 7.6 eV — a factor of three *below*
the rule's first sample. The rule never looks where the energy is. And of
course it doesn't: it was validated on PEC, whose ξ-integrand is broad and
retardation-dominated, i.e. the one material for which it happens to be exact.
A perfect mirror has no dispersion to resolve.

## The part that made me go back and change someone else's conclusion

Q-66, last night, recorded a side finding for me in strong terms: SCUFF's
dielectric two-current path "is not mesh-converged at 0.7 nm — the flat Ir
pair moves −32 % under one mesh halving, *away* from TMM", with the explicit
instruction not to soften it. I didn't soften it. I checked it, and it turns
out to mean the opposite of what it looks like.

Three flat-Ir rows exist, from two sessions and two unit-cell shapes. Against
the GL-10 prediction of 0.6292:

| row | panel | E/E_TMM | / prediction |
|---|---|---|---|
| M-03, square cell | 0.35 nm | 0.6185 | **0.983** |
| Q-66, rect cell | 0.70 nm | 0.9779 | 1.554 |
| Q-66, rect cell | 0.35 nm | 0.6623 | **1.053** |

The two fine-mesh rows agree with the prediction to −1.7 % and +5.3 %, with a
7.1 % spread between them that is precisely the cell-shape systematic Q-66
itself logged as its G1 miss. The **coarse** row is the outlier, at +55 %.

Which means the coarse row's comfortable 0.978 agreement with TMM was two
errors cancelling: a mesh running 1.55× high against a ξ-rule running 0.63×
low. The refinement did not drift away from the right answer. It converged
*onto* the right answer **of the protocol as configured**. The dielectric path
is fine. The rule is not.

I like this one because the "failing" run was the honest one and the "passing"
run was the lie, which is the opposite of how it feels at the time.

## The other three questions, briefly

**Softening.** No. Over s ∈ [0.5, 1.0] nm the local exponent goes 2.072 →
2.033, monotone, zero curvature sign changes, |E| strictly growing. A 1.9 %
drift in the exponent over a factor-two change in gap — a straight line on
log-log paper, sitting next to a factor-0.62 discrepancy. There is nothing
here for a solver to fail to reproduce. The corrected curve *does* soften hard
(p 2.043 → 0.975) but that is the N3b tunneling charge, and **SCUFF has no
tunneling in it**. Comparing the miss against the corrected curve would have
been a category error; I made the plot show both curves side by side so nobody
makes it later.

**Thresholds.** They don't align. N3b's gold stalls at 0.40 / none / 0.70 nm
and reproduces exactly. Iridium doesn't stall anywhere above 0.20 nm on any of
nine rungs, and 0.20 nm is outside the continuum limit anyway. At the top of
gold's stall window iridium has given up 4.3 % of its energy and is still
growing at p = 1.70. Q-37's ε_b story again: large surface admittance, hard to
short.

**ε at ξ_c.** The band is 12.533–12.664 orders, 0.131 wide, record inside at
0.028 from the pessimistic edge. But the interesting finding is that the brief
aimed at the wrong decade, and so had we: **only 0.24 % of the 0.7 nm energy
sits above ξ_c at all**, every dataset agrees at 141 eV to ±2.9 %, and the
three genuinely independent ones (Windt 1988, PTB OCDB 2026, Henke 1993) agree
to 0.9 %. ξ_c = c/2s is a scale, not a location. Also, embarrassingly: spine A
and spine B are *not independent* at ξ_c — both take Windt above 100 eV — so
our two-spine band has been blind there. The OCDB and Henke swaps are the
first real probes of that band, and they cost 0.001 and 0.004 orders.

## What I'm handing forward

One protocol ask, cheap and general: **choose the ξ-rule from the target
material's own ξ-weight, not from the PEC validation**, and add a pre-flight
guard that refuses a dielectric row when more than ~10 % of the CPU-side
ξ-weight falls below the rule's lowest node. It costs seconds. It would have
caught M-03 before five hours of container time.

And a caveat I want on the record loudly, because this report is otherwise
good news and good news travels too fast here: **M-03 is still open.** What
closed today is the question "does the SCUFF miss mean iridium or Lifshitz is
wrong below a nanometre?" — no, and structurally it never could have said so.
The 3-D BEM verification of the floor cell is still owed. 12.64 did not move,
and it did not move because nothing in this work was capable of moving it.

Static, T = 0, no sampling time, no Ford-Roman quantity anywhere. F1–F4 clean.
