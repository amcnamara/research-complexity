import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace AdaptiveMenuCheck
open Finset

/-- Reorder the rows of the reversal target. The normalized kernel
vector has a coordinate of absolute value one at the selected row.
A bound on the entrywise discrepancy must pay for this coordinate. -/
theorem reversal {α : Type} [Fintype α] [DecidableEq α]
    (a x : α → ℝ) (i : α) (ε : ℝ)
    (hk : ∑ j, a j * x j = 0)
    (hd : ∀ j, |(if i = j then 1 else 0) - a j| ≤ ε)
    (hu : ∀ j, |x j| ≤ 1) (hi : |x i| = 1) :
    1 ≤ Fintype.card α * ε := by
  have e : ∑ j, ((if i = j then 1 else 0) - a j) * x j = x i := by
    simp only [sub_mul, sum_sub_distrib, hk, sub_zero]
    simp [ite_mul]
  calc
    1 = |∑ j, ((if i = j then 1 else 0) - a j) * x j| := by rw [e, hi]
    _ ≤ ∑ j, |((if i = j then 1 else 0) - a j) * x j| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _j : α, ε := by
      refine sum_le_sum fun j _ => ?_
      rw [abs_mul]
      exact (mul_le_of_le_one_right (abs_nonneg _) (hu j)).trans (hd j)
    _ = _ := by simp

/-- A common count mass can be coupled first, independently of the
continuation. The risk condition is only required where the mass is used. -/
theorem firstMismatch {α : Type} [Fintype α]
    (w d : α → ℝ) (r δ : ℝ) (hw : ∀ i, 0 ≤ w i)
    (hlo : 1 - δ ≤ ∑ i, w i) (hhi : ∑ i, w i ≤ 1)
    (hr : 0 ≤ r) (hd : ∀ i, 0 < w i → d i ≤ r) :
    1 - (∑ i, w i) + (∑ i, w i * d i) ≤ δ + r := by
  have hb : (∑ i, w i * d i) ≤ ∑ i, w i * r := by
    refine sum_le_sum fun i _ => ?_
    rcases (hw i).eq_or_lt with h|h
    · simp [← h]
    · exact mul_le_mul_of_nonneg_left (hd i h) (hw i)
  rw [← sum_mul] at hb
  linarith [hb.trans (mul_le_of_le_one_left hr hhi)]

#print axioms reversal
#print axioms firstMismatch
end AdaptiveMenuCheck
