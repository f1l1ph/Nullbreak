# data/materials/ho - Ho optical data for the Q-81 lanthanide screen

Retrieved 2026-08-30 for `scripts/t1_lanthanide_screen.py` (Q-81). n,k table
converted from the refractiveindex.info database (CC0); the .nff file is
Henke 1993 atomic scattering factors from CXRO (KK tail >= ~30 eV ONLY --
not an optical/UV source).
**Evidence class: screen-grade** - single spine, Q-2-style gates.

- `fernandez-perea-2011-ho.txt` - M. Fernandez-Perea et al., Transmittance and optical constants of Ho films in the 3-1340 eV spectral range, J. Appl. Phys. 109, 083525 (2011), DOI 10.1063/1.3556451
  - GOLD group (IO-CSIC) in-situ UHV transmittance measurement, unoxidized
    film; measured window 3-1340 eV; film density 8.33 g/cm^3 (file comment).
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ho/nk/Fernandez-Perea.yml
- `henke-ho.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/ho.nff

Units: n,k table is `wavelength_um n k`; .nff is `E_eV f1 f2`.
