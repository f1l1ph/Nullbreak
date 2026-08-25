"""Parameterized warp-metric families for the T2 search (Phase 3).

Each :class:`MetricFamily` bundles a name, a bounded parameter space for
CMA-ES, a reference grid, and an Octave snippet that constructs a Warp
Factory-compatible ``metric`` struct. The snippet runs inside the driver's
custom template (:data:`ignition.driver._CUSTOM_TEMPLATE`), which provides
``Ns, gs, v, gridSize, wc, gsc`` plus one Octave variable per family parameter,
and expects ``metric`` in scope afterwards.

Families are registered in :data:`FAMILIES`; physics definitions live at the
bottom of this module. Each family documents its regression anchor — the
parameter point where it must reproduce a stock Warp Factory metric — which the
tests verify against the real container.
"""

from dataclasses import dataclass, field

from ignition.driver import evaluate_custom_metric, evaluate_custom_metric_s1

# Shared reference grid for all Phase-3 families: the S3 common-grid box, so
# search results and S3 comparisons live on the same footing. v is FIXED
# (subluminal transport spec; the optimizer must not win by not warping).
DEFAULT_REFERENCE = {"Ns": 25, "domain": 30.0, "v": 0.1}


@dataclass(frozen=True)
class MetricFamily:
    """A parameterized metric family evaluable by Warp Factory."""

    name: str
    bounds: dict          # ordered {param: (lo, hi)}
    code: str             # Octave snippet; leaves `metric` in scope
    doc: str              # one-paragraph physics description
    anchor: str = ""      # regression anchor (documented, tested)
    reference: dict = field(default_factory=lambda: dict(DEFAULT_REFERENCE))
    # True if the snippet fills ALL time slices (loops t=1:gridSize(1) with the
    # moving-bubble displacement); families that hardcode slice 1 must refuse
    # Nt>1 or the extra slices are silently Minkowski (wrong physics).
    time_dependent: bool = False
    # Driver template: "legacy" (byte-identical validated path) or "s1"
    # (Stage-1 template with proper-volume energies, contravariant payload,
    # face gates and support counts — required by the `demand` objective).
    template: str = "legacy"

    @property
    def param_names(self) -> tuple:
        return tuple(self.bounds)

    def to_physical(self, x) -> dict:
        """Map normalized coords x in [0,1]^n to physical parameters."""
        if len(x) != len(self.param_names):
            raise ValueError(
                f"{self.name}: expected {len(self.param_names)} coords, got {len(x)}"
            )
        out = {}
        for xi, name in zip(x, self.param_names):
            lo, hi = self.bounds[name]
            out[name] = lo + float(xi) * (hi - lo)
        return out

    def validate(self, params: dict) -> None:
        missing = [p for p in self.param_names if p not in params]
        if missing:
            raise ValueError(f"{self.name}: missing params {missing}")
        if int(params.get("Nt", 1)) > 1 and not self.time_dependent:
            raise ValueError(
                f"{self.name} does not support time-dependent solves "
                "(its snippet only fills time slice 1)")


def evaluate_family(family: MetricFamily, params: dict,
                    evaluate_custom=None) -> dict:
    """Evaluate one family member; params = grid keys + physical parameters.

    The evaluator follows ``family.template`` unless one is injected
    (tests / stubs): "legacy" -> evaluate_custom_metric (byte-identical
    validated path), "s1" -> evaluate_custom_metric_s1.
    """
    family.validate(params)
    if evaluate_custom is None:
        evaluate_custom = (evaluate_custom_metric_s1 if family.template == "s1"
                           else evaluate_custom_metric)
    return evaluate_custom(family.name, family.code, params)


FAMILIES: dict = {}


def register(family: MetricFamily) -> MetricFamily:
    if family.name in FAMILIES:
        raise ValueError(f"duplicate family name: {family.name}")
    FAMILIES[family.name] = family
    return family


# =============================================================================
# Family (a) — Generalized Alcubierre: flat-top wall + front-back asymmetry.
#
# Standard Alcubierre shift beta^x = -v f, spatial-flat, but the single tanh
# wall is replaced by the average of two tanh steps at r = Rdir -+ w (a flat-top
# plateau splitting the (f')^2 energy shell into two gentler shells) with a
# smooth directional radius Rdir = R + asym*(x/r). Reduces to stock Alcubierre
# at w=0, asym=0 (container-verified: NEC_min matches metricGet_Alcubierre to
# 0.5%; residual is the sigma*R large-argument wall-normalization difference).
# Landscape (Ns=21, v=0.1): w sweep -2.87e40 -> -1.73e40 -> -2.73e40 (interior
# optimum near w~2); asym enters through |asym| only (weak knob).
# =============================================================================
GEN_ALCUBIERRE = register(MetricFamily(
    name="gen_alcubierre",
    bounds={
        "R_a": (3.0, 10.0),      # bubble radius, m
        "sig_a": (0.3, 1.0),     # wall sharpness, 1/m (full width ~4/sigma)
        "w_a": (0.0, 4.0),       # flat-top half-width, m
        "asym_a": (-3.0, 3.0),   # front-back radius offset, m
    },
    doc=("Alcubierre shift with flat-top wall (width 2w) and front-back "
         "asymmetry; reduces to stock Alcubierre at w=0, asym=0. Trades wall "
         "geometry against peak exotic density; still violates NEC/WEC."),
    anchor="w_a=0, asym_a=0 -> stock metricGet_Alcubierre(R,sigma) to ~0.5%",
    time_dependent=True,
    code=r"""
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3); z=k*gsc(4)-wc(4);
   for t=1:gridSize(1)
    xp=(x-(t*gsc(1)-wc(1))*v*c);
    r=sqrt(xp^2+y^2+z^2); rr=max(r,1e-9);
    Rdir=R_a+asym_a*(xp/rr);
    f=0.25*((1-tanh(sig_a*(r-Rdir+w_a)))+(1-tanh(sig_a*(r-Rdir-w_a))));
    beta{1}(t,i,j,k)=-v*f;
   end
  end
 end
end
metric=struct(); metric.type="metric"; metric.name="GenAlcubierre";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
""",
))

