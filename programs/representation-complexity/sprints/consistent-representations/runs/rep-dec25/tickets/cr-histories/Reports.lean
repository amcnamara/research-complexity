import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Reports

/-- A report agrees with its input with probability (1+b)/2.
    Two independent reports carry the squared bias about agreement. -/
theorem squared (b : ℝ) :
    ((1+b)/2)^2 + ((1-b)/2)^2 = (1+b^2)/2 ∧
    2*((1+b)/2)*((1-b)/2) = (1-b^2)/2 := by
  constructor <;> ring

/-- The nonzero field supplies a strictly negative log contrast. -/
theorem contrast (s : ℝ) (h : 0 < s) :
    1+2*s^2 < (1+s^2)^2 := by
  have t := sq_pos_of_pos (sq_pos_of_pos h)
  nlinarith only [t]

/-- A restored half-charge can receive the entire mask entropy surplus.
    The stated deficit survives if the entropy and credit budgets allow. -/
theorem allCredit (price F I D h m maskGiven J extra gap : ℝ)
    (last : J = 2*I-m+maskGiven)
    (entropy : I-F = D-h) (cond : maskGiven ≤ 2*h)
    (budget : gap < m/2-price*D-(1-price)*h-extra/2) :
    (J+extra)/2+gap < price*F+(1-price)*I := by
  rw [show F = I-D+h by linarith only [entropy], last]
  linarith only [cond, budget]

#print axioms squared
#print axioms contrast
#print axioms allCredit
end Reports
