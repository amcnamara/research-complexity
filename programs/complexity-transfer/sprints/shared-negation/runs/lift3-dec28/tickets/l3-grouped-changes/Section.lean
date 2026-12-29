import Mathlib.LinearAlgebra.Dual.Lemmas

/-! One set of lifts for an entire family of rank-dependent replacements.
The equations on the remaining coordinates may vary across the family. -/
namespace GroupedSection
open Module
variable {K V W F : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W] [AddCommGroup F] [Module K F]

/-- This also applies inside the short support space obtained by deleting
the coordinates outside the common band. The lifts of a basis of the domain
of U then suffice simultaneously. -/
theorem common (D : V →ₗ[K] W) (J : V →ₗ[K] F) :
    let F₀ := J.comp (LinearMap.ker D).subtype
    ∃ U : LinearMap.range F₀ →ₗ[K] V,
      (∀ y, D (U y) = 0 ∧ J (U y) = y.val) ∧
      (∀ x, D x = 0 → ∃ y, ∀ a : Dual K F, a (J (U y)) = a (J x)) := by
  let F₀ := J.comp (LinearMap.ker D).subtype
  obtain ⟨L,hL⟩ := F₀.rangeRestrict.exists_rightInverse_of_surjective F₀.range_rangeRestrict
  let U := (LinearMap.ker D).subtype.comp L
  have h : ∀ y, J (U y) = y.val := by
    intro y
    have eq : F₀.rangeRestrict (L y) = y := by
      rw [← LinearMap.comp_apply, hL]
      rfl
    exact congrArg Subtype.val eq
  refine ⟨U,fun y ↦ ⟨(L y).property,h y⟩,?_⟩
  intro x hx
  refine ⟨F₀.rangeRestrict ⟨x,hx⟩,fun a ↦ ?_⟩
  rw [h]
  rfl

/-- An available dropped-row witness is replaced by one common lift.
Every retained row functional is preserved simultaneously. -/
theorem pivot {I R : Type*} (D : V →ₗ[K] W) (J : V →ₗ[K] F) (U : I → V)
    (zero : ∀ i, D (U i) = 0)
    (rep : ∀ x, D x = 0 → ∃ i, ∀ a : Dual K F, a (J (U i)) = a (J x))
    (a : Dual K F) (B : R → Dual K F) (x : V)
    (d : D x = 0) (drop : a (J x) = 1) (keep : ∀ j, B j (J x) = 0) :
    ∃ i, D (U i) = 0 ∧ a (J (U i)) = 1 ∧ ∀ j, B j (J (U i)) = 0 := by
  obtain ⟨i,all⟩ := rep x d
  exact ⟨i,zero i,(all a).trans drop,fun j ↦ (all (B j)).trans (keep j)⟩

/-- Fix the old right side without affecting common rows.
The new equation is checked separately. -/
theorem translate (D : V →ₗ[K] W) (a : Dual K V) (x u : V)
    (zero : D u = 0) (one : a u = 1) :
    D (x - a x • u) = D x ∧ a (x - a x • u) = 0 := by
  simp [map_sub, map_smul, zero, one]

#print axioms common
#print axioms pivot
#print axioms translate
end GroupedSection
