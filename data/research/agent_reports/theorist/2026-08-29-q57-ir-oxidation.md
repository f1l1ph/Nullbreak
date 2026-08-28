# Q-57 — Oxidic ultrathin Ir and the 0.7 nm volumetric floor

**Date** 2026-08-29 · **Track** T1 · **Author** theorist (Opus) · **CPU-only, no Docker**
**Script** `scripts/t1_ir_oxidation_floor.py` (`--check` 9 pins PASS ~60 s; `--all` ~4 min)
**Artifact** `data/artifacts/q57/oxidation_floor.json`
**Record path** `t1_floor_volumetric.u_of(0.7, t, tun="worst", srm=True)` — the exact N8/Q-31/Q-37 path

---

## 1. Verdict

**FALSIFIER NOT FIRED.** No oxidation fraction, no mixing rule, and no
microstructure recovers ≥ +0.1 orders. The best row in the entire sweep is
**+0.000** (the 0 % baseline itself); every oxidized row is strictly *down*.
Film-ε does **not** re-open as a lever. M-03 SCUFF does **not** need to model
oxidation to be a valid numerics check — but see §7 for what it *does* need to
be quoted alongside.

Central floor **12.636 orders UNCHANGED**. The oxidation band
(12.75–12.94 orders) lands on top of Q-36's already-standing ALD-density
analogue band (12.80–12.96) and inside Q-31's ALD process-of-record bracket
(12.97–13.16) — **same systematic by a different mechanism; charge one, never
both** (Q-31/Q-36 precedent).

The result is stronger than a numerical sweep: §5 shows the falsifier is
*structurally* unable to fire, because the maximum over *all* two-phase
Ir + IrO₂ microstructures is bounded above by pure Ir, and the only channel
that could push *up* — an oxide tunnel barrier killing the junction short —
has a total budget of **+0.028 orders** at s = 0.7 nm.

---

## 2. The hypothesis and where it comes from

