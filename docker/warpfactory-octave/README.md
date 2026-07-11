# Warp Factory — GNU Octave compatibility layer

Warp Factory (https://github.com/NerdsWithAttitudes/WarpFactory, MIT) is a
MATLAB toolkit; the maintainers do not officially support Octave. It runs under
GNU Octave 8.4 with `tryGPU=0` plus this small compatibility layer, verified by
running the full `metricGet_Alcubierre -> getEnergyTensor -> getEnergyConditions`
pipeline (the Einstein solver itself needs no changes).

Pinned commit: `03b10cb02e73998af28db87201a43f2fa0e30319` (2024-05-23).

## `shims/` — functions MATLAB provides but this Octave build lacks
- `string.m`     — MATLAB string type -> return char arrays.
- `isgpuarray.m` — always false (no GPU under Octave).
- `gpuArray.m`   — identity (any un-gated call becomes a no-op).
- `gather.m`     — identity.
- `pagemtimes.m` — page-wise matrix multiply over leading 2 dims, supporting the
  `'transpose'`/`'none'` option forms Warp Factory uses.
- `smooth.m`     — MATLAB moving-average smoother (Curve Fitting Toolbox):
  column-vector return, shrinking end windows, fractional-span rule,
  vectorized via cumsum. Unlocks the native TOV-backed
  `metricGet_WarpShellComoving` (10 smooth() calls on 1e5-sample profiles).

Add this dir to the Octave path *before* running Warp Factory.

## `octave-compat.patch` — source edits (3 files, 6 lines)
- `Solver/verifyTensor.m` — MATLAB string `+` concatenation -> `[..., char(...)]`.
- `Analyzer/utils/getEulerianTransformationMatrix.m` — `sum(X,'all')` -> `sum(X(:))`.
- `Analyzer/utils/generateUniformField.m` — pass `tryGPU` to `getEvenPointsOnSphere`
  instead of a hard-coded `1` (it was forcing the GPU `zeros(...,'gpuArray')`
  code path even when `tryGPU=0`).

These are baked into `docker/octave-warpfactory.Dockerfile`.

## PR packaging (upstream readiness)

- `test_shims.m` — direct unit tests for every shim (run in the image:
  `octave --no-gui test_shims.m`; all-PASS as of 2026-07-11). An upstream PR
  ships these alongside the shims so the WF maintainers can verify each
  function in isolation, not just through the physics pipeline.
- Suggested PR split (per docs/upstream/wf-bugs.md offer): (1) the Octave
  compat layer (shims + this README + tests) as an optional `octave/`
  directory upstream; (2) the `metricGet_ModifiedTime` fixes as a separate
  small PR (three one-line diffs, or the combined patch); (3) the
  `octave-compat.patch` source edits proposed individually, since two of the
  three are Octave-syntax-compatibility only and one
  (`generateUniformField` tryGPU passthrough) is an upstream bug in its own
  right on MATLAB too.

## `shims/metricGet_PolyWarpShell.m` — NOT a shim: our polytropic-EOS builder

Self-consistent polytropic TOV source (P = K rho^Gamma on [R1,R2], P(R2)=0,
mass-matched) replacing WF's constant-density + TOVconstDensity construction;
downstream metric assembly byte-identical to metricGet_WarpShellComoving.
Lives here because this directory is already on every container script's
Octave path. Anchor: Gamma=8 reproduces the native constant-density family
to 4.1%. See diary/2026-07-11-eos-floor.md for the physics result.

## `shims/metricGet_AnisoWarpShell.m` — NOT a shim: anisotropic-pressure builder

metricGet_PolyWarpShell + Bowers-Liang-style proportional anisotropy
P_t = P_r*(1 + lambda); the radial TOV equation gains the conservation-law
term `+2*lambda*P_r/r` (exactly zero at lambda = 0, so the isotropic path is
bit-identical to the poly builder — container-verified: max tensor deviation
0.0 at Gamma=1.7, R1=6, Rthick=5, M=2e27). Extra diagnostics report
source-fluid DEC ratios (diag.max_Pt_over_rhoc2 / max_Pr_over_rhoc2).
See diary/2026-07-11-aniso-shell.md.
