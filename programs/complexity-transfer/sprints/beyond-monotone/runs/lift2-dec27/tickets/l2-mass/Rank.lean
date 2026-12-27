import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.FieldTheory.Finiteness

/-! Count the translations after saving the first physical image. -/
namespace SharedRanks
open Module LinearMap

abbrev F := ZMod 2
variable {X Y U V : Type} [AddCommGroup X] [Module F X]
  [AddCommGroup Y] [Module F Y] [AddCommGroup U] [Module F U]
  [AddCommGroup V] [Module F V]

theorem clamp (B₁ : Y →ₗ[F] U) (B₂ : Y →ₗ[F] V) (A : X →ₗ[F] V)
    (y₀ : Y) (x : X) :
    (∃ y, B₁ y = B₁ y₀ ∧ B₂ (y - y₀) = A x) ↔
       x ∈ ((ker B₁).map B₂).comap A := by
  constructor
  · rintro ⟨y, hy, hz⟩
    exact ⟨y - y₀, by change B₁ (y - y₀) = 0; rw [map_sub, hy, sub_self], hz⟩
  · rintro ⟨z, hz, h⟩
    change B₁ z = 0 at hz
    exact ⟨z + y₀, by rw [map_add, hz, zero_add], by rw [add_sub_cancel_right, h]⟩

variable [FiniteDimensional F X]

theorem loss (A : X →ₗ[F] V) (K : Submodule F V) :
    finrank F (X ⧸ K.comap A) =
      finrank F (range A) - finrank F (range A ⊓ K : Submodule F V) := by
  let L := K.comap A
  have h := (A.domRestrict L).finrank_range_add_finrank_ker
  have hl : (ker (A.domRestrict L)).map L.subtype = ker A := by
    ext x
    constructor
    · rintro ⟨z, hz, rfl⟩
      exact hz
    · intro hx
      have m : x ∈ L := by
        rw [mem_ker] at hx
        change A x ∈ K
        rw [hx]
        exact K.zero_mem
      exact ⟨⟨x,m⟩, hx, rfl⟩
  have hr : range (A.domRestrict L) = range A ⊓ K := by
    rw [range_domRestrict, Submodule.map_comap_eq]
  rw [hr, ← Submodule.finrank_map_subtype_eq L, hl] at h
  have h₁ := A.finrank_range_add_finrank_ker
  have h₂ := L.finrank_quotient_add_finrank
  change finrank F (X ⧸ L) = _
  omega

theorem copies (A : X →ₗ[F] V) (K : Submodule F V)
    [Fintype (X ⧸ K.comap A)] :
    Fintype.card (X ⧸ K.comap A) =
      2 ^ (finrank F (range A) - finrank F (range A ⊓ K : Submodule F V)) := by
  rw [Module.card_eq_pow_finrank (K := F), loss]
  simp [F, ZMod.card]

omit [FiniteDimensional F X] in
theorem translates (L : Submodule F X) (x : X) :
    ∃ a : X ⧸ L, x - a.out ∈ L := by
  refine ⟨Submodule.Quotient.mk x, ?_⟩
  rw [← Submodule.Quotient.eq]
  exact (Quotient.out_eq _).symm

#print axioms clamp
#print axioms loss
#print axioms copies
#print axioms translates
end SharedRanks
