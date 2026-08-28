---
tags: [diary, t1, casimir, floor, materials]
date: 2026-08-29
task: Q-57
---

# 2026-08-29 — Q-57: oxidic ultrathin Ir, and why the falsifier could never fire

The queue handed me a genuinely good hypothesis. Q-36 had flagged
"bulk ε for a 2.35 ML film" as the floor's biggest un-modelled systematic,
one-sided down. Q-57 sharpened it into a mechanism: Paul et al. 2023 measure
ALD Ir at ~0.9 nm as **68 % metallic / 32 % oxidic** by XPS, and say that
below ~0.3 nm the layers are "mainly O–Ir–O bonded". N8's floor film is
0.5203 nm = 2.35 ML. If sputtered Ir behaves the same, the floor's plate is
not Ir — it is a metal/oxide composite. The gate: any oxidation fraction
recovering ≥ +0.1 orders re-opens film-ε as a **lever** and forces M-03
SCUFF to model oxidation.

**It does not fire.** Best row in a 26-row sweep is the 0 % baseline itself.

## What I actually built

Two new pieces of measured physics entered the repo:

- **ε_IrO₂(iξ)** from Kim et al. (Noh group), arXiv:cond-mat/0607027,
  Table I — sputtered IrO₂, reflectivity 3.7 meV–20 eV, KK, Drude–Lorentz.
  Seven oscillators + ε_∞ = 2.4. Their own bookkeeping checks out:
  ε_∞ + Σ(ω_pj/ω_j)² = 31.1 vs the 29 ± 5 they quote.
- **Bruggeman mixing on the imaginary axis**, which turns out to be the nice
  case: all ε are real and positive there, so the BG quadratic has exactly
  one positive root and none of the branch-selection pathology it has on the
  real axis. BG is also what Paul et al. themselves prefer above ~50 % metal
  fraction, in this exact material system.

Then the record path, unchanged: `u_of(0.7, t, tun="worst", srm=True)`,
`eps_plate` override only (Q-36 scope precedent), t\* re-optimized.

## The numbers

| x oxidic | u\* [J/m³] | Δ orders | gap |
|---|---|---|---|
| 0 % | 1.4559003e7 | +0.000 | 12.636 |
| 30 % | 1.1143e7 | −0.116 | 12.752 |
| 50 % | 9.6146e6 | −0.180 | 12.816 |
| 70 % | 8.4753e6 | −0.235 | 12.871 |
| 100 % | 7.2749e6 | −0.301 | 12.937 |

t\* moves *up* with a weaker plate (0.5203 → 0.6206 nm) and recovers
≤ +0.004 orders. The optimizer wants a thicker film and gets nothing for it.

## The part I care about

A ladder of numbers is not an answer to a falsifier — it only tests the
fractions I happened to run, with the mixing rule I happened to pick, on the
oxide model I happened to build. So I closed it structurally instead:

1. **ε_IrO₂(iξ) < ε_Ir(iξ) pointwise**, everywhere on 10¹³–10¹⁹ rad/s, and
   also for a deliberately *generous* oxide (Kim's IrO₂ plus Ir's own
   14.0/72.9 eV oscillators at full metallic strength — i.e. assuming
   oxidation removes none of the deep interband strength that dominates the
   source band). No crossover exists: Ir's Drude is 8.97 eV against IrO₂'s
   2.9, and Ir's sub-2 eV bound strength is 42.6 against 22.0.
2. **Every two-phase mixture ≤ the Wiener parallel mean ≤ pure Ir.** That
   bound is microstructure-free — isotropic, laminated, percolating,
   core–shell, any orientation. So the EMT choice cannot rescue the
   hypothesis, and neither can a microstructure I did not think of.
3. **The only channel that pushes up is the tunneling junction** — an oxide
   barrier would suppress the N3b conductive short. I bounded that channel
   exactly by switching tunneling off entirely: **+0.028 orders**. The gate
   wants +0.100. It is not close, and it never could be.

