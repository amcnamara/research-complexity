import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SignBoundary

/-- The cap on the odd completion can rise by at most one. -/
theorem cap (a b c d : ℤ) (h : a ≤ b) (k : b ≤ a + 1)
    (u : c ≤ d) (v : d ≤ c + 1) :
    min a c ≤ min b d ∧ min b d ≤ min a c + 1 := by
  constructor
  · exact min_le_min h u
  · rw [← min_add_add_right]
    exact min_le_min k v

/-- Successful rows have a positive full ratio and negative
log ratio after omitting an ordinary pair. -/
theorem ratios :
    (1:ℝ) < (5/4)^4/2 ∧ (5/4:ℝ)^3/2 < 1 ∧
    (5/4:ℝ)^4/4 < 1 ∧ (5/4:ℝ)^4/4 < 2/(5/4)^4 := by
  norm_num

theorem survive (w W p eps : ℝ) (hW : 0 < W)
    (he : eps ≤ 1/2) (he' : 0 ≤ eps)
    (mass : (1-eps)*W ≤ w) (bad : p ≤ eps*W) :
    p ≤ 2*eps*w := by
  nlinarith [mul_nonneg he' (sub_nonneg.mpr mass),
    mul_nonneg he' (mul_nonneg (sub_nonneg.mpr he) hW.le)]

#print axioms cap
#print axioms ratios
#print axioms survive
end SignBoundary
