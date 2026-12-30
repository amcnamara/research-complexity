import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

/-! Cost of passing from one apex activation to the common base activation. -/
namespace PackedAncestor
open Submodule Module

variable {ι : Type} {E : Type} [AddCommGroup E] [Module ℝ E]

/-- Use one common facet normal for the whole family. The raw rows are
    the direct terms after projection. The two subtractions express the
    slot equations on the apex and the change on crossing the facet. -/
theorem rank_transfer [FiniteDimensional ℝ E] (raw apex base : ι → E) (n : E) (hn : n ≠ 0)
    (wire : ∀ i, raw i - apex i ∈ span ℝ (Set.range apex))
    (wall : ∀ i, apex i - base i ∈ ℝ ∙ n) :
    finrank ℝ (span ℝ (Set.range raw)) ≤ finrank ℝ (span ℝ (Set.range base)) + 1 := by
  have ra : span ℝ (Set.range raw) ≤ span ℝ (Set.range apex) := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    have a : apex i ∈ span ℝ (Set.range apex) := subset_span (Set.mem_range_self i)
    exact sub_add_cancel (raw i) (apex i) ▸
      (span ℝ (Set.range apex)).add_mem (wire i) a
  have ab : span ℝ (Set.range apex) ≤ span ℝ (Set.range base) ⊔ ℝ ∙ n := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact mem_sup.mpr ⟨base i, subset_span (Set.mem_range_self i),
      apex i - base i, wall i, add_sub_cancel _ _⟩
  have r := Submodule.finrank_mono (ra.trans ab)
  have s := Submodule.finrank_add_le_finrank_add_finrank (span ℝ (Set.range base)) (ℝ ∙ n)
  rw [finrank_span_singleton hn] at s
  exact r.trans s

/-- The off-diagonal block projections leave only one exceptional direction.
    Independence of that direction from the listed space completes avoidance. -/
theorem avoidance {F : Type} [AddCommGroup F] [Module ℝ F]
    (L : E →ₗ[ℝ] F) (T V : Submodule ℝ E) (n : E)
    (image : Disjoint (T.map L) (V.map L))
    (lost : T ⊓ LinearMap.ker L ≤ ℝ ∙ n)
    (good : n ∉ V) : Disjoint T V := by
  apply disjoint_def.mpr
  intro x xt xv
  have hz : L x = 0 :=
    disjoint_def.mp image (L x) (mem_map_of_mem xt) (mem_map_of_mem xv)
  obtain ⟨c, hc⟩ := mem_span_singleton.mp (lost (show x ∈ T ⊓ LinearMap.ker L from
    ⟨xt, LinearMap.mem_ker.mpr hz⟩))
  by_cases h : c = 0
  · rw [← hc, h, zero_smul]
  · exfalso
    apply good
    have hv := V.smul_mem c⁻¹ xv
    rwa [← hc, inv_smul_smul₀ h] at hv

#print axioms rank_transfer
#print axioms avoidance
end PackedAncestor
