import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
namespace CommonCorrection
open Module LinearMap

variable {F V W M : Type*} [Field F] [AddCommGroup V] [Module F V]
  [AddCommGroup W] [Module F W] [AddCommGroup M] [Module F M] [FiniteDimensional F M]

/-- Compare a reading with a fixed decoding lift of its measurement.
    Only dependencies supported inside the joint coefficient space J
    are required. -/
theorem discrepancy (D : V →ₗ[F] W) (C : V →ₗ[F] M) (L : W →ₗ[F] V)
    (T J : Submodule F V) (hl : ∀ y, D (L y) = y) (ht : T ≤ J)
    (hj : range L ≤ J) :
    finrank F (T.map C) ≤ finrank F ((J ⊓ ker D).map C) +
      finrank F (range (C.comp L)) := by
  let A := (J ⊓ ker D).map C
  let B := range (C.comp L)
  have hb : T.map C ≤ A ⊔ B := by
    rintro _ ⟨x,hx,rfl⟩
    refine Submodule.mem_sup.mpr ⟨C (x - L (D x)), ?_, C (L (D x)), ?_, ?_⟩
    · refine ⟨_, ⟨J.sub_mem (ht hx) (hj ⟨D x,rfl⟩), ?_⟩, rfl⟩
      apply mem_ker.mpr
      rw [map_sub, hl, sub_self]
    · exact ⟨D x,rfl⟩
    · rw [map_sub, sub_add_cancel]
  have hr := Submodule.finrank_mono hb
  have he := Submodule.finrank_sup_add_finrank_inf_eq A B
  change finrank F (T.map C) ≤ finrank F A + finrank F B
  omega

#print axioms discrepancy
end CommonCorrection
