# data/materials/ce - Ce optical data for the Q-81 lanthanide screen

Retrieved 2026-08-30 for `scripts/t1_lanthanide_screen.py` (Q-81). n,k table
converted from the refractiveindex.info database (CC0); the .nff file is
Henke 1993 atomic scattering factors from CXRO (KK tail >= ~30 eV ONLY --
not an optical/UV source).
**Evidence class: screen-grade** - single spine, Q-2-style gates.

- `fernandez-perea-2008-ce.txt` - M. Fernandez-Perea et al., Transmittance and optical constants of Ce films in the 6-1200 eV spectral range, J. Appl. Phys. 103, 073501 (2008), DOI 10.1063/1.2901137
  - GOLD group (IO-CSIC) in-situ UHV transmittance measurement, unoxidized
    film; measured window 6-1200 eV; film density 6.771 g/cm^3 (file comment).
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ce/nk/Fernandez-Perea.yml
- `henke-ce.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/ce.nff
- `eps_ixi-ce.txt` - eps(i xi) table (screen-grade, sigma_DC-constrained
  Drude tail + measured branch + Henke tail; central / gamma-bracket /
  kill-bound upper-envelope columns), written by
  `scripts/t1_lanthanide_screen.py --tables`.

Units: n,k table is `wavelength_um n k`; .nff is `E_eV f1 f2`.
