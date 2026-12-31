import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! One step in the greedy selection of sign patterns. Matrices are stored by
columns. The substitute outside vector may be real, arbitrary and signal dependent. -/
namespace MixedDiscrepancy
open Module Submodule

variable {E J : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E] [Fintype J]

theorem step (old new : Submodule ℝ (J → E)) (le : old ≤ new)
    (s t : E) (f : E →ₗ[ℝ] ℝ)
    (hs : f s = 1) (ht : f t = 0) (prior : ∀ x ∈ old, ∀ j, f (x j) = 0)
    (R : Set (J → ℝ))
    (rows : ∀ u ∈ R, ∃ v : J → ℝ, (fun j => u j • s - v j • t) ∈ new) :
    finrank ℝ (span ℝ R) + finrank ℝ old ≤ finrank ℝ new := by
  let g : new →ₗ[ℝ] (J → ℝ) :=
    { toFun := fun x j => f (x.val j)
      map_add' := by intros; ext; simp
      map_smul' := by intros; ext; simp }
  have image : span ℝ R ≤ LinearMap.range g := by
    apply span_le.mpr
    intro u hu
    obtain ⟨v, hv⟩ := rows u hu
    refine ⟨⟨_, hv⟩, ?_⟩
    funext j
    change f (u j • s - v j • t) = u j
    simp [hs, ht]
  have kill (x : old) : Submodule.inclusion le x ∈ LinearMap.ker g := by
    apply LinearMap.mem_ker.mpr
    funext j
    exact prior _ x.property j
  let i := (Submodule.inclusion le).codRestrict (LinearMap.ker g) kill
  have inj : Function.Injective i := by
    intro x y h
    exact Subtype.ext (congrArg (fun v : LinearMap.ker g => v.val.val) h)
  rw [← g.finrank_range_add_finrank_ker]
  exact Nat.add_le_add (finrank_mono image) (LinearMap.finrank_le_finrank_of_injective inj)

#print axioms step
end MixedDiscrepancy
