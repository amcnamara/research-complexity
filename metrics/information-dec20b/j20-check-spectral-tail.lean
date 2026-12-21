import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpectralCheck

/-- Clipping a density above a positive threshold controls its second moment. -/
theorem clip (x b : ℝ) (hx : 0 ≤ x) (hb : 0 ≤ b) :
    (min x b)^2 ≤ b*x := by
  rcases le_total x b with h|h
  · rw [min_eq_left h, pow_two]
    exact mul_le_mul_of_nonneg_right h hx
  · rw [min_eq_right h, pow_two]
    exact mul_le_mul_of_nonneg_left h hb

/-- Cost of one crossing-edge indicator with an arbitrary weighted coefficient. -/
theorem crossed (w x y : ℝ) (hx : x^2=1) (hy : y^2=1) :
    (w*(1-x*y)/2-w/2)^2=w^2/4 := by
  calc
    _ = w^2*x^2*y^2/4 := by ring
    _ = _ := by rw [hx,hy]; ring

/-- The mask coupling charges the square of each mismatch probability. -/
theorem weighted (d p w : ℝ) (hp : p^2 ≤ d/2) :
    (w*p)^2 ≤ w^2*d/2 := by
  rw [mul_pow, mul_div_assoc]
  exact mul_le_mul_of_nonneg_left hp (sq_nonneg w)

#print axioms clip
#print axioms crossed
#print axioms weighted

end SpectralCheck
