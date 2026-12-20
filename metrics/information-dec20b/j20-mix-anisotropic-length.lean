import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LengthBarrier

/-- Common mass at a single exterior value. -/
theorem oneCell (p q a b : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    min (p*a) (q*b) ≤ (p+q) * min a b := by
  rcases le_total a b with h|h
  · rw [min_eq_left h]
    exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_right (by linarith) ha)
  · rw [min_eq_right h]
    exact (min_le_right _ _).trans (mul_le_mul_of_nonneg_right (by linarith) hb)

/-- After discarding rare slices, if the best conditional overlap is r
    the total surviving common mass is at most 2r. -/
theorem slice (a lost kept r : ℝ) (total : a ≤ lost + kept)
    (bad : lost ≤ a/2) (good : kept ≤ 2*r) : a/4 ≤ r := by linarith

/-- Conversion from a soft-covering tail lower bound to information. -/
theorem tail (eps z q t info : ℝ) (ht : 0 ≤ t)
    (mass : 1-z ≤ eps + q + z) (charge : q*t ≤ info + 1) :
    (1-eps-2*z)*t ≤ info + 1 := by
  exact (mul_le_mul_of_nonneg_right (show 1-eps-2*z ≤ q by linarith) ht).trans charge

#print axioms oneCell
#print axioms slice
#print axioms tail
end LengthBarrier