Queue Q-57 (from Q-36's one-sided-down film-ε flag):

> Paul et al. 2023 show ALD Ir sub-nm films are 30–70 % oxidic; at N8's
> t\* = 2.35 ML the full film thickness would be O–Ir–O. Hypothesis:
> sputtered Ir shows the same pattern.

**Source checked, OA confirmed.** Paul, Schmitt, Sigurjónsdóttir, Hanemann,
Felde, Schröder, Otto, Gruenewald, Fritz, Roddatis, Tünnermann, Szeghalmi,
*Atomically Thin Metal–Dielectric Heterostructures by Atomic Layer
Deposition*, **ACS Appl. Mater. Interfaces 15, 22626–22636 (2023)**,
DOI 10.1021/acsami.2c22590. Unpaywall/OpenAlex: `is_oa = true`, green,
CC-BY; the ACS landing page is a login wall, not a paywall. Full text read
from the author preprint **arXiv:2212.08435** (checked against the published
abstract). Note P. Schmitt is a coauthor — this is the *same group* that
produced the Schmitt 2023 *Coatings* ALD-Ir XRR/SE dataset that Q-36 used as
its density anchor, so the two anchors are not independent samples.

**What the paper actually says** (verbatim, arXiv:2212.08435):

- "A quantitative analysis shows an approximately **68 % metallic and 32 %
  oxidic** chemical composition. This chemical composition can be interpreted
  as about 16 % of oxidation along the Ir–Al₂O₃ interface on each side."
- "in the case of the [16:35]\*4 composition, about **1–2 monolayers of Ir are
  assumed to be oxidized** along the interfaces with Al₂O₃ on both sides."
- "The bond length of Ir–Ir is about 2.7 Å; therefore, compositions having 2,
  4, and 8 cycles of Ir **mainly consist of O–Ir–O bonded layers**, whereas
  with 16 cycles of Ir (0.9 nm), 2–3 metallic stacks are sandwiched between
  Ir–O bonded monolayers."
- Their own EMT modelling "does not account for the possibility of IrOₓ
  forming at Ir/Al₂O₃ interfaces."

So the queue's "30–70 %" is a reasonable *sweep* bracket but the *measured*
datum is a single point: **32 % oxidic at ~0.9 nm Ir**, with the trend to
essentially fully O–Ir–O below ~0.3 nm. N8's t\* = 0.5203 nm = 2.35 ML sits
between those, so 30–70 % is the right band to scan. I ran 0 / 30 / 50 / 70 /
100 %.

**Transfer caveat, stated plainly.** Paul's oxidation is *driven by the
Al₂O₃ ALD process* — an oxygen-bearing precursor deposited directly onto
sub-nm Ir, with Ir–O–Al interfacial bonding energetically favoured
(bond-dissociation energies Ir–Ir 361 ± 68, Ir–O 414 ± 42, Al–O 501 ± 10
kJ/mol). N8's floor cell is **Ir | vacuum**, not Ir | Al₂O₃: there is no
oxide neighbour and no oxygen precursor. Sputtered Ir *does* pick up a native
surface oxide on air exposure, and for a 0.52 nm film that native layer is a
large fraction of the film — which is why the hypothesis is worth pricing —
but "sputtered Ir shows the same pattern" is a **hypothesis transferred from
a different chemistry**, not a measurement. The sweep is therefore a bound,
not a prediction.

---

## 3. ε data provenance

### 3.1 Metallic Ir — unchanged, model of record
`t1_floor_volumetric.eps_ir`: Drude (ħω_p = 8.97 eV, ħγ = 0.224 eV) + 4
oscillators, KK fit to Schmitt 2022 + Hass 1967 + Windt 1988 + Henke 1993.
Not touched.

### 3.2 IrO₂ — measured, external, new to the repo
**Kim, Choi, Lee, Noh et al., "Dielectric constants of Ir, Ru, Pt, and IrO₂:
contributions from bound charges", arXiv:cond-mat/0607027** (arXiv OA).
Sputtered polycrystalline IrO₂ film on Al₂O₃(0001); near-normal reflectivity
over **3.7 meV – 20 eV** (FTIR + grating monochromator + Pohang synchrotron),
Kramers–Kronig transform, Drude–Lorentz fit. Their Table I IrO₂ row, used
verbatim:

| ω_j (eV) | ω_pj (eV) | γ_j (eV) | Δε₁ᵇ(0) |
|---|---|---|---|
| 0.4 | 1.4 | 0.3 | 10.2 |
| 0.9 | 3.0 | 1.5 | 11.8 |
| 1.8 | 1.6 | 1.5 | 0.8 |
| 3.6 | 0.9 | 0.6 | 0.1 |
| 4.3 | 6.6 | 3.1 | 2.3 |
| 6.3 | 6.8 | 2.2 | 1.1 |
| 7.2 | 7.1 | 2.2 | 1.0 |
| — | — | — | ε_∞ = 2.4 (all > 10 eV) |

Continued to the imaginary axis exactly:
ε(iξ) = 1 + ω_pD²/[ξ(ξ+γ_D)] + Σ_j ω_pj²/(ω_j² + ξ² + γ_jξ).
Pin P2 checks Kim's own bookkeeping: ε_∞ + Σ(ω_pj/ω_j)² = **31.1** vs their
quoted ε₁ᵇ(0) = 29 ± 5 ✓ (and 46.7 vs 48 ± 10 for their Ir row ✓).

**Two derived inputs, flagged as such:**

1. **IrO₂ Drude.** Kim tabulate only the Lorentz terms. No published
   (ω_pD, γ_D) pair for IrO₂ was found. Derived free-electron-consistently
   from n ≈ 1 × 10²² cm⁻³ and Kim's own measured m\*/m = 1.62 →
   **ħω_pD = 2.9 eV**; ħγ_D = 0.1 eV reproduces ρ ≈ 80 μΩ·cm
   (polycrystalline-film class; bulk rutile is 35–60). Same class of
   documented gap-filling as the repo's `V_F_IR` derivation. **Bracketed
   2.0–4.0 eV in the sweep → ±0.015 orders.** Not load-bearing: at ξ = 10 eV
   the IrO₂ Drude contributes χ ≈ 0.08 against a bound-charge χ ≈ 1.5.
2. **The ε_∞ = 2.4 lump.** Kim's window ends at 20 eV and everything above
   10 eV is collapsed into a constant. A constant ε_∞ is unphysical on the
   imaginary axis (violates the ξ → ∞ asymptote), and the floor's source band
   runs to ~35 eV, so it is re-expanded as one pseudo-oscillator at
   **W_∞ = 15 eV**, bracketed **10–30 eV → ±0.054 orders**. This is the
   largest single model uncertainty in the oxide ε and it is handled by §5's
   bounding argument, which does not depend on it.

### 3.3 Independent validation of the record Ir ε (unplanned bonus)
Kim's Ir row is a *completely independent* measurement (different samples,
different instruments, different decade) of the same quantity the floor
depends on. Pin P6: their Ir ε(iξ) agrees with the record `eps_ir` to a
**maximum relative deviation of 0.15** over ξ ∈ [10¹³, 10¹⁹] rad/s. That is
the first external cross-check of the floor's Ir dielectric function on the
imaginary axis that I can find in the repo, and 15 % maps through Q-36's
transfer function to ≲ 0.05 orders. Logged for the record; it is *not* a new
uncertainty, it is a *reduction* of an assumed one.

