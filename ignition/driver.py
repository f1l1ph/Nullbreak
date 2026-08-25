"""Python driver for Warp Factory metric evaluation (T2 / ignition).

`evaluate_metric` builds a warp-drive metric with Warp Factory
(github.com/NerdsWithAttitudes/WarpFactory, pinned commit 03b10cb) inside the
``nullbreak/octave-warpfactory`` Docker image, solves the Einstein field
equations for the full stress-energy tensor, and evaluates the four pointwise
energy conditions (Null / Weak / Strong / Dominant).

Physics / units
---------------
* Warp Factory writes the metric in geometrized ``c = 1`` form (time and space
  in the same units) on a Cartesian grid whose spatial step is ``gridScale``
  metres. The Einstein solver (``met2den`` -> ``einE``) multiplies the Einstein
  tensor by ``c**4 / (8 pi G)``, so the returned stress-energy is in **SI**
  units of Joules / m^3.
* We evaluate a **single time slice** (``gridSize(1) = 1``). Warp Factory's
  finite-difference stencil returns a zero derivative along any axis with fewer
  than 5 samples, so a single slice zeroes the time derivatives and yields the
  *static* Hamiltonian-constraint energy density. This is exactly the quantity
  Alcubierre (1994) wrote in closed form, and it avoids reconciling the
  time-coordinate factor of ``c`` (the space step is metres, the time step is
  seconds). The orchestrator's confirmed smoke test likewise used a t=1 grid.
* With lapse ``alpha = 1`` (true for both metrics here) the Eulerian energy
  density measured by normal observers equals the contravariant ``T^{00}``
  component, so ``energy.tensor{1,1}`` *is* the Eulerian energy density.

Energy-condition sign convention
--------------------------------
``getEnergyConditions`` returns, at every gridpoint, the most-violating value of
the relevant contraction of the stress-energy over a family of observer/null
vectors. **Negative => the condition is violated** (exotic / negative energy
required). We report the per-map minimum and a boolean ``<condition>`` that is
True when the condition is *satisfied* (min value above a small negative
tolerance that absorbs finite-difference noise).
"""

import json
import subprocess
import tempfile
from pathlib import Path

METRICS_DIR = Path(__file__).parent / "metrics"

OCTAVE_IMAGE = "nullbreak/octave-warpfactory:latest"

# Small negative tolerance (relative to the map magnitude) below which a
# min-value is treated as numerical noise rather than a genuine violation.
_EC_NOISE_REL = 1e-6

