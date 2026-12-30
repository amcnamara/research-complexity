import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! Loss of simultaneous calibration rank on a tree cut. -/

namespace MatchedFlips

open Module

variable {𝕜 : Type*} [Field 𝕜] {J : Type*}
variable {Y : Type*} [AddCommGroup Y] [Module 𝕜 Y]
variable {V : Type*} [AddCommGroup V] [Module 𝕜 V] [FiniteDimensional 𝕜 V]

lemma mapAndKernel (f : V →ₗ[𝕜] Y) (W : Submodule 𝕜 V) :
    finrank 𝕜 (W.map f) + finrank 𝕜 (W ⊓ LinearMap.ker f : Submodule 𝕜 V) =
      finrank 𝕜 W := by
  have h := (f.domRestrict W).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict,
    ← Submodule.finrank_map_subtype_eq, Submodule.map_comap_subtype] at h
  exact h

/-- Restricting W to W ∩ D costs at most the codimension of D in C,
even when rank is measured by a linear map with a kernel. -/
lemma restrictLoss (f : V →ₗ[𝕜] Y) {C W D : Submodule 𝕜 V}
    (hW : W ≤ C) (hD : D ≤ C) :
    finrank 𝕜 (W.map f) + finrank 𝕜 D ≤
      finrank 𝕜 ((W ⊓ D : Submodule 𝕜 V).map f) + finrank 𝕜 C := by
  have h₁ := mapAndKernel f W
  have h₂ := mapAndKernel f (W ⊓ D)
  have h₃ := Submodule.finrank_mono (sup_le hW hD)
  have h₄ := W.finrank_sup_add_finrank_inf_eq D
  have h₅ := Submodule.finrank_mono
    (inf_le_inf (inf_le_left : W ⊓ D ≤ W) (le_refl (LinearMap.ker f)))
  omega

/-- Keep the vectors of C supported entirely on A. -/
def kept (C : Submodule 𝕜 (J → 𝕜)) (A : Set J) : Submodule 𝕜 (J → 𝕜) where
  carrier := {x | x ∈ C ∧ ∀ j, j ∉ A → x j = 0}
  zero_mem' := ⟨C.zero_mem, fun _ _ => rfl⟩
  add_mem' := by
    rintro x y ⟨hx, hx'⟩ ⟨hy, hy'⟩
    exact ⟨C.add_mem hx hy, fun j hj => by simp [hx' j hj, hy' j hj]⟩
  smul_mem' := by
    rintro a x ⟨hx, hx'⟩
    exact ⟨C.smul_mem a hx, fun j hj => by simp [hx' j hj]⟩

variable (C : Submodule 𝕜 (J → 𝕜)) (A H : Set J)

lemma kept_le (S : Set J) : kept C S ≤ C := fun _ hx => hx.1

lemma separated : Disjoint (kept C H) (kept C Hᶜ) := by
  apply Submodule.disjoint_def.mpr
  intro x hx hy
  ext j
  by_cases hj : j ∈ H
  · exact hy.2 j (by simpa using hj)
  · exact hx.2 j hj

lemma splitRestriction :
    kept C A ⊓ (kept C H ⊔ kept C Hᶜ) ≤
      kept C (A ∩ H) ⊔ kept C (A ∩ Hᶜ) := by
  classical
  rintro x ⟨hx, hx'⟩
  obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.mp hx'
  refine Submodule.mem_sup.mpr ⟨y, ⟨hy.1, ?_⟩, z, ⟨hz.1, ?_⟩, rfl⟩
  · intro j hj
    by_cases h : j ∈ H
    · have hsum := hx.2 j (fun ha => hj ⟨ha,h⟩)
      simpa [hz.2 j (by simpa using h)] using hsum
    · exact hy.2 j h
  · intro j hj
    by_cases h : j ∈ H
    · exact hz.2 j (by simpa using h)
    · have hsum := hx.2 j (fun ha => hj ⟨ha,h⟩)
      simpa [hy.2 j h] using hsum

variable [Fintype J]

noncomputable def connectivity : ℕ :=
  finrank 𝕜 C - (finrank 𝕜 (kept C H) + finrank 𝕜 (kept C Hᶜ))

/-- A cut made inside any previously shortened group loses at most the
original cut connectivity in each destination's calibration rank. -/
theorem cutLoss (f : (J → 𝕜) →ₗ[𝕜] Y) :
    finrank 𝕜 ((kept C A).map f) ≤
      finrank 𝕜 ((kept C (A ∩ H)).map f) +
      finrank 𝕜 ((kept C (A ∩ Hᶜ)).map f) + connectivity C H := by
  have hloss := restrictLoss f (kept_le C A)
    (sup_le (kept_le C H) (kept_le C Hᶜ))
  have hdim := (kept C H).finrank_sup_add_finrank_inf_eq (kept C Hᶜ)
  rw [(separated C H).eq_bot, finrank_bot, add_zero] at hdim
  have hsplit := Submodule.finrank_mono
    (Submodule.map_mono (f := f) (splitRestriction C A H))
  rw [Submodule.map_sup] at hsplit
  have hsub := Submodule.finrank_add_le_finrank_add_finrank
    ((kept C (A ∩ H)).map f) ((kept C (A ∩ Hᶜ)).map f)
  unfold connectivity
  omega

#print axioms cutLoss

end MatchedFlips