# =============================================================================
# Family (b) — Bobrick-Martire-CLASS shell (self-implemented).
#
# Smooth positive-mass shell (enclosed mass a tanh ramp 0 -> Mshell across
# [R1, R1+Rthick]) curving space via gamma_ij = delta_ij + (B-1) n_i n_j with
# B = 1/(1 - 2GM(r)/rc^2), Schwarzschild lapse alpha = sqrt(1 - 2GM/rc^2),
# plus a warp shift beta^x = -v*shiftP(r) transitioning through the shell.
# Exterior = exact Schwarzschild; interior = flat; fully smooth, Octave-native.
#
# HONEST CAVEAT: WF's native WarpShell is MATLAB-only under this image (calls
# toolbox smooth(); confirmed failure), so this is a BM-class GEOMETRY without
# the TOV pressure/EOS Bobrick-Martire use to argue reduced exotic matter.
# Container-measured: adding shell mass makes NEC WORSE here (monotonic in M),
# so this family does NOT reproduce the BM positive-energy claim — it maps a
# physically-parameterized shell+shift trade space. Mshell=0 = pure spherical
# shift limit (v^2 scaling of T00 verified exactly: ratio 4.00 at v 0.1->0.2).
# =============================================================================
WARP_SHELL = register(MetricFamily(
    name="warp_shell",
    bounds={
        "R1_b": (2.0, 7.0),        # inner shell radius, m
        "Rthick_b": (2.0, 6.0),    # shell thickness, m (R2 = R1 + Rthick)
        "Mshell_b": (0.0, 2e27),   # shell mass, kg (0 = pure shift)
        "sigS_b": (0.3, 1.5),      # shell/shift edge sharpness, 1/m
    },
    doc=("BM-class shell: positive-mass tanh shell (Schwarzschild exterior, "
         "flat interior) + warp shift through the shell. No TOV pressure -> "
         "does NOT reproduce the Bobrick-Martire low-energy claim; maps the "
         "shell+shift geometry trade space. Violation localizes at the shell."),
    anchor="Mshell_b=0 -> pure spherical-shift limit; T00 ~ v^2 verified (4.00)",
    code=r"""
Gc=6.67430e-11; cc=299792458; R2_b=R1_b+Rthick_b; mid_b=(R1_b+R2_b)/2;
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3); z=k*gsc(4)-wc(4);
   r=sqrt(x^2+y^2+z^2); rr=max(r,1e-6);
   Mr=Mshell_b*0.5*(1+tanh(sigS_b*(r-mid_b)));
   rsf=min(2*Gc*Mr/(rr*cc^2),0.9);
   B=1/(1-rsf); al=sqrt(1-rsf);
   shiftP=0.5*(1-tanh(sigS_b*(r-mid_b)));
   nx=x/rr; ny=y/rr; nz=z/rr;
   alpha(1,i,j,k)=al;
   gamma{1,1}(1,i,j,k)=1+(B-1)*nx*nx; gamma{2,2}(1,i,j,k)=1+(B-1)*ny*ny; gamma{3,3}(1,i,j,k)=1+(B-1)*nz*nz;
   gamma{1,2}(1,i,j,k)=(B-1)*nx*ny; gamma{2,1}(1,i,j,k)=gamma{1,2}(1,i,j,k);
   gamma{1,3}(1,i,j,k)=(B-1)*nx*nz; gamma{3,1}(1,i,j,k)=gamma{1,3}(1,i,j,k);
   gamma{2,3}(1,i,j,k)=(B-1)*ny*nz; gamma{3,2}(1,i,j,k)=gamma{2,3}(1,i,j,k);
   beta{1}(1,i,j,k)=-v*shiftP;
  end
 end
end
metric=struct(); metric.type="metric"; metric.name="BMShell";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
""",
))

