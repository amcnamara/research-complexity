import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Algebra.BigOperators.Module

namespace PriceColumns

open Finset Submodule

variable {I E : Type} [Fintype I] [AddCommGroup E] [Module ℝ E]

/-- Write a raw price reading as a sum using one of two fixed columns per
    strict gate. The term at a tied gate vanishes identically. -/
theorem strictSum [DecidableEq I] (g : I → ℝ) (A : (I → ℝ) →ₗ[ℝ] (I → ℝ)) :
    g - A (fun i => max (g i) 0) =
      ∑ i ∈ univ.filter (fun i => g i ≠ 0),
        g i • (if 0 < g i then (Pi.single i 1 : I → ℝ) - A (Pi.single i 1 : I → ℝ)
               else (Pi.single i 1 : I → ℝ)) := by
  have expand (v : I → ℝ) : v = ∑ i, v i • (Pi.single i 1 : I → ℝ) := by
    funext j
    simp [Finset.sum_apply, Pi.single_apply]
  conv_lhs =>
    lhs
    rw [expand g]
  conv_lhs =>
    rhs
    arg 2
    rw [expand (fun i => max (g i) 0)]
  rw [map_sum, ← sum_sub_distrib, sum_filter]
  apply sum_congr rfl
  intro i _
  rcases lt_trichotomy (g i) 0 with h | h | h
  · simp [max_eq_right h.le, h.ne, not_lt.mpr h.le]
  · simp [h]
  · simp [max_eq_left h.le, h.ne', h, smul_sub]

omit [Fintype I] in
/-- Translate to a maximizing point strict on every row outside the
    whole-face tight set. Work in the direction space, so equations have
    disappeared. A kernel direction admits a small feasible step. -/
private theorem smallStep (row : I → E →ₗ[ℝ] ℝ) (s : I → ℝ)
    (feas : ∀ i, 0 ≤ s i) (v : E) (zero : ∀ i, s i = 0 → row i v = 0)
    (B : Finset I) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ d : ℝ, 0 ≤ d → d ≤ δ → ∀ i ∈ B, d * row i v ≤ s i := by
  classical
  induction B using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert i B _ ih =>
    obtain ⟨δ, hp, rest⟩ := ih
    by_cases h : 0 < row i v
    · have pos : 0 < s i := (feas i).lt_of_ne (fun he => h.ne (zero i he.symm).symm)
      refine ⟨min δ (s i / row i v), lt_min hp (div_pos pos h), ?_⟩
      intro d hd hl j hj
      rcases mem_insert.mp hj with rfl | hj
      · exact (le_div_iff₀ h).mp (le_trans hl (min_le_right _ _))
      · exact rest d hd (le_trans hl (min_le_left _ _)) j hj
    · refine ⟨δ, hp, ?_⟩
      intro d hd hl j hj
      rcases mem_insert.mp hj with rfl | hj
      · exact le_trans (mul_nonpos_of_nonneg_of_nonpos hd (le_of_not_gt h)) (feas _)
      · exact rest d hd hl j hj

/-- No bound on a fiber, no pointedness and no rank requirement on rows. -/
theorem tightSpan (row : I → E →ₗ[ℝ] ℝ) (s : I → ℝ) (f : E →ₗ[ℝ] ℝ)
    (feas : ∀ i, 0 ≤ s i) (opt : ∀ v, (∀ i, row i v ≤ s i) → f v ≤ 0) :
    f ∈ span ℝ (Set.range fun i : {i // s i = 0} => row i.val) := by
  have sign (v : E) (zero : ∀ i, s i = 0 → row i v = 0) : f v ≤ 0 := by
    obtain ⟨δ, hp, h⟩ := smallStep row s feas v zero univ
    have hδ := opt (δ • v) (by
      intro i
      simpa using h δ hp.le le_rfl i (mem_univ _))
    rw [map_smul, smul_eq_mul] at hδ
    exact nonpos_of_mul_nonpos_right hδ hp
  apply mem_span_of_iInf_ker_le_ker
  intro v hv
  have zero (i) (hi : s i = 0) : row i v = 0 :=
    (Submodule.mem_iInf _).mp hv ⟨i,hi⟩
  exact LinearMap.mem_ker.mpr (le_antisymm (sign v zero)
    (by simpa using sign (-v) (fun i hi => by simp [zero i hi])))

#print axioms strictSum
#print axioms tightSpan
end PriceColumns
