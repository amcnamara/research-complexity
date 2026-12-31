import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.Data.Fintype.Card

namespace Opposite

/-- The coordinate restrictions to W have an independent spanning subfamily.
If assignments can be read as vectors in W, those few entries determine them. -/
theorem grid {I E : Type*} [Fintype I] [Fintype E] [Nonempty E]
    (W : Submodule ℝ (I → ℝ)) (embed : E → ℝ) (inj : Function.Injective embed)
    (Z : Finset (I → E)) (inside : ∀ z ∈ Z, embed ∘ z ∈ W) :
    Z.card ≤ Fintype.card E ^ Module.finrank ℝ W := by
  classical
  let ev : I → Module.Dual ℝ W :=
    fun i => (LinearMap.proj i : (I → ℝ) →ₗ[ℝ] ℝ).comp W.subtype
  obtain ⟨K, p, hp, eqspan, lin⟩ := exists_linearIndependent' ℝ ev
  letI := Fintype.ofInjective p hp
  have hdim : Fintype.card K ≤ Module.finrank ℝ W := by
    rw [← Subspace.dual_finrank_eq (K := ℝ) (V := W)]
    exact lin.fintype_card_le_finrank
  let code : Z → K → E := fun z k => z.val (p k)
  have unique : Function.Injective code := by
    intro z w he
    let x : W := ⟨embed ∘ z.val, inside _ z.property⟩
    let y : W := ⟨embed ∘ w.val, inside _ w.property⟩
    apply Subtype.ext
    funext i
    apply inj
    change ev i x = ev i y
    have mem : ev i ∈ Submodule.span ℝ (Set.range (ev ∘ p)) := by
      rw [eqspan]
      exact Submodule.subset_span ⟨i, rfl⟩
    generalize hr : ev i = v at mem ⊢
    clear hr
    induction mem using Submodule.span_induction with
    | mem a ha =>
      obtain ⟨j, rfl⟩ := ha
      exact congrArg embed (congrFun he j)
    | zero => rfl
    | add a b _ _ ha hb => simp [ha, hb]
    | smul c a _ ha => simp [ha]
  have hc := Fintype.card_le_of_injective code unique
  rw [Fintype.card_coe, Fintype.card_fun] at hc
  exact hc.trans (Nat.pow_le_pow_right (Fintype.card_pos_iff.mpr inferInstance) hdim)

end Opposite

#print axioms Opposite.grid
