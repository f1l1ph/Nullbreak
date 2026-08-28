# data/materials/mos2 — MoS₂ optical data for the T1 2D-material screen (Q-52)

Retrieved 2026-08-28 for `scripts/t1_mos2_eps_ixi.py` (Q-52, the MoS₂ successor
to Q-51's graphene test). n,k tables converted from the refractiveindex.info
database (CC0); `.nff` files are Henke 1993 atomic scattering factors from CXRO.

**MoS₂ is strongly uniaxial** (optic axis = crystal c, i.e. normal to the
layers). `-o` = ordinary ray = **in-plane** (E ⊥ c); `-e` = extraordinary ray =
**out-of-plane** (E ∥ c). Casimir TM response needs BOTH — see the script
docstring for the uniaxial Fresnel algebra.

Units: n,k tables are `wavelength_um n k`; `.nff` are `E_eV f1 f2`.
Datasets published as "tabulated n" only (no absorption branch) are stored with
`k = 0` in column 3 — that is the source's own statement, not an assumption of
ours, and those files are used ONLY as index anchors, never as ε₂ input.

## Spine (the broadband set — this is the one that matters)

- `beal-1979-mos2-o.txt` — **Beal & Hughes 1979**, KK analysis of 2H-MoS₂
  reflectivity, **1.00–15.29 eV**, in-plane (E ⊥ c), bulk single crystal.
  The only measured MoS₂ dataset that reaches the T1 floor's source band
  (1–35 eV) at all. 100 points.
  - J. Phys. C **12**, 881 (1979), doi:10.1088/0022-3719/12/5/017
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/MoS2/nk/Beal.yml

## X-ray / VUV closure

- `henke-mo.nff` — Henke f1,f2 for Mo, 10 eV – 30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/mo.nff
- `henke-s.nff` — Henke f1,f2 for S, 10 eV – 30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/s.nff

ε₂ from the formula unit MoS₂ is assembled as f2(Mo) + 2·f2(S) at
n_unit = 1.879e28 formula units/m³ (2H-MoS₂, a = 3.161 Å, c = 12.295 Å).

## Anisotropy anchors (visible/NIR, both rays)

- `munkhbat-2022-mos2-o.txt` / `-e.txt` — **Munkhbat, Wróbel, Antosiewicz &
  Shegai 2022**, multilayer flakes, spectroscopic ellipsometry, 0.73–4.13 eV.
  The canonical modern TMD anisotropy dataset; `-e` is published as n only
  (n_e ≈ 2.74, essentially dispersionless over the range).
  - ACS Photonics **9**, 2398 (2022), doi:10.1021/acsphotonics.2c00433
  - source: .../MoS2/nk/Munkhbat-o.yml, Munkhbat-e.yml
- `ermolaev-2020-mos2-o.txt` / `-e.txt` / `-1L.txt` — **Ermolaev et al. 2020**,
  bulk (o: 0.38–4.28 eV; e: 0.73–3.44 eV, n only) and monolayer.
  - npj 2D Mater. Appl. **4**, 21 (2020), doi:10.1038/s41699-020-0155-x
  - source: .../MoS2/nk/Ermolaev-o.yml, Ermolaev-e.yml, Ermolaev-1L.yml
- `islam-2021-mos2-o.txt` / `-e.txt` — **Islam et al. 2021**, 33.5 nm film,
  in-plane 0.73–6.53 eV (nk), out-of-plane 0.73–1.30 eV (n only).
  - Adv. Photonics Res. **2**, 2000180 (2021), doi:10.1002/adpr.202000180
  - source: .../MoS2/nk/Islam-o.yml, Islam-e.yml

## Cross-spine and monolayer cross-checks

- `song-2019-mos2-bulk.txt` / `-1L.txt` — **Song et al. 2019**, wafer-scale
  layer-resolved SE, 0.73–6.42 eV. Independent of Beal over 1–6.4 eV; used as
  the cross-assembly ("Song spine") in the source-spread gate.
  - Adv. Opt. Mater. **7**, 1801250 (2019), doi:10.1002/adom.201801250
  - source: .../MoS2/nk/Song-bulk.yml, Song-1L.yml
- `hsu-2019-mos2-1L.txt` — Hsu et al., Adv. Opt. Mater. 7, 1900239 (2019),
  1.45–3.12 eV monolayer.
- `jung-2019-mos2-1L.txt` — Jung, Yoo & Park, Nanophotonics 8, 263 (2019),
  1.39–3.25 eV CVD monolayer.
- `zhang-2015-mos2-1L.txt` — Zhang et al., Sci. Rep. 5, 8440 (2015),
  1.65–3.10 eV monolayer.

## Known gaps (recorded, not papered over)

1. **No measured MoS₂ ε₂ exists between ~15.3 eV and the Henke join.** Beal
   stops at 15.29 eV; everything else stops at ≤6.5 eV. The 15–35 eV window —
   which carries a real share of the T1 floor's source band — is covered ONLY
   by the atomic-scattering-factor branch. Valence-EELS work (e.g.
   arXiv:2012.09924, MoS₂ π+σ plasmon ≈ 23 eV) supports the atomic branch
   qualitatively but publishes loss functions, not ε₂ tables.
2. **No measured out-of-plane ε₂ exists at any energy.** Every `-e` dataset in
   the database is index-only (k = 0 asserted below the in-plane gap). The
   out-of-plane branch is therefore modelled, not measured — see
   `scripts/t1_mos2_eps_ixi.py` and the Q-52 report §3 for the construction and
   its (one-sided, against-MoS₂) error direction.
3. Monolayer vs bulk: monolayer datasets exist only to ≤6.5 eV. The audit uses
   BULK in-plane data for the broadband spine and grades monolayer-vs-bulk as a
   systematic; see report §3.4.
