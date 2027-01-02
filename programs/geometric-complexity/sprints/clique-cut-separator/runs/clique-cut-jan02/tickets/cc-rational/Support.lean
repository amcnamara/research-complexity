import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CliqueCut

/-- 'avg' is the sum of the small-set tests after clearing denominators.
    The last term in the identity has a strictly positive gap. -/
theorem above (s t h z : ℝ) (st : 1 ≤ s-t) (tpos : 2 ≤ t)
    (high : 2*s ≤ t*h)
    (avg : 0 ≤ s*(s-1)-t*(s-1)*h+t*(t-1)*z) :
    1 ≤ t^2*(1-h+z) ∧ 0 ≤ 2*z-h := by
  have gap : 1 ≤ (s-t)*(t*h-s-t+1) := by
    have lower : 1 ≤ t*h-s-t+1 := by linarith
    exact (one_mul (1:ℝ)).symm.le.trans
      (mul_le_mul st lower zero_le_one (by linarith))
  have main : 1 ≤ t*(t-1)*(1-h+z) := by linarith
  have t1 : 0 ≤ t*(t-1) := mul_nonneg (by linarith) (by linarith)
  have p : 0 ≤ 1-h+z := by
    by_contra! bad
    linarith [mul_nonpos_of_nonneg_of_nonpos t1 bad.le]
  have hh : 2 ≤ h := by
    by_contra! bad
    linarith [mul_lt_mul_of_pos_left bad (show 0 < t by linarith)]
  constructor
  · linarith [mul_nonneg (show 0 ≤ t by linarith) p]
  · linarith

/-- The averaging inequality forces a cost in internal pairs on a large
    support, even when its component does not come from actual masks. -/
theorem pairCost (s t h z u : ℝ) (large : 0 ≤ s-1)
    (high : 2*s*u ≤ t*h)
    (avg : 0 ≤ s*(s-1)*u-t*(s-1)*h+t*(t-1)*z) (tp : 0 < t) :
    (s-1)*h ≤ 2*(t-1)*z := by
  apply le_of_mul_le_mul_left _ tp
  linarith [mul_le_mul_of_nonneg_left high large]

/-- Coefficients after multiplying by the high binomial layers. -/
theorem absorb (M t h z a b c err : ℝ)
    (A : 1 ≤ t^2*(1-h+z)) (B : 0 ≤ 2*z-h) (C : 0 ≤ z)
    (pos : 0 ≤ M) (ha : a = M*t^2) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (loss : err ≤ M) :
    0 ≤ a*(1-h+z) + b*(2*z-h) + c*z - err := by
  rw [ha]
  linarith [mul_le_mul_of_nonneg_left A pos, mul_nonneg hb B, mul_nonneg hc C]

#print axioms above
#print axioms pairCost
#print axioms absorb
end CliqueCut
