import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace TranslatedQueries

open Module

variable {K V : Type} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- Changing a projection by conjugacy costs at most twice the rank
of the change of coordinates minus the identity. No norm estimate is used. -/
theorem conjugate_rank (g : V ≃ₗ[K] V) (P : V →ₗ[K] V) :
    finrank K (LinearMap.range
      (g.toLinearMap.comp (P.comp g.symm.toLinearMap) - P)) ≤
        2 * finrank K (LinearMap.range (g.toLinearMap - LinearMap.id)) := by
  let D := LinearMap.range (g.toLinearMap - LinearMap.id)
  have h : LinearMap.range (g.toLinearMap.comp (P.comp g.symm.toLinearMap) - P)
      ≤ D ⊔ D.map P := by
    rintro _ ⟨x, rfl⟩
    let y := g.symm x
    have hy : g y = x := g.apply_symm_apply x
    refine Submodule.mem_sup.mpr ⟨g (P y) - P y, ⟨P y, rfl⟩, P (y - g y), ?_, ?_⟩
    · refine ⟨y - g y, ⟨-y, ?_⟩, rfl⟩
      change g (-y) - -y = y - g y
      rw [map_neg]
      abel
    · change g (P y) - P y + P (y - g y) = g (P y) - P x
      rw [map_sub, hy]
      abel
  have h₁ := Submodule.finrank_mono h
  have h₂ := D.finrank_sup_add_finrank_inf_eq (D.map P)
  have h₃ := Submodule.finrank_map_le P D
  change _ ≤ 2 * finrank K D
  omega

/-- An extra space can increase intersection with a test space
by at most its own dimension modulo the existing measurements. -/
theorem price_extension (Y Z R : Submodule K V) :
    finrank K (Y ⊓ (Z ⊔ R) : Submodule K V) + finrank K Z ≤
    finrank K (Y ⊓ Z : Submodule K V) + finrank K (Z ⊔ R : Submodule K V) := by
  have h := Submodule.finrank_mono (show Y ⊔ Z ≤ Y ⊔ (Z ⊔ R) from
    sup_le_sup_left le_sup_left _)
  have h₁ := Y.finrank_sup_add_finrank_inf_eq Z
  have h₂ := Y.finrank_sup_add_finrank_inf_eq (Z ⊔ R)
  omega

/-- When the augmented list supplies all sections, its new dimensions
must cover the full conditional rank, even with arbitrary overlap. -/
theorem price_redesign (Y Z R : Submodule K V) (h : Y ≤ Z ⊔ R) :
    finrank K Y + finrank K Z ≤
      finrank K (Y ⊓ Z : Submodule K V) + finrank K (Z ⊔ R : Submodule K V) := by
  have he := price_extension Y Z R
  have eq : Y ⊓ (Z ⊔ R) = Y := inf_eq_left.mpr h
  rw [eq] at he
  exact he

#print axioms conjugate_rank
#print axioms price_extension
#print axioms price_redesign
end TranslatedQueries
