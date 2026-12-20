import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WordPrice

/-- In the tangent comparison z is the zero-column posterior residual.
The square is scaled to avoid any division in the certificate. -/
theorem support (x y a c l u p : ℝ)
    (hu : 0 ≤ u) (ha : 2/3 ≤ a)
    (hl : a*l ≤ u*c - 4/9*a*u)
    (hp : 81/64*u ≤ p) :
    l*x^2 + u*x*y ≤ p*(c*x+a*y)^2 := by
  have ha' : 0 < a := by linarith
  have hsq : (4/9)*a^2*(81/64) ≥ 1/4 := by
    nlinarith [sq_nonneg (a-2/3)]
  have h : 0 ≤ (4/9*a*x-(c*x+a*y)/2)^2 +
      ((4/9)*a^2*(81/64)-1/4)*(c*x+a*y)^2 :=
    add_nonneg (sq_nonneg _) (mul_nonneg (by linarith) (sq_nonneg _))
  have hb : (4/9)*a*x^2 + (81/64)*a*(c*x+a*y)^2 ≥ x*(c*x+a*y) := by
    apply le_of_mul_le_mul_left _ (show 0 < (4/9:ℝ)*a by positivity)
    nlinarith only [h]
  apply le_of_mul_le_mul_left _ ha'
  nlinarith only [mul_le_mul_of_nonneg_right hl (sq_nonneg x),
    mul_le_mul_of_nonneg_left hb hu,
    mul_le_mul_of_nonneg_right hp (mul_nonneg ha'.le (sq_nonneg (c*x+a*y)))]

#print axioms support
end WordPrice
