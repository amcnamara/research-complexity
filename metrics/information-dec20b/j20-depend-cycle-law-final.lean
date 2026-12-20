import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace CycleGluing
open Finset

/-- The product cut survives any positive diagonal coordinate balance. -/
theorem balance {ι : Type} (s : Finset ι) (x y d : ι → ℝ)
    (h : ∀ i ∈ s, d i ≠ 0) :
    ∑ i ∈ s, (d i*x i)*(y i / d i) = ∑ i ∈ s, x i*y i := by
  apply sum_congr rfl
  intro i hi
  have := h i hi
  field_simp
  ring

/-- Use the low-eigenvalue portion itself as the vector in the dual test. -/
theorem low (x y : ℝ) (hy : 0 ≤ y) (h : x^2 ≤ x*y) :
    x ≤ y := by nlinarith

/-- Squared variation on adding a fair bit. -/
theorem split (x y m : ℝ) :
    ((x-m)^2+(y-m)^2)/2 = ((x+y)/2-m)^2+(x-y)^2/4 := by ring

/-- A PSD matrix in eigen-coordinates has squared Hilbert-Schmidt norm
    at most the square of its trace. -/
theorem eigen {ι : Type} (s : Finset ι) (x : ι → ℝ) (hx : ∀ i ∈ s, 0 ≤ x i) :
    ∑ i ∈ s, (x i)^2 ≤ (∑ i ∈ s, x i)^2 := by
  rw [sq, sum_mul]
  apply sum_le_sum
  intro i hi
  rw [sq]
  exact mul_le_mul_of_nonneg_left (single_le_sum hx hi) (hx i hi)

/-- The projection is allowed to depend on the mask.
    Flatten the two matrix indices into a single coordinate type. -/
theorem adaptive {ι κ : Type} (s : Finset ι) (t : Finset κ)
    (a b p : ι × κ → ℝ) (r : ℝ)
    (hp : ∀ i ∈ s, ∑ j ∈ t, (p (i,j))^2 ≤ r) :
    (∑ z ∈ s ×ˢ t, p z * (a z-b z))^2 ≤
      ((s.card : ℝ)*r) * ∑ z ∈ s ×ˢ t, (a z-b z)^2 := by
  apply le_trans (sum_mul_sq_le_sq_mul_sq (s ×ˢ t) p (fun z => a z-b z))
  apply mul_le_mul_of_nonneg_right _ (sum_nonneg (fun _ _ => sq_nonneg _))
  rw [sum_product]
  simpa using sum_le_sum hp

#print axioms balance
#print axioms low
#print axioms split
#print axioms eigen
#print axioms adaptive
end CycleGluing
