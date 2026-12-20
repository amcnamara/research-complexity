import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace CollisionBit

/-- A class with nearly constant report ratios has small chi-square divergence. -/
theorem coarse {ι : Type*} (s : Finset ι) (q f : ι → ℝ) (u : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i) (h : ∑ i ∈ s, q i = 1)
    (hl : ∀ i ∈ s, -u ≤ f i - 1) (hr : ∀ i ∈ s, f i - 1 ≤ u) :
    ∑ i ∈ s, q i * (f i - 1)^2 ≤ u^2 := by
  calc
    _ ≤ ∑ i ∈ s, q i * u^2 := by
      apply Finset.sum_le_sum
      intro i hi
      apply mul_le_mul_of_nonneg_left _ (hq i hi)
      nlinarith [mul_nonneg (sub_nonneg.mpr (hl i hi)) (sub_nonneg.mpr (hr i hi))]
    _ = _ := by rw [← Finset.sum_mul, h, one_mul]

/-- Diagonal and disjoint mutual selections bound the second moment,
after clearing the common denominator. -/
theorem count (a : ℝ) (ha : 1 ≤ a) :
    a^4 + a^2 * (a-1)^2 ≤ 2*a^4 := by
  nlinarith [mul_le_mul_of_nonneg_left ha (sq_nonneg a)]

#print axioms coarse
#print axioms count
end CollisionBit
