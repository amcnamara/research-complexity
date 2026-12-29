import Mathlib.Tactic.Basic

namespace Ratio

def RealPrice (n : Nat) := 2 * ((2*n-1)/3)

/-- Hypotheses are the proven interval estimates, including the separately
    certified upper bound at cap twelve. No binary formula inside the gap
    is assumed. -/
def Bounds (q n b : Nat) : Prop :=
  (4*n ≤ 11*q → b = 3*q) ∧
  (11*q < 4*n → n ≤ 3*q → 3*q ≤ b ∧ 2*b ≤ 7*q) ∧
  (n = 12 → b ≤ 12) ∧
  (3*q < n → b = 4*q)

theorem ordering {q n b : Nat} (multiple : q % 4 = 0)
    (low : 2*q < n) (high : n ≤ 4*q) (cost : Bounds q n b) :
    (b > RealPrice n ↔ 4*n ≤ 9*q) ∧
    (b = RealPrice n ↔ 4*n = 9*q+4 ∨ n = 3*q+1) := by
  unfold Bounds at cost
  unfold RealPrice
  constructor <;> omega

theorem estimates {q n b : Nat} (multiple : q % 4 = 0)
    (low : 2*q < n) (high : n ≤ 4*q) (cost : Bounds q n b) :
    3 * RealPrice n < 4*b ∧ 8*b ≤ 9 * RealPrice n + 6 ∧
    5*b ≤ 6 * RealPrice n ∧ (5*b = 6 * RealPrice n ↔ n = 9) := by
  unfold Bounds at cost
  unfold RealPrice
  refine ⟨?_,?_,?_,?_⟩ <;> omega

#print axioms ordering
#print axioms estimates
end Ratio
