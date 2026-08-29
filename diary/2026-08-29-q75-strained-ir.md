---
tags: [diary, t1, materials, q-75, iridium, strain, falsifier]
date: 2026-08-29
---

# 2026-08-29 — Q-75: the strain lever, killed by the f-sum rule

CPU-only, no Docker, ~2 h. Gate does not fire. Hypothesis falsified. The
interesting part is *how*.

## What I expected vs what happened

The queue's own risk note said it: band shifts are ~10 meV per per-cent of
strain, iridium's floor samples 1–35 eV, so the material-level effect should
be ~0.1 %. That was right about the size. It was not right about the
mechanism, and the mechanism is worth keeping.

I started by measuring what the floor actually responds to, one elasticity per
channel. ω_p: +0.31. Oscillator positions: +0.76. Oscillator amplitudes:
+0.59. Damping: −0.009, i.e. nothing. Then the two model-free operators — a
uniform amplitude scale on (ε−1), E_amp = +0.7396, and a uniform spectral
dilation, E_dil = +1.0517.

Those two numbers are the whole task, because strain cannot move them
independently. The optical f-sum rule is exact: S = ω_p² + Σ C_j ω_j² is the
total oscillator strength, equal to n_e e²/(ε₀ m_e), and strain conserves
electrons, so S(r) = r·S₀ exactly. That ties the dilation λ = r^γ to the
amplitude a = r^(1−2γ), and the entire strain response of the floor collapses
to one line:

    d(orders)/d log₁₀ r  =  E_amp + γ(E_dil − 2 E_amp)  =  +0.7396 − 0.4274 γ

It crosses zero at γ = 1.730. The Harrison d-band scaling for iridium gives
γ = 5/3 = 1.667. **Iridium sits essentially on the zero of its own strain
response.** Pushing the bands up in frequency helps by almost exactly as much
as spreading a fixed amount of oscillator strength over a wider range hurts.

There is a sign surprise in there too: above γ = 1.73 the *favourable*
direction is tension, not compression, because moving fixed spectral weight
*down* in frequency raises ε(iξ) for ξ above the oscillator. I had assumed
compression all the way in and would have swept only one side if I hadn't
written the line out.

## The two structural kills

Neither of them needed the ε model at all, which is the part I like.

**The hypothesis picked the one substrate that cannot strain iridium.**
a_Ir·√2 = 5.4293 Å; a_Si = 5.43095 Å. The 45°-rotated Ir(001)/Si(001)
relation — the one an Ir film on Si actually wants — is lattice-matched to 3.3
parts in 10⁴. So the Ir/Si heterofilm supplies ε∥ = +0.033 %, worth
+0.000008 orders. And it is chemically unavailable anyway: Ir on Si reacts to
IrSi/IrSi₃, so a 0.52 nm elemental-Ir film on Si is not a stable object. Two
hours of literature to learn that the named system is both geometrically and
chemically the worst possible choice.

**The template costs more period than the material could ever return.**
Strain needs a substrate, and in a periodic supply stack the substrate lives
inside the cell. Si template: −0.146 to −0.471 orders. Ir template (the
model-free ceiling, Q-70's P7 family bound): still −0.105 at 0.5 nm, because
t\* already prices the last nanometre of period. Best-case ε gain +0.036
against a floor cost of −0.105. The lever is worth a third of what it costs at
its most generous.

## The uncomfortable arm, reported as-is

One corner does reach +0.1057: drop the f-sum rule, set both Grüneisen
exponents to 3, and demand 5 % coherent biaxial strain (41 GPa). Dropping the
sum rule means asserting that compressing iridium by 7.4 % in volume adds
19.5 % more electrons to its optical sum rule. Thomas–Reiche–Kuhn is exact, so
that is a bug-class configuration, and I have labelled it `FREE*` everywhere it
appears rather than quietly excluding it. Restore only the sum rule and the
same corner gives +0.036. Restore only the strain realism and it gives +0.042.

## Method note to myself

Third bound-kill in a row: Q-57 used the Wiener mixture bound, Q-70 used the
ε ≤ ε_Ir coat ceiling, Q-75 uses the f-sum rule. The pattern is now explicit —
a falsifier dies properly when you find the *exact constraint* the lever must
respect, and then the verdict stops depending on which Grüneisen constant you
guessed. I spent maybe twenty minutes hunting for measured strain-optical
coefficients for iridium (there are none, for any 5d metal in usable form)
before deciding the honest move was to make the answer independent of them.
The inversion is the receipt: firing the gate needs |γ_ib| ≈ 6–9, against a
d-band scaling of 1.67.

Byproduct worth reusing: E_amp = +0.740 and E_dil = +1.052 now pre-screen any
future "perturb the material" hypothesis in one line, before a floor run gets
scheduled. If the perturbation preserves the sum rule and dilates at γ ≈ 1.7,
it does nothing, and we can say so without running anything.

23/23 pins PASS, 12 fast tests, no Docker. 12.6356 / ±0.1411 / 15.24
untouched. F1–F4 clean.
