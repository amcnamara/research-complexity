import Mathlib.LinearAlgebra.Dual.Lemmas

/-! Image of a commutator from the hypothesis on the *row* space alone.
Use H for the matrix after subtracting a scalar. The other transversality
condition in the existence proof controls the dimension of this image. -/

open Module LinearMap
namespace GateCheck
variable {K V : Type} [Field K] [AddCommGroup V] [Module K V]

theorem commutatorImage (T H : V →ₗ[K] V)
    (transverse : ∀ a ∈ range H.dualMap, T.dualMap a ∈ range H.dualMap → a = 0) :
    range (T.comp H - H.comp T) = range H ⊔ (range H).map T := by
  rw [← Subspace.dualAnnihilator_inj, Submodule.dualAnnihilator_sup_eq]
  ext f
  rw [Submodule.mem_inf, Submodule.mem_dualAnnihilator, Submodule.mem_dualAnnihilator,
    Submodule.mem_dualAnnihilator]
  constructor
  · intro kill
    have eq (v : V) : f (T (H v)) = f (H (T v)) := by
      have hv := kill _ ⟨v, rfl⟩
      change f (T (H v) - H (T v)) = 0 at hv
      rwa [map_sub, sub_eq_zero] at hv
    have z : H.dualMap f = 0 := by
      apply transverse _ ⟨f, rfl⟩
      exact ⟨T.dualMap f, LinearMap.ext eq⟩
    have van (v : V) : f (H v) = 0 := DFunLike.congr_fun z v
    constructor
    · rintro _ ⟨v, rfl⟩
      exact van v
    · rintro _ ⟨_, ⟨v, rfl⟩, rfl⟩
      exact (eq v).trans (van (T v))
  · rintro ⟨left, right⟩ _ ⟨v, rfl⟩
    change f (T (H v) - H (T v)) = 0
    rw [map_sub, right _ ⟨H v, ⟨v, rfl⟩, rfl⟩, left _ ⟨T v, rfl⟩, sub_zero]

#print axioms commutatorImage
end GateCheck
