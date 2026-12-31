import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- The recovered component sums to one. Each group sees that component
   with squared attenuation at most h. No sign condition on the summands. -/
namespace RestrictionCone
open Finset

theorem energy {ι : Type} (s : Finset ι) (a E : ι → ℝ) (h : ℝ)
    (total : ∑ i ∈ s, a i = 1)
    (thin : ∀ i ∈ s, (a i)^2 ≤ h * E i) :
    1 ≤ (s.card : ℝ) * h * ∑ i ∈ s, E i := by
  let n := (s.card : ℝ)
  have hn : 0 < n := by
    have hs : s.Nonempty := by
      by_contra h0
      rw [Finset.not_nonempty_iff_eq_empty.mp h0, Finset.sum_empty] at total
      exact zero_ne_one total
    exact Nat.cast_pos.mpr (card_pos.mpr hs)
  have each : ∀ i ∈ s, (2*n) * a i ≤ 1 + (n^2*h) * E i := by
    intro i hi
    have aux := mul_le_mul_of_nonneg_left (thin i hi) (sq_nonneg n)
    nlinarith [sq_nonneg (n * a i - 1)]
  have H := sum_le_sum each
  rw [← mul_sum, total, sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum] at H
  change 2*n*1 ≤ n*1 + n^2*h*(∑ i ∈ s, E i) at H
  change 1 ≤ n*h*(∑ i ∈ s, E i)
  apply le_of_mul_le_mul_left _ hn
  nlinarith

#print axioms energy
end RestrictionCone
