# data/materials/lu - Lu optical data for the Q-81 lanthanide screen

Retrieved 2026-08-30 for `scripts/t1_lanthanide_screen.py` (Q-81). n,k table
converted from the refractiveindex.info database (CC0); the .nff file is
Henke 1993 atomic scattering factors from CXRO (KK tail >= ~30 eV ONLY --
not an optical/UV source).
**Evidence class: screen-grade** - single spine, Q-2-style gates.

- `garcia-cortes-2010-lu.txt` - S. Garcia-Cortes et al., Transmittance and optical constants of Lu films in the 3-1800 eV spectral range, J. Appl. Phys. 108, 063514 (2010), DOI 10.1063/1.3481062
  - GOLD group (IO-CSIC) in-situ UHV transmittance measurement, unoxidized
    film; measured window 3-1800 eV (file carries the GOLD group's own KK-consistent IR/X-ray extensions beyond the measured window; the Q-81 screen uses the measured window only); film density 9.84 g/cm^3 (file comment).
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Lu/nk/Larruquert.yml
- `henke-lu.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/lu.nff
- `eps_ixi-lu.txt` - eps(i xi) table (screen-grade, sigma_DC-constrained
  Drude tail + measured branch + Henke tail; central / gamma-bracket /
  kill-bound upper-envelope columns), written by
  `scripts/t1_lanthanide_screen.py --tables`.

Units: n,k table is `wavelength_um n k`; .nff is `E_eV f1 f2`.
