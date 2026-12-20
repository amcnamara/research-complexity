import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace RankNNCones
open Finset

/-- A finite diagonal of the slice sum. Entries here are square
roots of the marginal masses on the two disjoint sets of levels. -/
theorem diagonal {ι : Type*} [Fintype ι] (a b : ι → ℝ)
    (left : ∑ i, (a i)^2 ≤ 1) (right : ∑ i, (b i)^2 ≤ 1) :
    ∑ i, a i * b i ≤ 1 := by
  have h : ∑ i, 2*(a i*b i) ≤ ∑ i, ((a i)^2+(b i)^2) := by
    apply sum_le_sum
    intro i _
    nlinarith [sq_nonneg (a i - b i)]
  rw [← mul_sum, sum_add_distrib] at h
  linarith

/-- Discrepancy accounting at s²=4e. -/
theorem price {ι : Type*} [Fintype ι] (e C : ℝ) (he : 0 < e) (delta : ι → ℝ)
    (low : 2*e ≤ ∑ i, delta i)
    (high : ∀ i, delta i ≤ 8*C*(4*e)*(5*e)) :
    1 ≤ Fintype.card ι * (80*C*e) := by
  have bound := low.trans (sum_le_sum fun i _ => high i)
  rw [sum_const, card_univ, nsmul_eq_mul] at bound
  apply le_of_mul_le_mul_right _ he
  linarith

#print axioms diagonal
#print axioms price
end RankNNCones
