import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace MixedPurificationCheck
open scoped InnerProductSpace

/-- Opposite supports suffice. No estimate of the two lost norms
is required for the cross term. -/
theorem preserve {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    (A B : V →ₗ[ℂ] V) (x y : V)
    (hA : ∀ u v, ⟪A u, v⟫_ℂ = ⟪u, A v⟫_ℂ)
    (hB : ∀ u v, ⟪B u, v⟫_ℂ = ⟪u, B v⟫_ℂ)
    (com : ∀ v, A (B v) = B (A v)) (ax : A y = y) (by' : B x = x) :
    ⟪A x, B y⟫_ℂ = ⟪x,y⟫_ℂ := by
  rw [hA, com, ax, ← hB, by']

/-- A term is bounded by its Frobenius norm and by the slice bound.
C is the marginal cap times square root of the alphabet size. -/
theorem phaseTerm (s p C : ℝ) (hp : 0 ≤ p) (fro : p ≤ s) (slice : p*s ≤ C) :
    p^2 ≤ C := by nlinarith [mul_le_mul_of_nonneg_left fro hp]

/-- At each common history the two binary affinities multiply
against the child bounds even when the tests differ by history. -/
theorem branches (u v a b c r : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hr : 0 ≤ r)
    (ha : a ≤ r) (hb : b ≤ r) (hc : u+v ≤ c) :
    u*a + v*b ≤ c*r := by
  calc
    _ ≤ u*r+v*r := add_le_add (mul_le_mul_of_nonneg_left ha hu)
      (mul_le_mul_of_nonneg_left hb hv)
    _ ≤ _ := by rw [← add_mul]; exact mul_le_mul_of_nonneg_right hc hr

#print axioms preserve
#print axioms phaseTerm
#print axioms branches
end MixedPurificationCheck
