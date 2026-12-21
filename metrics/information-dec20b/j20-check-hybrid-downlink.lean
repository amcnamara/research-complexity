import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace HybridCheck
open Finset

/-- The entropy price of the chosen string is bounded by its
description cost. Only the positive-probability strings are listed. -/
theorem price {ι : Type} (s : Finset ι) (p w : ι → ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hw : ∀ i ∈ s, 0 < w i)
    (hp1 : ∑ i ∈ s, p i = 1) (hw1 : ∑ i ∈ s, w i ≤ 1) :
    ∑ i ∈ s, p i * Real.log (w i / p i) ≤ 0 := by
  calc
    _ ≤ ∑ i ∈ s, (w i - p i) := by
      refine sum_le_sum fun i hi => ?_
      have hh := Real.log_le_sub_one_of_pos (div_pos (hw i hi) (hp i hi))
      apply (mul_le_mul_of_nonneg_left hh (hp i hi).le).trans
      rw [mul_sub, mul_div_cancel₀ _ (hp i hi).ne', mul_one]
    _ ≤ 0 := by rw [sum_sub_distrib, hp1]; exact sub_nonpos.mpr hw1

/-- After observing a selected index, Jensen introduces a probability
denominator. Weighting by its probability recovers the code price. -/
theorem selection {ι : Type} (s : Finset ι) (p w f : ι → ℝ) (c : ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hw : ∀ i ∈ s, 0 < w i)
    (hp1 : ∑ i ∈ s, p i = 1) (hw1 : ∑ i ∈ s, w i ≤ 1)
    (hj : ∀ i ∈ s, f i ≤ c - Real.log (p i)) :
    ∑ i ∈ s, p i * f i ≤ c - ∑ i ∈ s, p i * Real.log (w i) := by
  have t := price s p w hp hw hp1 hw1
  have e : ∑ i ∈ s, p i * Real.log (w i / p i) =
      ∑ i ∈ s, (p i * Real.log (w i) - p i * Real.log (p i)) := by
    refine sum_congr rfl fun i hi => ?_
    rw [Real.log_div (hw i hi).ne' (hp i hi).ne', mul_sub]
  rw [e, sum_sub_distrib] at t
  calc
    _ ≤ ∑ i ∈ s, p i * (c - Real.log (p i)) :=
      sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hj i hi) (hp i hi).le
    _ ≤ _ := by
      simp only [mul_sub, sum_sub_distrib, ← sum_mul, hp1, one_mul]
      linarith

#print axioms price
#print axioms selection
end HybridCheck