# =============================================================================
# Family (b2) — NATIVE Warp Factory WarpShell (TOV-backed Bobrick-Martire).
#
# Wraps WF's own metricGet_WarpShellComoving (Helmerich/Fuchs et al., the
# Applied Physics implementation behind the CQG paper): constant-density shell
# rho on [R1,R2], TOV pressure profile, numerically-solved lapse, smoothed
# radial profiles (10 smooth() calls on 1e5-sample vectors — enabled under
# Octave by our smooth.m shim, a faithful MATLAB moving-average), plus a
# compact-sigmoid warp shift through the shell (doWarp=1, vWarp=v).
#
# THE physics contrast with our no-TOV `warp_shell` family: container-measured
# NEC_min vs shell mass is MONOTONICALLY IMPROVING here (-1.56e41 at 1e25 kg
# -> -8.3e40 at 2e27 kg, Ns=17 box 30 v=0.1) — the TOV pressure structure is
# exactly what the Bobrick-Martire reduced-exotic-matter argument needs, and
# our approximation showed the opposite trend without it. Fixed internals:
# Rbuff=0.2 m, sigma=0.5 (shift sigmoid sharpness).
# =============================================================================
WARP_SHELL_TOV = register(MetricFamily(
    name="warp_shell_tov",
    bounds={
        "Mshell_t": (1e25, 2e27),   # shell mass, kg (TOV: more mass = LESS violation)
        "R1_t": (2.0, 7.0),         # inner shell radius, m
        "Rthick_t": (2.0, 6.0),     # shell thickness, m (R2 = R1 + Rthick)
        "smoothF_t": (50.0, 1500.0),  # profile smoothing span (1e5-sample profiles)
    },
    doc=("Native WF WarpShell (comoving): constant-density shell + TOV "
         "pressure + numeric lapse + warp shift. The real Bobrick-Martire "
         "test: mass monotonically REDUCES the NEC violation (opposite of "
         "the no-TOV warp_shell family). Still violates NEC/WEC at v=0.1."),
    anchor="NEC vs Mshell monotone improving (TOV mechanism); cf. warp_shell",
    code=r"""
metric = metricGet_WarpShellComoving(gridSize, wc, Mshell_t, R1_t, ...
    R1_t + Rthick_t, 0.2, 0.5, smoothF_t, v, 1, gsc);
""",
))

# =============================================================================
# Family (d) — Bobrick-Martire modified interior time rate (Task F).
#
# BM 2021 (Class. Quantum Grav. 38, 105009 — NOT Phys Rev D; citation
# corrected) propose subluminal positive-energy warp shells, with a modified
# interior time rate among the claimed energy-reducing ingredients. This
# family isolates that knob: standard Alcubierre shift g01 = -v f plus a free
# interior lapse alpha = (1-f) + f/A (A>1 = slowed interior clocks, the BM
# direction). Reduces BIT-IDENTICALLY to stock metricGet_Alcubierre at A=1
# (max tensor diff 0.0 — reuses WF's own shapeFunction_Alcubierre).
#
# CONTAINER-MEASURED VERDICT (F3-honest): the isolated lapse modification
# STRICTLY WORSENS the violation — NEC_min is convex in A with its global
# minimum exactly at A=1 (Ns=17: A=0.25 -> -3.2e41, A=1 -> -2.8e40,
# A=4 -> -1.5e41; confirmed at Ns=21). The BM low-energy mechanism therefore
# requires the self-consistent TOV mass/pressure structure (warp_shell_tov),
# not the time-rate trick alone. Under the utility objective this family is
# expected to collapse to A~1 (stock Alcubierre): it is a hypothesis test
# that falsifies the isolated-lapse claim, not a champion candidate.
#
# NOTE: WF's native Metrics/ModifiedTime/metricGet_ModifiedTime.m is buggy
# against the 4-vector grid convention (gridScaling(1/2/3) for x/y/z, an
# undefined gridScale in the time loop, a tensor{2,1} index typo), so the
# intended physics is reproduced directly via threePlusOneBuilder instead.
# Lab-frame variant deliberately (comoving would zero the transport test).
# =============================================================================
MODIFIED_TIME = register(MetricFamily(
    name="modified_time",
    bounds={
        "R_mt": (3.0, 10.0),     # bubble radius, m
        "sig_mt": (0.3, 1.0),    # wall sharpness, 1/m
        "A_mt": (0.5, 4.0),      # interior lapse mod (alpha_int = 1/A); 1 = stock
    },
    doc=("Alcubierre + free interior time-rate knob (BM 2021 isolated-lapse "
         "hypothesis). Measured: lapse mod strictly worsens NEC (convex, "
         "min at A=1); falsifies the isolated-lapse energy-reduction claim."),
    anchor="A_mt=1 -> stock metricGet_Alcubierre BIT-IDENTICAL (tensor diff 0.0)",
    time_dependent=True,
    code=r"""
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3); z=k*gsc(4)-wc(4);
   for t=1:gridSize(1)
    xp=(x-(t*gsc(1)-wc(1))*v*c);
    r=sqrt(xp^2+y^2+z^2);
    fs=shapeFunction_Alcubierre(r,R_mt,sig_mt);
    beta{1}(t,i,j,k)=-v*fs;
    alpha(t,i,j,k)=(1-fs)+fs/A_mt;
   end
  end
 end
end
metric=struct(); metric.type="metric"; metric.name="ModifiedTime";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
""",
))

