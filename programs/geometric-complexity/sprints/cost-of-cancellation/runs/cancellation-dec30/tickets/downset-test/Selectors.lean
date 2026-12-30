import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace DownsetTest

open Finset

/-- Values of integral affine barycentric coordinates at a Boolean input. -/
def penalty {ι : Type} [Fintype ι] (c : ι → ℤ) : ℤ :=
  ∑ i, c i * (c i - 1)

theorem term (z : ℤ) : 0 ≤ z * (z-1) := by
  by_cases h : 1 ≤ z
  · exact mul_nonneg (by omega) (by omega)
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem reject {ι : Type} [Fintype ι] (c : ι → ℤ) :
    0 ≤ penalty c := sum_nonneg (fun _ _ => term _)

/-- The exact zero set. No sign constraint is imposed on the coordinates. -/
theorem isolate {ι : Type} [Fintype ι] (c : ι → ℤ) (unit : ∑ i, c i = 1) :
    penalty c = 0 ↔ ∃ j, c j = 1 ∧ ∀ i, i ≠ j → c i = 0 := by
  classical
  constructor
  · intro h
    have binary (i : ι) : c i = 0 ∨ c i = 1 := by
      have eq := (sum_eq_zero_iff_of_nonneg (s := univ)
        (f := fun j => c j * (c j - 1)) (fun _ _ => term _)).mp h i (mem_univ i)
      exact (mul_eq_zero.mp eq).imp_right sub_eq_zero.mp
    obtain ⟨j, hj⟩ : ∃ j, c j ≠ 0 := by
      by_contra none
      have empty (i : ι) : c i = 0 := by
        by_contra hi
        exact none ⟨i, hi⟩
      simp [empty] at unit
    have one := (binary j).resolve_left hj
    refine ⟨j, one, ?_⟩
    have erase : ∑ i ∈ univ.erase j, c i = 0 := by
      have eq := sum_erase_add _ c (mem_univ j)
      omega
    intro i ne
    exact (sum_eq_zero_iff_of_nonneg (s := univ.erase j) (f := c)
      (fun l _ => by have := binary l; omega)).mp erase i (mem_erase.mpr ⟨ne, mem_univ i⟩)
  · rintro ⟨j, one, rest⟩
    apply sum_eq_zero
    intro i _
    by_cases eq : i = j
    · simp [eq, one]
    · simp [rest i eq]

#print axioms reject
#print axioms isolate

end DownsetTest