# Octave template. Tokens %NAME% are substituted by ``evaluate_metric``.
# Uses jsonencode (available in the pinned Octave 8.4 build) delimited by
# markers so the driver can parse a single clean JSON blob from stdout.
_OCTAVE_TEMPLATE = r"""
addpath('/opt/warpfactory-octave-shims');
addpath(genpath('/opt/warp-factory'));

family = '%FAMILY%';
Ns = %NS%;
gs = %GRIDSCALE%;
v  = %V%;

Nt = %NT%;                 % time slices; 1 = static Hamiltonian constraint
m  = (Nt+1)/2;             % central (only trustworthy) time slice
% Time-dependent recipe (validated vs Alcubierre closed form): gsc(1) is a
% time step in SECONDS — ricciT.m applies the 1/c internally — chosen as
% gs/c so the geometrized x0 step equals the spatial step; wc(1) = m*gsc(1)
% puts the bubble at the origin on the central slice. At Nt=1 this reduces
% exactly to the legacy static configuration (gsc(1) value irrelevant).
if Nt > 1
    gsc1 = gs / c();
else
    gsc1 = 1;
end
gridSize = [Nt, Ns, Ns, Ns];
% optional sub-cell world-center offsets (grid-offset averaging studies):
% shifting the bubble relative to the grid by a fraction of dx samples the
% grid-alignment noise that oscillatory continuum fits otherwise inherit.
wc  = [m*gsc1, (Ns+1)/2*gs + %OFFX%, (Ns+1)/2*gs + %OFFY%, (Ns+1)/2*gs + %OFFZ%];
gsc = [gsc1, gs, gs, gs];

if strcmp(family, 'alcubierre')
    R = %R%; sigma = %SIGMA%;
    metric = metricGet_Alcubierre(gridSize, wc, v, R, sigma, gsc);
elseif strcmp(family, 'lentz')
    scale = %SCALE%;
    metric = metricGet_Lentz(gridSize, wc, v, scale, gsc);
else
    error('unknown metric family: %s', family);
end

energy = getEnergyTensor(metric, 0, 'fourth');
T00 = squeeze(energy.tensor{1,1}(m,:,:,:));   % central-slice Eulerian energy density, J/m^3

% --- pointwise energy conditions (min over the map; negative = violated) ---
% read every map on the CENTRAL time slice only: WF's finite difference
% COPIES interior derivatives onto the edge slices, so edge slices mix local
% metric values with foreign derivatives and are unphysical.
tmp = getEnergyConditions(energy, metric, 'Null',     20, 5, 0, 0); nec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Weak',     20, 5, 0, 0); wec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Strong',   20, 5, 0, 0); sec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Dominant', 20, 5, 0, 0); dec = min(vec(tmp(m,:,:,:)));

dV = prod(gsc(2:4));
out.family     = family;
out.Ns         = Ns;
out.Nt         = Nt;
out.gridScale  = gs;
out.v          = v;
out.t00_min    = min(T00(:));
out.t00_max    = max(T00(:));
out.total_energy = sum(T00(:)) * dV;        % integrated Eulerian energy, J
out.neg_energy   = sum(T00(T00 < 0)) * dV;  % integrated negative part, J
out.nec_min = nec;
out.wec_min = wec;
out.sec_min = sec;
out.dec_min = dec;

% --- radius of the most-negative energy-density cell (localization) ---
[I, J, K] = ndgrid(1:Ns, 1:Ns, 1:Ns);
X = I*gs - wc(2); Y = J*gs - wc(3); Z = K*gs - wc(4);
r = sqrt(X.^2 + Y.^2 + Z.^2);
[~, li] = min(T00(:));
out.min_cell_radius = r(li);
% cells deeper than half the most-negative density: with min_cell_radius this
% yields a geometry-agnostic wall-thickness proxy Delta ~ V_half/(4 pi r^2)
% (an axis-line FWHM would fail for Alcubierre-types, whose Eulerian density
% vanishes on the motion axis).
out.t00_half_cells = sum(T00(:) < out.t00_min/2);

% --- transported (co-moving payload) volume: cells riding WITH the bubble,
% i.e. x-shift within 5% of full bubble velocity in the travel direction.
% g_{01} is the covariant shift beta_1 for every family here and the payload
% region has g01 = -v (so the signed test excludes counter-moving regions,
% e.g. the wfx=-2 rear lobe of the Lentz template, which is not payload).
% Zero cells => the metric transports nothing.
g01 = squeeze(metric.tensor{1,2}(m,:,:,:));
out.transport_cells  = sum(g01(:) <= -0.95*v);
out.transport_volume = out.transport_cells * dV;

if strcmp(family, 'alcubierre')
    % Closed-form Alcubierre Eulerian energy density (SI):
    %   rho = c^4/(8 pi G) * [ -(v^2 (y^2+z^2)/(4 r^2)) (f'(r))^2 ]
    pref = c()^4 / (8*pi*G());
    s2 = @(u) (1./cosh(u)).^2;   % sech^2
    fp = sigma*(s2(sigma*(R+r)) - s2(sigma*(R-r))) / (2*tanh(R*sigma));
    rho_an = pref * ( -(v^2*(Y.^2+Z.^2)./(4*r.^2)) .* fp.^2 );
    rho_an(r == 0) = 0;
    out.analytic_min = min(rho_an(:));
    out.R = R;
    % L2 relative error on the interior (drop 2 boundary cells) where the
    % analytic density is appreciable (> 1e-3 of its peak magnitude).
    keep = false(size(T00)); keep(3:end-2, 3:end-2, 3:end-2) = true;
    big  = abs(rho_an) > 1e-3*max(abs(rho_an(:)));
    m = keep & big;
    out.l2_relerr = norm(T00(m) - rho_an(m)) / norm(rho_an(m));
    out.n_compare = sum(m(:));
end

printf('@@@JSON_START@@@\n%s\n@@@JSON_END@@@\n', jsonencode(out));

function y = vec(A)
    y = A(:);
end
"""