# =============================================================================
# Family (e) — Natário 2002 zero-expansion warp (Task G).
#
# Natário (Class. Quantum Grav. 19, 1157 (2002), gr-qc/0110086): the warp
# drive as a DIVERGENCE-FREE shift field X on flat slices (alpha=1,
# gamma=delta), so the Eulerian expansion theta = div X vanishes identically —
# rebutting the "contract front / expand rear" picture. The EC violation does
# not vanish: it is carried by SHEAR instead (container-measured: Natario
# max|shear^2| 1.4e-3 vs Alcubierre 5.8e-4 interior, while max|theta| falls
# 7.7e-3 -> 3.4e-3 with Ns 17->21 vs Alcubierre's resolution-stable 4.0e-2).
# First solenoidal-shift family in the registry; every other family has
# nonzero expansion lobes.
#
# Spherical form X^r = 2 v f cos(th), X^th = -v(2f + r f') sin(th) with
# f: 1/2 (interior, uniform co-motion X = v x_hat -> g01 = -v, transport
# criterion satisfied; LAB frame deliberately — the comoving variant would
# register zero transport) -> 0 (exterior, Minkowski to 6e-9 at the box
# boundary). div X = 0 exactly for ANY f(r) (verified analytically and by
# central-difference div X on the grid). Origin regularized (rr = max(r,1e-9);
# all 1/r terms carry vanishing numerators).
#
# F3: still violates NEC/WEC everywhere (NEC_min ~ -8.4e40 at defaults, same
# order as Alcubierre at v=0.1) — zero expansion is a kinematic statement,
# not an energy reduction. Compact co-moving core (solenoidal field diverts
# shift tangentially near the wall) => expect a worse utility score at equal
# R than Alcubierre-types; that is physics, not a bug.
# =============================================================================
NATARIO = register(MetricFamily(
    name="natario",
    bounds={
        "R_n": (3.0, 10.0),    # bubble radius, m (keep R + 3/sigma <~ 14)
        "sig_n": (0.3, 1.0),   # wall sharpness, 1/m
    },
    doc=("Natario 2002 zero-expansion warp: divergence-free shift, violation "
         "carried by shear not expansion. Kinematic counterpoint to the "
         "Alcubierre family; still violates NEC/WEC everywhere."),
    anchor=("solenoidal: max|expansion| << stock Alcubierre at matched grid "
            "AND decreasing with Ns (continuum theta = 0); f=1/2 core -> "
            "uniform co-motion g01 = -v"),
    time_dependent=True,
    code=r"""
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3); z=k*gsc(4)-wc(4);
   rho2=y^2+z^2;
   for t=1:gridSize(1)
    xp=x-(t*gsc(1)-wc(1))*v*c;
    r=sqrt(xp^2+rho2); rr=max(r,1e-9);
    f =0.25*(1-tanh(sig_n*(r-R_n)));
    fp=-0.25*sig_n*(sech(sig_n*(r-R_n)))^2;
    Xx=v*(2*f+fp*rho2/rr); Xy=-v*fp*xp*y/rr; Xz=-v*fp*xp*z/rr;
    beta{1}(t,i,j,k)=-Xx; beta{2}(t,i,j,k)=-Xy; beta{3}(t,i,j,k)=-Xz;
   end
  end
 end
end
metric=struct(); metric.type="metric"; metric.name="Natario";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
""",
))

# =============================================================================
# Family (b3) — Polytropic-EOS TOV warp shell (Phase 7; the D3 follow-up).
#
# P = K rho^Gamma solved self-consistently on [R1, R2] (relativistic TOV,
# P(R2)=0, enclosed mass matched to 6 digits), replacing WF's constant-density
# + TOVconstDensity source; downstream metric assembly byte-identical to
# metricGet_WarpShellComoving (builder: docker/warpfactory-octave/shims/
# metricGet_PolyWarpShell.m, baked into the image).
#
# THE RESULT (physicist, container-validated, 2 compactness points, 2 res):
# **the D3 floor is EOS-MOBILE** — a causal polytrope at Gamma~1.7 lowers the
# peak-NEC floor 38-42% below constant density AND lowers total negative
# energy 43% simultaneously (no peak-vs-total trade). The optimum is
# resolution-stable (+0.1% Ns 21->25) while the const-density baseline drifts
# +6.5%. D3's "saturation" was a property of the acausal Gamma->inf
# idealization. Gamma < 1.5 at high compactness is FD-limited (cliff, +11%
# res drift) -> lower bound 1.5. Causality caps stiffness (~Gamma 8 at
# rsf 0.8) -> upper bound 6. Boundary-clean by construction (shift == 0 at
# faces; the domain-clipping falsifier cannot fire). F3: still violates
# NEC/WEC everywhere; this LOWERS the exotic requirement, not eliminates it.
# Next levers (documented): pressure anisotropy; joint EOS+shift search.
# =============================================================================
WARP_SHELL_POLY = register(MetricFamily(
    name="warp_shell_poly",
    bounds={
        "Mshell_p": (1e26, 3.6e27),   # kg (rsf ~ 0.03..0.9 at R1=6)
        "R1_p": (3.0, 8.0),           # inner radius, m
        "Rthick_p": (3.0, 7.0),       # thickness, m
        "Gamma_p": (1.5, 6.0),        # polytropic exponent (EOS knob)
    },
    doc=("Polytropic-EOS TOV warp shell; Gamma->inf recovers the D3 "
         "constant-density family. Measured: EOS softening moves the "
         "peak-NEC floor down 38-42% at Gamma~1.7. Still violates NEC/WEC."),
    anchor="Gamma=8 (stiffest causal) -> native const-density D3 point to 4.1%",
    code=r"""
metric = metricGet_PolyWarpShell(gridSize, wc, Mshell_p, R1_p, ...
    R1_p + Rthick_p, 0.2, 0.5, 500, v, gsc, Gamma_p, 400);
""",
))

