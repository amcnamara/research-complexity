import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SharedSources
open Finset

/-- A simultaneous choice of physical label sets with common density.
The high-load set depends on the whole choice. -/
theorem highLoad {I J : Type} [DecidableEq J] (splits : Finset I)
    (labels : Finset J) (used : I → Finset J) (η : ℝ)
    (pos : 0 < splits.card) (sub : ∀ s ∈ splits, used s ⊆ labels)
    (dense : ∀ s ∈ splits, η * labels.card ≤ ((used s).card : ℝ)) :
    let count (j : J) := ∑ s ∈ splits, if j ∈ used s then (1 : ℝ) else 0
    let hot := labels.filter fun j => η * splits.card / 2 ≤ count j
    η * labels.card ≤ (2-η) * hot.card := by
  intro count hot
  have low : ∑ _s ∈ splits, η * labels.card ≤ ∑ j ∈ labels, count j := by
    unfold count
    rw [sum_comm]
    apply sum_le_sum
    intro i hi
    rw [← sum_filter, filter_mem_eq_inter, inter_eq_right.mpr (sub i hi)]
    simpa using dense i hi
  rw [sum_const, nsmul_eq_mul] at low
  have bound (j : J) : count j ≤ (splits.card : ℝ) := by
    calc
      count j ≤ ∑ _i ∈ splits, (1:ℝ) := sum_le_sum fun i _ => by split <;> simp
      _ = _ := by simp
  have upper : ∑ j ∈ labels, count j ≤
      ∑ j ∈ labels, (η * splits.card / 2 +
        (if η * splits.card / 2 ≤ count j then (1:ℝ) else 0) *
        (splits.card - η * splits.card / 2)) := by
    apply sum_le_sum
    intro j _
    split
    · linarith [bound j]
    · linarith
  rw [sum_add_distrib, ← sum_mul, ← sum_filter] at upper
  simp only [sum_const, nsmul_eq_mul, mul_one] at upper
  have comb := low.trans upper
  apply le_of_mul_le_mul_left _ (show (0:ℝ) < splits.card by exact_mod_cast pos)
  unfold hot
  linarith

#print axioms highLoad
end SharedSources
