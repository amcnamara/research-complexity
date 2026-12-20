import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace AssignmentStatistics

/-- If the same candidate is close at two supports, they differ in few rows. -/
theorem radius (n d a b R : ℕ) (h : 2*n*d ≤ a+b)
    (ha : a ≤ R) (hb : b ≤ R) : n*d ≤ R := by linarith

/-- Two small-rank perturbations at each of t assignments cannot
erase the entire rank of a separated block difference. -/
theorem separated (t R n k d : ℕ) (hbudget : 8*t*R < n*k)
    (hsupport : k ≤ d) (hlower : n*d ≤ 4*(2*t*R)) : False := by
  nlinarith [Nat.mul_le_mul_left n hsupport]

/-- The tuple map is injective once distances away from zero
preclude small pairwise errors. -/
theorem packed {α β : Type*} [Fintype β] (s : Finset α) (f : α → β)
    (cost : α → α → ℕ) (T : ℕ)
    (hfar : ∀ x ∈ s, ∀ y ∈ s, x ≠ y → T < cost x y)
    (hclose : ∀ x ∈ s, ∀ y ∈ s, f x = f y → cost x y ≤ T) :
    s.card ≤ Fintype.card β := by
  classical
  have h : Set.InjOn f s := by
    intro x hx y hy hxy
    by_contra hne
    exact (Nat.not_lt_of_le (hclose x hx y hy hxy)) (hfar x hx y hy hne)
  rw [← Finset.card_image_of_injOn h]
  exact Finset.card_le_univ _

/-- Multiplicative control of the coarse event plus two phase errors. -/
theorem coarse (x y x' y' e : ℝ) (hx : x ≤ x'+e) (hy : y' ≤ y+e)
    (h : x' ≤ 2*y') : x ≤ 2*y+3*e := by linarith

#print axioms radius
#print axioms separated
#print axioms packed
#print axioms coarse
end AssignmentStatistics
