import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace Overlap
open Finset

/-- Retained mass and its weighted standard deviation form a planar vector. -/
theorem retained {ι : Type} [Fintype ι] (r d a : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (h : ∀ i, r i ^ 2 + d i ^ 2 = a i ^ 2) :
    (∑ i, r i) ^ 2 + (∑ i, d i) ^ 2 ≤ (∑ i, a i) ^ 2 := by
  simp only [sq, sum_mul, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  apply sum_le_sum
  intro j _
  have hs : (r i * r j + d i * d j) ^ 2 ≤ (a i * a j) ^ 2 := by
    rw [mul_pow, ← h i, ← h j]
    nlinarith [sq_nonneg (r i * d j - d i * r j)]
  nlinarith [mul_nonneg (ha i) (ha j)]

#print axioms retained
end Overlap
