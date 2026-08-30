# data/materials/yb - Yb optical data for the Q-81 lanthanide screen

Retrieved 2026-08-30 for `scripts/t1_lanthanide_screen.py` (Q-81). n,k table
converted from the refractiveindex.info database (CC0); the .nff file is
Henke 1993 atomic scattering factors from CXRO (KK tail >= ~30 eV ONLY --
not an optical/UV source).
**Evidence class: screen-grade** - single spine, Q-2-style gates.

- `larruquert-2003-yb.txt` - J. I. Larruquert et al., Optical properties of ytterbium films in the far and the extreme ultraviolet, Appl. Opt. 42, 4566-4572 (2003), DOI 10.1364/AO.42.004566; extended per M. Fernandez-Perea et al., J. Opt. Soc. Am. A 24, 3691 (2007), DOI 10.1364/JOSAA.24.003691
  - GOLD group (IO-CSIC) in-situ UHV transmittance measurement, unoxidized
    film; measured window 6-1700 eV; film density 6.81 g/cm^3 (file comment).
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Yb/nk/Larruquert.yml
- `henke-yb.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/yb.nff
- `eps_ixi-yb.txt` - eps(i xi) table (screen-grade, sigma_DC-constrained
  Drude tail + measured branch + Henke tail; central / gamma-bracket /
  kill-bound upper-envelope columns), written by
  `scripts/t1_lanthanide_screen.py --tables`.

Units: n,k table is `wavelength_um n k`; .nff is `E_eV f1 f2`.
