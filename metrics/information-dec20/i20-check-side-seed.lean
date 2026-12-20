import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SideSeedCheck

/-- A single private-tree draw carries at most its list weight in row overlap. -/
theorem increment {ι : Type} [Fintype ι] (base extra goal : ι → ℝ) (a : ℝ)
    (h : ∀ i, 0 ≤ extra i) (mass : ∑ i, extra i = a) :
    (∑ i, min (goal i) (base i + extra i)) ≤ (∑ i, min (goal i) (base i)) + a := by
  rw [← mass, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  rcases le_total (goal i) (base i) with h₁ | h₁
  · rw [min_eq_left h₁]
    exact (min_le_left _ _).trans (le_add_of_nonneg_right (h i))
  · rw [min_eq_right h₁]
    exact min_le_right _ _

/-- Premature observation clipping pays for q times the distance
    between the two report rows on each observed letter. -/
theorem premature (q a : ℝ) (lo : 0 ≤ q) (hi : q ≤ 1/2) :
    q * (1-2*q) ≤ (1-q)*|a-q| + q*|a-(1-q)| := by
  nlinarith only [mul_nonneg (show 0 ≤ 1-2*q by linarith) (abs_nonneg (a-q)),
    mul_le_mul_of_nonneg_left (le_abs_self (a-q)) lo,
    mul_le_mul_of_nonneg_left (neg_le_abs (a-(1-q))) lo]

#print axioms increment
#print axioms premature
end SideSeedCheck
