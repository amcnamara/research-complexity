import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring

namespace TranslationSpan
open LinearMap Module

/-- Expansion of a translate after replacing one placeholder by a product. -/
theorem fresh {R : Type*} [CommSemiring R] (f g a b u v : R) :
    f + (a + u) * (b + v) * g =
    (f + a * b * g) + (u * v) * g + a * (v * g) + b * (u * g) := by
  ring

/-- The possible additional coefficient space has at most half the dimension. -/
theorem half {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (D : V →ₗ[K] V) (h : ∀ x, D (D x) = 0) :
    2 * finrank K (range D) ≤ finrank K V := by
  have sub : range D ≤ ker D := by
    rintro _ ⟨x, rfl⟩
    exact h x
  have hdim := Submodule.finrank_mono sub
  have hr := D.finrank_range_add_finrank_ker
  omega

/-- A cycle which is not a boundary persists after splitting off a new
square-zero variable. On coefficient pairs the new operator is
(u,v) ↦ (D u, B u + D v). -/
theorem lift_cycle {V : Type*} [AddCommMonoid V] (two : ∀ z : V, z + z = 0)
    (D B : V →+ V) (comm : ∀ z, D (B z) = B (D z)) (nil : ∀ z, B (B z) = 0)
    (x : V) (hx : D x = 0) (hn : ∀ z, D z ≠ x) :
    ∃ u v, D u = 0 ∧ B u + D v = 0 ∧
      ∀ a b, (D a, B a + D b) ≠ (u,v) := by
  by_cases hb : ∃ y, D y = B x
  · obtain ⟨y, hy⟩ := hb
    refine ⟨x, y, hx, by rw [hy, two], ?_⟩
    intro a b h
    exact hn a (congrArg Prod.fst h)
  · refine ⟨B x, 0, by rw [comm, hx, map_zero], by rw [nil, map_zero, add_zero], ?_⟩
    intro a b h
    exact hb ⟨a, congrArg Prod.fst h⟩

#print axioms TranslationSpan.fresh
#print axioms TranslationSpan.half
#print axioms TranslationSpan.lift_cycle
end TranslationSpan