# Template for CUSTOM metric families (ignition/metrics/families.py). Same
# preamble/tail physics as _OCTAVE_TEMPLATE (deliberately duplicated rather
# than shared so the validated R1/R3 legacy path stays byte-identical); the
# metric construction block is injected as %METRIC_CODE% and family parameters
# as %PARAM_DEFS%. The snippet must leave a WF-compatible `metric` in scope.
_CUSTOM_TEMPLATE = r"""
addpath('/opt/warpfactory-octave-shims');
addpath(genpath('/opt/warp-factory'));

Ns = %NS%;
gs = %GRIDSCALE%;
v  = %V%;

Nt = %NT%;                 % time slices; 1 = static Hamiltonian constraint
m  = (Nt+1)/2;             % central (only trustworthy) time slice
% Time-dependent recipe (validated vs Alcubierre closed form): gsc(1) is a
% time step in SECONDS — ricciT.m applies the 1/c internally — chosen as
% gs/c so the geometrized x0 step equals the spatial step; wc(1) = m*gsc(1)
% puts the bubble at the origin on the central slice. At Nt=1 this reduces
% exactly to the legacy static configuration (gsc(1) value irrelevant).
if Nt > 1
    gsc1 = gs / c();
else
    gsc1 = 1;
end
gridSize = [Nt, Ns, Ns, Ns];
% optional sub-cell world-center offsets (grid-offset averaging studies):
% shifting the bubble relative to the grid by a fraction of dx samples the
% grid-alignment noise that oscillatory continuum fits otherwise inherit.
wc  = [m*gsc1, (Ns+1)/2*gs + %OFFX%, (Ns+1)/2*gs + %OFFY%, (Ns+1)/2*gs + %OFFZ%];
gsc = [gsc1, gs, gs, gs];

%PARAM_DEFS%

%METRIC_CODE%

energy = getEnergyTensor(metric, 0, 'fourth');
T00 = squeeze(energy.tensor{1,1}(m,:,:,:));   % central-slice Eulerian energy density, J/m^3

% --- pointwise energy conditions (min over the map; negative = violated) ---
% read every map on the CENTRAL time slice only: WF's finite difference
% COPIES interior derivatives onto the edge slices, so edge slices mix local
% metric values with foreign derivatives and are unphysical.
tmp = getEnergyConditions(energy, metric, 'Null',     20, 5, 0, 0); nec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Weak',     20, 5, 0, 0); wec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Strong',   20, 5, 0, 0); sec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Dominant', 20, 5, 0, 0); dec = min(vec(tmp(m,:,:,:)));

dV = prod(gsc(2:4));
out.family     = '%FAMILY%';
out.Ns         = Ns;
out.Nt         = Nt;
out.gridScale  = gs;
out.v          = v;
out.t00_min    = min(T00(:));
out.t00_max    = max(T00(:));
out.total_energy = sum(T00(:)) * dV;        % integrated Eulerian energy, J
out.neg_energy   = sum(T00(T00 < 0)) * dV;  % integrated negative part, J
out.nec_min = nec;
out.wec_min = wec;
out.sec_min = sec;
out.dec_min = dec;

% --- radius of the most-negative energy-density cell (localization) ---
[I, J, K] = ndgrid(1:Ns, 1:Ns, 1:Ns);
X = I*gs - wc(2); Y = J*gs - wc(3); Z = K*gs - wc(4);
r = sqrt(X.^2 + Y.^2 + Z.^2);
[~, li] = min(T00(:));
out.min_cell_radius = r(li);
% cells deeper than half the most-negative density: with min_cell_radius this
% yields a geometry-agnostic wall-thickness proxy Delta ~ V_half/(4 pi r^2)
% (an axis-line FWHM would fail for Alcubierre-types, whose Eulerian density
% vanishes on the motion axis).
out.t00_half_cells = sum(T00(:) < out.t00_min/2);

% --- transported (co-moving payload) volume: cells riding WITH the bubble,
% i.e. x-shift within 5% of full bubble velocity in the travel direction.
% g_{01} is the covariant shift beta_1 for every family here and the payload
% region has g01 = -v (so the signed test excludes counter-moving regions,
% e.g. the wfx=-2 rear lobe of the Lentz template, which is not payload).
% Zero cells => the metric transports nothing.
g01 = squeeze(metric.tensor{1,2}(m,:,:,:));
out.transport_cells  = sum(g01(:) <= -0.95*v);
out.transport_volume = out.transport_cells * dV;

printf('@@@JSON_START@@@\n%s\n@@@JSON_END@@@\n', jsonencode(out));

function y = vec(A)
    y = A(:);
end
"""


