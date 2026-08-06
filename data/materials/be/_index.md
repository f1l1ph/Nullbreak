# data/materials/be - Be optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `rakic-1998-be-bb.txt` - Rakic 1998 BB model fit, 0.02-5 eV branch + tail fit (model, not raw data)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Be/nk/Rakic-BB.yml
- `svechnikov-2020-be.txt` - Svechnikov 2020, J. Synchrotron Rad. 27, 75: sputtered Be films, 20.4-250 eV branch. NOTE 5-20.4 eV is a declared log-log bridge - no data
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Be/nk/Svechnikov.yml
- `henke-be.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/be.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
