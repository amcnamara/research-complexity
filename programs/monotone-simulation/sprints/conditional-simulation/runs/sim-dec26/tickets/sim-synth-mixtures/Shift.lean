import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Shift

/-- The yes placement has marginal p on the selected edge. The no
    placement has marginal p+w. Each branch's slack can be spent once. -/
theorem split (p w a b c d : ℝ) :
    ((1-p)*a+p*b)-((1-p-w)*c+(p+w)*d)
    = w*(a-d)-(1-p-w)*(c-a)-p*(d-b) := by
  linarith only

/-- The signed comparison uses one interior response
    for each of the two endpoint branches. -/
theorem absorb (p w a b c d x y z : ℝ) (hw : 0 ≤ w)
    (lo : a ≤ x) (hi : y ≤ d)
    (budget : w*z ≤ (1-p-w)*(c-a)+p*(d-b)) :
    ((1-p)*a+p*b)-((1-p-w)*c+(p+w)*d) ≤ -w*((y-x)+z) := by
  rw [split]
  have h := mul_le_mul_of_nonneg_left (show a-d ≤ x-y by linarith) hw
  linarith only [h, budget]

theorem extra (p w s t m z : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (low : m ≤ p) (high : m ≤ 1-p-w) (cap : w*z ≤ m*(s+t)) :
    w*z ≤ (1-p-w)*s + p*t := by
  exact cap.trans (by
    rw [mul_add]
    exact add_le_add (mul_le_mul_of_nonneg_right high hs)
      (mul_le_mul_of_nonneg_right low ht))

/-- For a weight cut the artificial response is between both placements,
    including the one-step change of the auxiliary completion. -/
theorem endpoints (W D j d : ℕ) (hd : d ≤ D) (l : ℕ) (hl : W ≤ l+1)
    (hu : l ≤ W+1) (start : j ≤ W) :
    j+d ≤ l+D+1 ∧ l+D+1 ≤ W+D+2 := by omega

#print axioms split
#print axioms absorb
#print axioms extra
#print axioms endpoints
end Shift
