import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LinearProjection

/-- The positive test retains the linear term even after arbitrary
positive mass is supplied by a failure branch. -/
theorem support (a x y added : ℝ) (ha : 0 ≤ added) :
    2*a*(x-a) ≤ x^2 + y^2 + added - a^2 := by
  nlinarith [sq_nonneg (x-a), sq_nonneg y]

/-- Deviations from the unperturbed vector in a positive quadratic form. -/
theorem base (a b : ℝ) : a^2 ≤ 2*(a+b)^2 + 2*b^2 := by
  nlinarith [sq_nonneg (a+2*b)]

/-- Collect the TV, acceptance and symmetric-contamination terms. -/
theorem collect (p h loss tv d r : ℝ)
    (hh : 0 ≤ h) (hl : 0 ≤ loss) (ht : 0 ≤ tv)
    (hd : d ≤ 8*loss + 8*p) (hr : r ≤ d + p)
    (test : p/2 - h*(4*d + 2*r + 6*p) ≤ 8*h*tv) :
    p ≤ 112*h*(tv + loss + p) := by
  have he : 4*d + 2*r + 6*p ≤ 48*loss + 56*p := by linarith
  nlinarith [mul_le_mul_of_nonneg_left he hh, mul_nonneg hh hl, mul_nonneg hh ht]

#print axioms support
#print axioms base
#print axioms collect
end LinearProjection
