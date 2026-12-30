import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Linear algebra behind the two uses of one slack factorization.
    No assumptions about convexity, nonnegative rank, or projections enter here. -/

namespace ShadowPrior

open Module

variable {K X Y Z : Type*} [Field K]
  [AddCommGroup X] [Module K X]
  [AddCommGroup Y] [Module K Y] [FiniteDimensional K Y]
  [AddCommGroup Z] [Module K Z]

/-- Rank-nullity for the first factor restricted to the image of the second. -/
theorem restricted (W : Y →ₗ[K] Z) (H : X →ₗ[K] Y) :
    finrank K (LinearMap.range (W.comp H)) + finrank K ↥(LinearMap.range H ⊓ LinearMap.ker W) =
      finrank K (LinearMap.range H) := by
  have hr := (W.comp (LinearMap.range H).subtype).finrank_range_add_finrank_ker
  rw [LinearMap.range_comp, Submodule.range_subtype, LinearMap.ker_comp] at hr
  have hi := (Submodule.equivMapOfInjective (LinearMap.range H).subtype
    (LinearMap.range H).subtype_injective
    ((LinearMap.ker W).comap (LinearMap.range H).subtype)).finrank_eq
  rw [Submodule.map_comap_subtype] at hi
  rw [LinearMap.range_comp, ← hi]
  exact hr

/-- With the two affine dimensions and the slack rank supplied, the two dimensions
    fit the common budget. Equality requires the full kernel in the intermediate image. -/
theorem comparison (W : Y →ₗ[K] Z) (H : X →ₗ[K] Y) {d e k : ℕ}
    (hd : finrank K (LinearMap.range H) = d + 1) (he : finrank K (LinearMap.range W) = e + 1)
    (hk : finrank K (LinearMap.range (W.comp H)) = k + 1) :
    d + e + 1 ≤ finrank K Y + k ∧
      (d + e + 1 = finrank K Y + k ↔ LinearMap.ker W ≤ LinearMap.range H) := by
  have h := restricted W H
  have hW := W.finrank_range_add_finrank_ker
  have hle : LinearMap.range H ⊓ LinearMap.ker W ≤ LinearMap.ker W := inf_le_right
  have hm := Submodule.finrank_mono hle
  refine ⟨by omega, ?_, ?_⟩
  · intro heq
    exact inf_eq_right.mp (Submodule.eq_of_le_of_finrank_le hle (by omega))
  · intro hker
    rw [inf_eq_right.mpr hker] at h
    omega

#print axioms restricted
#print axioms comparison

end ShadowPrior
