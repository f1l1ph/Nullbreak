"""S1-C3 fast tests: fell_heisenberg family (Fell & Heisenberg 2021 scrutiny).

Container-free tests only. The physics is checked with a pure-Python reference
implementation of arXiv:2104.06488 Eq. (11) (the smooth C^2 irrotational
shift-vector potential) so the metric transcription and the falsification are
validated WITHOUT any Docker/Octave run. The container (slow) test lives in
test_r3_fell_heisenberg.py.

What these tests pin (see the report for the full argument):
  * registration contract (name, bounds bracket the paper's anchor point
    (Pi,r,V,sigma) = (1/4,6,10,1), time_dependent, legacy template);
  * template dispatch via the fake-_run_octave script-capture pattern;
  * the Octave snippet contains the paper's key metric terms (erf, rho^(2*Pi),
    threePlusOneBuilder, the anchor params);
  * transcription correctness: phi(0)=0 (paper: "approaches zero as x->0"),
    spherical symmetry at m=n=1, analytic gradient == literal gradient;
  * the Eulerian energy density rho_E = c^4/(8 pi G)(h1+h2+h3) takes BOTH
    signs (robustly negative near the origin cusp, positive in the shell) —
    so the m=n=1 realization does NOT have positive semi-definite rho_E;
  * the integral identity: int dV[(lap phi)^2 - tr(H^2)] = 0 for smooth
    irrotational flat-slice shift fields -> positive-semi-definite rho_E
    everywhere is impossible for this ansatz class (CPU-provable falsification).
"""

import math

import numpy as np
import pytest

from ignition.driver import _CUSTOM_TEMPLATE  # noqa: F401 (import guard)
import ignition.driver as drv
from ignition.metrics.families import FAMILIES, evaluate_family

FH = FAMILIES["fell_heisenberg"]

# --- the paper's anchor (arXiv:2104.06488, Eq. (11), line 397) ----------------
PII, R, V, SIG = 0.25, 6.0, 10.0, 1.0
G = 6.67430e-11
C = 299792458.0
PREF = C ** 4 / (8 * math.pi * G)      # SI prefactor, kg/m^3 per (h1+h2+h3)


# ------------------------------------------------------------------------------
# pure-Python reference: the exact transcription of Eq. (11) with m = n = 1
# ------------------------------------------------------------------------------
def fh_phi(x, y, z):
    """Literal Eq. (11): phi = V/(m+n) * [ sigma*(mn e^{-((r - rho^{2Pi}/m)/sqrt(sig))^2}
    + mn e^{-((r + rho^{2Pi}/n)/sqrt(sig))^2} - (m+n) e^{-r^2/sig})
    + sqrt(sig pi)*( -(m+n) r Erf[r/sqrt(sig)]
        + n (m r - rho^{2Pi}) Erf[(r - rho^{2Pi}/m)/sqrt(sig)]
        + m (n r - rho^{2Pi}) Erf[(r + rho^{2Pi}/n)/sqrt(sig)] ) ]
    with m = n = 1."""
    rho2 = x * x + y * y + z * z
    u = rho2 ** PII
    e1 = math.exp(-((R - u) ** 2) / SIG)
    e2 = math.exp(-((R + u) ** 2) / SIG)
    e0 = math.exp(-(R * R) / SIG)
    E1 = math.erf((R - u) / math.sqrt(SIG))
    E2 = math.erf((R + u) / math.sqrt(SIG))
    E0 = math.erf(R / math.sqrt(SIG))
    gauss = SIG * (e1 + e2 - 2 * e0)
    erfp = math.sqrt(SIG * math.pi) * (-2 * R * E0 + (R - u) * (E1 + E2))
    return (V / 2.0) * (gauss + erfp)


def fh_grad_numeric(x, y, z, h=1e-6):
    """grad phi via central differences of the literal transcription."""
    gx = (fh_phi(x + h, y, z) - fh_phi(x - h, y, z)) / (2 * h)
    gy = (fh_phi(x, y + h, z) - fh_phi(x, y - h, z)) / (2 * h)
    gz = (fh_phi(x, y, z + h) - fh_phi(x, y, z - h)) / (2 * h)
    return np.array([gx, gy, gz])


def fh_dphi_du(u):
    """Analytic d phi / d u, u = rho^{2 Pi}, m = n = 1 (derived from Eq. 11)."""
    e2 = math.exp(-((R + u) ** 2) / SIG)
    E1 = math.erf((R - u) / math.sqrt(SIG))
    E2 = math.erf((R + u) / math.sqrt(SIG))
    return -(V / 2.0) * (4 * u * e2 + math.sqrt(SIG * math.pi) * (E1 + E2))