# =============================================================================
# Family (b4) — Pressure-ANISOTROPIC polytropic TOV warp shell (Task W).
#
# metricGet_PolyWarpShell + Bowers-Liang-style proportional anisotropy
# P_t = P_r*(1 + lambda): the radial TOV equation gains the conservation-law
# term +2*lambda*P_r/r (SI units, matching the poly shim). dM/dr and the lapse
# equation depend only on M and the RADIAL pressure, so the downstream metric
# assembly is byte-identical to the poly builder; the Einstein tensor of the
# resulting metric carries the tangential stress self-consistently. Builder:
# docker/warpfactory-octave/shims/metricGet_AnisoWarpShell.m (baked into the
# image next to the poly shim).
#
# lambda = 0 is BIT-IDENTICAL to metricGet_PolyWarpShell (container-verified
# at Gamma=1.7, R1=6, Rthick=5, M=2e27: max tensor dev 0.0 — the anisotropy
# term is exactly zero, not approximately). lambda > 0 (P_t > P_r) lets the
# tangential stress carry part of the hydrostatic support, LOWERING the
# required radial pressure — the classic anisotropic-star compactness lever
# (Bowers & Liang 1974).
#
# 6th parameter choice (documented per task): warp_shell_poly fixes
# smoothFactor=500 and sigma=0.5 internally; smoothFactor is carried here as
# the 6th CMA-ES knob (same bounds as warp_shell_tov's smoothF_t) since the
# profile smoothing directly trades against the FD spike at the shell edges.
# Source-fluid EC diagnostics (diag.max_Pt_over_rhoc2 > 1 = the FLUID itself
# violates DEC) are reported by the builder; F3: metric-level NEC/WEC remain
# violated everywhere at v=0.1 — anisotropy moves the floor, nothing more.
# =============================================================================
WARP_SHELL_ANISO = register(MetricFamily(
    name="warp_shell_aniso",
    bounds={
        "Mshell_an": (1e26, 3.6e27),   # kg (rsf ~ 0.03..0.9 at R1=6)
        "R1_an": (3.0, 8.0),           # inner radius, m
        "Rthick_an": (3.0, 7.0),       # thickness, m
        "Gamma_an": (1.5, 6.0),        # polytropic exponent (EOS knob)
        "lambda_an": (0.0, 5.0),       # anisotropy: P_t = P_r*(1+lambda)
        "smoothF_an": (50.0, 1500.0),  # profile smoothing span (poly fixes 500)
    },
    doc=("Pressure-anisotropic polytropic TOV warp shell (Bowers-Liang-style "
         "P_t = P_r*(1+lambda)); lambda=0 recovers warp_shell_poly exactly. "
         "Tangential stress shares the hydrostatic load, reducing the radial "
         "pressure the TOV solve needs. Still violates NEC/WEC."),
    anchor=("lambda_an=0, smoothF_an=500 -> metricGet_PolyWarpShell "
            "BIT-IDENTICAL (max tensor dev 0.0, container-verified)"),
    code=r"""
metric = metricGet_AnisoWarpShell(gridSize, wc, Mshell_an, R1_an, ...
    R1_an + Rthick_an, 0.2, 0.5, smoothF_an, v, gsc, Gamma_an, lambda_an, 400);
""",
))

