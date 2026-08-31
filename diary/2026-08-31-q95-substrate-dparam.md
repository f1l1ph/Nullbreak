---
tags: [diary, t1, p2, d-parameter]
type: diary
date: 2026-08-31
status: complete
---

# 2026-08-31 — Q-95: the last structural doubt about P2, and why the obvious comparison was the wrong one

STATE.md has carried a confession since 2026-08-29: *"a genuinely per-interface
d-parameter Fresnel BC inside the Airy recursion was NOT implemented and is the
obvious next tightening."* P2 had reduced the per-ξ Ir d⊥(iξ) curves to a single
energy-matched rigid shift on a **flat** Ir pair, then assumed that number carried
over to a layered stack. Q-95 is the audit of that assumption. It holds.

**The physics I had to write.** The repo already had Gonçalves Eq. (1) for a
vacuum|metal interface. A buried interface needs it for two arbitrary media, so I
generalised it and expanded to first order in d. The pleasant result is that the
structure survives verbatim: the correction is *still* a pure displacement of that
interface's reflection plane, δ = [ε₂k²d⊥ + ε₁K₂²d∥]/[k²(ε₁+ε₂) + ε₁ε₂(ξ/c)²].
Set ε₁ = 1 and it collapses onto the repo's `local_shift` term by term; set
d⊥ = d∥ and δ ≡ d for *any* pair of media, which is the statement that equal
d-parameters are a rigid geometric displacement. That second identity is what made
the implementation honest: because equal d's *are* a displacement, I could put the
BC into the Airy recursion as a per-interface displacement with (ξ,k)-dependent
amplitude — unitarity-safe by construction, no ad-hoc modification of r that would
have silently broken tt' = 1 − r². It reproduces `E_flat_dpar` at 1.3e-16 and P2's
δ_eq(M4) = +0.003384998 nm to nine significant figures. When a new code path
lands on a frozen number to nine figures you have probably not fooled yourself.

**Where I nearly fooled myself anyway.** The queue's falsifier says: fire if
|δ_eff(Ir|Au) − δ_eff(Ir|Ir)| > 0.05 nm, and asks for Au-on-Ir in the same breath.
My first run duly compared all three geometries against Ir|Ir and printed FAIL:
Au|Ir sits at δ_eff ≈ +0.048 nm against Ir|Ir's +0.0034, a difference of 0.045 nm
climbing to 0.053 at other thicknesses. For about a minute that looked like a real
result. It is not one. Au|Ir and Ir|Ir do not share a gap-facing metal, so their
δ_eff difference is a **material** property of the free surface — it would be there
with no substrate at all. The substrate question needs the film held fixed, which
means an Au|Au control the brief did not ask for. With it, the substrate effect
collapses to 8.6e-3 nm worst-case over every buried model, and to **1.25e-3 nm** on
the Ir-faced record path. Gate 0.05 nm, so PASS by 6× to 40×. Order impact of the
interaction: 0.0019 orders on the record path, 0.0245 anywhere in the scan, against
a 0.1-order gate. F3 discipline says surprising = bug first; here it was not a code
bug but a comparison bug, which is the harder kind to see because the code is right.

**The thing I refused to assert.** Nobody has ever computed d⊥ at a buried Ir|Au
interface, and Q-80 was refused for inventing exactly this class of number. So the
buried d⊥ is scanned across five models — zero, the film's own curve, the
matched-jellium difference, and ±Q-39's 0.08423 nm material-independent bound as a
deliberate over-charge — and the spread is reported as a bound, not a value. Every
one of the five passes both gates with ≥2.8× margin, so the verdict does not depend
on the choice. That is the right shape for an answer built on a missing datum.

**Trend worth keeping.** The substrate's reach into δ_eff falls ~2 decades per
4.5 nm of film (2.8e-4 → 2.1e-5 → 1.7e-6 nm at t = 0.52 / 2 / 5 nm), which is just
exp(−2κt) screening of the buried interface. A d-parameter is a *surface* object;
the substrate only touches it through the film's evanescent transparency — and that
transparency is already exactly what the local (d = 0) substrate effect measures.
So (a) and (b) are not two independent channels; (b) is (a) seen through a factor
of ~1e-3. Stated that way the result is almost forced, which is reassuring after
the fact and would have been a bad reason not to compute it.

**Honest caveat I put in §3 of the report rather than the headline.** The
Au-vs-Ir free-surface contrast (0.0566 vs 0.0034 nm, ×17) is mostly a model
artefact, not a fact about the metals. Ir and Au have the same Drude ω_p in our
models to 0.5 %; what differs is that Ir carries four interband oscillators
(ε_b,static = 76) which screen the SRM's longitudinal term, and our Au model carries
none. Give Au an interband background and the gap shrinks. Nobody should relay
"Ir's reflection plane is 17× stiffer than gold's" as physics.

Gates 9/9. G5 independently reproduces Q-82 §5's 2e-5 residual at a 20 nm stack.
Gradient-expansion validity measured at weighted k|d⊥| = 0.095, 5.3× inside the
repo's own mask, and the over-unity clamp never fires (weight fraction exactly 0).

Net: P2 stays closed and adverse at ±0.1411; Q-95 removes its last named
structural doubt for ≤0.002 orders on the record path. No headroom, not a lever —
the reflection-plane axis is now bounded from two directions, amplitude (Q-39) and
structure (this). 12.6356 / ±0.1411 / 15.24 / u* untouched; F1–F4 clean.
