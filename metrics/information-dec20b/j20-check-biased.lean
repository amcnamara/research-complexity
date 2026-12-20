import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BiasedCheck

/-- A reverse-quantile threshold intersection attains the least possible mass. -/
theorem threshold (a b i : ℝ) (hi : 0 ≤ i) (hu : a+b-i ≤ 1) :
    max 0 (a+b-1) ≤ i := by
  exact max_le hi (by linarith)

/-- A successful reflection contributes at most 1/16 to midpoint loss. -/
theorem reflected (j k c : ℝ) (hr : |k-2*c| ≤ 1/2) :
    ((j + (k-j))/2 - c)^2 ≤ 1/16 := by
  obtain ⟨hl,hu⟩ := abs_le.mp hr
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hl)]

/-- Anti-diagonal residuals give a unit coefficient of the interaction. -/
theorem interaction (a b c d v : ℝ) (h : v*(a+b+c+d)=1) :
    v*a - (-v*b) - (-v*c) + v*d = 1 := by
  linarith

/-- Boundary type (n-3,1,1,1) with both margins 2. -/
theorem boundary (n : ℝ) :
    7*(2*(n-2)*(n-3)) -
    4*((n-2)*(n-3)/2 + 2*(n-2)*(n-3) + (n-3)^2) = 4*(n-3) := by
  ring

#print axioms threshold
#print axioms reflected
#print axioms interaction
#print axioms boundary
end BiasedCheck