# =============================================================================
# Family (c) — Parameterized Lentz with template smoothing.
#
# Lentz's piecewise-constant shift template (getWarpFactorByRegion regions)
# rebuilt on the grid, then Gaussian-smoothed via convn with width s (metres)
# before metric assembly, plus template scale and a y-aspect stretch. At s=0
# this is BIT-IDENTICAL to stock metricGet_Lentz (container-verified: NEC_min
# -1.567005e41 both, 0.000%). Headline landscape (Ns=21): smoothing cuts the
# NEC violation >13x monotonically (s=0 -> 2: -1.57e41 -> -1.17e40),
# confirming R3's finding that the violation is FD-spike-dominated at the
# template edges. NOTE: part of that gain suppresses a grid artifact, not
# necessarily better continuum physics — judge on the S3 common grid only.
# =============================================================================
LENTZ_SMOOTHED = register(MetricFamily(
    name="lentz_smoothed",
    bounds={
        "scaleL_c": (2.5, 5.0),    # template size, m (extent ~3*scale)
        "smoothS_c": (0.0, 2.5),   # Gaussian smoothing sigma, m (0 = stock)
        "ar_c": (0.6, 1.8),        # y-axis aspect stretch
    },
    doc=("Lentz soliton template with Gaussian shift-field smoothing and "
         "aspect stretch; s=0 is bit-identical to stock metricGet_Lentz. "
         "Asks directly: does smoothing the template discontinuities reduce "
         "the (FD-spike-dominated) violation? Yes, >13x at Ns=21."),
    anchor="smoothS_c=0, ar_c=1 -> stock metricGet_Lentz(scale) bit-identical",
    time_dependent=True,
    code=r"""
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
BX=zeros(gridSize); BY=zeros(gridSize);
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3);
   for t=1:gridSize(1)
    xp=x-(t*gsc(1)-wc(1))*v*c;
    xr=xp; yr=abs(y/ar_c); s=scaleL_c; wfx=0; wfy=0;
    if (xr>=s && xr<=2*s) && (xr-s>=yr), wfx=-2; wfy=0;
    elseif (xr>s && xr<=2*s) && (xr-s<=yr) && (-yr+3*s>=xr), wfx=-1; wfy=1;
    elseif (xr>0 && xr<=s) && (xr+s>yr) && (-yr+s<xr), wfx=0; wfy=1;
    elseif (xr>0 && xr<=s) && (xr+s<=yr) && (-yr+3*s>=xr), wfx=-0.5; wfy=0.5;
    elseif (xr>-s && xr<=0) && (-xr+s<yr) && (-yr+3*s>=-xr), wfx=0.5; wfy=0.5;
    elseif (xr>-s && xr<=0) && (xr+s<=yr) && (-yr+s>=xr), wfx=1; wfy=0;
    elseif (xr>=-s && xr<=s) && (xr+s>yr), wfx=1; wfy=0;
    end
    wfy=sign(y/ar_c)*wfy;
    BX(t,i,j,k)=-wfx*v; BY(t,i,j,k)=wfy*v;
   end
  end
 end
end
if smoothS_c>0
  sc=smoothS_c/gsc(2); L=2*ceil(3*sc)+1; ax=(-(L-1)/2:(L-1)/2);
  g1=exp(-(ax.^2)/(2*sc^2)); g1=g1/sum(g1);
  K=reshape(g1,[1 L 1 1]).*reshape(g1,[1 1 L 1]).*reshape(g1,[1 1 1 L]);
  BX=convn(BX,K,'same'); BY=convn(BY,K,'same');
end
beta{1}=BX; beta{2}=BY;
metric=struct(); metric.type="metric"; metric.name="ParamLentz";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
""",
))

