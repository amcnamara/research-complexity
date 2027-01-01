import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace SquareRotations
open Finset
variable {K : Type*} [Field K]

/-- Two shears fixing the same null line add their displacements. -/
theorem add_shears {I : Type*} [Fintype I] (a b : K) (c s t : I → K) :
    let B := b - 2 * (∑ i, c i * s i) - a * (∑ i, s i ^ 2)
    (B - 2 * (∑ i, (c i + a*s i)*t i) - a * (∑ i, t i ^ 2) =
        b - 2 * (∑ i, c i * (s i + t i)) - a * ∑ i, (s i + t i)^2) ∧
    (∀ i, c i + a*s i + a*t i = c i + a*(s i + t i)) := by
  dsimp
  constructor
  · have h : ∑ i, (s i+t i)^2 =
        (∑ i, s i ^ 2) + 2*(∑ i, s i * t i) + ∑ i, t i ^ 2 := by
      simp only [mul_sum, ← sum_add_distrib]
      exact sum_congr rfl (fun _ _ => by ring)
    rw [h]
    simp only [add_mul, mul_add, sum_add_distrib, mul_assoc, ← mul_sum]
    ring
  · intro
    ring

/-- Splitting a list and an orthogonal copy of opposite Gram. -/
theorem null_pairs (ss sd ds dd : K) (h : dd = -ss) (h₁ : sd = 0) (h₂ : ds = 0) :
    (ss + sd + ds + dd = 0) ∧ (ss - sd - ds + dd = 0) := by
  subst dd sd ds
  simp

/-- The orthogonal conjugate of a shear has the transported displacement. -/
theorem conjugate {V : Type} [AddCommGroup V] [Module K V] (R : V →ₗ[K] V)
    (B : V → V → K) (iso : ∀ u v, B (R u) (R v) = B u v) (a b : K) (c s : V) :
    (b - 2 * B c s - a * B s s =
      b - 2 * B (R c) (R s) - a * B (R s) (R s)) ∧
    (R (c + a • s) = R c + a • R s) := by
  rw [iso, iso, map_add, map_smul]
  exact ⟨rfl,rfl⟩

#print axioms add_shears
#print axioms null_pairs
#print axioms conjugate
end SquareRotations