def fh_grad_analytic(x, y, z):
    """grad phi from the analytic derivative: N_i = (dphi/du)(du/drho)(x_i/rho)."""
    rho = math.sqrt(x * x + y * y + z * z)
    if rho < 1e-12:
        return np.zeros(3)
    u = rho ** (2 * PII)
    dudr = 2 * PII * rho ** (2 * PII - 1)
    g = fh_dphi_du(u) * dudr
    return g * np.array([x, y, z]) / rho


def fh_phip(rho):
    u = rho ** (2 * PII)
    return fh_dphi_du(u) * (2 * PII * rho ** (2 * PII - 1))


def fh_phipp(rho):
    u = rho ** (2 * PII)
    dudr = 2 * PII * rho ** (2 * PII - 1)
    d2udr2 = 2 * PII * (2 * PII - 1) * rho ** (2 * PII - 2)
    e1 = math.exp(-((R - u) ** 2) / SIG)
    e2 = math.exp(-((R + u) ** 2) / SIG)
    dA = -(V / 2.0) * (6 * e2 - 2 * e1 - 8 * u * (R + u) * e2 / SIG)
    return dA * dudr ** 2 + fh_dphi_du(u) * d2udr2


def fh_rhoE_spherical(rho):
    """Eulerian energy density (kg/m^3) for the spherical m=n=1 config:
    rho_E = PREF * (phip/rho)(2 phipp + phip/rho).  Fully analytic (no FD)."""
    p = fh_phip(rho) / rho
    return PREF * p * (2 * fh_phipp(rho) / rho + p)


# ------------------------------------------------------------------------------
# fast: registration + template dispatch + snippet content
# ------------------------------------------------------------------------------
def test_fh_registered_contract():
    assert FH.param_names == ("Pi_fh", "r_fh", "V_fh", "sig_fh")
    # bounds must bracket the paper's anchor point (1/4, 6, 10, 1)
    for name, anchor in (("Pi_fh", 0.25), ("r_fh", 6.0), ("V_fh", 10.0),
                         ("sig_fh", 1.0)):
        lo, hi = FH.bounds[name]
        assert lo < anchor < hi, f"{name}: anchor {anchor} outside {lo},{hi}"
    assert FH.time_dependent, "superluminal bubble: must fill all time slices"
    assert FH.template == "legacy", "no S1 payload/demand outputs needed"
    assert FH.reference["v"] <= 1.0


def test_fh_anchor_reachable_via_to_physical():
    n = len(FH.param_names)
    mid = FH.to_physical([0.5] * n)
    for name, anchor in (("Pi_fh", 0.25), ("r_fh", 6.0), ("V_fh", 10.0),
                         ("sig_fh", 1.0)):
        lo, hi = FH.bounds[name]
        assert lo < anchor < hi
    assert mid["r_fh"] == pytest.approx((4.0 + 8.0) / 2)


def test_fh_dispatches_to_legacy_template():
    captured = {}

    def fake_run(script, image, timeout):
        captured["script"] = script
        raise RuntimeError("stop before docker")

    orig = drv._run_octave
    drv._run_octave = fake_run
    try:
        with pytest.raises(RuntimeError, match="stop before docker"):
            evaluate_family(FH, {"Ns": 41, "gridScale": 30.0 / 40, "v": 1.0,
                                 "Pi_fh": 0.25, "r_fh": 6.0, "V_fh": 10.0,
                                 "sig_fh": 1.0})
    finally:
        drv._run_octave = orig
    script = captured["script"]
    # legacy template: no S1 output markers
    assert "neg_energy_proper" not in script
    assert "payload_cells" not in script
    # family params emitted as Octave variable defs; grid keys not leaked
    assert "Pi_fh = 0.25;" in script
    assert "r_fh = 6.0;" in script
    assert "V_fh = 10.0;" in script
    assert "sig_fh = 1.0;" in script
    assert "Nt = 1;" in script


def test_fh_snippet_contains_paper_metric_terms():
    code = FH.code
    # the metric struct is alpha=1, beta_i = d_i phi, gamma = delta via
    # threePlusOneBuilder (paper Eq. 7 line element transcription).
    assert "threePlusOneBuilder" in code
    assert "setMinkowskiThreePlusOne" in code
    # Eq. (11) analytic-gradient transcription terms
    assert "rho^(2*Pi_fh)" in code          # u = rho^{2 Pi}
    assert "erf(" in code
    assert "sqrt(sig_fh*pi)" in code
    assert "-(V_fh/2)" in code              # d phi / d u prefactor
    # covariant shift is grad phi, filled on every time slice
    assert "beta{1}" in code and "beta{2}" in code and "beta{3}" in code
    assert "for t=1:gridSize(1)" in code
    # origin-cusp clamp documented in the snippet itself
    assert "rho > 1e-9" in code