# =============================================================================
# Family (f) — Van Den Broeck pocket (S1-B, ADR-004; docs/s1-vdb-design.md).
#
# VdB (CQG 16, 3973 (1999)) modifies Alcubierre by one conformal factor on the
# spatial slice: gamma_ij = B^2(r) delta_ij with B = 1+amp inside a pocket of
# coordinate radius Rp = Rp_frac*R_v, -> 1 across a neck of thickness ~4/sigp_v,
# all nested deep inside the f = 1 warp interior. Interior proper volume is
# (1+amp)^3 x coordinate volume: a large proper payload bay behind a small
# exterior surface, so the warp wall only encloses the neck. Lapse = 1 exactly
# (B^2 v^2 f^2 terms cancel), preserving the driver's Eulerian-T00 convention.
#
# THE trap (design doc §1.2): WF's threePlusOneBuilder takes the COVARIANT
# shift, so beta{1} = gamma_xx beta^x = -B^2 v f. A naive -v*f is a silently
# different spacetime that still runs fine.
#
# Pre-registered expectation (§4.3): at metre-scale necks the neck stress
# DOMINATES what the wall saves — the demand-objective optimizer should drive
# amp_v -> 0. amp > 0 winning at metre scale is a probable aliasing exploit
# (falsifier F3) before it is a result. The 30-order VdB reduction lives at
# sub-mm necks, reached via the split-grid protocol (§4.4), not on one grid.
#
# Infeasible params (pocket+neck not nested inside f=1, or wall tail not
# closed before the box face) raise an Octave error() -> driver exception ->
# CMA PENALTY (v1 decision per design doc; upgrade to conditional-bounds
# squashing only if the early failure rate exceeds ~30%).
#
# Uses the S1 driver template: proper-volume energy integrals (the objective
# measure — coordinate volume undercounts the neck by B^3), contravariant
# payload spec, in-run face gates, neck/wall support counts.
# Reference departs from DEFAULT_REFERENCE: the two-scale geometry needs
# Ns=33 (cost ~2.3x per eval; bounds re-derived if the reference changes:
# sig bounds satisfy sig_max <= 0.8*(Ns-1)/L at dx = 0.9375 m).
#
# F3/F4 statement: this family REDUCES the total-negative-energy demand at
# best; it does not remove the NEC/WEC violation (Santiago-Schuster-Visser
# 2021 — generic warp drives violate the NEC) and every macroscopic config
# remains QI-forbidden as a semiclassical field configuration.
# =============================================================================
VDB_POCKET = register(MetricFamily(
    name="vdb_pocket",
    bounds={
        "R_v": (4.0, 10.0),        # warp bubble radius, m
        "sig_v": (0.3, 1.0),       # warp wall sharpness, 1/m (Delta ~ 4/sig)
        "amp_v": (0.0, 9.0),       # pocket amplitude; B_max = 1+amp; 0 = anchor
        "Rp_frac": (0.15, 0.55),   # pocket radius as fraction of R_v
        "sigp_v": (0.4, 0.85),     # neck sharpness, 1/m (neck ~ 4/sigp)
    },
    doc=("Van Den Broeck pocket: conformal factor B on the spatial slice "
         "puts a (1+amp)^3-times-larger proper payload bay behind a small "
         "neck nested inside an Alcubierre wall. Demand-curve family for "
         "minimum TOTAL negative energy at fixed transport spec. Still "
         "violates NEC/WEC; reduces the demand, never removes it."),
    anchor=("amp_v=0 -> stock metricGet_Alcubierre BIT-IDENTICAL (target "
            "tensor dev 0.0; WF's own shapeFunction_Alcubierre for f); "
            "v=0 closed form rho_E = -(c^4/2piG) psi^-5 lap(psi); exact "
            "lambda-scaling of totals"),
    reference={"Ns": 33, "domain": 30.0, "v": 0.1},
    time_dependent=True,
    template="s1",
    code=r"""
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
Rp = Rp_frac*R_v; L_box = (Ns-1)*gs;
if (Rp + 2/sigp_v + 2*gs) > (R_v - 2/sig_v)
  error('vdb_pocket: pocket+neck does not nest inside the f=1 interior');
end
if sig_v*(0.45*L_box - R_v) < 4
  error('vdb_pocket: outer wall tail not closed before the box face');
end
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3); z=k*gsc(4)-wc(4);
   for t=1:gridSize(1)
    xp=(x-(t*gsc(1)-wc(1))*v*c);
    r=sqrt(xp^2+y^2+z^2);
    fs=shapeFunction_Alcubierre(r,R_v,sig_v);   % WF's own f: exact anchor
    gB=0.5*(1-tanh(sigp_v*(r-Rp)));             % pocket profile 1 -> 0
    B2=(1+amp_v*gB)^2;
    gamma{1,1}(t,i,j,k)=B2; gamma{2,2}(t,i,j,k)=B2; gamma{3,3}(t,i,j,k)=B2;
    beta{1}(t,i,j,k)=-B2*v*fs;                  % COVARIANT shift (doc §1.2)
   end
  end
 end
end
metric=struct(); metric.type="metric"; metric.name="VdBPocket";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
""",
))

