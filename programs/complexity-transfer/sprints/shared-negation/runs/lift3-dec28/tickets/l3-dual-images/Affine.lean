import Mathlib.LinearAlgebra.Dual.Lemmas

namespace ImageCells

variable {K V Z Y : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup Z] [Module K Z] [AddCommGroup Y] [Module K Y]

/-- Each form may have a different pair of witnesses. All pairs lie in the
    desired translate after projection, so the accepted point lies there too. -/
theorem marginal (U : Subspace K Z) (π : V →ₗ[K] Z) (S T : Set V) (o z : Z)
    (sound : ∀ x ∈ S, ∀ y ∈ T, π (x + y) - o ∈ U)
    (accept : ∀ φ : Module.Dual K Z, ∃ x ∈ S, ∃ y ∈ T, φ (π x) + φ (π y) = φ z) :
    z - o ∈ U := by
  apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff U _).mp
  intro φ ann
  obtain ⟨x, hx, y, hy, e⟩ := accept φ
  have w := ((Submodule.mem_dualAnnihilator φ).mp ann) _ (sound x hx y hy)
  rw [map_sub, map_add, map_add, e] at w
  exact (map_sub φ z o).trans w

/-- At an onto list a vector in the sum fiber supplies witnesses for every
    form on any projected representation. -/
theorem exact (C : V →ₗ[K] Y) (π : V →ₗ[K] Z) (onto : Function.Surjective C)
    {a b : Y} {v : V} (hv : C v = a + b) (φ : Module.Dual K Z) :
    ∃ x y : V, C x = a ∧ C y = b ∧ φ (π x) + φ (π y) = φ (π v) := by
  obtain ⟨y, e⟩ := onto b
  exact ⟨v - y, y, by rw [map_sub, hv, e, add_sub_cancel_right], e,
    by rw [← map_add, ← map_add, sub_add_cancel]⟩

/-- The trailing part of the old key and the leading part of the shifted
    new one form a single affine label on each filtered branch. -/
theorem hybrid {L : Type*} [AddCommGroup L] [Module K L]
    (U : Subspace K V) (A : V →ₗ[K] Z) (B : V →ₗ[K] L)
    (sep : ∀ d ∈ U, A d = 0 → B d = 0 → d = 0)
    {x y : V} (c : V) (diff : x - y ∈ U)
    (old : A x = A y) (new : B (x + c) = B (y + c)) :
    x = y := by
  rw [map_add, map_add] at new
  apply sub_eq_zero.mp
  exact sep _ diff (by rw [map_sub, old, sub_self])
    (by rw [map_sub, add_right_cancel new, sub_self])

#print axioms marginal
#print axioms exact
#print axioms hybrid
end ImageCells
