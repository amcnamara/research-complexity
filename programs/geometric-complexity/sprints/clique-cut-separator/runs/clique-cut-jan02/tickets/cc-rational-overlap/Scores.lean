import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace OverlapScores

/-- Combining the sign-threshold rounding and mean-square estimates. -/
theorem recover (gap k err mass : ℝ)
    (rounding : err * gap^2 ≤ 2*mass) (choice : 2*mass < gap^3*k) :
    err < gap*k := by
  by_contra! h
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg gap)]

/-- The face bound once the shared negative position of two stars is flipped. -/
theorem long (h r k g : ℝ) (hh : 0 < h) (hr : r ≤ k-g) :
    2*h*(r-k)+(2*g-2)*h+(h/2-1) < 0 := by
  nlinarith [mul_le_mul_of_nonneg_left hr hh.le]

#print axioms recover
#print axioms long
end OverlapScores