# ------------------------------------------------------------------------------
# fast: CPU-only physics reference — the transcription and the falsification
# ------------------------------------------------------------------------------
def test_fh_transcription_phi_zero_at_origin():
    # paper: phi "approaches zero as x -> 0"
    assert fh_phi(0.0, 0.0, 0.0) == pytest.approx(0.0, abs=1e-12)


def test_fh_transcription_spherical_symmetry():
    # with m = n = 1, phi depends only on rho
    vals = [fh_phi(*p) for p in ((1.0, 0, 0), (0, 1.0, 0), (0, 0, 1.0),
                                 (2.0, 2.0, 0), (2.0, 0, 2.0), (0, 2.0, 2.0))]
    assert vals[0] == pytest.approx(vals[1])
    assert vals[1] == pytest.approx(vals[2])
    assert vals[3] == pytest.approx(vals[4])
    assert vals[4] == pytest.approx(vals[5])


def test_fh_analytic_gradient_matches_literal():
    # the Octave snippet computes the shift from the analytic gradient; it must
    # equal the gradient of the literal Eq. (11) transcription (CPU check).
    for p in ((1.0, 0.2, -0.3), (3.0, 1.0, 2.0), (7.0, -0.5, 1.0),
              (10.0, 3.0, -2.0)):
        an = fh_grad_analytic(*p)
        nu = fh_grad_numeric(*p)
        assert np.abs(an - nu).max() < 1e-6, (p, an, nu)


def test_fh_superluminal_shift_exists():
    # the anchor config is a SUPERLUMINAL soliton: |N| > 1 somewhere
    mags = [np.linalg.norm(fh_grad_analytic(r, 0, 0)) for r in (3.0, 6.0, 10.0)]
    assert any(m > 1.0 for m in mags), mags
    assert mags[0] > 1.0 and mags[1] > 1.0


def test_fh_eulerian_density_not_positive_semidefinite():
    """The m=n=1 transcription has sign-changing Eulerian density: robustly
    negative near the origin cusp, positive in the shell. This falsifies the
    paper's 'positive semi-definite energy' claim FOR THIS REALIZATION."""
    neg = fh_rhoE_spherical(0.3)   # cusp region, rho < ~1.05 -> negative
    pos = fh_rhoE_spherical(3.0)   # shell -> positive
    assert neg < 0, f"rho_E(0.3) should be negative, got {neg:.3e}"
    assert pos > 0, f"rho_E(3.0) should be positive, got {pos:.3e}"
    # order-of-magnitude check against the paper's quoted scale (rho_max ~ 3e26
    # kg/m^3 was quoted for THEIR m,n; our realization is much larger — the
    # paper's numbers are not reproducible without m,n, which is the finding).
    assert abs(neg) > 1e30


def test_fh_integral_identity_smooth_fields():
    """CPU-provable falsification of the ansatz basis: for ANY smooth
    irrotational shift field N = grad phi on flat slices (alpha=1, gamma=delta),
    int dV[(lap phi)^2 - tr(H^2)] = 0 (integration by parts), so
    rho_E = c^4/(16 pi G)[(lap phi)^2 - tr(H^2)] integrates to exactly zero.
    A positive-semi-definite rho_E everywhere is therefore impossible for any
    non-trivial smooth irrotational warp field. Verified here on smooth
    spherical test fields via the closed-form rho_E = c^4/(8 pi G)(phi'/rho)
    (2 phi'' + phi'/rho)."""

    def gaussian_phip(r, A, s):
        return A * (-r / s ** 2) * np.exp(-r ** 2 / (2 * s ** 2))

    def gaussian_phipp(r, A, s):
        return A * (r ** 2 / s ** 4 - 1 / s ** 2) * np.exp(-r ** 2 / (2 * s ** 2))

    for A, s in ((1.0, 1.5), (3.0, 2.0)):
        rr = np.linspace(1e-3, 20.0, 4000)
        phip = gaussian_phip(rr, A, s)
        phipp = gaussian_phipp(rr, A, s)
        hs = (phip / rr) * (2 * phipp + phip / rr)      # h1+h2+h3
        integrand = 4 * np.pi * rr ** 2 * hs
        total = np.trapezoid(integrand, rr)
        scale = np.trapezoid(4 * np.pi * rr ** 2 * np.abs(hs), rr)
        assert abs(total) < 1e-5 * scale, (A, s, total, scale)


def test_fh_paper_admits_wec_violation():
    """Anchor the report's framing in the paper's OWN text (Sec. 3.2): the
    authors state the full WEC is violated in compact regions via the principal
    momenta (rho + p_i^p < 0). Our family doc must not over-claim."""
    assert "violates" in FH.doc or "violating" in FH.doc
    assert "positive semi-definite" in FH.doc
