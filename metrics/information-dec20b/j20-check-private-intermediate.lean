import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FoldCheck

/-- Expected number of surviving forest edges, with denominators cleared. -/
theorem survival (k s loss C : ℝ) (hk : 0 < k)
    (h : loss*k*(k-1) ≤ C*k*s*(s-1)) :
    loss*(k-1) ≤ C*s*(s-1) := by
  apply le_of_mul_le_mul_left _ hk
  convert h using 1 <;> ring

/-- Integrating out the g-th report makes the estimator affine in it. -/
theorem oneReport (x y a b q prod : ℝ) (hab : q*b = a) :
    (a*x + q*(1-x*b)*prod) - (a*y + q*(1-y*b)*prod) =
    a*(x-y)*(1-prod) := by
  rw [← hab]
  ring

/-- A variance bound for an independent product with a bounded mean.
Applied at each step with v the previous squared mean, t the extra variance. -/
theorem step (x w v t : ℝ) (hx1 : x ≤ 1)
    (hw : 0 ≤ w) (hv : v ≤ 1) (ht : 0 ≤ t) :
    (x+t)*(v+w)-x*v ≤ (1+t)*(1+w)-1 := by
  nlinarith [mul_le_mul_of_nonneg_right hx1 hw,
    mul_le_mul_of_nonneg_left hv ht]

end FoldCheck

#print axioms FoldCheck.survival
#print axioms FoldCheck.oneReport
#print axioms FoldCheck.step
