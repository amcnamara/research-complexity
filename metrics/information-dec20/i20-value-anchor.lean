import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueAnchor
open Finset

/-- A successful anchor dominates one path only. The unscaled
exceptional mass of *every* path survives conditioning on the union.
A later replacement law can lose at most its positive-part deficit. -/
theorem preserved {I : Type} [Fintype I] (a : ℝ)
    (flag target actual replacement : I → ℝ)
    (ha : a ≤ 1) (nn : ∀ i, 0 ≤ actual i)
    (subset : ∀ i, flag i ≤ a * actual i)
    (dom : ∀ i, flag i ≤ target i) :
    ∑ i, flag i ≤ ∑ i, min (target i) (replacement i) +
      ∑ i, max (actual i - replacement i) 0 := by
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro i _
  have bound : flag i ≤ actual i :=
    (subset i).trans (mul_le_of_le_one_left (nn i) ha)
  rcases le_total (target i) (replacement i) with h | h
  · rw [min_eq_left h]
    exact (dom i).trans (le_add_of_nonneg_right (le_max_right _ _))
  · rw [min_eq_right h]
    linarith only [bound, le_max_left (actual i - replacement i) 0]

/-- Sum the anchor-specific bounds for a fixed completed baseline cell,
with probabilities still multiplied by the union mass. -/
theorem baseline {I : Type} [Fintype I] (mass : I → ℝ)
    (target : ℝ) (anchor : ∀ i, mass i ≤ target) :
    ∑ i, mass i ≤ (Fintype.card I : ℝ) * target := by
  simpa using (sum_le_sum (s := univ) fun i _ => anchor i)

#print axioms preserved
#print axioms baseline
end ValueAnchor