# Template for the S1 (Stage-1, ADR-004) metric families. Copy of
# _CUSTOM_TEMPLATE per the deliberate-duplication convention (the validated
# legacy path stays byte-identical) extended with the S1-B outputs
# (docs/s1-vdb-design.md §3.5): proper-volume energy integrals, the
# contravariant payload spec, in-run face gates (the box-45 domain-clipping
# lesson), and neck/wall support counts for the dual-scale resolution ladder.
# %EXTRA_OUT% is an optional Octave hook for family/test-specific outputs
# (e.g. the B-sector closed-form comparison); it runs with T00, r, gs and all
# parameter variables in scope, and defaults to empty.
_S1_TEMPLATE = r"""
addpath('/opt/warpfactory-octave-shims');
addpath(genpath('/opt/warp-factory'));

Ns = %NS%;
gs = %GRIDSCALE%;
v  = %V%;

Nt = %NT%;                 % time slices; 1 = static Hamiltonian constraint
m  = (Nt+1)/2;             % central (only trustworthy) time slice
% Time-dependent recipe (validated vs Alcubierre closed form): gsc(1) is a
% time step in SECONDS — ricciT.m applies the 1/c internally — chosen as
% gs/c so the geometrized x0 step equals the spatial step; wc(1) = m*gsc(1)
% puts the bubble at the origin on the central slice. At Nt=1 this reduces
% exactly to the legacy static configuration (gsc(1) value irrelevant).
if Nt > 1
    gsc1 = gs / c();
else
    gsc1 = 1;
end
gridSize = [Nt, Ns, Ns, Ns];
% optional sub-cell world-center offsets (grid-offset averaging studies):
% shifting the bubble relative to the grid by a fraction of dx samples the
% grid-alignment noise that oscillatory continuum fits otherwise inherit.
wc  = [m*gsc1, (Ns+1)/2*gs + %OFFX%, (Ns+1)/2*gs + %OFFY%, (Ns+1)/2*gs + %OFFZ%];
gsc = [gsc1, gs, gs, gs];

%PARAM_DEFS%

%METRIC_CODE%

energy = getEnergyTensor(metric, 0, 'fourth');
T00 = squeeze(energy.tensor{1,1}(m,:,:,:));   % central-slice Eulerian energy density, J/m^3

% --- pointwise energy conditions (min over the map; negative = violated) ---
% read every map on the CENTRAL time slice only: WF's finite difference
% COPIES interior derivatives onto the edge slices, so edge slices mix local
% metric values with foreign derivatives and are unphysical.
tmp = getEnergyConditions(energy, metric, 'Null',     20, 5, 0, 0); nec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Weak',     20, 5, 0, 0); wec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Strong',   20, 5, 0, 0); sec = min(vec(tmp(m,:,:,:)));
tmp = getEnergyConditions(energy, metric, 'Dominant', 20, 5, 0, 0); dec = min(vec(tmp(m,:,:,:)));

dV = prod(gsc(2:4));
out.family     = '%FAMILY%';
out.Ns         = Ns;
out.Nt         = Nt;
out.gridScale  = gs;
out.v          = v;
out.t00_min    = min(T00(:));
out.t00_max    = max(T00(:));
out.total_energy = sum(T00(:)) * dV;        % integrated Eulerian energy, J
out.neg_energy   = sum(T00(T00 < 0)) * dV;  % integrated negative part, J
out.nec_min = nec;
out.wec_min = wec;
out.sec_min = sec;
out.dec_min = dec;

% --- radius of the most-negative energy-density cell (localization) ---
[I, J, K] = ndgrid(1:Ns, 1:Ns, 1:Ns);
X = I*gs - wc(2); Y = J*gs - wc(3); Z = K*gs - wc(4);
r = sqrt(X.^2 + Y.^2 + Z.^2);
[~, li] = min(T00(:));
out.min_cell_radius = r(li);
% cells deeper than half the most-negative density: with min_cell_radius this
% yields a geometry-agnostic wall-thickness proxy Delta ~ V_half/(4 pi r^2)
% (an axis-line FWHM would fail for Alcubierre-types, whose Eulerian density
% vanishes on the motion axis).
out.t00_half_cells = sum(T00(:) < out.t00_min/2);

% --- legacy transported volume (kept for cross-family comparability; for
% B != 1 the COVARIANT g01 test is NOT the payload measure — see below).
g01 = squeeze(metric.tensor{1,2}(m,:,:,:));
out.transport_cells  = sum(g01(:) <= -0.95*v);
out.transport_volume = out.transport_cells * dV;

% ===================== S1 extensions (docs/s1-vdb-design.md) ================
% Spatial metric block on the central slice (covariant); determinant and
% inverse via closed-form cofactors so conformally-flat AND full 3x3 shell
% families are served by the same code.
sg11=squeeze(metric.tensor{2,2}(m,:,:,:)); sg12=squeeze(metric.tensor{2,3}(m,:,:,:));
sg13=squeeze(metric.tensor{2,4}(m,:,:,:)); sg22=squeeze(metric.tensor{3,3}(m,:,:,:));
sg23=squeeze(metric.tensor{3,4}(m,:,:,:)); sg33=squeeze(metric.tensor{4,4}(m,:,:,:));
detg = sg11.*(sg22.*sg33-sg23.^2) - sg12.*(sg12.*sg33-sg23.*sg13) ...
     + sg13.*(sg12.*sg23-sg22.*sg13);
sqg = sqrt(max(detg, 0));               % proper-volume weight per cell

% Proper-volume energy integrals: T00 is J per PROPER m^3, so only the
% sqrt(gamma)-weighted integral is the energy Eulerian observers ascribe to
% the slice. Coordinate-measure integration undercounts the neck by B^3 —
% exactly the optimizer exploit the demand objective must not have.
out.neg_energy_proper   = sum(T00(T00 < 0) .* sqg(T00 < 0)) * dV;
out.pos_energy_proper   = sum(T00(T00 > 0) .* sqg(T00 > 0)) * dV;
out.total_energy_proper = sum(T00(:) .* sqg(:)) * dV;

% Contravariant shift beta^i = gamma^{ij} beta_j: the payload test must be
% B-independent (covariant g01 = -B^2 v f would let a half-shifted neck cell
% at B^2 = 4 masquerade as payload). At v = 0 every quiet cell trivially
% passes the co-moving test — degenerate but only exercised by anchors.
sb1=squeeze(metric.tensor{1,3}(m,:,:,:)); sb2=squeeze(metric.tensor{1,4}(m,:,:,:));
iv11=(sg22.*sg33-sg23.^2)./detg; iv12=(sg13.*sg23-sg12.*sg33)./detg;
iv13=(sg12.*sg23-sg13.*sg22)./detg; iv22=(sg11.*sg33-sg13.^2)./detg;
iv23=(sg12.*sg13-sg11.*sg23)./detg; iv33=(sg11.*sg22-sg12.^2)./detg;
bux=iv11.*g01+iv12.*sb1+iv13.*sb2;
buy=iv12.*g01+iv22.*sb1+iv23.*sb2;
buz=iv13.*g01+iv23.*sb1+iv33.*sb2;
% payload = co-moving (rides at >= 95% bubble velocity, transverse <= 5%)
% AND quiet (|T00| <= 1e-3 max: cargo space, not neck/wall interior).
% NaN-guard: a NaN in T00 (e.g. at a sharp neck where det(gamma) -> 0 and the
% Einstein tensor FD blows up) would make max(abs(T00)) = NaN -> quiet all
% False -> payload_cells = 0 for the WHOLE eval. That is a solver artifact,
% not a physics statement; treat NaN cells as non-quiet and exclude them
% explicitly so a single pathological cell cannot zero the payload count.
tnan = isnan(T00);
tmax = max(abs(T00(~tnan)));           % ignore NaN cells for the scale
if isempty(tmax) || tmax == 0
    tmax = 1;                          % fully-degenerate slice: no quiet cells
end
comov = (bux <= -0.95*v) & (abs(buy) <= 0.05*v) & (abs(buz) <= 0.05*v) & ~tnan;
quiet = (abs(T00) <= 1e-3 * tmax) & ~tnan;
pay = comov & quiet;
out.payload_cells = sum(pay(:));
out.payload_volume_proper = sum(sqg(pay)) * dV;

% Face gates (domain-clipping falsifier IN-RUN, the box-45 lesson): max
% covariant shift (relative to v) and gamma deviation from flat over the
% 6 boundary faces. Violating evals get PENALTY during search.
fmask=false(size(T00)); fmask(1,:,:)=true; fmask(end,:,:)=true;
fmask(:,1,:)=true; fmask(:,end,:)=true; fmask(:,:,1)=true; fmask(:,:,end)=true;
shmag = max(abs(g01), max(abs(sb1), abs(sb2)));
out.face_shift_max = max(shmag(fmask)) / max(abs(v), 1e-30);
gdev = max(abs(sg11-1), max(abs(sg22-1), abs(sg33-1)));
gdev = max(gdev, max(abs(sg12), max(abs(sg13), abs(sg23))));
out.face_gamma_dev = max(gdev(fmask));

% Resolution bookkeeping (F3 dual-scale ladder): cell counts supporting the
% two structures — spatial-metric variation (neck / B-sector) and
% contravariant-shift variation (wall / f-sector) — thresholded at 1e-3 of
% each max gradient magnitude. Must grow ~ Ns^3 when actually resolved.
[d1,d2,d3] = gradient(sg11); gB = sqrt(d1.^2 + d2.^2 + d3.^2);
[d1,d2,d3] = gradient(bux);  gF = sqrt(d1.^2 + d2.^2 + d3.^2);
out.neck_cells = sum(gB(:) > 1e-3*max(gB(:)));
out.wall_cells = sum(gF(:) > 1e-3*max(gF(:)));

%EXTRA_OUT%

printf('@@@JSON_START@@@\n%s\n@@@JSON_END@@@\n', jsonencode(out));

function y = vec(A)
    y = A(:);
end
"""


