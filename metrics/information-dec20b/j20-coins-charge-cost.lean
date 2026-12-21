import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.GeomSum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ChargeCost
open Real

/-- From a cosine difference to a scaled squared sinc. -/
theorem kernel (a x c : ℝ) (ha : a ≠ 0) (hx : x ≠ 0) :
    c*(1-cos (2*(a*x)))/x^2 = (2*a^2*c)*(sin (a*x)/(a*x))^2 := by
  rw [cos_two_mul]
  have h : cos (a*x)^2 = 1-sin (a*x)^2 := by linarith [sin_sq_add_cos_sq (a*x)]
  rw [h]
  field_simp
  ring

/-- Geometric cost of every threshold, including the final one. -/
theorem total (J : ℕ) (r : ℝ) (hr : 1 < r) :
    (∑ j ∈ Finset.range (J+1), r^j) ≤ r*r^J/(r-1) := by
  apply (le_div_iff₀ (sub_pos.mpr hr)).mpr
  rw [geom_sum_mul, pow_succ]
  linarith

/-- The mass and second moment of the two-scale jitter mixture. -/
theorem mixture (s : ℝ) :
    (5/8:ℝ)*(s/2)^2 + 3/8*(3*s/2)^2 = s^2 := by ring

#print axioms kernel
#print axioms total
#print axioms mixture
end ChargeCost
