---
tags: [data, materials, silicon, optical-constants, primary-source]
type: index
date: 2026-08-03
---

# data/materials/si — primary optical data for the Si ε(iξ) reference

Verbatim third-party optical data, redistributed unmodified except for column
reordering / header text. Consumed by `scripts/t1_si_eps_ixi.py`, which
Kramers–Kronig transforms them into ε(iξ). Method, validation and the
resulting closed-form model: **`docs/t1-si-dielectric-reference.md`**.

| File | Source | Range | Columns |
|---|---|---|---|
| `franta-2017-cSi-25C.txt` | D. Franta, A. Dubroka, C. Wang, A. Giglia, J. Vohánka, P. Franta, I. Ohlídal, *Temperature-dependent dispersion model of float zone crystalline silicon*, Appl. Surf. Sci. **421**, 405–419 (2017), doi:10.1016/j.apsusc.2017.02.021; 25 °C table | 0.0310–310 µm (0.004–40 eV), 4001 rows | wavelength [µm], n, k |
| `henke-si.nff` | B. L. Henke, E. M. Gullikson, J. C. Davis, At. Data Nucl. Data Tables **54**, 181 (1993); CXRO atomic scattering factors | 10 eV – 30 keV, 756 rows | E [eV], f₁, f₂ |

Retrieval (2026-08-03, CPU-only, no Docker):

```
# Franta 25 degC — via the refractiveindex.info database (CC0)
curl -L https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/Si/nk/Franta-25C.yml
#   -> the `DATA: tabulated nk` block, dumped as three columns

# Henke f1/f2
curl https://henke.lbl.gov/optical_constants/sf/si.nff
```

`f₁ = −9999` in the first Henke rows is the tables' own sentinel for "below the
range where f₁ is tabulated"; only **f₂** is used here, and it is valid
throughout. Above ~30 eV the Henke tables are the trustworthy branch; below
that they ignore solid-state structure and overstate ε₂ by up to 4×, so
`t1_si_eps_ixi.py` uses Franta up to the 40 eV handover.

Sample class: **float-zone** (high-resistivity) crystalline Si, 25 °C, no
free-carrier term — the sample class the Casimir literature uses.