def _run_octave(script: str, image: str, timeout: int) -> dict:
    """Run an Octave script in the WF image; parse the delimited JSON payload."""
    with tempfile.TemporaryDirectory() as td:
        workdir = Path(td)
        (workdir / "run.m").write_text(script)
        proc = subprocess.run(
            [
                "docker", "run", "--rm",
                "-v", f"{workdir}:/work", "-w", "/work",
                image, "octave", "--no-gui", "run.m",
            ],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    stdout = proc.stdout
    if "@@@JSON_START@@@" not in stdout:
        raise RuntimeError(
            "Warp Factory run produced no JSON payload.\n"
            f"return code: {proc.returncode}\n"
            f"stdout:\n{stdout}\nstderr:\n{proc.stderr}"
        )
    blob = stdout.split("@@@JSON_START@@@", 1)[1].split("@@@JSON_END@@@", 1)[0].strip()
    return json.loads(blob)


def _package_result(metric_family: str, params: dict, raw: dict) -> dict:
    """Shape the raw Octave JSON into the public result dict."""

    def _satisfied(mn: float, scale: float) -> bool:
        return mn >= -_EC_NOISE_REL * abs(scale)

    ec_scale = max(abs(raw[k]) for k in ("nec_min", "wec_min", "sec_min", "dec_min"))
    return {
        "family": metric_family,
        "params": params,
        "status": "ok",
        "grid": {"Ns": raw["Ns"], "Nt": raw.get("Nt", 1),
                 "gridScale": raw["gridScale"]},
        "energy_density": {
            "min": raw["t00_min"],
            "max": raw["t00_max"],
            "total": raw["total_energy"],
            "negative": raw["neg_energy"],
        },
        "energy_conditions": {
            "nec_min": raw["nec_min"],
            "wec_min": raw["wec_min"],
            "sec_min": raw["sec_min"],
            "dec_min": raw["dec_min"],
        },
        "nec": _satisfied(raw["nec_min"], ec_scale),
        "wec": _satisfied(raw["wec_min"], ec_scale),
        "sec": _satisfied(raw["sec_min"], ec_scale),
        "dec": _satisfied(raw["dec_min"], ec_scale),
        "total_energy": raw["total_energy"],
        "min_cell_radius": raw["min_cell_radius"],
        "t00_half_cells": raw.get("t00_half_cells", 0),
        "transport": {
            "cells": raw["transport_cells"],
            "volume": raw["transport_volume"],   # m^3 of co-moving interior
        },
    }


def evaluate_custom_metric(
    family_name: str,
    metric_code: str,
    params: dict,
    image: str = OCTAVE_IMAGE,
    timeout: int = 900,
) -> dict:
    """Run Warp Factory on a CUSTOM metric family (ignition/metrics/families.py).

    Args:
        family_name: label recorded in the result (no Octave dispatch on it).
        metric_code: Octave code that, given the driver preamble variables
            (``Ns, gs, v, gridSize, wc, gsc``) and the emitted parameter
            variables, leaves a WF-compatible ``metric`` struct in scope.
        params: grid keys ``Ns``, ``gridScale``, ``v`` plus the family's
            physical parameters (floats; emitted as Octave variables).
        image / timeout: as in :func:`evaluate_metric`.

    Returns:
        Same result shape as :func:`evaluate_metric` (no ``analytic`` block).
    """
    grid_keys = {"Ns", "gridScale", "v", "Nt", "offX", "offY", "offZ"}
    defs = []
    for name, value in params.items():
        if name in grid_keys:
            continue
        if not name.isidentifier():
            raise ValueError(f"invalid Octave parameter name: {name!r}")
        defs.append(f"{name} = {float(value)!r};")

    script = (
        _CUSTOM_TEMPLATE
        .replace("%NS%", str(int(params["Ns"])))
        .replace("%NT%", str(_valid_nt(params)))
        .replace("%GRIDSCALE%", repr(float(params["gridScale"])))
        .replace("%V%", repr(float(params["v"])))
        .replace("%OFFX%", repr(float(params.get("offX", 0.0))))
        .replace("%OFFY%", repr(float(params.get("offY", 0.0))))
        .replace("%OFFZ%", repr(float(params.get("offZ", 0.0))))
        .replace("%FAMILY%", family_name)
        .replace("%PARAM_DEFS%", "\n".join(defs))
        .replace("%METRIC_CODE%", metric_code)
    )
    raw = _run_octave(script, image, timeout)
    return _package_result(family_name, params, raw)


def _package_result_s1(family_name: str, params: dict, raw: dict) -> dict:
    """Package an S1-template result: legacy shape + the S1 output blocks."""
    result = _package_result(family_name, params, raw)
    result["proper_energy"] = {
        "negative": raw["neg_energy_proper"],   # J, sqrt(gamma)-weighted
        "positive": raw["pos_energy_proper"],
        "total": raw["total_energy_proper"],
    }
    result["payload"] = {
        "cells": raw["payload_cells"],                    # coordinate cells
        "volume_proper": raw["payload_volume_proper"],    # proper m^3
    }
    result["faces"] = {
        "shift_max": raw["face_shift_max"],   # max |beta_i|/v on the 6 faces
        "gamma_dev": raw["face_gamma_dev"],   # max |g_ij - delta_ij| on faces
    }
    result["support"] = {
        "neck_cells": raw["neck_cells"],
        "wall_cells": raw["wall_cells"],
    }
    return result


def evaluate_custom_metric_s1(
    family_name: str,
    metric_code: str,
    params: dict,
    image: str = OCTAVE_IMAGE,
    timeout: int = 900,
    extra_out: str = "",
) -> dict:
    """Run Warp Factory on an S1-template family (docs/s1-vdb-design.md).

    Same contract as :func:`evaluate_custom_metric` plus the S1 outputs
    (``proper_energy``, ``payload``, ``faces``, ``support``). ``extra_out``
    is optional Octave code appended after the standard outputs (family/test
    diagnostics — e.g. the B-sector closed-form comparison); it may add
    fields to ``out`` and sees ``T00``, ``r``, ``gs`` and the parameter
    variables in scope.
    """
    grid_keys = {"Ns", "gridScale", "v", "Nt", "offX", "offY", "offZ"}
    defs = []
    for name, value in params.items():
        if name in grid_keys:
            continue
        if not name.isidentifier():
            raise ValueError(f"invalid Octave parameter name: {name!r}")
        defs.append(f"{name} = {float(value)!r};")

    script = (
        _S1_TEMPLATE
        .replace("%NS%", str(int(params["Ns"])))
        .replace("%NT%", str(_valid_nt(params)))
        .replace("%GRIDSCALE%", repr(float(params["gridScale"])))
        .replace("%V%", repr(float(params["v"])))
        .replace("%OFFX%", repr(float(params.get("offX", 0.0))))
        .replace("%OFFY%", repr(float(params.get("offY", 0.0))))
        .replace("%OFFZ%", repr(float(params.get("offZ", 0.0))))
        .replace("%FAMILY%", family_name)
        .replace("%PARAM_DEFS%", "\n".join(defs))
        .replace("%METRIC_CODE%", metric_code)
        .replace("%EXTRA_OUT%", extra_out)
    )
    raw = _run_octave(script, image, timeout)
    result = _package_result_s1(family_name, params, raw)
    if extra_out:
        result["raw"] = raw   # expose extra_out fields to the caller
    return result


def _valid_nt(params: dict) -> int:
    """Validated time-slice count: 1 (static) or odd >= 5 (live derivatives).

    WF's stencil needs >= 5 samples for a live derivative, and only the central
    slice is physical (edges copy interior derivatives), so Nt must be odd.
    """
    nt = int(params.get("Nt", 1))
    if nt != 1 and (nt < 5 or nt % 2 == 0):
        raise ValueError(f"Nt must be 1 (static) or an odd value >= 5, got {nt}")
    return nt


def _render_script(metric_family: str, params: dict) -> str:
    """Substitute params into the Octave template. Fails on missing keys."""
    tokens = {
        "%FAMILY%": metric_family,
        "%NS%": params["Ns"],
        "%NT%": _valid_nt(params),
        "%GRIDSCALE%": params["gridScale"],
        "%V%": params["v"],
        "%OFFX%": float(params.get("offX", 0.0)),
        "%OFFY%": float(params.get("offY", 0.0)),
        "%OFFZ%": float(params.get("offZ", 0.0)),
    }
    if metric_family == "alcubierre":
        tokens["%R%"] = params["R"]
        tokens["%SIGMA%"] = params["sigma"]
        tokens["%SCALE%"] = 0  # unused
    elif metric_family == "lentz":
        tokens["%SCALE%"] = params["scale"]
        tokens["%R%"] = 0  # unused
        tokens["%SIGMA%"] = 0  # unused
    else:
        raise ValueError(f"unsupported metric family: {metric_family!r}")

    script = _OCTAVE_TEMPLATE
    for tok, val in tokens.items():
        script = script.replace(tok, repr(float(val)) if isinstance(val, float) else str(val))
    return script


def evaluate_metric(
    metric_family: str,
    params: dict,
    image: str = OCTAVE_IMAGE,
    timeout: int = 900,
) -> dict:
    """Run Warp Factory on a warp-drive metric; return energy-condition results.

    Args:
        metric_family: ``"alcubierre"`` or ``"lentz"``.
        params: metric + grid parameters. Required keys:
            ``Ns`` (int, points per spatial axis), ``gridScale`` (float, metres
            per step), ``v`` (float, speed in units of c). Alcubierre also needs
            ``R`` (bubble radius, m) and ``sigma`` (wall thickness, 1/m); Lentz
            needs ``scale`` (soliton template size).
        image: Docker image tag holding Warp Factory + the Octave shim layer.
        timeout: subprocess timeout in seconds.

    Returns:
        dict with keys ``family``, ``params``, ``status`` and, on success,
        ``energy_density`` (min/max/total/negative, J/m^3 & J), the four
        energy-condition min-values, boolean ``nec``/``wec``/``sec``/``dec``
        (True = satisfied), ``total_energy`` (J), ``min_cell_radius`` (m) and,
        for Alcubierre, an ``analytic`` sub-dict (closed-form min + L2 rel error).
    """
    script = _render_script(metric_family, params)
    raw = _run_octave(script, image, timeout)
    result = _package_result(metric_family, params, raw)
    if metric_family == "alcubierre":
        result["analytic"] = {
            "analytic_min": raw["analytic_min"],
            "l2_relerr": raw["l2_relerr"],
            "R": raw["R"],
            "n_compare": raw["n_compare"],
        }
    return result
