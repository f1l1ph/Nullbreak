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

## Promotion-audit additions (2026-08-06, `scripts/t1_ir_eps_ixi.py`)

- `schmitt-2022-ir-ald.txt` - Schmitt 2022 ALD film, 0.06-6.2 eV (spine-B IR branch)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ir/nk/Schmitt-ALD.yml
- `hass-1967-ir-40c.txt` - Hass 1967 40C film, 2.27-24.8 eV (spine-B mid branch; independent of Windt over the xi_c-critical 10-25 eV band)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ir/nk/Hass-40C.yml
- `roberts-1986-ir.txt` - Roberts 1986 Drude-Lorentz parametrization, 1.65-4.96 eV (printed cross-check only; sits ~33% below Schmitt in eps2)
  - source: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/master/database/data/main/Ir/nk/Roberts.yml

Ir is AUDIT-GRADE as of 2026-08-06 (two-spine KK, closed-form fit, 19-gate
battery): see `data/research/agent_reports/literature_miner/2026-08-06-ir-promotion-audit.md`.

## P3a addition (2026-08-29, Ir ε₂ data watch)

- `ocdb-2026-ir.txt` - Saadeh et al. 2026 via PTB OCDB, **35.42-247.97 eV**
  (235 pts), 43 nm Ir film on Si, angle-dependent synchrotron reflectance,
  measured 10/2024. First Ir dataset with a published uncertainty band
  (3-sigma; median 1.67 % on eps2 - the bounds are NOT carried into this file).
  Opt. Express 34(15), 28239 (2026), DOI 10.1364/OE.595748, gold CC-BY.
  - source: https://www.ocdb.ptb.de/fileadmin/documents/ocdb/data/Ir_nk.txt
  - NOT part of spine A or B. Held as an external cross-check: substituting it
    for the Windt branch over its range moves eps(i xi) by <= +0.096 %
    (median eps2 ratio OCDB/Windt = 0.9856). See
    `data/research/agent_reports/literature_miner/2026-08-29-p3a-ir-eps2-scan.md`.
