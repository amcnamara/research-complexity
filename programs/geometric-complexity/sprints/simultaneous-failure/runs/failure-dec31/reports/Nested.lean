import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local checks for the nested two-intersection tests. -/
namespace NestedPrices
open Finset

theorem loss (t z : ℤ) : 0 ≤ (t-z)*(t-z-1) := by
  by_cases h : t ≤ z
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem slice (t : ℤ) :
    (t-1)*(t-1-1) = (t-1)*(t-2) ∧ (t-t)*(t-t-1) = 0 := by
  constructor <;> ring

theorem tight {I : Type*} [Fintype I] (u y : I → ℝ)
    (hu : ∀ i, 0 ≤ u i) (hy : ∀ i, 0 ≤ y i)
    (hz : ∑ i, u i*y i = 0) (i : I) (hi : 0 < u i) : y i = 0 := by
  have hi' := single_le_sum (f := fun j => u j * y j)
    (fun j _ => mul_nonneg (hu j) (hy j)) (mem_univ i)
  have he : u i * y i = 0 := le_antisymm (hi'.trans hz.le) (mul_nonneg (hu i) (hy i))
  exact (mul_eq_zero.mp he).resolve_left hi.ne'

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- Under the restriction at the last nonzero coefficient, every other
    summand has either a zero scalar or a zero image. -/
theorem last_image {k : ℕ} (Y : Fin k → V) (T : Fin k → V →ₗ[ℝ] W)
    (vanish : ∀ i j, i < j → T j (Y i) = 0)
    (a : Fin k → ℝ) (ha : ∃ i, a i ≠ 0) :
    ∃ j, a j ≠ 0 ∧ T j (∑ i, a i • Y i) = a j • T j (Y j) := by
  classical
  let S := univ.filter (fun i => a i ≠ 0)
  have hn : S.Nonempty := by simpa [S, Finset.Nonempty] using ha
  let j := S.max' hn
  have mem : j ∈ S := max'_mem _ _
  refine ⟨j, (mem_filter.mp mem).2, ?_⟩
  rw [map_sum, sum_eq_single j, map_smul]
  · intro i _ hij
    by_cases h : a i = 0
    · simp [h]
    have il : i ≤ j := le_max' S i (mem_filter.mpr ⟨mem_univ _, h⟩)
    rw [map_smul, vanish i j (lt_of_le_of_ne il hij), smul_zero]
  · simp

#print axioms NestedPrices.loss
#print axioms NestedPrices.slice
#print axioms NestedPrices.tight
#print axioms NestedPrices.last_image
end NestedPrices
