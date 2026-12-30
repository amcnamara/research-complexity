import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

namespace MixedCuts
open Module

variable {E F : Type*} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup F] [Module ℝ F]

/-- A partial decoder rank is charged to the dimension of one quotient.
L and R are the subspaces of the joint kernel supported on each side. -/
theorem crossing [FiniteDimensional ℝ E] (V W : E →ₗ[ℝ] F) (L R : Submodule ℝ E)
    (cancel : ∀ z, V z + W z = 0) (dis : Disjoint L R)
    (l : L ≤ LinearMap.ker W) (r : R ≤ LinearMap.ker V) :
    finrank ℝ (LinearMap.range V) + finrank ℝ L + finrank ℝ R ≤ finrank ℝ E := by
  have left : L ≤ LinearMap.ker V := by
    intro z hz
    apply LinearMap.mem_ker.mpr
    simpa [LinearMap.mem_ker.mp (l hz)] using cancel z
  have m := Submodule.finrank_mono (sup_le left r)
  have d := L.finrank_sup_add_finrank_inf_eq R
  rw [disjoint_iff.mp dis, finrank_bot, add_zero] at d
  have f := V.finrank_range_add_finrank_ker
  omega

/-- Losing at most q dimensions in a proposed location also loses
at most q dimensions of the partial mixed readings there. -/
theorem restrict_rank [FiniteDimensional ℝ E] (V : E →ₗ[ℝ] F)
    (M : Submodule ℝ E) :
    finrank ℝ (LinearMap.range V) + finrank ℝ M ≤
      finrank ℝ (M.map V) + finrank ℝ E := by
  let f : LinearMap.ker (V.domRestrict M) →ₗ[ℝ] LinearMap.ker V :=
    (M.subtype.comp (LinearMap.ker (V.domRestrict M)).subtype).codRestrict
      (LinearMap.ker V) (fun x => x.property)
  have hi : Function.Injective f := by
    intro x y hxy
    exact Subtype.ext (Subtype.ext (congrArg (fun z : LinearMap.ker V => (z : E)) hxy))
  have bound := LinearMap.finrank_le_finrank_of_injective hi
  have e := (V.domRestrict M).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict] at e
  have full := V.finrank_range_add_finrank_ker
  omega

/-- Both sides of one cut decode the same coordinates with opposite signs. -/
theorem opposite {U : Type*} [AddCommGroup U] [Module ℝ U]
    (V W : E →ₗ[ℝ] F) (Z : U →ₗ[ℝ] E) (D : F →ₗ[ℝ] U)
    (cancel : ∀ x, V (Z x) + W (Z x) = 0)
    (read : ∀ x, D (V (Z x)) = x) :
    (∀ x, D (W (Z x)) = -x) ∧ Function.Injective (W.comp Z) := by
  have h : ∀ x, D (W (Z x)) = -x := by
    intro x
    have e := congrArg D (cancel x)
    rw [map_add, map_zero, read, add_eq_zero_iff_neg_eq] at e
    exact e.symm
  refine ⟨h, ?_⟩
  intro x y hxy
  simp only [LinearMap.comp_apply] at hxy
  exact neg_injective ((h x).symm.trans ((congrArg D hxy).trans (h y)))

#print axioms MixedCuts.crossing
#print axioms MixedCuts.restrict_rank
#print axioms MixedCuts.opposite
end MixedCuts
