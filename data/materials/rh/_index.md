# data/materials/rh - Rh optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `weaver-1977-rh.txt` - Weaver 1977, 0.1-6.2 eV branch + tail fit
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Rh/nk/Weaver.yml
- `windt-1988-rh.txt` - Windt 1988, Appl. Opt. 27, 246: 10.2-517 eV branch (e-beam films, density < bulk)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Rh/nk/Windt.yml
- `henke-rh.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/rh.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
