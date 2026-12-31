import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Projection
import Mathlib.Data.Real.Basic
open Submodule LinearMap Module

namespace CommonBatches
noncomputable section
open scoped Classical

variable {Q I Y E V : Type} [Fintype Q] [AddCommGroup Y] [Module ℝ Y]
    [AddCommGroup E] [Module ℝ E] [AddCommGroup V] [Module ℝ V]

/-- F stacks all lifts of this batch. A different common D may be chosen for
    each system of scalar multipliers. All coefficients in F stay fixed. -/
theorem freeScalars (F : (Q → Y) →ₗ[ℝ] E) (B : Q → Y →ₗ[ℝ] V)
    (nz : ∀ q, Function.Injective (B q)) :
    (∀ w : Q → ℝ, ∃ D : E →ₗ[ℝ] V, ∀ z : Q → Y,
      D (F z) = ∑ q, w q • B q (z q)) ↔ Function.Injective F := by
  constructor
  · intro all
    apply ker_eq_bot.mp
    apply ker_eq_bot'.mpr
    intro z hz
    funext i
    obtain ⟨D,hD⟩ := all (fun q => if q = i then 1 else 0)
    have h := hD z
    simp [hz, ite_smul] at h
    apply nz i
    exact h.symm.trans (map_zero (B i)).symm
  · intro inj w
    obtain ⟨G,hG⟩ := F.exists_leftInverse_of_injective (ker_eq_bot.mpr inj)
    let T : (Q → Y) →ₗ[ℝ] V := ∑ q, w q • (B q).comp (LinearMap.proj q)
    refine ⟨T.comp G,fun z => ?_⟩
    have hz : G (F z) = z := DFunLike.congr_fun hG z
    rw [comp_apply, hz]
    simp [T, LinearMap.sum_apply]

/-- If the batch is independent, a common sample containing whole
    subspaces of its coefficient images pays their direct sum. -/
theorem sample [FiniteDimensional ℝ Y] (F : (Q → Y) →ₗ[ℝ] E)
    (inj : Function.Injective F) (S : Submodule ℝ E) [FiniteDimensional ℝ S]
    (T : Q → Submodule ℝ Y) (j : ℕ)
    (sizes : ∀ q, j ≤ finrank ℝ (T q))
    (hit : ∀ z : Q → Y, (∀ q, z q ∈ T q) → F z ∈ S) :
    Fintype.card Q * j ≤ finrank ℝ S := by
  let inc : ((q : Q) → ↥(T q)) →ₗ[ℝ] (Q → Y) :=
    LinearMap.pi (fun q => (T q).subtype.comp (LinearMap.proj q))
  have inject : Function.Injective inc := by
    intro x y e
    funext q
    exact Subtype.ext (congrFun e q)
  let G : ((q : Q) → ↥(T q)) →ₗ[ℝ] S :=
    (F.comp inc).codRestrict S (fun z => hit _ (fun q => (z q).property))
  have hG : Function.Injective G := by
    intro x y e
    exact inject (inj (congrArg Subtype.val e))
  have h := LinearMap.finrank_le_finrank_of_injective hG
  rw [Module.finrank_pi_fintype] at h
  calc
    _ = ∑ _q : Q, j := by simp
    _ ≤ _ := (Finset.sum_le_sum (fun q _ => sizes q)).trans h

end
#print axioms freeScalars
#print axioms sample
end CommonBatches
