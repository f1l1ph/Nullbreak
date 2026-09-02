#!/usr/bin/env python3
"""T=0 Lifshitz energy for a COATED lower stack vs a homogeneous upper plate.

The independent analytic anchor for the T1 multilayer track (T1-ML):
lower plate = substrate half-space + coating of thickness t, upper plate
= homogeneous half-space, vacuum gap d. Standard imaginary-frequency
Fresnel algebra; the coated reflection coefficient is

    r_low,p = (r_vc,p + r_cs,p e^{-2 kappa_c t}) /
              (1 + r_vc,p r_cs,p e^{-2 kappa_c t})

with kappa_i = sqrt(kappa^2 + (eps_i - 1) xi^2/c^2). Limits t -> 0
(bare substrate) and t -> inf (bulk coating) reduce to the half-space
formula in scripts/lifshitz_ref.py — pinned by tests.

Same GL log-substitution quadrature family as run_t1_sphereplate's
lifshitz_pp_energy_si (validated against closed forms to <5e-3 there).
"""
import sys

import numpy as np

HBAR, C = 1.0546e-34, 2.998e8


def _fresnel(eps_i, eps_j, kap_i, kap_j):
    """(r_TM, r_TE) for i -> j at imaginary frequency."""
    r_tm = (eps_j * kap_i - eps_i * kap_j) / (eps_j * kap_i + eps_i * kap_j)
    r_te = (kap_i - kap_j) / (kap_i + kap_j)
    return r_tm, r_te


