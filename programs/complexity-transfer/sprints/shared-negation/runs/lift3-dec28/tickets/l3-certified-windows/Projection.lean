import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/- Projection on the actual local direction spaces. No independent
   surjectivity assumption on visible and hidden coordinates. -/
namespace ControlWindow
open Module
variable {K V W : Type} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]

/-- If zero boundary cannot carry demand, the latter factors linearly
    on the attainable boundary image. -/
theorem observe (cross : V →ₗ[K] W) (demand : V →ₗ[K] K)
    (blocked : ∀ x, cross x = 0 → demand x = 0) :
    ∃ f : LinearMap.range cross →ₗ[K] K, ∀ x, f (cross.rangeRestrict x) = demand x := by
  let r := cross.rangeRestrict
  obtain ⟨g, hg⟩ := LinearMap.exists_rightInverse_of_surjective r
    (LinearMap.range_eq_top.mpr (by
      rintro ⟨_, x, rfl⟩
      exact ⟨x, rfl⟩))
  refine ⟨demand.comp g, ?_⟩
  intro x
  have he : r (g (r x)) = r x := LinearMap.congr_fun hg (r x)
  have h : cross (g (r x) - x) = 0 := by
    rw [map_sub, sub_eq_zero]
    exact congrArg Subtype.val he
  have ht := blocked _ h
  rw [map_sub, sub_eq_zero] at ht
  exact ht

variable [FiniteDimensional K V]

theorem exactSplit (f : V →ₗ[K] W) (L : Submodule K V) :
    finrank K (L.map f) + finrank K (L ⊓ LinearMap.ker f : Submodule K V) = finrank K L := by
  have h := (f.comp L.subtype).finrank_range_add_finrank_ker
  rw [LinearMap.range_comp, Submodule.range_subtype,
    ← Submodule.finrank_map_subtype_eq L (LinearMap.ker (f.comp L.subtype)),
    LinearMap.ker_comp, Submodule.map_comap_eq, Submodule.range_subtype] at h
  simpa only [inf_comm] using h

theorem slack (f : V →ₗ[K] W) (L M : Submodule K V) (h : L ≤ M) :
    finrank K L - finrank K (L.map f) ≤ finrank K M - finrank K (M.map f) := by
  have he := exactSplit f L
  have he' := exactSplit f M
  have hi : finrank K (L ⊓ LinearMap.ker f : Submodule K V) ≤
      finrank K (M ⊓ LinearMap.ker f : Submodule K V) :=
    Submodule.finrank_mono (inf_le_inf_right _ h)
  omega

/-- Only passing indices must be trusted. The actual invisible rank
    supplies one of them. -/
theorem combine (r d a z : ℕ) (ans : Prop) (cut : ℕ → Prop)
    (lo : a ≤ r+d) (hi : r+d ≤ z)
    (agree : ∀ i ≤ z, a ≤ r+i → r+i ≤ z → (cut i ↔ ans)) :
    (∃ i ≤ z, i ≤ d ∧ a ≤ r+i ∧ cut i) ↔ ans := by
  constructor
  · rintro ⟨i, iz, id', ai, ci⟩
    exact (agree i iz ai (by omega)).mp ci
  · exact fun h => ⟨d, by omega, le_rfl, lo, (agree d (by omega) lo hi).mpr h⟩

#print axioms observe
#print axioms exactSplit
#print axioms slack
#print axioms combine
end ControlWindow
