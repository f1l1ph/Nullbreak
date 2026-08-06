# data/materials/ir - Ir optical data for the T1 material screen

Retrieved 2026-08-06 for `scripts/t1_material_screen.py` (Q-2). n,k tables
converted from the refractiveindex.info database (CC0); .nff files are
Henke 1993 atomic scattering factors from CXRO.
**Evidence class: screen-grade** - see the script docstring; below
Task-A reference grade (single spine, coarser gates).

- `schmitt-2022-ir-ms.txt` - Schmitt 2022 magnetron-sputtered film, 0.06-6.2 eV branch + tail fit
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ir/nk/Schmitt-MS.yml
- `hass-1967-ir-300c.txt` - Hass 1967 (300C film), 6.2-10.2 eV branch (coarse, 17 pts)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ir/nk/Hass-300C.yml
- `windt-1988-ir.txt` - Windt 1988, 10.2-517 eV branch (e-beam films, density < bulk)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ir/nk/Windt.yml
- `henke-ir.nff` - Henke f1,f2, 10 eV-30 keV
  - source: https://henke.lbl.gov/optical_constants/sf/ir.nff

Units: n,k tables are `wavelength_um n k`; .nff are `E_eV f1 f2`.
