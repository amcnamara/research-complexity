import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedPools

/-- The limiting quadratic on the three means at a fixed cardinality.
    a is the marker deviation, b the endpoint deviation,
    z the filler sum times 2/3, and r the limiting count offset. -/
theorem means (a b z r : ℝ) (hr : -2 ≤ r) :
    (a^2 + b^2 + z^2) / 100 ≤
    5*a^2/4 + a*b/2 + 2*b^2 + 2*(a+b)*z + z^2 +
      (a+2*b)*(a/2-z)/8 + r*a^2/16 := by
  let s := z + (15*a+14*b)/16
  have he : 5*a^2/4 + a*b/2 + 2*b^2 + 2*(a+b)*z + z^2 +
      (a+2*b)*(a/2-z)/8 + r*a^2/16 =
      s^2 + (65*(a-2*b)^2 + 14*a^2 + 56*b^2)/256 + (r+2)*a^2/16 := by
    unfold s
    ring
  have hb : z^2 ≤ 3*(s^2 + a^2 + b^2) := by
    unfold s
    nlinarith [sq_nonneg (z+(15*a+14*b)/16+15*a/16),
      sq_nonneg (z+(15*a+14*b)/16+14*b/16), sq_nonneg ((15*a-14*b)/16)]
  rw [he]
  nlinarith [sq_nonneg s, sq_nonneg (a-2*b),
    mul_nonneg (show 0 ≤ r+2 by linarith) (sq_nonneg a)]

/-- Wrong assignment when a marker coordinate should be one. -/
theorem marker (x y : ℝ) (h : y ≤ 1/2) :
    |x^2 - 1| ≤ 12*((x-1)^2 + (y-1)^2) := by
  have hy : 1/4 ≤ (y-1)^2 := by nlinarith
  apply abs_le.mpr
  constructor <;> nlinarith [sq_nonneg (x-1), sq_nonneg (x-2)]

/-- Wrong assignment when a filler coordinate should be zero. -/
theorem filler (x y : ℝ) (h : 1/2 ≤ y) :
    |2*x - x^2| ≤ 12*(x^2 + y^2) := by
  have hh := marker (1-x) (1-y) (by linarith)
  rw [show (1-x)^2 - 1 = -(2*x-x^2) by ring, abs_neg,
    show 1-x-1 = -x by ring, show 1-y-1 = -y by ring, neg_sq, neg_sq] at hh
  exact hh

#print axioms means
#print axioms marker
#print axioms filler
end MixedPools
