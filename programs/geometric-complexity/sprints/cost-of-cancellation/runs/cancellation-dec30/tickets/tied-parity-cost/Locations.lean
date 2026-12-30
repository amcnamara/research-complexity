import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TiedLocations

open Finset

/-- The isolated summand cannot disappear in a digit expansion, even when
all displacements are real and the bits are no longer binary. -/
theorem digit {I : Type} [Fintype I]
    (x : ℝ) (w y : I → ℝ) (nz : x ≠ 0)
    (eq : x = ∑ i, w i * y i) : ∃ i, y i ≠ 0 := by
  by_contra h
  apply nz
  rw [eq]
  refine sum_eq_zero ?_
  intro i _
  have h₀ : y i = 0 := by
    by_contra hn
    exact h ⟨i, hn⟩
  rw [h₀, mul_zero]

/-- A maximizer chosen using just the active group and its mass term
works for every choice of the common outside contribution. -/
theorem conditionalPick {Q : Type} (S : Set Q) (active outside : Q → ℝ)
    (q best : Q) (top common : ℝ) (hq : q ∈ S) (hb : best ∈ S)
    (fixed : ∀ x ∈ S, outside x = common)
    (maximizes : ∀ x ∈ S, active x ≤ active best)
    (witness : active q + outside q = top)
    (valid : active best + outside best ≤ top) :
    active best + outside best = top := by
  linarith [fixed q hq, fixed best hb, maximizes q hq]

/-- A lower bound on the total number of forced choices from active slots.
The hypotheses use natural counts scaled to avoid rounding. -/
theorem many {I : Type} [Fintype I] (active : Finset I)
    (m : ℕ) (weight : I → ℕ)
    (half : Fintype.card I ≤ 2 * active.card)
    (spread : ∀ i ∈ active, m ≤ (2^60 : ℕ) * weight i) :
    2 * m * Fintype.card I ≤ (2^62 : ℕ) * ∑ i, weight i := by
  have lower : active.card * m ≤ (2^60 : ℕ) * ∑ i ∈ active, weight i := by
    have h := sum_le_sum spread
    simpa only [sum_const, smul_eq_mul, ← mul_sum] using h
  have upper : ∑ i ∈ active, weight i ≤ ∑ i, weight i :=
    sum_le_sum_of_subset (subset_univ _)
  have h₀ := Nat.mul_le_mul_left (2*m) half
  have h₁ := Nat.mul_le_mul_left (2^60) upper
  linarith

/-- A zero set on the copied positions fixes every keep-or-zero choice
where the underlying displacement is nonzero. -/
theorem determined (s t : Bool) (x y : ℝ)
    (hx : x ≠ 0) (hy : y ≠ 0)
    (same : ((if s then x else 0) = 0) ↔ ((if t then y else 0) = 0)) :
    s = t := by
  cases s <;> cases t <;> simp_all

/-- In a family with homogeneous constraints the direction need not be
the difference of two generators. The kept-coordinate rule is linear. -/
theorem pass (s : Bool) (x y z w : ℝ)
    (a : z = if s then x else 0)
    (b : w = if s then y else 0) :
    z-w = if s then x-y else 0 := by
  cases s <;> simp_all

#print axioms digit
#print axioms conditionalPick
#print axioms many
#print axioms determined
#print axioms pass

end TiedLocations
