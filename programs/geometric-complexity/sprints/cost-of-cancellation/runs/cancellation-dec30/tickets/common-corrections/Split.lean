import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace CommonCorrections
open Finset Module

variable {U H V : Type} [AddCommGroup U] [Module ℝ U]
  [AddCommGroup H] [Module ℝ H] [AddCommGroup V] [Module ℝ V]

/-- At one reference row the common part drops out for two
    columns from the same class. A change of payload must be read
    in the complementary map, including all its signed sums. -/
theorem reference (C P : U →ₗ[ℝ] H) (x y : U) (a b z : H)
    (hx : C x = 0) (hy : C y = 0)
    (ex : C x + P x = a-z) (ey : C y + P y = b-z) :
    P (x-y) = a-b := by
  rw [hx, zero_add] at ex
  rw [hy, zero_add] at ey
  rw [map_sub, ex, ey, sub_sub_sub_cancel_right]

/-- The signed sum can use a factor of smaller rank than the
    collection of slots producing it. -/
theorem projected [FiniteDimensional ℝ U]
    (A : U →ₗ[ℝ] V) (B : V →ₗ[ℝ] H) :
    finrank ℝ (LinearMap.range (B.comp A)) ≤ finrank ℝ (LinearMap.range A) := by
  rw [LinearMap.range_comp]
  exact Submodule.finrank_map_le B _

/-- Any choice of pivots supported on at most L selector groups each
    controls the sum of the group ranks. -/
theorem multiplicity {ι κ : Type} [Fintype ι] [Fintype κ]
    (A : ι → κ → ℕ) (rank : ι → ℕ) (L : ℕ)
    (rows : ∀ i, rank i ≤ ∑ j, A i j)
    (cols : ∀ j, (∑ i, A i j) ≤ L) :
    (∑ i, rank i) ≤ Fintype.card κ * L := by
  calc
    _ ≤ ∑ i, ∑ j, A i j := sum_le_sum fun i _ => rows i
    _ = ∑ j, ∑ i, A i j := sum_comm
    _ ≤ ∑ _j : κ, L := sum_le_sum fun j _ => cols j
    _ = _ := by simp

/-- With an independent coordinate for each target and each level,
    distinct prefix changes from the shortest to a longer length
    are independent even across the different targets. -/
theorem prefixes {ι κ : Type} [Fintype ι] [DecidableEq κ]
    (cell : ι → κ) (len : ι → ℕ) (base : κ → ℕ)
    (higher : ∀ i, base (cell i) < len i)
    (distinct : ∀ i j, cell i = cell j → len i = len j → i = j) :
    LinearIndependent ℝ (fun i => fun a : κ × ℕ =>
      if cell i = a.1 ∧ base a.1 < a.2 ∧ a.2 ≤ len i then (1:ℝ) else 0) := by
  classical
  apply Fintype.linearIndependent_iff.mpr
  intro c h i
  by_contra bad
  let s := univ.filter fun j => c j ≠ 0
  have si : i ∈ s := mem_filter.mpr ⟨mem_univ _, bad⟩
  obtain ⟨a, ha, big⟩ := exists_max_image s len ⟨i, si⟩
  have nz := (mem_filter.mp ha).2
  have atA := congrFun h (cell a, len a)
  simp only [sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at atA
  rw [sum_eq_single a] at atA
  · simp [higher a] at atA
    exact nz atA
  · intro j _ ne
    by_cases hc : c j = 0
    · simp [hc]
    · have le := big j (mem_filter.mpr ⟨mem_univ _, hc⟩)
      split
      · rename_i hh
        exact (ne (distinct _ _ hh.1 (le_antisymm le hh.2.2))).elim
      · exact mul_zero _
  · simp

#print axioms reference
#print axioms projected
#print axioms multiplicity
#print axioms prefixes
end CommonCorrections
