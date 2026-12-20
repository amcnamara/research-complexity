import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace HiddenLeakage

/-- cost of updating the conditioning word before observation repair -/
theorem restore {kl old x extra : ℝ} (h : kl = old + extra)
    (cond : extra ≤ x) : kl ≤ old + x := by linarith

/-- change of target denominator on the repeated law -/
theorem tail {a b r : ℝ} (bad : b ≤ r*a) :
    (1-r)*a ≤ a-b := by linarith

/-- rounded budgets for two simultaneous likelihood tests -/
theorem pay {a b r s slack : ℝ}
    (first : a ≤ r+slack) (both : a+b ≤ r+s+slack) :
    a + max (b-s) 0 ≤ r+slack := by
  rcases le_total (b-s) 0 with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

#print axioms restore
#print axioms tail
#print axioms pay
end HiddenLeakage
