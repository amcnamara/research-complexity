import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace RadialComparisons
open Finset

/-- Transfer a subtraction to a supported product with two nonnegative terms.
    The bound on that product is split into one bound per side. -/
theorem supported (a b u v T M : ℝ) :
    a*b*M*T - u*v =
      a*b*(M*T - 1) + (a-u)*b + u*(b-v) := by ring

/-- The strict inversions pay the count difference. The opposite
    contribution can be put back using positive terms. -/
theorem imbalance {ι : Type*} [Fintype ι] (x y : ι → ℝ) :
    (∑ i, x i) - (∑ i, y i) =
      (∑ i, x i * (1-y i)) - (∑ i, (1-x i)*y i) := by
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  ring

/-- Two multipliers from an anchor table cost only single-entry changes
    when replacing its column version by the row version. -/
theorem replacePair (x y u v : ℝ) :
    x*y - u*v = (x-u)*y + u*(y-v) := by ring

/-- Turn a strictly negative row term into a common unit subtraction. -/
theorem reversed (T M g ε : ℝ) (h : 0 < ε) (gap : g ≤ -ε) :
    0 ≤ -g-ε ∧ M/ε*T - 1 = (M*T + g + (-g-ε))/ε := by
  refine ⟨by linarith, ?_⟩
  rw [div_mul_eq_mul_div, ← div_self (ne_of_gt h), ← sub_div]
  ring

def loss (a j : ℤ) : ℤ := (a+j)*(a+j-1)

/-- The integer proxy needs no new price row. -/
theorem proxy (a j k : ℤ) :
    0 ≤ loss a k ∧ loss a j = loss a k + (j-k)*(2*a+j+k-1) := by
  unfold loss
  constructor
  · rcases le_or_gt (a+k) 0 with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos h (by linarith)
    · exact mul_nonneg h.le (by omega)
  · ring

#print axioms supported
#print axioms imbalance
#print axioms replacePair
#print axioms reversed
#print axioms proxy
end RadialComparisons
