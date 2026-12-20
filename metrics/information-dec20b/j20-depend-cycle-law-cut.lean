import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace CycleCut
open Finset

/-- The agreement mask on two signs cancels all crossing interactions. -/
theorem cancel (c x y : ℝ) : c*x*y+c*x*(-y) = 0 := by ring

/-- Extract one cross summand by alternating both signs. -/
theorem alternating (a b c d : ℝ) :
    (a+b+c+d) - (a+b-c-d) - (a-b+c-d) + (a-b-c+d) = 4*d := by ring

/-- A two-copy variance charge. -/
theorem variance (u v m : ℝ) :
    (u+v-2*m)^2 ≤ 2*((u-m)^2+(v-m)^2) := by nlinarith [sq_nonneg (u-v)]

/-- The Gaussian information increment rearranged. -/
theorem insert (a b c : ℕ → ℝ) (k : ℕ)
    (h : ∀ i, a i + b i = a (i+1) + c i) :
    ∑ i ∈ range k, b i = a k - a 0 + ∑ i ∈ range k, c i := by
  have hh : ∀ i, b i = (a (i+1) - a i) + c i := by
    intro i
    linarith [h i]
  simp_rw [hh]
  rw [sum_add_distrib, sum_range_sub]

/-- Charging the discarded rows. -/
theorem discard {ι : Type} (s : Finset ι) (v : ι → ℝ) (b : ℝ)
    (h : ∀ i ∈ s, b ≤ v i) : (s.card : ℝ)*b ≤ ∑ i ∈ s, v i := by
  simpa only [sum_const, nsmul_eq_mul] using sum_le_sum h

#print axioms cancel
#print axioms alternating
#print axioms variance
#print axioms insert
#print axioms discard
end CycleCut
