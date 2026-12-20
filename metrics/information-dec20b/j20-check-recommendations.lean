import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace RecommendationReview
open Finset

/-- Positive rows can be merged across all row groups, at one fixed
column group. A single cut then controls the full marginal residual. -/
theorem marginal {ι : Type*} (s : Finset ι) (a : ι → ℝ) (δ : ℝ)
    (mass : ∑ i ∈ s, a i = 0)
    (cut : ∀ t : Finset ι, t ⊆ s → ∑ i ∈ t, a i ≤ δ) :
    ∑ i ∈ s, |a i| ≤ 2 * δ := by
  classical
  let t := s.filter fun i => 0 ≤ a i
  have h : ∑ i ∈ s, (|a i| + a i) = ∑ i ∈ t, (a i + a i) := by
    unfold t
    rw [sum_filter]
    apply sum_congr rfl
    intro i _
    split
    next hx => rw [abs_of_nonneg hx]
    next hx => rw [abs_of_neg (lt_of_not_ge hx), neg_add_cancel]
  rw [sum_add_distrib, sum_add_distrib, mass] at h
  linarith [cut t (filter_subset _ _)]

/-- A sign test from a left bucket loses at most the sum of the
absolute errors of its target and supply coefficients after evaluation. -/
theorem sign (x y u v : ℝ) :
    max (x-y) 0 - (if v < u then x-y else 0) ≤ |x-u| + |y-v| := by
  have hx := le_abs_self (x-u)
  have hy := le_abs_self (y-v)
  have hx' := neg_le_abs (x-u)
  have hy' := neg_le_abs (y-v)
  have h := add_nonneg (abs_nonneg (x-u)) (abs_nonneg (y-v))
  split <;> rw [sub_le_iff_le_add] <;> apply max_le <;> linarith

#print axioms marginal
#print axioms sign
end RecommendationReview
