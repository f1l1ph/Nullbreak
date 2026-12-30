import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Test with Lean 4.19.0 and Mathlib v4.19.0. In a project with that dependency,
run lake env lean Nullbreak.lean.

Real-number lemmas for two identical, isotropic, nonmagnetic half-spaces.
See Sopova and Ford, arXiv:quant-ph/0504143, equations (6)-(8).
At imaginary frequency write u = (xi / (c * kappa))^2, h = kappa1/kappa.
a, b are the TE, TM reflection coefficients. q = exp(-2*kappa*d).
The result concerns the empty-space-subtracted field. Removing the separate
single-interface terms as well changes the observable.

Scope: algebra and implications of sign assumptions. No proof of Maxwell
theory, QFT renormalization, integrability, material data or quadrature errors.
-/
namespace Nullbreak

/-- TM reflection is at least the magnitude of TE. The two equations for a
and b write the Fresnel fractions with their denominators cleared. -/
theorem fresnel_order (ε u h a b : ℝ)
    (he : 1 ≤ ε) (hu : 0 ≤ u) (hv : u ≤ 1) (hh : 0 ≤ h)
    (hh2 : h*h = 1 + (ε-1)*u)
    (ha : a*(1+h) = 1-h) (hb : b*(ε+h) = ε-h) :
    a ≤ 0 ∧ -a ≤ b := by
  have H1 : 1 ≤ h := by
    by_contra! hsmall
    nlinarith [mul_nonneg (sub_nonneg.mpr he) hu]
  have H2 : h*h ≤ ε := by
    nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hv)]
  constructor
  · by_contra! apos
    nlinarith [mul_nonneg (le_of_lt apos) hh]
  · have hid : (a+b)*((1+h)*(ε+h)) = 2*(ε-h*h) := by
      calc
        _ = (a*(1+h))*(ε+h) + (b*(ε+h))*(1+h) := by ring
        _ = _ := by rw [ha,hb]; ring
    have hp : 0 < (1+h)*(ε+h) := mul_pos (by linarith) (by linarith)
    by_contra! bad
    have hn := mul_neg_of_neg_of_pos (show a+b < 0 by linarith) hp
    linarith

/-- The factor multiplying cosh in (8) is nonnegative. The denominator
conditions are explicit because reflection and propagation are physical inputs. -/
theorem reflection_sum (a b q : ℝ) (ha : a ≤ 0) (hab : -a ≤ b)
    (hq : 0 ≤ q) (da : 0 < 1-a*a*q) (db : 0 < 1-b*b*q) :
    0 ≤ a/(1-a*a*q) + b/(1-b*b*q) := by
  have h : (-a)/(1-a*a*q) ≤ b/(1-b*b*q) := by
    apply (div_le_div_iff₀ da db).2
    have hs : a*a ≤ b*b := by nlinarith
    have hd : 1-b*b*q ≤ 1-a*a*q := by
      linarith [mul_le_mul_of_nonneg_right hs hq]
    exact mul_le_mul hab hd db.le (by linarith)
  rw [neg_div] at h
  linarith

/-- For each imaginary-frequency mode, a nonnegative position factor w
and C = cosh(...) ≥ 1 imply a minimum at the midpoint. The pressure term
is independent of position, so it may be included in the offset k. -/
theorem midpoint_mode (ε u h a b q w C k : ℝ)
    (he : 1 ≤ ε) (hu : 0 ≤ u) (hv : u ≤ 1) (hh : 0 ≤ h)
    (hh2 : h*h = 1 + (ε-1)*u)
    (ha : a*(1+h) = 1-h) (hb : b*(ε+h) = ε-h)
    (hq : 0 ≤ q) (da : 0 < 1-a*a*q) (db : 0 < 1-b*b*q)
    (hw : 0 ≤ w) (hc : 1 ≤ C) :
    k + w*(a/(1-a*a*q) + b/(1-b*b*q)) ≤
    k + w*(a/(1-a*a*q) + b/(1-b*b*q))*C := by
  obtain ⟨h1,h2⟩ := fresnel_order ε u h a b he hu hv hh hh2 ha hb
  have hp := mul_nonneg hw (reflection_sum a b q h1 h2 hq da db)
  exact add_le_add_left (le_mul_of_one_le_right hp hc) _

/-- Sum any list of quadrature contributions, allowing repeated nodes.
Nonnegative weights can be absorbed into w and the offset in midpoint_mode. -/
theorem sum_modes (indices : List ℕ) (mid off : ℕ → ℝ)
    (mode : ∀ i, mid i ≤ off i) :
    (indices.map mid).sum ≤ (indices.map off).sum := by
  induction indices with
  | nil => simp
  | cons i rest ih =>
    simp only [List.map_cons, List.sum_cons]
    exact add_le_add (mode i) ih

/-- For a static diagonal, trace-free stress tensor with equal tangential
pressures, checking the midpoint suffices under the stated bounds. The input
z is the squared normal direction cosine for a normalized null vector. -/
theorem null_all_directions (ρmid ρ pz pt z : ℝ)
    (hmin : ρmid ≤ ρ) (hr : 0 ≤ ρmid) (hp : 0 ≤ ρmid + pz)
    (ht : 2*pt + pz = ρ) (_hz : 0 ≤ z) (hz1 : z ≤ 1)
    (hattract : pz ≤ 0) :
    0 ≤ ρ + (1-z)*pt + z*pz := by
  have h : 0 ≤ (1-z)*(pt-pz) := mul_nonneg (by linarith) (by linarith)
  linarith

/-- Integrated energy in a static isolated ideal parallel-plate model.
U is the positive magnitude of field binding energy. Longitudinal balance
and the supporting matter's integrated dominant-energy bound are premises.
This does not derive either premise, or apply to general warp metrics. -/
theorem supported_ideal_plates (U supportEnergy supportStress : ℝ)
    (balance : supportStress - 3*U = 0)
    (dominance : supportStress ≤ supportEnergy) :
    2*U ≤ supportEnergy - U := by
  linarith

end Nullbreak

#print axioms Nullbreak.midpoint_mode
#print axioms Nullbreak.sum_modes
#print axioms Nullbreak.null_all_directions
#print axioms Nullbreak.supported_ideal_plates
