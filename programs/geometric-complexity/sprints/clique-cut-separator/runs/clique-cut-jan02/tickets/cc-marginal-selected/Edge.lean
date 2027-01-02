import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SelectedEdge

/-- Conditioned on one varying label, each singleton is fixed. -/
theorem pinned {I : Type*} [Fintype I] (q z : I → ℝ)
    (hq : ∀ i, 0 < q i) (hz : ∀ i, 0 ≤ z i)
    (ht : (∑ i, q i * z i) = 0) (i : I) : z i = 0 := by
  have h := Finset.single_le_sum (f := fun j => q j * z j)
    (fun j _ => mul_nonneg (hq j).le (hz j)) (Finset.mem_univ i)
  rw [ht] at h
  exact le_antisymm (nonpos_of_mul_nonpos_right h (hq i)) (hz i)

/-- The familiar expression for the weighted mismatch of two bit indicators. -/
theorem mismatch (x y : ℝ) (hx : x*x = x) (hy : y*y = y) :
    (x-y)^2 = x+y-2*x*y := by linarith

/-- Averaging independent choices in the two edge classes recovers
    every linear reading of the original measure, with one common law. -/
theorem two_lists {I J : Type*} [Fintype I] [Fintype J]
    (u : I → ℝ) (v : J → ℝ) (hu : ∑ i, u i = 1) (hv : ∑ j, v j = 1)
    (f : I → ℝ) (g : J → ℝ) :
    (∑ i, ∑ j, u i * v j * (f i + g j)) =
    (∑ i, u i * f i) + (∑ j, v j * g j) := by
  have h (i : I) (j : J) :
      u i * v j * (f i + g j) = u i * f i * v j + u i * (v j * g j) := by ring
  simp_rw [h, Finset.sum_add_distrib, ← Finset.mul_sum, hv, mul_one]
  rw [← Finset.sum_mul, hu, one_mul]

#print axioms pinned
#print axioms mismatch
#print axioms two_lists
end SelectedEdge
