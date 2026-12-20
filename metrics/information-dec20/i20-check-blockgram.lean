import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace FullContrast
open Finset

/-- Two signs of the missing-direction test on all subsets force agreement
in mean absolute value, even if the tested block set depends on the score. -/
theorem bothSigns {I : Type*} [Fintype I] (z : I → ℝ) (c : ℝ)
    (upper : ∀ s : Finset I, ∑ i ∈ s, z i ≤ c)
    (lower : ∀ s : Finset I, ∑ i ∈ s, -z i ≤ c) :
    ∑ i, |z i| ≤ 2*c := by
  classical
  have eq (i : I) : |z i| =
      (if 0 ≤ z i then z i else 0) + (if z i < 0 then -z i else 0) := by
    rcases le_or_gt 0 (z i) with h | h
    · rw [abs_of_nonneg h, if_pos h, if_neg (not_lt.mpr h), add_zero]
    · rw [abs_of_neg h, if_neg (not_le.mpr h), if_pos h, zero_add]
  simp_rw [eq]
  rw [sum_add_distrib, ← sum_filter, ← sum_filter, two_mul]
  exact add_le_add (upper _) (lower _)

#print axioms bothSigns
end FullContrast
