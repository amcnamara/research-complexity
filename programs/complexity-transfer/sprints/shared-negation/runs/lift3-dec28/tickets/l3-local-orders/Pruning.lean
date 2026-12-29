import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LocalOrders

/-- Price of one public record, including the chosen continuation.
Here r counts remaining public nodes per path, s is the sum of the
two control formula sizes, and q is the maximum pruned child cost. -/
theorem publicCost {a b r s q : ℝ} (hr : 0 ≤ r) (hq : 0 ≤ q)
    (ctrl : a^2 ≤ 2*s) (cont : b^2 ≤ 2*r*q) :
    (a+b)^2 ≤ 2*(r+1)*(s+q) := by
  by_cases hz : r = 0
  · subst r
    have hb : b = 0 := by nlinarith
    rw [hb]
    linarith
  have hp := lt_of_le_of_ne hr (Ne.symm hz)
  have mid : 2*a*b ≤ 2*r*s+2*q := by
    apply le_of_mul_le_mul_left _ hp
    linarith [sq_nonneg (r*a-b), mul_le_mul_of_nonneg_left ctrl (sq_nonneg r)]
  linarith

theorem privateCost {a b c r s t : ℝ}
    (combine : c^2 = a^2+b^2) (left : a^2 ≤ 2*r*s) (right : b^2 ≤ 2*r*t) :
    c^2 ≤ 2*r*(s+t) := by
  linarith

#print axioms publicCost
#print axioms privateCost

end LocalOrders
