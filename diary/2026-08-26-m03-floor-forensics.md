---
tags: [t1, casimir, iridium, floor, tunneling, m03, scuff, forensics, theorist]
type: diary
date: 2026-08-26
---

# 2026-08-26 — M-03 floor forensics (CPU-only, no Docker)

Two questions in one task: is the 0.7 nm Ir floor self-consistent as physics,
and why did scuff-cas3D disagree with it badly enough to fail M-03? They
turned out to have completely independent answers, which is the good outcome
— the failed solver run says nothing about the floor.

## The floor

Nothing moved. u\*(0.7 nm) = 1.4559e7 J/m³ = 12.636 orders, bit-reproducing
N8. The interesting part is what the fine sweep shows about *why* it does not
move: local Lifshitz below 1 nm is boring. The per-area running exponent goes
2.070 → 2.049 → 2.019 between 1.0 and 0.3 nm, monotone, converging on the
exact non-retarded van der Waals value 2 from above. No knee, no inflection,
nothing a floor argument could hang on. Iridium had already crossed into the
vdW regime *above* 1 nm, so the sub-nm region is not a new regime at all.

Every kink in the sweep is the tunneling charge. Gold's worst-variant
exponent goes **negative at 0.70 nm** — its growth is dead exactly where N3b
said. Iridium's dips to 0.94 at 0.45 nm and climbs back; it never turns over
at any gap I could compute, down to 0.07 nm.

I tried to break that. N8 flagged the obvious objection itself: the N3b
junction medium is free-carrier-only, so it structurally cannot short a metal
that has an interband background — "Ir never dies" could be an artifact of a
model that cannot kill it. The `bound=True` switch already in the code is not
a fair test (it adds the background regardless of τ, so it suppresses Ir by
93 % at 1 nm, where the barrier transmission is 6e-11 — that is falsified by
the existence of ordinary nm-gap force measurements). So I built a
τ-interpolated junction that is vacuum at τ = 0 and the plate at τ = 1, pinned
to 2.2e-16 at the contact limit. It moves the 0.7 nm suppression from 0.9395
to 0.9389. Six hundredths of a percent. **The objection is dismissed on
evidence, not on authority**, which is worth more than the original claim was.

Two things the record did not have. Volumetrically there *is* a mild
softening — the local differential exponent p_u falls 3.100 → 2.997 → 2.917
between 5, 0.7 and 0.5 nm — and its cause is that **t\*/s rises as the gap
closes**: 0.597 at 5 nm, 0.743 at 0.7, and 0.940 at 0.5 nm, where the
"optimal" iridium film is 4.2 monolayers and as thick as the gap. The period
stops shrinking with the gap, so the volumetric lever softens even though the
per-area one does not. And charging the corrections moves *Au's* t\* rule a
lot (0.555 local → 0.858 at 0.7 nm) while leaving Ir's alone, because Au pays
0.064 nm/surface of plane recession and Ir pays 0.003. N2's t\* ≈ 0.5 s is not
only Drude-Au-specific, it is correction-naive.

## The spectral thing I did not expect

The record keeps saying the floor is probed at ξ_c = c/2s = 141 eV. I
resolved dE/dlnξ and it is not. At 0.7 nm the **median** of the energy sits
at 7.6 eV and 90 % is below 31.2 eV; above 100 eV there is 0.77 %. Between
5 nm and 0.7 nm the probe frequency moves 5.4 → 7.6 eV, not 19.7 → 141 eV.
The reason is that at 0.7 nm you are deep in the non-retarded regime — the
transverse-momentum integral runs to 1/2s ≫ ξ/c and the ξ cutoff is set by
where the *material* stops responding, not by retardation. Retardation only
binds while ε is still large at ξ_c, and Ir's ε − 1 is 0.079 there.

No number changes, but two explanations in the record get corrected: the
material/gap anti-correlation (Ir 11.9 % → 2.2 % of PEC) is the s⁻³-vs-s⁻²
exponent split, not a spectral shift; and the f-sum deficit's high-energy
branches do weigh 77× more at the floor, but from 0.01 % to 0.77 %.

