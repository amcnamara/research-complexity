import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MasksReview

/-- r and t are the discounted initial and steady budgets. z accumulates
squared charges without discount. -/
theorem pay (err next a r t z w l b : ℝ)
    (ha : 0 ≤ a) (ha' : a ≤ 1) (hz : 0 ≤ z)
    (prev : err ≤ r + 5*t^2 + z)
    (recurrence : next ≤ (1-a)*err + 4*a*t^2 + 2*a*l*b)
    (scale : t*w = l) :
    next ≤ (1-a)*r + 5*t^2 + (z + a*w^2*b^2) := by
  rw [← scale] at recurrence
  linarith only [recurrence, mul_le_mul_of_nonneg_left prev (sub_nonneg.mpr ha'),
    mul_nonneg ha (sq_nonneg (t - w*b)), mul_nonneg ha hz]

/-- The right projection independently shortens every row before reweighting. -/
theorem row (weight mass energy : ℝ) (hw : 0 ≤ weight)
    (proj : energy ≤ weight * mass) :
    weight * energy ≤ weight^2 * mass := by
  nlinarith [mul_le_mul_of_nonneg_left proj hw]

#print axioms pay
#print axioms row
end MasksReview
