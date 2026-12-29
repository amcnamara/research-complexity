import Mathlib

namespace GlobalCache

open Submodule

variable {K X M : Type*} [Field K] [AddCommGroup X] [Module K X]
    [AddCommGroup M] [Module K M]

/-- After lifting low-rank cache forms, suppress a common set of output
    directions. Any shared test comes from a cache form, an observation
    in the intersection, and a suppressed form of the current record. -/
theorem repeated (F : M →ₗ[K] X) (L : Subspace K X) (U V : Subspace K M)
    (P : M →ₗ[K] M)
    (pu : ∀ u ∈ U, P u ∈ U) (pv : ∀ v ∈ V, P v ∈ V)
    (lift : ∀ u ∈ U, ∀ v ∈ V, F (u-v) ∈ L → P (u-v) = u-v) :
    (L ⊔ U.map F) ⊓ (L ⊔ V.map F) ≤ L ⊔ ((U ⊓ V).map F ⊔ (U.map P).map F) := by
  intro x hx
  obtain ⟨a, ha, _, ⟨u, hu, rfl⟩, h⟩ := mem_sup.mp hx.1
  obtain ⟨b, hb, _, ⟨v, hv, rfl⟩, k⟩ := mem_sup.mp hx.2
  have diff : F (u-v) ∈ L := by
    rw [map_sub, show F u - F v = b-a from
      sub_eq_sub_iff_add_eq_add.mpr (by rw [add_comm (F u), h, k])]
    exact L.sub_mem hb ha
  have agree := lift u hu v hv diff
  rw [map_sub] at agree
  have common : u - P u ∈ U ⊓ V := by
    refine ⟨U.sub_mem hu (pu u hu), ?_⟩
    rw [show u - P u = v - P v from by linear_combination (norm := abel) -agree]
    exact V.sub_mem hv (pv v hv)
  refine mem_sup.mpr ⟨a, ha, F u, ?_, h⟩
  exact mem_sup.mpr ⟨F (u - P u), ⟨_, common, rfl⟩, F (P u),
    ⟨_, ⟨_, hu, rfl⟩, rfl⟩, by rw [map_sub, sub_add_cancel]⟩

#print axioms repeated
end GlobalCache