Bonus, and a relief: the closed-form 4-oscillator ε fit of record reproduces
its own parent spine to ×1.0000 at 0.7 nm despite being 28 % low at 400 eV
and 45 % low at 800 eV — because nothing lives up there. The model of record
is validated at the frequencies that matter.

The band itself came out at exactly the record's ±0.13 (12.539–12.662
orders, width 0.124). I can now say where it comes from — 44 % from 10–25 eV
— which means the P3 lit-watch target is correctly aimed. But I priced it
honestly rather than enthusiastically: the band is asymmetric (−0.027 A→B,
+0.094 f-sum/renorm), so closing 10–25 eV buys 12 % of the width. The
dominant edge is the film-density deficit, and that needs a density
measurement, not an ε₂ one.

## Why SCUFF disagreed

This is the part I enjoyed. I rebuilt all five M-03 rows from the CPU side
under the runner's own protocol, and they come back to within 0.4–6.9 % with
exactly two ingredients.

The first is the ξ grid, and the M-03 owner had already found it in the v2
amendment: GL-10 over [0, 6c/s] puts its lowest node at 21.9 eV when 90 % of
the Ir integrand is below 31.2 eV. Factor 0.6292, reconstruction 0.604
against 0.6185 measured. I get the same 4 significant figures from
independent code, which is a nice cross-check for both of us. The root cause
of the *grading* failure is subtler and worth writing down: the prereg's
predicted centre was `cc9_factor × mesh_residual`, and `cc9_factor` is a
ratio whose numerator and denominator both use the GL-10 nodes — so the ξ
error cancels inside it and was never charged, while `E_ref` was computed on
a dense grid running to 3ξ_max. Worth 0.01 % for PEC, 37 % at the floor gap.

The second is not what the amendment says. It attributes the ×4 film rows to
an inverted REGIONS assignment. But the run's own A/B diagnostic returned
**bit-identical energies for both variants** — `-1.6404462447875086` twice,
to the last digit — so swapping REGIONS order is a no-op and cannot be the
cause of anything. What actually happens is a reference-state mismatch:
scuff-cas3D defines its energy relative to *all surfaces* infinitely
separated, and a free-standing film built from two SURFACEs therefore gets
charged its own interface–interface energy, which our TMM reference (two
intact films brought together) does not contain. E_self = −5.06e-2 J/m² for
a 0.52 nm Ir film against a −1.88e-2 interaction reference: factor 6.37. The
GL-10 rule happens to under-sample the self term worse than the interaction
term, which is why the measured ratio landed at 4.0 rather than 6.4.

Four strands of evidence, all from the log: the bit-identical A/B; the fact
that the pathology shows up at 50 nm in gold, where the quadrature is
innocent and the flat control passes; the ratio being ≈ 4 across gaps
differing by 71× and film thicknesses by 48×; and mesh drift 0.956 with zero
warnings, so it is not the mesh. Against that, the inverted-stack hypothesis
predicts +72 % (Ir) and +163 % (Au) errors. One hypothesis fits everything,
the other fits nothing.

So: SCUFF's iridium is fine. The MATERIAL block algebra is exactly `eps_ir`
at w = iξ, the documented rad/s units trap is absent, and the reconstruction
that lands within 2.4 % *uses* `eps_ir` — a wrong ε would have shown up as a
residual.

The actionable output is a forecast I pre-registered in the report: if the
frozen v2 amendment runs as written, `flat_ir_0p7_gl32` lands at 1.016 (pass)
and `film_ir_0p7_n4_gl32` lands at **6.23** against a 0.979 centre — worse
than v1, because fixing the quadrature removes the accidental suppression of
the term the reference omits. Two one-line fixes: add 2·E_self to the film
reference (the GL-32 row then lands at 0.977, on the amendment's own centre),
or better, difference two gaps so the gap-independent self terms cancel
exactly and φ becomes directly measurable.

## Bookkeeping

M-03's FAIL-with-cause verdict was right as a grading outcome; half its
recorded cause is not. Nothing here is evidence against the floor, and
nothing here verifies it either — 3D BEM verification of the floor cell is
still open. F1–F4 clean throughout: static T = 0 Casimir, the suppression
gate (P7) passes at every gap, and the ×0.40 deep-gap suppression floor
below 0.2 nm is labelled as the model-scope artifact it is rather than
quoted as physics.
