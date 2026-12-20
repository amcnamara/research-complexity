import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Recommendations

/-- If an estimate selects the wrong sign, the positive-part loss is
at most the approximation error on the two arguments. -/
theorem cell (a b x y u v : ℝ) (ha : -u ≤ a-x) (ha' : a-x ≤ u)
    (hb : -v ≤ b-y) (hb' : b-y ≤ v) :
    max (a-b) 0 ≤ (if y ≤ x then a-b else 0) + u + v := by
  split
  · apply max_le <;> linarith
  · apply max_le <;> linarith

/-- Replacing both marginal distributions in the same cell. -/
theorem product (a b x y u v : ℝ) (hy : 0 ≤ y) (ha : 0 ≤ a)
    (hu : -u ≤ b-y) (hu' : b-y ≤ u)
    (hv : -v ≤ a-x) (hv' : a-x ≤ v) :
    |a*b-x*y| ≤ a*u+y*v := by
  apply abs_le.mpr
  constructor <;> nlinarith only [mul_le_mul_of_nonneg_left hu ha,
    mul_le_mul_of_nonneg_left hu' ha, mul_le_mul_of_nonneg_left hv hy,
    mul_le_mul_of_nonneg_left hv' hy]

/-- Disclosure converts useful tail mass into marginal and product tails. -/
theorem tail (l q r x : ℝ) (hl : 1 ≤ l) (hq : l^3*r ≤ q)
    (hx : x ≤ l^2*r) : l*x ≤ q := by
  have := mul_le_mul_of_nonneg_left hx (show 0 ≤ l by linarith)
  linarith

#print axioms cell
#print axioms product
#print axioms tail
end Recommendations
