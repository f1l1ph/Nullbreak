---
tags: [diary, t1, n3b, n8, floor, tunneling, iridium, f3]
date: 2026-08-27
---

# 2026-08-27 — Ir tunneling verify: the gate fires, the floor doesn't move

Task from Filip via Mike: re-run the Lifshitz+SRM+tunneling calculation for
Ir/vacuum at 0.3 / 0.5 / 0.7 nm, compute the suppression factor
F(s) = |E_tun| / |E_SRM-only|, grade it against N3b's WKB prediction, and if
anything deviates by more than 10 %, recompute the N8 floor and say whether
12.64 moves. CPU-only, no Docker, ~1 h wall.

## Headline

**The gate fires at 4 of 9 graded points. The floor does not move by one
digit.** u\*(0.7 nm, t\* = 0.5202693 nm) = 1.4559003e7 J/m³ = 12.636 orders,
dev 0.00e+00 against the committed Q-37 artifact. Falsifier band
[12.5, 13.0] — NOT fired, no escalation.

The dispatch anticipated this ("the record path already charges Ir's own
worst-variant tunneling — if so, say exactly that rather than manufacturing a
correction"), and that is exactly what happened. But the interesting part is
*why* the gate fires, and that turned out to be worth the run.

## The numbers

Worst-variant F on the record path (SRM charged in numerator and denominator,
per the dispatch convention): **0.9373 / 0.6781 / 0.3939** at 0.7 / 0.5 /
0.3 nm. The first two reproduce Q-37 §4's committed −6.3 % / −32.2 %
bit-exactly. Worst rung is cond_mid/au_anchor at all three gaps — no variant
crossover, the maximin surface stays smooth, consistent with Q-37.

Graded against N3b: +21.4 % (0.7/cond-mid), +210.3 % (0.5/cond-mid), +87.5 %
(0.3/cond-WKB), −32.9 % (0.3/cond-mid). Both gradings — (b) N3b's model
re-evaluated at Ir's W = 5.27 eV, and (a) N3b §2's literal Au numbers — agree
on which points fire and differ by ≤ 3 percentage points. So the barrier
transport (κ_t rises only 1.65 % going Au → Ir) explains almost none of the
deviation.

## What I actually learned

I set the grading up specifically so the gate could not be circular: (b) runs
N3b's *own code path* (Au plate optics, Au junction, N3b's γ_t = 5.32e13)
with Ir's work function substituted, so any residual deviation is
attributable only to the plate/junction optics — which is precisely what N3b
§3 asserted was irrelevant ("same knee location — tunneling parameters are
baseline-independent").

Then I decomposed it. Holding the junction and the barrier fixed and varying
only the plate's bound-electron background:

    eps_b(0):   1.0 (Drude-Au)  →  8.16 (KK-Au)  →  76.0 (Ir)
    F(0.7, mid):    0.7780      →    0.9279      →    0.9442
    F(0.5, mid):    0.2235      →    0.6513      →    0.6936
    F(0.3, wkb):    0.4517      →    0.8076      →    0.8469

Monotone at every clean point. The mechanism is visible in the impedance
form the junction enters through: r_TM = (κ₃/ε₃ − z_p)/(κ₃/ε₃ + z_p). A plate
that is already strongly polarizable in the low-/mid-ξ band the junction
plasma can short has a large z_p, so the junction barely moves r_TM.
**Iridium is hard to short.** Its interband background is 76× Drude-Au's in
exactly the band the QCM junction operates in.

That decomposition then falsified N3b §3's sentence on N3b's own machinery
without any iridium involved: the cond/WKB knee is s\* = 0.40 nm on the
Drude-Au baseline (reproducing N3b §2's 0.38 to one grid step) but **does not
exist at all** down to 0.25 nm on the KK-Au baseline — |E| still growing
monotonically. Two Au baselines, no shared knee. So the §3 transferability
claim is withdrawn; N3b's §2 Au table and its Au conclusions are untouched
(they reproduce to 4 d.p. from N3b's own code, pin P4).

Nice side effect: this reframes m03-forensics' "Ir never turns over at any
gap down to 0.07 nm" as a general ε_b effect rather than an iridium quirk —
same physics, broader statement, and it makes the forensics result less
surprising and more robust.

## The one number that could have moved the floor, and didn't

If the whole 21 % deviation had been junction-side, the floor would have been
charging the wrong tunneling. So I ran it as a real TMM computation rather
than a ratio extrapolation: put N3b's *Au* junction (wp = 1.37e16,
γ_t = 5.32e13, W = 5.10 eV) inside the Ir stack at the record geometry.
Result: 12.640 orders, **+0.004 vs the record**. Four millioorders. The
junction side is essentially identical between N3b and N8 (Ir's wp is within
0.5 % of Au's, and the record's worst rung already uses Au's γ_t as the
`au_anchor` pessimistic bracket); the entire deviation is plate-side, and the
plate in the floor cell is correctly Ir.

## Process notes

- **Three paths, not one.** Flat-SRM (the exact N3b §2 construction with the
  Ir plate), flat-shift (m03-forensics' path, SRM as a rigid plane shift),
  and the stack/record path. They agree on direction, ordering and magnitude
  to ≤ 4 %, which is the real confidence-builder — and having all three meant
  every prior cross-pin the dispatch named could be reproduced in *its own
  convention* rather than argued about.
- **Convention trap caught.** m03-forensics' published "supp" divides by an
  un-shifted E_vac, so it charges SRM to the tunneling column only; the
  dispatch's F charges SRM to both. 1.8 % at 0.7 nm. Small, but if I had
  pinned against 0.940 with the dispatch's denominator the pin would have
  failed for a bookkeeping reason and I would have gone looking for a physics
  bug. Pin P3 reproduces forensics in forensics' convention; the report quotes
  both columns side by side.
- **No physics forked.** Everything imports `t1_nonlocal_floor` and
  `t1_floor_volumetric`; the committed `--check` gates in both are untouched.
  25 pins in the new script, including bit-exact reproduction of the N8/Q-37
  record and the N3b §2 Au table.
- **0.3 nm is diagnostic only** and I labelled it three ways: 1.10 Ir atomic
  diameters, t\* = 1.67 ML (far under any measured percolation threshold),
  and τ_mid = 2.9e-2 leaving the QCM's τ ≪ 1 regime. The m03 model-scope
  artifact (×0.40 saturation) lives below 0.2 nm and never reaches 0.3, but
  granularity binds first anyway. The 11.948-order number exists in the
  artifact and is explicitly not quotable.
- **F3 exercised, not assumed.** Max F over 3 gaps × 12 rungs × 2 flat paths
  = 0.999999305. Everything suppresses. Ir's F is strictly monotone from
  1.0 down to 0.25 nm, so unlike Au there is no crossover regime to caveat in
  this window.

## Score

Central 12.64 unchanged, buildable 15.24 untouched, no frozen doc edited, no
funding escalation. One frozen-doc sentence corrected with numbers. Fast
suite 109 passed, 3 deselected, no Docker.
