import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing

namespace SurvivingInteractions

open Finset

/-- Select a collection with little total weight. No remaining single
block has large new dimension relative to its weight. -/
theorem chooseBlocks {ι : Type} [DecidableEq ι] (S : Finset ι)
    (w : ι → ℝ) (r : Finset ι → ℝ) (τ : ℝ) (r0 : r ∅ = 0) :
    ∃ J ⊆ S, τ * (∑ i ∈ J, w i) ≤ r J ∧
      ∀ i ∈ S, i ∉ J → r (insert i J) - r J ≤ τ * w i := by
  let gain := fun J : Finset ι => r J - τ * (∑ i ∈ J, w i)
  have hem : ∅ ∈ S.powerset := mem_powerset.mpr (empty_subset _)
  obtain ⟨J, hs, maxJ⟩ := exists_max_image S.powerset gain ⟨∅, hem⟩
  have sub := mem_powerset.mp hs
  refine ⟨J, sub, ?_, ?_⟩
  · have test := maxJ ∅ hem
    simp only [gain, r0, sum_empty, mul_zero, sub_zero] at test
    linarith
  · intro i hi hij
    have add := maxJ (insert i J) (mem_powerset.mpr (insert_subset hi sub))
    simp only [gain, sum_insert hij] at add
    linarith

/-- The price of requiring zero residual interface is at most its rank.
The surviving images are projected by any linear map, such as the
column differences J in the column projection. -/
theorem kernelLoss {V W X : Type} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] [AddCommGroup W] [Module ℝ W]
    [AddCommGroup X] [Module ℝ X]
    (z : V →ₗ[ℝ] W) (f : V →ₗ[ℝ] X) :
    Module.finrank ℝ (LinearMap.range f) ≤
      Module.finrank ℝ ((LinearMap.ker z).map f) +
        Module.finrank ℝ (LinearMap.range z) := by
  let g := f.domRestrict (LinearMap.ker z)
  let j : LinearMap.ker g →ₗ[ℝ] LinearMap.ker f :=
    { toFun := fun x => ⟨x.val.val, x.property⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have inj : Function.Injective j := by
    intro x y e
    exact Subtype.ext (Subtype.ext (congrArg (fun v : LinearMap.ker f => v.val) e))
  have le := LinearMap.finrank_le_finrank_of_injective inj
  have a := f.finrank_range_add_finrank_ker
  have b := z.finrank_range_add_finrank_ker
  have c := g.finrank_range_add_finrank_ker
  rw [← LinearMap.range_domRestrict]
  change Module.finrank ℝ (LinearMap.range f) ≤
    Module.finrank ℝ (LinearMap.range g) + Module.finrank ℝ (LinearMap.range z)
  omega

#print axioms chooseBlocks
#print axioms kernelLoss
end SurvivingInteractions
