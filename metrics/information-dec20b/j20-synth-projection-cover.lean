import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ProjectionCover

-- The exponent identity after clearing 2 v s (2 v - s), s is noise variance.
theorem square (v s x y : ℝ) :
    (2*v-s) * (-2*v*(y-x)^2 + s*y^2) =
    -((2*v-s)*y - 2*v*x)^2 + 2*v*s*x^2 := by
  ring

theorem threshold (f q p r a : ℝ) (hp : 0 < p) (hr : 0 < r)
    (ha : 0 < a) (ht : a*p*r ≤ q) :
    f^2/(p*q) ≤ f^2/(a*p^2*r) := by
  apply div_le_div_of_nonneg_left (sq_nonneg _) (mul_pos (mul_pos ha (sq_pos_of_pos hp)) hr)
  nlinarith only [mul_le_mul_of_nonneg_left ht hp.le]

theorem normalizer (p q e : ℝ) (h : |q-p| ≤ e) (he : e < p) :
    0 < q ∧ (|q-p| + e)/2 ≤ e := by
  constructor
  · linarith [(abs_le.mp h).1]
  · linarith

theorem equal_weights (p e m v : ℝ) (hm : 2*v ≤ m*p^2*e^3) :
    v ≤ (e/2)*p^2*m*e^2 := by
  linarith

#print axioms square
#print axioms threshold
#print axioms normalizer
#print axioms equal_weights
end ProjectionCover
