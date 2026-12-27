import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators

/- The lift is used in the integral domain of binary polynomials, before
   any reduction. Only the displayed hypotheses on the ring are needed. -/
namespace AddressLoad

theorem pair {R : Type*} [CommRing R] [IsDomain R] (x y z w : R)
    (h3 : (3 : R) ≠ 0) (hne : x + y ≠ 0)
    (lin : x + y = z + w) (cub : x^3 + y^3 = z^3 + w^3) :
    (x = z ∧ y = w) ∨ (x = w ∧ y = z) := by
  have h : 3 * (x + y) * (x*y - z*w) = 0 := by
    calc
      _ = ((x+y)^3 - (x^3+y^3)) - 3*(x+y)*(z*w) := by ring
      _ = 0 := by rw [lin, cub]; ring
  have hp := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (mul_ne_zero h3 hne))
  have root : (x-z)*(x-w) = 0 := by
    calc
      _ = x*x - x*(z+w) + z*w := by ring
      _ = 0 := by rw [← lin, ← hp]; ring
  rcases mul_eq_zero.mp root with h1 | h2
  · have a := sub_eq_zero.mp h1
    rw [a] at lin
    exact Or.inl ⟨a, add_left_cancel lin⟩
  · have a := sub_eq_zero.mp h2
    rw [a, add_comm z w] at lin
    exact Or.inr ⟨a, add_left_cancel lin⟩

open Finset
variable {Ω : Type*} [Fintype Ω]

/-- The inputs are a collision count, the bad event indicator and the
    two moment bounds. The conclusion bounds the mass of bad outcomes. -/
theorem badMass (p c bad : Ω → ℝ) (t k μ : ℝ)
    (ht : 0 < t) (hk : 0 < k) (hm : μ ≤ t/8)
    (hp : ∀ i, 0 ≤ p i)
    (hb : ∀ i, bad i = 0 ∨ (bad i = 1 ∧ t/2 ≤ c i))
    (hv : 2*k * (∑ i, p i * (c i - μ)^2) ≤ t^2) :
    9*k * (∑ i, p i * bad i) ≤ 32 := by
  have localCost (i : Ω) : (3*t/8)^2 * bad i ≤ (c i - μ)^2 := by
    rcases hb i with hz | ⟨ho, hi⟩
    · rw [hz, mul_zero]; exact sq_nonneg _
    · rw [ho, mul_one]
      exact pow_le_pow_left₀ (by linarith) (by linarith) 2
  have upper : (3*t/8)^2 * (∑ i, p i * bad i) ≤ ∑ i, p i * (c i - μ)^2 := by
    rw [mul_sum]
    exact sum_le_sum fun i _ => by
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left (localCost i) (hp i)
  have scaled := le_trans (mul_le_mul_of_nonneg_left upper (show 0 ≤ 2*k by linarith)) hv
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos ht)
  linarith only [scaled]

#print axioms pair
#print axioms badMass
end AddressLoad
