import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AxisCheck
open Finset

-- Each atom represents a comparison of one source and its successor.
-- An event with conditional name mass at least one may split across atoms.
theorem noBigLoss {ι : Type} (all forced : Finset ι)
    (w x y d : ι → ℝ) (M : ℝ) (mp : 0 ≤ M)
    (sub : forced ⊆ all) (wp : ∀ i ∈ all, 0 ≤ w i)
    (balance : ∑ i ∈ all, w i * x i = ∑ i ∈ all, w i * y i)
    (nonneg : ∀ i ∈ all, 0 ≤ x i + d i - y i)
    (budget : (∑ i ∈ all, w i * d i) < M)
    (big : ∀ i ∈ forced, M ≤ x i + d i - y i) :
    (∑ i ∈ forced, w i) < 1 := by
  by_contra h
  have contradiction : M ≤ ∑ i ∈ all, w i * d i := by
    calc
      M ≤ (∑ i ∈ forced, w i) * M := by
        simpa using mul_le_mul_of_nonneg_right (le_of_not_gt h) mp
      _ = ∑ i ∈ forced, w i * M := sum_mul _ _ _
      _ ≤ ∑ i ∈ forced, w i * (x i + d i - y i) := by
        exact sum_le_sum fun i hi =>
          mul_le_mul_of_nonneg_left (big i hi) (wp i (sub hi))
      _ ≤ ∑ i ∈ all, w i * (x i + d i - y i) :=
        sum_le_sum_of_subset_of_nonneg sub (fun i hi _ => mul_nonneg (wp i hi) (nonneg i hi))
      _ = _ := by
        simp only [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib]
        rw [balance]
        ring
  exact (not_le.mpr budget) contradiction

-- With no wrap, the number of intervals crossing a test point reduces
-- to the correction at the unique cut. The positions can be arbitrary.
theorem crossing {ι : Type} (S : Finset ι)
    (w x y z : ι → ℝ) (F : ℝ → ℝ)
    (balance : ∑ i ∈ S, w i * F (x i) = ∑ i ∈ S, w i * F (y i)) :
    (∑ i ∈ S, w i * (F (x i) - F (z i))) =
      ∑ i ∈ S, w i * (F (y i) - F (z i)) := by
  simp only [mul_sub, sum_sub_distrib, balance]

-- One extra predecessor suffices at the minimum supported bad key.
theorem descend (bad : Finset ℕ)
    (pred : ∀ k ∈ bad, ∃ j ∈ bad, j < k) : bad = ∅ := by
  by_contra h
  obtain ⟨k,hk,hmin⟩ := exists_min_image bad id (nonempty_iff_ne_empty.mpr h)
  obtain ⟨j,hj,hlt⟩ := pred k hk
  exact (not_le.mpr hlt) (hmin j hj)

#print axioms noBigLoss
#print axioms crossing
#print axioms descend
end AxisCheck
