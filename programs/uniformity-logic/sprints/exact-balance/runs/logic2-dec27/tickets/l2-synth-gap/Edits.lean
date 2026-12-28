import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Accounting for the edited signed sum and exact coordinate minimization. -/
namespace GapEdits

theorem reduce (total old new : ℝ) (pos : 0 < old) (forced : new ≤ -1) :
    total - old + new < total - 1 := by linarith

theorem count (base last : ℝ) (before : ℕ) (nonempty : 0 < last)
    (steps : last ≤ base - before) : ((before+1 : ℕ) : ℝ) < base + 1 := by
  rw [Nat.cast_add, Nat.cast_one]
  linarith

theorem exactZero (x mapCost updated localLoss updatedLoss alpha : ℝ)
    (nonnegative : 0 ≤ x) (weight : 0 < alpha)
    (identity : updated + alpha*x ≤ mapCost)
    (localBound : updatedLoss ≤ localLoss)
    (optimal : mapCost + localLoss ≤ updated + updatedLoss) : x = 0 := by
  by_contra ne
  have pos : 0 < x := lt_of_le_of_ne nonnegative (Ne.symm ne)
  linarith [mul_pos weight pos]

theorem dyadic (n t m l q : ℕ) (tlt : t < n) (row : m = 8*n+t)
    (query : l = 2*m+2*q*q-1) (fits : 2*q*q ≤ m+1) (qlo : 2 ≤ q) :
    16*n ≤ l ∧ l < 27*n := by
  have h : 1 ≤ 2*q*q := by nlinarith
  omega

#print axioms reduce
#print axioms count
#print axioms exactZero
#print axioms dyadic
end GapEdits