Point 3 is the one worth remembering: at s = 0.7 nm the *entire* tunneling
penalty the record charges is 0.028 orders. Any future hypothesis whose
mechanism is "something suppresses the junction short" is capped there
before it starts.

Small pleasure: rutile IrO₂ is a *metal* (ρ 35–60 μΩ·cm). A crystalline
oxide interlayer would not be a barrier at all — it would short the junction
*harder*. The +0.028 is the best case, for an insulating amorphous IrOₓ.

## Unplanned bonus

Kim's Table I also has an **Ir** row — an independent measurement, different
samples, different instruments, two decades apart, of exactly the quantity
the whole floor rests on. It agrees with our record `eps_ir(iξ)` to a maximum
relative deviation of **0.15** across six decades of ξ. Through Q-36's
transfer function that is ≲ 0.05 orders. This is the first external
validation of the floor's Ir dielectric function on the imaginary axis I can
find in the repo, and it *reduces* an assumed uncertainty rather than adding
one. It fell out of a sanity cross-check I only wrote to make sure I was
reading the table correctly.

## Ledger discipline

The oxidation band 12.75–12.94 lands right on top of Q-36's ALD-density
band 12.80–12.96. Under-dense Ir and oxidised Ir are two different
mechanisms producing the same systematic — "the film's ε is weaker than
bulk" — through the same shallow transfer function. **Not additive.** Q-31
vs Q-36 precedent applies: charge one, never both; Q-36's −0.322 still
governs.

What Q-57 adds is not a new debit, it is **robustness**: two independent
physical channels — XRR density and XPS chemistry — converge on ≈ −0.30 ±
0.02 orders as the mechanism-independent worst case. Q-36's conclusion got
harder to argue with, which is the good kind of null result.

## Honest limits

EMT is *formally out of regime* at 2.35 ML / 0.7 nm — the Casimir integrand's
lateral scale is comparable to the grain size, which is exactly Hövel's
"film ε is not a well-defined single quantity below percolation". That is why
the verdict rests on the Wiener bracket and not on Bruggeman. And the
chemistry transfer is unmeasured: Paul's oxidation is Al₂O₃-ALD-driven
(Ir–O–Al bonding, oxygen precursor on the film), while N8's cell is
Ir | vacuum. This is a bound over a hypothesis, not a measurement of our
film. One Ir 4f XPS deconvolution on the RIG-Q31 PVD-Ir samples would close
it — cheap, standard, and it should ride along next to the XRR density line.

Also: Paul 2023 and Q-36's Schmitt 2023 anchor share a coauthor, a group and
a tool. "Two independent mechanisms" is about the physics channels, not about
statistical independence of the samples. Worth saying out loud before someone
quotes it as two votes.

## Ops

Paul 2023 looked paywalled behind the ACS login wall; Unpaywall said green
CC-BY, Semantic Scholar coughed up **arXiv:2212.08435**, and the full text
read fine. The "check OA before saying paywalled" lesson paid for itself
again — and the extra step was Semantic Scholar's `externalIds`, which had
the arXiv ID when the Unpaywall record only had a repository landing page
that 403'd.

F1–F4 clean. F3 was exercised as a *designed* gate rather than asserted:
four of the nine pins check that the oxidised plate gives a *smaller* |E|.
An |E|-increasing oxidation row would have been a bug. None occurred.
Every number here is one-sided down. None of it is headroom.

Central 12.636 unchanged. No escalation. CPU-only, no Docker.

- Report: `data/research/agent_reports/theorist/2026-08-29-q57-ir-oxidation.md`
- Script: `scripts/t1_ir_oxidation_floor.py` (9 pins PASS ~60 s; `--all` ~4 min)
- Artifact: `data/artifacts/q57/oxidation_floor.json`
- Commit: `675ba4d`
