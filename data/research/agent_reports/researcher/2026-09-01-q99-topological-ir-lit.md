# Q-99 literature scan: engineered topological/Dirac Ir surface states

Scope: does any published Ir surface state have USABLE NUMBERS (band
parameters and/or optical response) for the physicist to price against
bulk Ir eps(i xi)? All arXiv IDs verified via arxiv.org abs/pdf pages
directly (OA by construction). No number below is invented; anything
not confirmed is marked "not found in abstract/fetch, needs full text".

## Table

| Ref | Material/system | Surface-state params | Optical data | Buildable on Ir (<=3nm foreign layer) | Credibility |
|---|---|---|---|---|---|
| Varykhalov et al., PRL 108, 066804 (2012); arXiv:1104.3308 | bare Ir(111) surface state (Rashba, NOT a Dirac cone) | parabolic band bottom E_B = 340 meV below E_F; alpha_R ~= 1.3-1.5 eV*A (two extractions differ slightly, both from same paper); spin splitting 2*dk_par = 0.075 A^-1; m* < 0 (sign only, no magnitude given); "indications" of topological protection, not a proven Z2 invariant | none (no eps(omega), no sigma(omega), no eps(i xi) anywhere in this paper) | Y - native Ir(111), zero foreign layer | primary ARPES + DFT measurement |
| same paper, graphene/Ir(111) | Ir Rashba surface state persists under 1 ML graphene | band bottom shifts to 190 meV (150 meV shift from bare); splitting alpha_R unchanged; graphene Dirac point +0.10 +/- 0.02 eV above E_F (cross-ref Pletikosic, PRL 102, 056808 (2009)); graphene v_F ~5.2-5.5 eV*A (~ freestanding, ~1e6 m/s) | none for the combined system | Y - graphene/Ir(111), 1-atom foreign layer | primary ARPES |
| Local Gating of an Ir(111) Surface Resonance by Graphene Islands, arXiv:1205.1999 | Ir(111) surface resonance, patterned by graphene islands (lateral quantum-well confinement) | under-graphene-island resonance E0 = -160 meV, m* = -0.18 m_e; bare-Ir baseline values not extracted (fetch limited to excerpt) | none | Y - graphene islands on Ir(111) | primary STS+DFT |
| SrIrO3 thin film Dirac semimetal (review: arXiv:1511.06979; growth: arXiv:1608.00482; ARPES: Nat. Sci. Rep. 6, 30309 (2016)) | Dirac node crossed by E_F, Jeff=1/2/3/2 band mixing, narrow bandwidth near E_F | none extracted (abstracts only; optical conductivity described qualitatively as "metallic / Drude-like, no gap" but no sigma(omega) or plasma-frequency VALUE retrieved) | none extracted; qualitative Drude-metallic statement only | N - SrIrO3 is a distinct perovskite oxide bulk, not an Ir surface skin; requires epitaxial oxide substrate, fails the Ir+<=3nm-foreign-layer floor | primary ARPES (band structure); optical data review-level only, needs full text |
| IrO2 rutile, Dirac nodal lines (arXiv:1707.01624 "role of SOC in IrO2"; review iopscience ad3603) | nodal lines near E_F, one type gapped by SOC, one type (BZ-edge, non-symmorphic-protected) SOC-immune | none extracted (abstract-level; no E_D/v_F numbers retrieved) | none found | Borderline - IrO2 could in principle be a native oxide skin (few nm) on an Ir surface, but chemically distinct from clean Ir/vacuum and no one has grown/measured it as an engineered skin | primary ARPES+DFT for bulk IrO2 crystals, not thin-skin-on-Ir |
| Ir1-xPtxTe2 type-II Dirac semimetal, APL Mater. 8, 061106 (2020) | type-II Dirac points close to E_F (qualitative only) | none found | N - bulk ditelluride alloy, not an Ir/vacuum surface | primary ARPES |

## CANDIDATES WITH NUMBERS (max 6, for physicist pricing)

