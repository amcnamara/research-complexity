import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CollisionSamples

/-- The midpoint cannot have nearly the same collision as both endpoints
when the endpoints concentrate on different letters. -/
theorem separate {ι : Type*} [DecidableEq ι] (s : Finset ι) (p q : ι → ℝ)
    (i j : ι) (hi : i ∈ s) (hj : j ∈ s) (hne : i ≠ j)
    (ha : 3/5 ≤ p i - q i) (hb : 3/5 ≤ q j - p j) :
    (9:ℝ)/50 ≤ ((∑ x ∈ s, p x ^ 2) + (∑ x ∈ s, q x ^ 2))/2 -
      ∑ x ∈ s, ((p x + q x)/2)^2 := by
  have hid : 2*((∑ x ∈ s, p x ^ 2) + (∑ x ∈ s, q x ^ 2)) -
      4 * (∑ x ∈ s, ((p x + q x)/2)^2) = ∑ x ∈ s, (p x - q x)^2 := by
    simp only [← Finset.sum_add_distrib, Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro x _
    ring
  have hsub : ({i, j} : Finset ι) ⊆ s := by
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl
    · exact hi
    · exact hj
  have ht : ∑ x ∈ ({i, j} : Finset ι), (p x - q x)^2 ≤ ∑ x ∈ s, (p x - q x)^2 :=
    Finset.sum_le_sum_of_subset_of_nonneg hsub fun _ _ _ => sq_nonneg _
  simp only [Finset.sum_pair hne] at ht
  nlinarith [sq_nonneg (p i - q i - 3/5), sq_nonneg (q j - p j - 3/5)]

#print axioms separate
end CollisionSamples
