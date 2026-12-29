import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Switch
open LinearMap Module

variable {K V W : Type} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup W] [Module K W]

/-- The separating functional is a left null vector of the old matrix. -/
theorem shrink (A B : V →ₗ[K] W) (test : V →ₗ[K] K) (sep : W →ₗ[K] K)
    (u : W) (delta : ∀ x, B x = A x + test x • u)
    (left : ∀ x, sep (A x) = 0) (detect : sep u ≠ 0)
    (v : V) (old : A v = 0) (split : test v ≠ 0) :
    ker B = ker A ⊓ ker test ∧ finrank K (ker B) < finrank K (ker A) := by
  have eq : ker B = ker A ⊓ ker test := by
    ext x
    change B x = 0 ↔ A x = 0 ∧ test x = 0
    constructor
    · intro hx
      have h := congrArg sep hx
      rw [delta, map_add, left, zero_add, map_smul, smul_eq_mul, map_zero] at h
      have z := (mul_eq_zero.mp h).resolve_right detect
      rw [delta, z, zero_smul, add_zero] at hx
      exact ⟨hx, z⟩
    · rintro ⟨h, q⟩
      rw [delta, q, zero_smul, add_zero, h]
  refine ⟨eq, Submodule.finrank_lt_finrank_of_lt ?_⟩
  rw [eq]
  refine ⟨inf_le_left, ?_⟩
  intro le
  have z : v ∈ ker A ⊓ ker test := le (mem_ker.mpr old)
  exact split (mem_ker.mp z.2)

theorem sparse_loss (vertices oldNeighbors newNeighbors touched : Nat)
    (start : 19 * vertices ≤ 10 * oldNeighbors)
    (spacing : 10 * touched ≤ vertices)
    (cost : oldNeighbors ≤ newNeighbors + touched) :
    9 * vertices ≤ 5 * newNeighbors := by omega

#print axioms shrink
#print axioms sparse_loss
end Switch
