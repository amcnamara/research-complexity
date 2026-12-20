import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv

open Filter Topology

namespace UniversalCheck

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]

/-- Positive noise can be chosen arbitrarily small inside the given admissible neighborhood. -/
theorem positiveNoise (F : E × ℝ → E × ℝ) (p : E)
    (D : (E × ℝ) ≃L[ℝ] (E × ℝ)) (S : Set (E × ℝ)) (hs : S ∈ 𝓝 (p, 0))
    (hd : HasStrictFDerivAt F (D : (E × ℝ) →L[ℝ] (E × ℝ)) (p, 0))
    (hp : F (p, 0) = (p, 0)) (ht : ∀ z, (F z).2 = z.2) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, 0 < t ∧ ∃ q : E, (q, t) ∈ S ∧ F (q, t) = (p, t) := by
  have him : F '' S ∈ 𝓝 (p, 0) := by
    have h := image_mem_map (m := F) hs
    rwa [hd.map_nhds_eq_of_equiv, hp] at h
  have hpt : Tendsto (fun t : ℝ => (p, t)) (𝓝[>] 0) (𝓝 (p, 0)) :=
    tendsto_const_nhds.prodMk_nhds nhdsWithin_le_nhds
  filter_upwards [self_mem_nhdsWithin, hpt him] with t ht0 ht1
  change (p, t) ∈ F '' S at ht1
  obtain ⟨⟨q, u⟩, hu, he⟩ := ht1
  have hut : u = t := (ht (q, u)).symm.trans (congrArg Prod.snd he)
  subst u
  exact ⟨ht0, q, hu, he⟩

#print axioms positiveNoise

end UniversalCheck