def lifshitz_coated_E_per_A(d_m, eps_up, eps_coat, eps_sub, t_m,
                            n_xi=64, n_k=64):
    """Energy per area (J/m^2, negative) for upper half-space | vacuum
    gap d | coating (t) | substrate. eps_* are callables eps(xi[rad/s])."""
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C / (2 * d_m)) * u / (1 - u)
    dxi = (C / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    total = 0.0
    for x, dx in zip(xi, dxi):
        kap = x / C + kap_extra          # vacuum kappa
        e_u, e_c, e_s = eps_up(x), eps_coat(x), eps_sub(x)
        k_u = np.sqrt(kap ** 2 + (e_u - 1.0) * (x / C) ** 2)
        k_c = np.sqrt(kap ** 2 + (e_c - 1.0) * (x / C) ** 2)
        k_s = np.sqrt(kap ** 2 + (e_s - 1.0) * (x / C) ** 2)
        ru_tm, ru_te = _fresnel(1.0, e_u, kap, k_u)
        rvc_tm, rvc_te = _fresnel(1.0, e_c, kap, k_c)
        rcs_tm, rcs_te = _fresnel(e_c, e_s, k_c, k_s)
        ex_c = np.exp(-2.0 * k_c * t_m)
        rl_tm = (rvc_tm + rcs_tm * ex_c) / (1.0 + rvc_tm * rcs_tm * ex_c)
        rl_te = (rvc_te + rcs_te * ex_c) / (1.0 + rvc_te * rcs_te * ex_c)
        ex = np.exp(-2.0 * kap * d_m)
        integ = (np.log1p(-ru_tm * rl_tm * ex)
                 + np.log1p(-ru_te * rl_te * ex))
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def lifshitz_nlayer_E_per_A(d_m, eps_up, layers, eps_sub, n_xi=64, n_k=64,
                            eps_gap=None):
    """N-layer generalization of lifshitz_coated_E_per_A: upper half-space |
    vacuum gap d | layers[0] | layers[1] | ... | layers[-1] | substrate.

    layers is a sequence of (eps_fn, thickness_m) pairs ordered from the
    gap-facing layer down to the one just above the substrate; an empty
    sequence reduces to the bare eps_sub half-space. Built via the standard
    bottom-up recursive reflection formula (Airy-sum equivalent): each
    interface's local Fresnel coefficient is combined with the already-
    reduced reflection of everything beneath it, one layer at a time — the
    n_layers=1 case reduces algebraically to lifshitz_coated_E_per_A's
    formula (pinned by test_nlayer_one_layer_matches_coated).

    eps_gap (added 2026-09-01, Q-100): optional callable eps(xi) for a
    NON-vacuum medium filling the gap (e.g. liquid/solid He, Ne, Ar). None
    keeps the vacuum arithmetic bit-for-bit. With a medium the gap wave-
    number is kappa_gap = sqrt(kappa^2 + (eps_gap - 1) xi^2/c^2), the two
    gap-facing Fresnel coefficients are taken across gap|metal instead of
    vacuum|metal, and the round-trip factor is exp(-2 kappa_gap d). The
    quadrature variable kappa (vacuum) is kept as a dummy: kappa dkappa =
    k dk is the transverse-momentum measure whatever fills the gap. For a
    non-dispersive gap eps_m between perfect conductors this reduces to
    E = -pi^2 hbar (c/sqrt(eps_m)) / (720 d^3) (pinned by Q-100 gate G2).
    eps_sub may be any callable, including a DebyeSubstrate instance
    (frequency-dependent eps(i xi) at fixed temperature).
    """
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C / (2 * d_m)) * u / (1 - u)
    dxi = (C / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    n = len(layers)
    total = 0.0
    for x, dx in zip(xi, dxi):
        kap = x / C + kap_extra
        if eps_gap is None:
            e_gap, k_gap = 1.0, kap
        else:
            e_gap = eps_gap(x)
            k_gap = np.sqrt(kap ** 2 + (e_gap - 1.0) * (x / C) ** 2)
        e_up = eps_up(x)
        k_up = np.sqrt(kap ** 2 + (e_up - 1.0) * (x / C) ** 2)
        ru_tm, ru_te = _fresnel(e_gap, e_up, k_gap, k_up)

        eps_seq = [e_gap] + [fn(x) for fn, _ in layers] + [eps_sub(x)]
        kap_seq = [k_gap] + [np.sqrt(kap ** 2 + (e - 1.0) * (x / C) ** 2)
                              for e in eps_seq[1:]]
        thick = [t for _, t in layers]

        r_tm, r_te = _fresnel(eps_seq[n], eps_seq[n + 1],
                               kap_seq[n], kap_seq[n + 1])
        for i in range(n - 1, -1, -1):
            ri_tm, ri_te = _fresnel(eps_seq[i], eps_seq[i + 1],
                                     kap_seq[i], kap_seq[i + 1])
            ex = np.exp(-2.0 * kap_seq[i + 1] * thick[i])
            r_tm = (ri_tm + r_tm * ex) / (1.0 + ri_tm * r_tm * ex)
            r_te = (ri_te + r_te * ex) / (1.0 + ri_te * r_te * ex)

        ex = np.exp(-2.0 * k_gap * d_m)
        integ = np.log1p(-ru_tm * r_tm * ex) + np.log1p(-ru_te * r_te * ex)
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


# ------------------------------------------------------------------------
# Q-100 (2026-09-01): temperature-parametrised dispersive substrate
# ------------------------------------------------------------------------
KB, E_CH, EPS0, M_E, AMU = (1.380649e-23, 1.602176634e-19, 8.8541878128e-12,
                            9.1093837e-31, 1.66053907e-27)
EV = E_CH / HBAR                       # rad/s per eV

# Rare-gas solids / liquid He at T = 4 K.  n = number density [m^-3],
# alpha = atomic polarisability [m^3, CGS volume convention], mass [amu],
# theta_d = Debye temperature [K], omega_res = first electronic resonance
# [rad/s], z_el = electron count (f-sum anchor).  Sources in the Q-100 report.
RARE_GAS_SOLIDS = {
    #  name          n          alpha      mass  theta_d  omega_res   z_el
    "He_liq":  dict(n=2.18e28, alpha=0.205e-30, mass=4.0026, theta_d=26.0,
                    omega_res=21.22 * EV, z_el=2),
    "He_sol":  dict(n=2.87e28, alpha=0.205e-30, mass=4.0026, theta_d=26.0,
                    omega_res=21.22 * EV, z_el=2),
    "Ne_sol":  dict(n=4.60e28, alpha=0.396e-30, mass=20.180, theta_d=75.0,
                    omega_res=16.85 * EV, z_el=10),
    "Ar_sol":  dict(n=2.75e28, alpha=1.641e-30, mass=39.948, theta_d=92.0,
                    omega_res=11.62 * EV, z_el=18),
}


def debye_phonon_eps_closed(xi, omega_p2, omega_d):
    """Undamped Debye acoustic-phonon dielectric contribution on the
    imaginary axis, closed form:
        chi(i xi) = Omega_p^2 int_0^w_D 3 w^2/w_D^3 dw / (w^2 + xi^2)
                  = (3 Omega_p^2 / w_D^3) [w_D - xi atan(w_D/xi)]
    -> 3 Omega_p^2 / w_D^2 at xi -> 0, Omega_p^2 / xi^2 for xi >> w_D."""
    xi = np.asarray(xi, dtype=float)
    return 3.0 * omega_p2 / omega_d ** 3 * (omega_d - xi * np.arctan(omega_d / xi))


class DebyeSubstrate:
    """eps(i xi; T) for a monatomic cryogenic solid = 1 + electronic
    (Clausius-Mossotti, single London oscillator) + acoustic-phonon
    (Debye density of states, effective charge Z*, T-dependent linewidth).

    Physics notes (Q-100 report Sec. 2):
    * The harmonic phonon susceptibility is T-INDEPENDENT; T enters only
      through the anharmonic linewidth Gamma(T) = Gamma0 (1 + 2 n_B(w_D/2)),
      which on the imaginary axis can only LOWER eps (Herglotz).  T = 4 K
      with Theta_D >= 26 K is the maximal-eps (ground-state) limit.
    * For He, Ne, Ar (monatomic, centrosymmetric) the Born effective charge
      is exactly zero: one-phonon IR activity is symmetry-forbidden.  z_star
      is therefore a DIAL for bounding, not a material parameter; the
      physical value is 0.
    * Thermal conductivity kappa_th(T) does not enter the Lifshitz
      integrand; it is exposed as a method only because the brief asked for
      "temperature-dependent kappa(T)".  The optical extinction coefficient
      kappa_opt(omega, T) = Im sqrt(eps(omega)) is the other reading of the
      same symbol and IS the quantity whose KK transform builds eps(i xi).
    """

    def __init__(self, n, alpha, mass, theta_d, omega_res, z_el,
                 T=4.0, z_star=0.0, gamma0_frac=0.0, electronic="resonance",
                 name="", n_quad=1000):
        self.name, self.T, self.z_star = name, float(T), float(z_star)
        self.n, self.alpha, self.mass_kg = n, alpha, mass * AMU
        self.theta_d, self.omega_d = theta_d, KB * theta_d / HBAR
        # Clausius-Mossotti static value from the CGS-volume polarisability
        cm = 4.0 * np.pi / 3.0 * n * alpha
        self.eps_static_el = (1.0 + 2.0 * cm) / (1.0 - cm)
        if electronic == "resonance":            # first resonance line
            self.omega_0 = omega_res
        elif electronic == "fsum":               # all z_el electrons in one pole
            self.omega_0 = np.sqrt(z_el * E_CH ** 2 / (4 * np.pi * EPS0 * M_E * alpha))
        else:
            raise ValueError(electronic)
        # ionic plasma frequency^2 for effective charge Z* e
        self.omega_p2_ion = n * (z_star * E_CH) ** 2 / (EPS0 * self.mass_kg)
        self.gamma0 = gamma0_frac * self.omega_d
        x = HBAR * self.omega_d / (2.0 * KB * self.T)
        n_b = 1.0 / np.expm1(x) if x < 700 else 0.0
        self.gamma_T = self.gamma0 * (1.0 + 2.0 * n_b)
        # Debye-DOS quadrature nodes, computed once (leggauss is O(n^2))
        w, ww = np.polynomial.legendre.leggauss(n_quad)
        self._w = 0.5 * (w + 1.0) * self.omega_d
        self._ww = 0.5 * ww * self.omega_d
        self._g = 3.0 * self._w ** 2 / self.omega_d ** 3

    # --- pieces -----------------------------------------------------------
    def eps_electronic(self, xi):
        xi = np.asarray(xi, dtype=float)
        cm0 = (self.eps_static_el - 1.0) / (self.eps_static_el + 2.0)
        cm = cm0 * self.omega_0 ** 2 / (self.omega_0 ** 2 + xi ** 2)
        return (1.0 + 2.0 * cm) / (1.0 - cm)

    def chi_phonon(self, xi):
        """Debye-DOS phonon susceptibility with linewidth Gamma(T)."""
        xi = np.asarray(xi, dtype=float)
        if self.omega_p2_ion == 0.0:
            return np.zeros_like(xi)
        if self.gamma_T == 0.0:
            return debye_phonon_eps_closed(xi, self.omega_p2_ion, self.omega_d)
        den = (self._w[None, :] ** 2 + xi[..., None] ** 2
               + self.gamma_T * xi[..., None])
        out = self.omega_p2_ion * np.sum(self._ww * self._g / den, axis=-1)
        return out.reshape(xi.shape)

    def __call__(self, xi):
        return self.eps_electronic(xi) + self.chi_phonon(xi)

    # --- the two readings of "kappa(T)" ----------------------------------
    def kappa_th(self, T=None, v_s=None, ell=1e-3):
        """Debye T^3 boundary-limited thermal conductivity [W/(m K)]
        kappa = C_v v_s ell / 3, C_v = (12 pi^4 / 5) n k_B (T/Theta_D)^3.
        Not used by the Lifshitz integrand (recorded for the brief)."""
        T = self.T if T is None else T
        if v_s is None:                            # Debye: w_D = v_s (6 pi^2 n)^(1/3)
            v_s = self.omega_d / (6.0 * np.pi ** 2 * self.n) ** (1.0 / 3.0)
        c_v = 12.0 * np.pi ** 4 / 5.0 * self.n * KB * (T / self.theta_d) ** 3
        return c_v * v_s * ell / 3.0

    def eps_real_axis(self, omega):
        """eps(omega) on the real axis (same oscillators, retarded)."""
        omega = np.asarray(omega, dtype=complex)
        cm0 = (self.eps_static_el - 1.0) / (self.eps_static_el + 2.0)
        cm = cm0 * self.omega_0 ** 2 / (self.omega_0 ** 2 - omega ** 2)
        e_el = (1.0 + 2.0 * cm) / (1.0 - cm)
        if self.omega_p2_ion == 0.0:
            return e_el
        den = (self._w[None, :] ** 2 - omega[..., None] ** 2
               - 1j * self.gamma_T * omega[..., None])
        chi = self.omega_p2_ion * np.sum(self._ww * self._g / den, axis=-1)
        return e_el + chi.reshape(omega.shape)

    def kappa_opt(self, omega):
        """Extinction coefficient Im sqrt(eps(omega)) at temperature T."""
        return np.imag(np.sqrt(self.eps_real_axis(omega)))


def make_substrate(name, T=4.0, **kw):
    """DebyeSubstrate for one of RARE_GAS_SOLIDS at temperature T."""
    return DebyeSubstrate(name=name, T=T, **RARE_GAS_SOLIDS[name], **kw)


# ------------------------------------------------------------------------
# Q-115 (2026-09-02): Ir film mass density as a free parameter
# ------------------------------------------------------------------------
RHO_IR_BULK = 22.56                    # g/cm^3, bulk Ir (CRC)


def _ir_params():
    """Audit-grade Ir fit of record (lifshitz_ref), imported lazily so this
    module keeps working when invoked from any cwd."""
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lifshitz_ref as L
    return L.IR_WP, L.IR_G, L.IR_C, L.IR_W


def eps_ir_film_density(rho_film, gamma=None, model="chi"):
    """eps(i xi) for an Ir film of mass density rho_film [g/cm^3].

    The audit fit is a bulk-density (22.56 g/cm^3) fit; a sub-dense film has
    fewer polarisable atoms per volume.  Three scalings, all reducing to the
    record bit-for-bit at rho_film == RHO_IR_BULK with gamma None:

      "chi"    chi(i xi) -> f chi(i xi), f = rho/rho_bulk, every term (free +
               bound) -- dilute-limit / no-local-field; identical to the
               f_chi channel of t1_film_eps_floor_sensitivity (Q-36).
      "drude"  only wp^2 -> f wp^2 (free-carrier density n_e ~ rho), bound
               oscillators untouched -- the f_wp2 channel of Q-36.
      "cm"     bound part via Clausius-Mossotti local-field scaling,
               (eps_b-1)/(eps_b+2) -> f (eps_b-1)/(eps_b+2); wp^2 -> f wp^2.
               Upper edge of the local-field ambiguity for the bound part;
               sub-dense films only (f > 1 hits the CM pole -> ValueError).

    gamma: Drude damping in rad/s (None -> record IR_G).  Pass the Q-88
    finite_t_floor.gamma_of_T(T, "film") value for the T-dependent model.
    rho_film > RHO_IR_BULK is allowed (compressed / hypothetical) so that
    two-sided derivatives about bulk are available; F3 requires |E| to be
    monotone in rho for every model (pinned in the Q-115 check battery).
    """
    wp, g_rec, cs, ws = _ir_params()
    g = g_rec if gamma is None else float(gamma)
    f = float(rho_film) / RHO_IR_BULK
    if f <= 0:
        raise ValueError("rho_film must be positive")
    if model not in ("chi", "drude", "cm"):
        raise ValueError(f"unknown model {model!r}")
    if model == "cm" and f > 1.0:
        # Clausius-Mossotti polarisation catastrophe: the record bound
        # susceptibility has (eps_b-1)/(eps_b+2) -> 0.96 at low xi, so any
        # f > ~1.04 drives eps through a pole.  Sub-dense films only.
        raise ValueError("model='cm' is defined for rho_film <= RHO_IR_BULK only")

    def _eps(xi):
        xi = np.asarray(xi, dtype=float)
        # same accumulation order as lifshitz_ref.eps_ir so that f == 1.0
        # reproduces the record bit-for-bit ("chi", "drude")
        out = 1.0 + f * (wp ** 2 / (xi * (xi + g)))
        if model in ("chi", "drude"):
            fb = f if model == "chi" else 1.0
            for c, w in zip(cs, ws):
                out = out + fb * c / (1.0 + (xi / w) ** 2)
            return out
        # "cm": local-field scaling of the bound susceptibility
        bound = np.zeros_like(xi)
        for c, w in zip(cs, ws):
            bound = bound + c / (1.0 + (xi / w) ** 2)
        cm = f * bound / (bound + 3.0)
        return out + 3.0 * cm / (1.0 - cm)
    return _eps


def main() -> int:
    sys.path.insert(0, "scripts")
    from lifshitz_ref import EPS, lifshitz_E_per_A
    d = 50e-9
    for coat, sub, t_nm in (("Au", "Si", 10), ("Au", "Si", 35),
                            ("Au", "SiO2", 35), ("Si", "Au", 35)):
        e = lifshitz_coated_E_per_A(d, EPS["Au"], EPS[coat], EPS[sub],
                                    t_nm * 1e-9)
        print(f"Au | 50nm | {coat}({t_nm}nm) on {sub}: {e:.4e} J/m^2")
    print(f"reference Au|Au half-spaces: {lifshitz_E_per_A(d, EPS['Au']):.4e}")

    for gap_nm in (5, 50):
        dg = gap_nm * 1e-9
        bulk = lifshitz_E_per_A(dg, EPS["Au"])
        print(f"\nAu/SiO2 periodic stack on Au substrate, gap={gap_nm}nm "
              f"(vs bulk Au {bulk:.4e} J/m^2):")
        for n_periods in (1, 2, 5, 10):
            layers = [(EPS["Au"], 10e-9), (EPS["SiO2"], 10e-9)] * n_periods
            e = lifshitz_nlayer_E_per_A(dg, EPS["Au"], layers, EPS["Au"])
            print(f"  N={n_periods:2d} periods (10/10nm): {e:.4e} J/m^2  "
                  f"ratio_to_bulk_Au={e / bulk:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
