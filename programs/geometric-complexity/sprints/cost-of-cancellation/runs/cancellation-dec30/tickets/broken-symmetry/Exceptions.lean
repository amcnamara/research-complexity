import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

/-! Rank accounting for sparse exceptions. No symmetry of the column data is assumed. -/

namespace BrokenSymmetry

open Finset Module
variable {I J V : Type*} [Fintype J] [AddCommGroup V] [Module ℝ V]

/-- Successive tests give independent exceptional columns when each test
is nonzero on its own column and vanishes on all later columns. -/
theorem triangular [Fintype I] [LinearOrder I] (v : I → V) (row : I → V →ₗ[ℝ] ℝ)
    (hit : ∀ i, row i (v i) ≠ 0)
    (drop : ∀ i j, i < j → row i (v j) = 0) :
    LinearIndependent ℝ v := by
  classical
  rw [Fintype.linearIndependent_iff]
  intro w hw i
  by_contra bad
  let S := univ.filter fun j => w j ≠ 0
  have ne : S.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _, bad⟩⟩
  let k := S.min' ne
  have nz := (mem_filter.mp (show k ∈ S from min'_mem S ne)).2
  have eq := congrArg (row k) hw
  rw [map_zero, map_sum, sum_eq_single k] at eq
  · rw [map_smul, smul_eq_mul] at eq
    exact mul_ne_zero nz (hit k) eq
  · intro j _ jk
    by_cases hj : w j = 0
    · rw [hj, zero_smul, map_zero]
    · have le : k ≤ j := min'_le S j (mem_filter.mpr ⟨mem_univ _, hj⟩)
      rw [map_smul, drop k j (lt_of_le_of_ne le (Ne.symm jk)), smul_zero]
  · simp

/-- A factor survives no mixed difference on columns tight at all
stages if each detected coefficient compares together with apart and
the latter is zero or already occurred. -/
theorem noMixed (x : J → ℝ) (active : I → J → ℝ)
    (delta same apart : J → ℝ)
    (nn : ∀ i j, 0 ≤ active i j * x j)
    (tight : ∀ i, ∑ j, active i j * x j = 0)
    (test : ∀ j, delta j ≠ 0 → same j ≠ apart j ∧
      (∃ i, active i j = same j) ∧
      (apart j = 0 ∨ ∃ i, active i j = apart j)) :
    ∑ j, delta j * x j = 0 := by
  apply sum_eq_zero
  intro j _
  by_cases hd : delta j = 0
  · rw [hd, zero_mul]
  by_cases hx : x j = 0
  · rw [hx, mul_zero]
  have vanish (i : I) : active i j = 0 := by
    have h : active i j * x j ≤ ∑ l, active i l * x l :=
      single_le_sum (f := fun l => active i l * x l) (fun l _ => nn i l) (mem_univ j)
    rw [tight i] at h
    exact (mul_eq_zero.mp (le_antisymm h (nn i j))).resolve_right hx
  obtain ⟨diff, ⟨a, ha⟩, hb⟩ := test j hd
  exfalso
  apply diff
  rw [← ha, vanish a]
  rcases hb with z | ⟨b, h⟩
  · exact z.symm
  · exact (vanish b).symm.trans h

/-- Isolated row tests on exceptional column differences give a rank
lower bound even when the exceptional coordinates have arbitrary signs. -/
theorem rankCost [Fintype I] [FiniteDimensional ℝ V] (v : I → V) (row : I → V →ₗ[ℝ] ℝ)
    (hit : ∀ i, row i (v i) ≠ 0)
    (off : ∀ i j, i ≠ j → row i (v j) = 0) :
    Fintype.card I ≤ finrank ℝ V := by
  classical
  have ind : LinearIndependent ℝ v := by
    rw [Fintype.linearIndependent_iff]
    intro w hw i
    have eq := congrArg (row i) hw
    rw [map_zero, map_sum, sum_eq_single i] at eq
    · rw [map_smul, smul_eq_mul] at eq
      exact (mul_eq_zero.mp eq).resolve_right (hit i)
    · intro j _ neq
      rw [map_smul, off i j (Ne.symm neq), smul_zero]
    · simp
  exact ind.fintype_card_le_finrank

#print axioms triangular
#print axioms noMixed
#print axioms rankCost

end BrokenSymmetry
