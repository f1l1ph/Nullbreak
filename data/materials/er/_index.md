# data/materials/er - Er optical data for the Q-81 lanthanide screen

Retrieved 2026-08-30 for `scripts/t1_lanthanide_screen.py` (Q-81). n,k table
converted from the refractiveindex.info database (CC0); the .nff file is
Henke 1993 atomic scattering factors from CXRO (KK tail >= ~30 eV ONLY --
not an optical/UV source).
**Evidence class: screen-grade** - single spine, Q-2-style gates.

- `larruquert-2011-er.txt` - J. I. Larruquert et al., Transmittance and optical constants of erbium films in the 3.25-1580 eV spectral range, Appl. Opt. 50, 2211-2219 (2011), DOI 10.1364/AO.50.002211
  - GOLD group (IO-CSIC) in-situ UHV transmittance measurement, unoxidized
    film; measured window 3.25-1580 eV; film density 9.066 g/cm^3 (file comment).
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Er/nk/Larruquert.yml
- `henke-er.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/er.nff

Units: n,k table is `wavelength_um n k`; .nff is `E_eV f1 f2`.