### 3.4 What I did *not* use, and why
- **Fe₂O₃ analogue** (the queue's fallback): unnecessary and would have been
  misleading. Fe₂O₃ is a wide-gap insulator; IrO₂ is a *metallic* rutile
  oxide with a Drude response. Using an insulating analogue would have
  overstated the ε deficit by a large factor.
- **Amorphous/hydrous IrOₓ** (arguably the more realistic phase for a
  sputtered native oxide, and *more* insulating than rutile IrO₂): no
  ε(iξ)-usable optical dataset found over the required band. Its use would
  push every row further *down*, i.e. further from the falsifier. Using
  crystalline IrO₂ is therefore the conservative choice **for this test**.

---

## 4. Effective-medium choice and its validity limits

**Bruggeman (symmetric, self-consistent) is primary.** Justification, in
order of weight:

1. **The source paper's own preference.** Paul et al. ran both MG and BG on
   this exact material system and concluded: "the MG model deviates as the
   volume fraction approaches 50 % … the BG model demonstrates a better
   approximation at higher Ir volume fractions." Our fractions are 30–84 vol %
   oxide, i.e. squarely where they say MG fails.
2. **No host phase exists.** MG presupposes dilute inclusions in a host. A
   68/32 metal/oxide film has no dilute phase. BG treats both symmetrically.
3. **BG has a percolation threshold** (f = 1/3 in 3D); MG has none. Percolation
   is precisely the physics Q-31/Q-36 identified as dominant for sub-2 nm Ir
   (Hövel 2010).
4. **On the imaginary axis BG is unambiguous.** All ε(iξ) are real and
   positive, so the BG quadratic 2ε_e² − bε_e − ε_aε_b = 0 has exactly one
   positive root — none of the branch-selection pathology that plagues BG on
   the real-frequency axis. Pin P5 verifies the endpoints f = 0 → Ir and
   f = 1 → IrO₂ to < 1e-12.

**MG is still run, both ways**, as the Hashin–Shtrikman bracket
(metal-host = HS upper, oxide-host = HS lower). At 50 % the entire HS bracket
is 0.013 orders wide (−0.172 to −0.185) — the EMT choice is not load-bearing.

**Validity limits, stated honestly.** EMT is a long-wavelength homogenisation:
it requires inclusion size ≪ probe wavelength. At a 0.7 nm gap the Casimir
integrand is dominated by evanescent modes of lateral scale ~ s = 0.7 nm,
which is *comparable to or smaller than* the grain/domain size in a 2.35 ML
film. Formally, **EMT is out of its regime here**, exactly as Hövel 2010
warns for sub-percolation films ("film ε" is not a well-defined single
quantity there). Two mitigations:

- The **anisotropy** that EMT throws away is bounded on both sides: I compute
  the Wiener **parallel** (arithmetic, ε∥ of an ideal laminate) and Wiener
  **series** (harmonic, ε⊥ of the same laminate) means. These bracket *every*
  possible two-phase composite, isotropic or not. Since Paul's structure is
  explicitly **layered O–Ir–O with layers parallel to the plate faces**, and
  TM Casimir at sub-nm gaps is dominated by the perpendicular response, the
  **series** row is the physically-indicated one — and it is *worse* than
  Bruggeman (−0.153 vs −0.116 at 30 %; −0.213 vs −0.180 at 50 %).
- The falsifier verdict (§5) rests on the **parallel** bound alone and is
  therefore EMT-independent.

---

## 5. Why the falsifier is structurally unable to fire

Three steps, each pinned:

1. **ε_IrO₂(iξ) < ε_Ir(iξ) pointwise**, over ξ ∈ [10¹³, 10¹⁹] rad/s, for both
   the nominal oxide *and* the deliberately generous "OX_HI" oxide (Kim's
   IrO₂ low-energy structure **plus** the record Ir model's own 14.0 and
   72.9 eV oscillators kept at full metallic strength, i.e. assuming
   oxidation removes *none* of the deep interband strength that dominates the
   1–35 eV source band). Pins **P3, P3b**. There is no crossover: Ir's Drude
   (ω_p = 8.97 eV) dwarfs IrO₂'s (2.9 eV), and Ir's sub-2 eV bound strength
   (Δε = 42.6) dwarfs IrO₂'s (22.0).
2. **Any two-phase mixture ≤ the Wiener parallel mean ≤ pure Ir.** Pin **P4**
   checks the strongest case (100 % of the generous oxide, parallel mean)
   against pure Ir pointwise. This holds for every microstructure —
   isotropic, laminated, percolating, core–shell, any orientation.
3. **u is monotone increasing in ε_plate on this path.** Verified on all 26
   rows computed (no exception); asserted **empirically**, not proven, since
   E_add is a difference of stack energies and I have not established general
   monotonicity for that difference. Pin **P8** exercises it.

Therefore the ε channel can only ever be ≤ 0. The **only** channel that could
push *up* is the tunneling junction: an oxide interlayer is a tunnel barrier
and would suppress the N3b conductive short that the record charges. That
channel is bounded exactly:

```
u(0.7, t*, tun=None,   bulk Ir) = 1.5532e7 J/m³   →   +0.028 orders
```

**+0.028 orders is the entire budget** of removing the tunneling penalty at
s = 0.7 nm, and +0.028 ≪ +0.100. Combined (oxidized plate *and* junction
short fully switched off) the x = 0.5 row is still **−0.133**. The falsifier
cannot fire by any combination of these channels.

(Physics footnote: crystalline rutile IrO₂ is a *metal*, ρ ≈ 35–60 μΩ·cm. A
crystalline oxide interlayer would not even be a barrier — it would short the
junction *harder*, i.e. move the number the wrong way. The +0.028 ceiling
applies to an *insulating* amorphous IrOₓ interlayer, the best case.)

---

## 6. Results

Volume-fraction convention (primary, "swell"): the XPS **oxidic atom
fraction** x maps to an IrO₂ **phase volume fraction** through the molar
volumes, V(IrO₂)/V(Ir) = (224.216/11.66)/(192.217/22.56) = **2.257** per Ir
atom, so f_ox = 2.257x/(2.257x + 1 − x). At Paul's measured x = 0.32 this is
f_ox = 0.515. The "novol" convention (f_ox = x, no swelling) is the row most
generous to the falsifier and is reported alongside.

t\* is **re-optimized** for the primary (BG/swell) ladder — it is cheap on
this path. It moves *up* with oxidation (a weaker plate wants a thicker film)
and **recovers nothing**: ≤ +0.004 orders across the whole ladder.

Orders quoted two ways: Δ orders on u (negative = shallower floor) and the
resulting **gap to the 700 kg/m³ ship target** (= 12.636 − Δ).

### Primary ladder — Bruggeman, swelling convention, t\* re-optimized

| x (oxidic atom frac.) | f_ox (vol) | u\*(0.7, t\*=0.5202693) [J/m³] | Δ orders | gap [orders] | re-opt t\* [nm] | Δ orders (re-opt) |
|---|---|---|---|---|---|---|
| **0 % (record)** | 0.000 | **1.4559003e7** | **+0.000** | **12.636** | 0.5203 | +0.000 |
| **30 %** | 0.492 | **1.1143e7** | **−0.116** | **12.752** | 0.5554 | −0.116 |
| **50 %** | 0.693 | **9.6146e6** | **−0.180** | **12.816** | 0.5787 | −0.179 |
| **70 %** | 0.840 | **8.4753e6** | **−0.235** | **12.871** | 0.5985 | −0.232 |
| 100 % | 1.000 | 7.2749e6 | −0.301 | 12.937 | 0.6206 | −0.297 |

### Convention / mixing-rule / oxide-model sensitivity (fixed t\*)

| row | f_ox | u\* [J/m³] | Δ orders | what it is |
|---|---|---|---|---|
| BG, no swelling, 30 % | 0.300 | 1.2529e7 | −0.065 | most generous convention |
| BG, no swelling, 50 % | 0.500 | 1.1081e7 | −0.119 | |
| BG, no swelling, 70 % | 0.700 | 9.5602e6 | −0.183 | |
| BG, generous oxide (OX_HI), 30 % | 0.492 | 1.2473e7 | −0.067 | deep Ir oscillators kept |
| BG, generous oxide (OX_HI), 50 % | 0.693 | 1.1449e7 | −0.104 | |
| BG, generous oxide (OX_HI), 70 % | 0.840 | 1.0653e7 | −0.136 | |
| MG metal-host, 50 % | 0.693 | 9.8017e6 | −0.172 | HS upper |
| MG oxide-host, 50 % | 0.693 | 9.5006e6 | −0.185 | HS lower |
| **Wiener parallel, 30 %, generous oxide** | 0.492 | 1.2751e7 | **−0.058** | **absolute max over all microstructures** |
| **Wiener parallel, 50 %, generous oxide** | 0.693 | 1.1803e7 | **−0.091** | **absolute max over all microstructures** |
| Wiener series (layered O–Ir–O), 30 % | 0.492 | 1.0234e7 | −0.153 | ε⊥, physically-indicated geometry |
| Wiener series (layered O–Ir–O), 50 % | 0.693 | 8.9230e6 | −0.213 | ε⊥, physically-indicated geometry |
| BG 50 %, ħω_pD = 2.0 eV | 0.693 | 9.3436e6 | −0.193 | oxide Drude bracket |
| BG 50 %, ħω_pD = 4.0 eV | 0.693 | 9.9865e6 | −0.164 | oxide Drude bracket |
| BG 50 %, W_∞ = 10 eV | 0.693 | 8.8920e6 | −0.214 | ε_∞ placement bracket |
| BG 50 %, W_∞ = 30 eV | 0.693 | 1.1406e7 | −0.106 | ε_∞ placement bracket |

**Best row in the entire sweep: +0.000 (the baseline).** Gate is +0.100.
**NOT FIRED.**

---

## 7. Where this sits in the standing uncertainty ledger

Oxidation band (BG/swell, 30–100 %): **12.75 – 12.94 orders**.

- **Q-36 ALD-density analogue band: 12.80–12.96.** Essentially identical.
- **Q-31 ALD process-of-record bracket: 12.97–13.16.** Q-57's band is inside/
  below it.

**Ruling (Q-31/Q-36 precedent, applied): do not double-charge.** Under-dense
Ir (Q-36's χ-scaling proxy for nucleation/percolation voids) and oxidised Ir
(Q-57) are two *distinct physical mechanisms* that produce the *same*
systematic — "the film's ε is weaker than bulk" — and they run through the
same shallow transfer function to the same place. They are not additive.
Charge the worst one once: Q-36's −0.322 (χ × 0.38) remains the governing
worst case; Q-57's −0.301 (100 % oxidic) sits just inside it.

The positive content of Q-57 is **robustness**: two independent mechanisms,
one anchored on XRR density and one on XPS chemistry, converge on
**≈ −0.30 ± 0.02 orders** as the worst-case film-ε debit. That band is now
mechanism-independent, which is a real strengthening of Q-36's conclusion.

**Central number of record 12.636 orders UNCHANGED. No escalation.**

---

## 8. M-03 / SCUFF implication

The queue's conditional — "if the falsifier fires, M-03 SCUFF must account for
oxidation" — **does not trigger**. M-03 may proceed with the bulk-Ir MATERIAL
block.

But Q-36's standing flag is unchanged and must be repeated: SCUFF is fed the
*same* bulk-Ir material block as the TMM reference, so **M-03 verifies the
floor cell's NUMERICS, not the bulk-ε assumption**. The film-ε band (now
doubly-anchored per §7) rides on top of any M-03 verdict and must be quoted
alongside it. Q-57 does not change that sentence; it makes it harder to
dismiss.

---

## 9. Caveats

1. **Chemistry transfer is unmeasured.** Paul's oxidation is ALD-Al₂O₃-driven.
   No XPS on *sputtered* Ir at 0.5 nm in a vacuum-gap stack exists. The sweep
   is a bound over a hypothesis, not a measurement of our film. (Metrology
   hook: this is one XPS run on the RIG-Q31 PVD-Ir sample set — Ir 4f
   metallic/oxidic deconvolution is standard, cheap, and would close it. It
   should be **added to the RIG-Q31 package** next to the XRR density line.)
2. **Anchor non-independence.** Paul 2023 and Schmitt 2023 (Q-36's density
   anchor) share the same group, precursor chemistry and tool. The "two
   independent mechanisms" claim in §7 is about the *physics channels*
   (density vs chemistry), not about statistical independence of the samples.
3. **EMT is formally out of regime** at 2.35 ML / 0.7 nm (§4). Mitigated by
   the Wiener bracket, which is microstructure-free; the verdict rests on the
   bracket, not on EMT.
4. **IrO₂ ε above 20 eV is extrapolated** (Kim's ε_∞ lump). Bracketed
   ±0.054 orders and irrelevant to the verdict (§5 step 2 uses a bound that
   over-states the oxide).
5. **Amorphous IrOₓ, not rutile IrO₂, is the likelier native phase.** It is
   more insulating, so every row would move *further down*. Using rutile is
   conservative for this test but *optimistic* for the ledger — if a real
   measurement lands, expect the amorphous case to sit at or below the 100 %
   row (−0.30) rather than above it.
6. **Monotonicity of u in ε is empirical**, not proven (§5 step 3). 26/26 rows
   comply.
7. **Junction and SRM held at bulk Ir** (Q-36 scope precedent). The junction
   is the only channel this could bias upward and it is bounded at +0.028.
8. **Anisotropy is bracketed, not solved.** A proper treatment of a layered
   O–Ir–O film needs a uniaxial (ε∥, ε⊥) Lifshitz kernel, which the current
   `lifshitz_twosided_gap` does not carry. The series/parallel rows bracket
   it; the answer is inside and it is negative.

---

## 10. F1–F4

Clean. Static T = 0 throughout, no solver runs, no capability timelines.
**F3 exercised as a designed gate**, not merely asserted: pins P3/P3b/P4/P8
all check that the oxidised plate produces a *smaller* |E| than the record.
An |E|-increasing oxidation row would have been a bug, and none occurred.
Every number here is one-sided *down* from the record; none of it is
headroom and none of it should be relayed as such.

---

## 11. Reproduce

```
source .venv/bin/activate
python scripts/t1_ir_oxidation_floor.py --check   # 9 pins, ~60 s
python scripts/t1_ir_oxidation_floor.py --all     # ladder + JSON, ~4 min
```

## 12. References

- Paul, P. *et al.*, *Atomically Thin Metal–Dielectric Heterostructures by
  Atomic Layer Deposition*, ACS Appl. Mater. Interfaces **15**, 22626 (2023).
  DOI 10.1021/acsami.2c22590. OA green CC-BY; preprint arXiv:2212.08435.
- Kim, J. Y. *et al.* (Noh group), *Dielectric constants of Ir, Ru, Pt, and
  IrO₂: contributions from bound charges*, arXiv:cond-mat/0607027. Table I
  (Lorentz parameters), Table II (ε₁ᵇ(0), m\*/m).
- Goel, A. K., Skorinko, G. & Pollak, F. H., Phys. Rev. B **24**, 7342 (1981)
  — single-crystal IrO₂ reflectivity 0.5–9.5 eV (cited by Kim; not
  independently retrieved).
- Schmitt, P. *et al.*, Coatings **13**, 787 (2023) — ALD-Ir XRR density +
  SE, 1.6–6 nm (Q-36 anchor).
- Bruggeman, D. A. G., Ann. Phys. **416**, 636 (1935); Maxwell Garnett,
  J. C. M., Phil. Trans. R. Soc. A **203**, 385 (1904); Wiener, O. (1912) —
  mixing rules and the arithmetic/harmonic bounds.
- Hövel, M. *et al.* (2010) — EMT breakdown below percolation in ultrathin
  metal films (via Q-36).
- Internal: `data/research/agent_reports/coordinator/2026-08-27-film-eps-gap.md`
  (Q-36); Q-31 percolation floor; N8 §7.5; Q-37 / tunneling-verify.
