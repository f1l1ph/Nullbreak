# data/materials/tm - Tm optical data for the Q-81 lanthanide screen

Retrieved 2026-08-30 for `scripts/t1_lanthanide_screen.py` (Q-81). n,k table
converted from the refractiveindex.info database (CC0); the .nff file is
Henke 1993 atomic scattering factors from CXRO (KK tail >= ~30 eV ONLY --
not an optical/UV source).
**Evidence class: screen-grade** - single spine, Q-2-style gates.

- `vidal-dasilva-2009-tm.txt` - M. Vidal-Dasilva et al., Transmittance and optical constants of Tm films in the 2.75-1600 eV spectral range, J. Appl. Phys. 105, 103110 (2009), DOI 10.1063/1.3129507
  - GOLD group (IO-CSIC) in-situ UHV transmittance measurement, unoxidized
    film; measured window 2.75-1600 eV; film density 9.33 g/cm^3 (file comment).
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Tm/nk/Vidal-Dasilva.yml
- `henke-tm.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/tm.nff
- `eps_ixi-tm.txt` - eps(i xi) table (screen-grade, sigma_DC-constrained
  Drude tail + measured branch + Henke tail; central / gamma-bracket /
  kill-bound upper-envelope columns), written by
  `scripts/t1_lanthanide_screen.py --tables`.

Units: n,k table is `wavelength_um n k`; .nff is `E_eV f1 f2`.
