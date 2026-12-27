import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! The local matrix step for the omitted tail, and the exact reader condition. -/
namespace VolumeExtension
open Module Function LinearMap

variable {K V W U : Type} [Field K]
  [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
  [AddCommGroup U] [Module K U]

/-- Add output rows, preserving the old ones, on a fixed double omission. -/
theorem complete [FiniteDimensional K V] [FiniteDimensional K W] [FiniteDimensional K U]
    (G : V →ₗ[K] W) (onto : Surjective G)
    (space : finrank K W + finrank K U ≤ finrank K V) :
    ∃ F : V →ₗ[K] U, Surjective (G.prod F) := by
  have h := G.finrank_range_add_finrank_ker
  rw [range_eq_top.mpr onto, finrank_top] at h
  let P := Fin (finrank K (ker G) - finrank K U) → K
  have dim : finrank K (ker G) = finrank K (U × P) := by
    simp only [P, Module.finrank_prod, Module.finrank_pi, Fintype.card_fin]
    omega
  obtain ⟨e⟩ := FiniteDimensional.nonempty_linearEquiv_of_finrank_eq dim
  let L := (LinearMap.fst K U P).comp e.toLinearMap
  obtain ⟨F,hF⟩ := L.exists_extend
  refine ⟨F, ?_⟩
  rintro ⟨w,u⟩
  obtain ⟨v,hv⟩ := onto w
  let z := e.symm (u - F v, 0)
  have fz : F z.val = u - F v := by
    change (F.comp (ker G).subtype) z = _
    rw [hF]
    simp [L, z]
  have gz : G z.val = 0 := z.property
  refine ⟨v + z.val, ?_⟩
  simp [hv, gz, fz]

/-- A prefix identity block absorbs every change to the new output rows. -/
theorem addPrefix (G : V →ₗ[K] W) (F : V →ₗ[K] U) (onto : Surjective G) :
    Surjective (fun x : V × U => (G x.1, F x.1 + x.2)) := by
  rintro ⟨w,u⟩
  obtain ⟨v,hv⟩ := onto w
  exact ⟨(v, u - F v), by simp [hv]⟩

/-- For a linear check, realizing every syndrome using the omitted coordinates
lets one return the required pattern using a single kernel. -/
theorem common {I : Type} (H : (I → K) →ₗ[K] W) (E : Set I)
    (repair : ∀ w, ∃ z, H z = w ∧ ∀ i ∈ E, z i = 0) (a : I → K) :
    ∃ x ∈ ker H, Set.EqOn x a E := by
  obtain ⟨z,hz,zero⟩ := repair (H a)
  refine ⟨a - z, by simp [hz], ?_⟩
  intro i hi
  simp [zero i hi]

#print axioms complete
#print axioms addPrefix
#print axioms common
end VolumeExtension