1. **Bare Ir(111) Rashba surface state** — Varykhalov et al., PRL 108,
   066804 (2012), arXiv:1104.3308. Use: parabolic band, bottom at
   E_B = 0.340 eV below E_F, Rashba coefficient alpha_R = 1.3-1.5 eV*A,
   momentum splitting 2*dk = 0.075 A^-1. NOTE FOR PHYSICIST: this is a
   Rashba-split free-electron-like parabola, not a linear Dirac cone —
   "topological protection" in the title is asserted from spin texture,
   not from a measured Z2 invariant or a Dirac point. No eps(omega) exists
   for it; any eps(i xi) would have to be built from scratch (Drude/Lorentz
   fit to a 0.34 eV band edge — a LOW-frequency feature relative to the
   0.7 nm floor's 1-35 eV dominant band, cf. Q-69 finding in
   SHARED_MEMORY: sub-eV features price at <0.01 orders at this gap).

2. **Graphene/Ir(111), Ir-derived component** — same ref. Band bottom
   190 meV, shift of -150 meV from bare Ir under 1 ML graphene, Rashba
   splitting unchanged. Graphene layer itself: Dirac point +0.10+/-0.02 eV
   above E_F (Pletikosic PRL 102, 056808 (2009)), v_F ~5.2-5.5 eV*A.
   ALREADY PRICED in Q-69 (SHARED_MEMORY, 2026-08-29): doped/undoped Dirac
   sheet on Ir buys < 0.01 orders because the lever only moves spectral
   weight below ~2*mu <~0.6 eV, off the 1-35 eV floor band. Re-use, don't
   re-derive.

3. **Graphene-island-gated Ir(111) resonance** — arXiv:1205.1999.
   E0 = -160 meV, m* = -0.18 m_e under the island. Same sub-eV-scale
   caveat as #1/#2 applies; no optical data to convert to eps(i xi).

4. SrIrO3 and IrO2 (rows 4-5 above): DO NOT PRICE without full-text
   optical numbers — none were recovered here, and both fail the
   Ir+<=3nm-foreign-layer buildability floor as bulk/skin oxides that
   are not simply "Ir plus a thin overlayer." If Filip wants these
   priced anyway (floor waived), flag for a follow-up full-text pull of
   Nat. Sci. Rep. 6, 30309 (2016) and arXiv:1707.01624.

## NOT FOUND (record as result)

- No eps(i xi), eps(omega), or sigma(omega) has ever been published for
  ANY Ir surface state (Rashba, graphene-covered, or otherwise) — this
  extends the SHARED_MEMORY Q-51/Q-69 null result (no eps(i xi) for any
  graphene-on-metal stack 2015-2026) to bare and gated Ir(111) too.
- Pb/Ir(111), Bi/Ir(111), Au/Ir heterostructure engineered for giant
  Rashba/topological splitting: no dedicated paper found (searches
  returned only Bi/Ag(111), Pb/Ag(111), Pb1-xSnxTe analogues — none on
  Ir).
- "Ir Weyl semimetal": no direct hits; searches redirect to IrO2/IrTe2
  nodal-line families, which are nodal-line not Weyl, and are bulk
  compounds not Ir-surface engineering.
- Casimir / Casimir-Polder force computed for a genuine measured
  Dirac-cone TI surface state with material-specific numbers: not found.
  Existing Casimir+TI literature (PRB 88, 085421 (2013); Universe 7, 237
  (2021); arXiv:2503.13955 (2025)) all use generic axion-electrodynamics
  TI-slab models or stanene — none reference Ir or use an Ir-measured
  band structure.
- "Iridium thin film quantum well states ARPES": no Ir-specific hit;
  general QWS literature only (Bi, Sb, In, Pb films).
- IrTe2 CDW/Dirac numeric band parameters (E_D, v_F): search returned
  only qualitative statements ("very close to E_F"), no extracted values.

## Bottom line for physicist phase

The only Ir-surface band structure with hard, verified numbers is the
Varykhalov Rashba state (bare and graphene-covered) — and it is NOT a
linear Dirac cone, has no optical data, and its energy scale (0.16-0.34
eV) sits well below the 0.7 nm floor's dominant 1-35 eV band, which the
Q-69 doped-Dirac-sheet calculation already showed buys <0.01 orders for
sub-eV features. SrIrO3/IrO2 have real topological band structure but
(a) no optical numbers were recoverable at abstract level and (b) both
violate the repo's Ir+thin-foreign-layer buildability floor. No paper
anywhere computes eps(i xi) for an Ir-adjacent topological/Dirac surface
state — this is a genuine literature null, third time it's been hit
(graphene/metal Casimir, graphene/Ir doping, now topological Ir states).
