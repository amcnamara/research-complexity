import Mathlib

namespace MovingCut

variable {K V Z : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup Z] [Module K Z]

/-- Intersecting at the previous cut lost no vector needed after the step. -/
theorem keep (U L L' J : Subspace K V) (later : L' ≤ L) (new : J ≤ L) :
    (U ⊔ J) ⊓ L' = ((U ⊓ L) ⊔ J) ⊓ L' := by
  apply le_antisymm
  · intro x hx
    obtain ⟨u, hu, y, hy, eq⟩ := Submodule.mem_sup.mp hx.1
    have h : u ∈ L := by
      have e := L.sub_mem (later hx.2) (new hy)
      simpa [← eq] using e
    exact ⟨Submodule.mem_sup.mpr ⟨u, ⟨hu, h⟩, y, hy, eq⟩, hx.2⟩
  · exact inf_le_inf_right _ (sup_le_sup_right inf_le_left _)

/-- Evidence of one nonzero value suffices for losing exactly one dimension. -/
theorem lower [FiniteDimensional K V] (φ : V →ₗ[K] K)
    {x : V} (hit : φ x ≠ 0) :
    Module.finrank K V = Module.finrank K (LinearMap.ker φ) + 1 := by
  have onto : Function.Surjective φ := by
    intro a
    refine ⟨(a / φ x) • x, ?_⟩
    rw [map_smul, smul_eq_mul, div_mul_cancel₀ a hit]
  have h := φ.finrank_range_add_finrank_ker
  rw [LinearMap.range_eq_top.mpr onto, finrank_top, Module.finrank_self] at h
  omega

/-- The image of a spanning family under a linear form cannot vanish if
    the form has a nonzero value. The family can be all zero/unit fibers. -/
theorem visible (T : Set V) (gen : Submodule.span K T = ⊤)
    (φ : V →ₗ[K] K) {x : V} (hit : φ x ≠ 0) :
    ∃ y ∈ T, φ y ≠ 0 := by
  by_contra! h
  have all : Submodule.span K T ≤ LinearMap.ker φ := by
    exact Submodule.span_le.mpr fun y hy => h y hy
  exact hit (all (show x ∈ Submodule.span K T by rw [gen]; exact Submodule.mem_top))

/-- For an onto projection all unit fibers and the zero fiber together span
    the source. No compatible basis choices need to be computed. -/
theorem generate {r : ℕ} (F : V →ₗ[K] (Fin r → K)) (surj : Function.Surjective F) :
    Submodule.span K {x : V | F x = 0 ∨ ∃ i, F x = Pi.single i 1} = ⊤ := by
  let S := {x : V | F x = 0 ∨ ∃ i, F x = Pi.single i 1}
  have image : (Submodule.span K S).map F = ⊤ := by
    apply top_unique
    rw [← (Pi.basisFun K (Fin r)).span_eq]
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    obtain ⟨x, hx⟩ := surj (Pi.single i 1)
    rw [Pi.basisFun_apply]
    exact ⟨x, Submodule.subset_span (show x ∈ S from Or.inr ⟨i, hx⟩), hx⟩
  apply top_unique
  intro x _
  have eq : F x ∈ (Submodule.span K S).map F := by rw [image]; exact Submodule.mem_top
  obtain ⟨y, hy, ey⟩ := eq
  have rest : x-y ∈ S := Or.inl (by rw [map_sub, ey, sub_self])
  simpa using (Submodule.span K S).add_mem (Submodule.subset_span rest) hy

/-- Before checking the new upper guard all possible indices for a
    deletion step lie in the same packable range as for an insertion. -/
theorem index {g p w old now r j d : ℕ}
    (cnt : p < w+g) (lo : old+w ≤ r+p) (hi : r ≤ old+d)
    (mono : now ≤ old) (step : old ≤ now+1)
    (idx : j = r ∨ (j+1 = r ∧ old = now+1)) :
    now+w ≤ j+p ∧ now ≤ j+g ∧ j ≤ now+d+1 := by
  omega

#print axioms keep
#print axioms lower
#print axioms visible
#print axioms generate
#print axioms index
end MovingCut
