import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ValueRelative

/-- The crossing reward forces an almost full normalized budget. -/
theorem near (H h P t r : ℝ) (ph : 0 < h) (small : h ≤ 1/10)
    (nn : 0 ≤ H) (sm : H ≤ 1/10) (p : 0 ≤ P)
    (pt : 0 ≤ t) (cap : r ≤ 1) (non : 0 ≤ r)
    (budget : H-h ≤ h*(r-1+4*t+P/3))
    (hit : 2*h-2*h^2-12*h*t ≤ 2*H-H^2-2*H*(1-H)*P) :
    1-h-20*t ≤ r := by
  by_cases large : h/2 ≤ H
  · have good : 9/10*h ≤ 2*H*(1-H) := by
      nlinarith only [large, mul_nonneg nn (sub_nonneg.mpr sm)]
    have cap' := mul_nonneg (show 0 ≤ 1-2*h by linarith)
      (mul_nonneg ph.le (sub_nonneg.mpr cap))
    have tan := mul_le_mul_of_nonneg_left budget (show 0 ≤ 2*(1-h) by linarith)
    apply le_of_mul_le_mul_left _ ph
    nlinarith only [cap', tan, hit, sq_nonneg (H-h),
      mul_le_mul_of_nonneg_left good p, mul_nonneg ph.le p,
      mul_nonneg (sq_nonneg h) p, mul_nonneg (sq_nonneg h) pt]
  · have ub : 2*H-H^2-2*H*(1-H)*P ≤ h := by
      nlinarith only [large, sq_nonneg H, mul_nonneg (mul_nonneg nn
        (show 0 ≤ 1-H by linarith)) p]
    have h₁ : 1 ≤ 2*h+12*t := by
      apply le_of_mul_le_mul_left _ ph
      nlinarith only [hit, ub]
    linarith

theorem upgrade (h d g : ℝ) (ph : 0 < h) :
    (1-h)*d+h*((d-g)+(1-(d-g))/h)=1+(1-h)*g := by
  rw [mul_add h, mul_div_cancel₀ _ ph.ne']
  ring

#print axioms near
#print axioms upgrade
end ValueRelative