# =============================================================================
# Family (g) — Fell & Heisenberg 2021 irrotational superluminal soliton
# (S1-C3 scrutiny target; CQG 38, 155020 (2021); arXiv:2104.06488 v4).
#
# The claim under scrutiny: a SUPERLUMINAL soliton with positive semi-definite
# Eulerian energy density, generated by a purely irrotational shift-vector
# potential phi on FLAT slices (lapse alpha = 1, spatial gamma_ij = delta_ij,
# shift N = grad phi). Eq. (7) of the paper gives the line element
#   ds^2 = -dt^2 + (dx + (d_x phi) dt)^2 + (dy + (d_y phi) dt)^2
#                       + (dz + (d_z phi) dt)^2
# i.e. the metric struct is alpha=1, beta_i = d_i phi, gamma_ij = delta_ij.
# Eq. (11) gives the smooth C^2 potential with parameters (Pi, r, V, sigma);
# the paper's stated anchor is (1/4, 6, 10, 1) with "suitable spherically
# symmetric choices" for the free functions m(x,y,z), n(x,y,z). The paper does
# NOT specify m,n numerically; we fix the fully-determined spherical limit
# m = n = 1 (exact transcription of Eq. (11) at the stated parameters).
#
# Shift is computed from the ANALYTIC gradient of Eq. (11) (validated to ~1e-8
# against the literal transcription, CPU-only):
#   u = rho^(2 Pi),  dphi/du = -(V/2)[4 u e^{-((r+u)/sqrt(sigma))^2}
#                                  + sqrt(sigma pi)(erf((r-u)/sqrt(sigma))
#                                                   + erf((r+u)/sqrt(sigma)))],
#   du/drho = 2 Pi rho^(2 Pi - 1),   N_i = (dphi/du)(du/drho)(x_i/rho).
#
# NOTE on the shift sign / transport: the driver's transport_cells test reads
# the COVARIANT x-shift g01 <= -0.95 v. For this spherical config the shift is
# RADIAL (N points inward, phi' < 0), so g01 < 0 on the +x side and the
# superluminal shell (|N| > 1 out to rho ~ 33 at the anchor) registers
# transport. The paper's "speed" is geometric (|N| ~ 1.26-1.3 central for the
# piecewise config), not a free v knob, so v is bookkeeping only (reference
# v=1.0 = the superluminal regime).
#
# S1-C3 pre-registered expectation (see the report + test_r3_fell_heisenberg):
# the m=n=1 realization has Eulerian density rho_E = c^4/(8 pi G)(h1+h2+h3)
# taking BOTH signs (CPU-verified) and, by the integration-by-parts identity
# int[(lap phi)^2 - tr(H^2)] = 0 for smooth irrotational flat-slice shifts,
# positive-semi-definite rho_E everywhere is IMPOSSIBLE for this ansatz class
# (total Eulerian energy exactly zero). WF is expected to report NEC/WEC
# violated (matching the paper's own admission: "the WEC is violated in compact
# regions ... rho + p_i^p < 0") -> FALSIFICATION of the positive-energy claim,
# the Lentz R3 pattern. The paper's piecewise config (Eq. 10) hides the
# negative contribution in non-C^1 seams (same FD-spike mechanism as Lentz);
# documented, not registered.
#
# Firewall F3/F4: this family is a scrutiny TARGET. Its reproduction outcome
# (violation) is the honest result, never a breakthrough. No FTL claim is
# endorsed (the metric is superluminal BY CONSTRUCTION as a target to test).
# =============================================================================
FELL_HEISENBERG = register(MetricFamily(
    name="fell_heisenberg",
    bounds={
        "Pi_fh": (0.2, 0.5),      # exponent; paper anchor 1/4 (Eq. 11)
        "r_fh": (4.0, 8.0),       # length scale; paper anchor 6
        "V_fh": (5.0, 15.0),      # amplitude; paper anchor 10
        "sig_fh": (0.5, 2.0),     # gaussian weight; paper anchor 1
    },
    doc=("Fell & Heisenberg 2021 irrotational superluminal soliton "
         "(arXiv:2104.06488 Eq. 11, alpha=1, gamma=delta, shift N=grad phi, "
         "m=n=1 spherical limit). S1-C3 scrutiny target: the paper claims "
         "positive semi-definite Eulerian energy; the transcription has "
         "sign-changing rho_E and total Eulerian energy exactly zero "
         "(integral identity), so the claim cannot reproduce. Still violates "
         "NEC/WEC, matching the paper's own WEC admission."),
    anchor=("(Pi,r,V,sig)=(1/4,6,10,1) -> exact arXiv:2104.06488 Eq. (11) "
            "transcription with m=n=1; analytic gradient == literal "
            "transcription to ~1e-8 (CPU-validated); int rho_E = 0 identity"),
    # Reference grid: domain 30 / Ns 41 -> dx=0.75 m resolves the negative
    # cusp region (rho < ~1.05 at the anchor; the m=n=1 transcription has a
    # |grad phi| ~ rho^-1/2 origin cusp). The outer superluminal shell
    # (|N|>1 out to rho~33) extends past the box — boundary contamination is
    # documented in the R3 test; the interior cusp dominates the EC verdict.
    reference={"Ns": 41, "domain": 30.0, "v": 1.0},
    time_dependent=True,
    code=r"""
m_fh = 1.0; n_fh = 1.0;
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3); z=k*gsc(4)-wc(4);
   rho=sqrt(x^2+y^2+z^2);
   % Analytic gradient of Eq. (11), m=n=1. Origin cell clamped: the
   % transcription has a |grad phi| ~ rho^{-1/2} cusp at rho=0 (m=n=1 choice;
   % the paper's actual m,n are unspecified). Single cell, measure zero.
   if rho > 1e-9
     u=rho^(2*Pi_fh);
     e2=exp(-((r_fh+u/n_fh)^2)/sig_fh);
     E1=erf((r_fh-u/m_fh)/sqrt(sig_fh));
     E2=erf((r_fh+u/n_fh)/sqrt(sig_fh));
     dudr=2*Pi_fh*rho^(2*Pi_fh-1);
     grad=-(V_fh/2)*(4*u*e2+sqrt(sig_fh*pi)*(E1+E2))*dudr;
     Nx=grad*x/rho; Ny=grad*y/rho; Nz=grad*z/rho;
   else
     Nx=0; Ny=0; Nz=0;
   end
   for t=1:gridSize(1)   % static shift: fill every time slice identically
     beta{1}(t,i,j,k)=Nx; beta{2}(t,i,j,k)=Ny; beta{3}(t,i,j,k)=Nz;
   end
  end
 end
end
metric=struct(); metric.type="metric"; metric.name="FellHeisenberg";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
""",
))
