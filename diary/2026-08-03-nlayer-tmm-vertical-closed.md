---
tags: [diary, t1, casimir, multilayer, tmm, t1-ml, lifshitz]
type: diary
date: 2026-08-03
---

# 2026-08-03 — T1-28: the vertical multilayer question, closed

CPU-only, no Docker, no SCUFF-EM. run-002 still owns the container.

T1-28 asked for an arbitrary-N flat-stack TMM recursion in
`scripts/lifshitz_multilayer.py` so the vertical Au/SiO₂ question could be
settled analytically. The implementation was already sitting uncommitted with
one failing test; I fixed the test, verified the recursion, ran the family it
was built for, and committed.

## The test that was wrong

`test_nlayer_zero_layers_matches_bare_substrate` asserted

```python
lifshitz_nlayer_E_per_A(d, EPS["Au"], [], EPS["Si"])
    == lifshitz_E_per_A(d, EPS["Si"])
```

i.e. an **Au-upper / Si-substrate** configuration against a **symmetric
Si|Si** one. Those are different physical quantities (−9.75e-7 vs −8.45e-7),
so the test could never have passed. It failed identically under
`eps_si_legacy`, so it had nothing to do with the same-day ε_Si replacement —
worth stating because the timing invited that assumption.

The zero-layer identity is worth pinning, so I kept the test and made it check
the thing it was reaching for, twice:

- **symmetric** — same material both sides, against `lifshitz_ref`'s
  independent trapezoid quadrature (cross-module, so cross-family tolerance
  1e-3, matching its sibling `test_nlayer_uniform_stack_matches_bulk`);
- **asymmetric** — Au over Si, against the coated path with the coating set
  *to the substrate material*, which makes `r_coat,sub = 0` and reduces to the
  bare substrate for any thickness. Same quadrature family, so `rel=1e-9`.

The second one is the case the first cannot reach, and it is the one the
original test was actually trying to write.

The recursion itself is correct — I checked the index bookkeeping (`eps_seq =
[vacuum] + layers + [substrate]`, thickness `t_i` pairing with `kap_seq[i+1]`,
zero layers collapsing to the vacuum→substrate Fresnel coefficient). 15/15.

## The physics, which came out stronger than the task asked for

The plan §3 already had "every periodic Au/SiO₂ stack on Au *loses* to bulk
Au" from a handful of sample points. With arbitrary N I could sweep the family
instead of sampling it, and the sharp statement is:

**The supremum over all vertical Au/SiO₂ layer schedules is bulk Au itself,
approached monotonically from below, never exceeded.**

`[Au(t)/SiO₂(10 nm)]×3` on an Au substrate, ratio to bulk Au:

| top Au t | 5 nm gap | 50 nm gap |
|---|---|---|
| 2 nm | 0.873 | 0.776 |
| 10 nm | 0.984 | 0.938 |
| 50 nm | 0.99994 | 0.99915 |
| 100 nm | 1.00002 | 1.00002 |

(the trailing 2e-5 is cross-family quadrature noise, not an excess).
Converged by ~5 periods at every thickness.

In hindsight this is one line of physics — burying a lower-ε material under
gold can only lower the stack's reflectivity, so the best a schedule can do is
get out of the way. But "obvious in hindsight" and "measured over the whole
two-parameter family" are different epistemic states, and only the second one
closes a task. It is also tighter than the §3 envelope corollary's ×1.025 cap,
and consistent with it.

**Consequence for T1-ML:** the reframing already in the plan (plumbing
validation + lateral contrast, *not* a magnitude search) is now backed by a
family sweep rather than an argument plus samples. Nothing about T1-ML's
lateral-contrast question is answered here — that remains open and is a
different experiment.

## Note

The Au/SiO₂ numbers are unaffected by today's ε_Si replacement (no Si in the
stack). `docs/t1-material-levers-plan.md` §3 and the Month-1 list updated,
T1-28 marked DONE in the queue.
