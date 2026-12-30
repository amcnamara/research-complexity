import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConflictParity

def sign (b : Bool) : ℤ := if b then -1 else 1

def miss (a b : Bool) : ℤ := if a = b then 0 else 1

/-- Each sign test pays twice its mismatch. -/
theorem pay (z a : Bool) : 1 - sign z * sign a = 2 * miss z a := by
  cases z <;> cases a <;> decide

/-- With independently chosen parity and auxiliary bits, a wrong decoded
edge bit costs a mismatch even at the endpoint not reading the signs. -/
theorem charge (p y b c : Bool) :
    miss y (b ^^ c) ≤ miss p b + miss (p ^^ y) c := by
  cases p <;> cases y <;> cases b <;> cases c <;> decide

/-- For any size clique the local signed discrepancy is affordable.
Here m includes the incident charges and twice the parity mismatch. -/
theorem localBudget (m K old new : ℝ) (hk : 0 ≤ K) (hm : 0 ≤ m)
    (h1 : 0 ≤ old) (h2 : new ≤ K) (eq : m < 1 → old = new) :
    0 ≤ K * m + old - new := by
  by_cases h : m < 1
  · linarith [eq h, mul_nonneg hk hm]
  · linarith [mul_le_mul_of_nonneg_left (le_of_not_gt h) hk]

/-- Summing the local budgets charges each edge twice. -/
theorem total (cap penalty old new K parity edges : ℝ) :
    cap + penalty - old + (K * (2 * parity + 2 * edges) + old - new) =
      cap + penalty - new + 2 * K * (parity + edges) := by
  ring

#print axioms pay
#print axioms charge
#print axioms localBudget
#print axioms total

end ConflictParity
