import Mathlib.Data.Nat.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace ActiveBank
open Finset

/-- Shift inside the carrier without assuming that a failure has many ones. -/
theorem compensate (p W t a f : ℕ) (enough : W+t ≤ p)
    (success : a ≤ W) (failure : f ≤ W) :
    ∃ q, p-(W+t) ≤ q ∧ q ≤ p+(W+t) ∧ q+f = p+a+t := by
  refine ⟨p+a+t-f, ?_⟩
  omega

/-- A pre-state comparison suffices when the successful corners tie. -/
theorem forcedTie (small large lower upper : ℕ)
    (same : small = large)
    (comparison : small ≤ lower) (nest : lower ≤ upper) (top : upper ≤ large) :
    upper = small := by omega

theorem increasingDigit (p q a b : ℕ) (h : 2*p+a ≤ 2*q+b) (agree : p = q) :
    a ≤ b := by omega

theorem variation {T X : Type} (steps : Finset T) (prefixes : Finset X)
    (changed : T → X → ℕ) (bad right : T → ℕ)
    (width v w : ℕ)
    (vertical : ∀ i ∈ prefixes, ∑ t ∈ steps, changed t i ≤ v)
    (horizontal : ∀ t ∈ steps, right t ≤ w)
    (cover : ∀ t ∈ steps, bad t ≤ (∑ i ∈ prefixes, changed t i) + width * right t) :
    ∑ t ∈ steps, bad t ≤ prefixes.card*v + steps.card*(width*w) := by
  have hor : ∀ t ∈ steps, width * right t ≤ width * w :=
    fun t ht => Nat.mul_le_mul_left _ (horizontal t ht)
  refine le_trans (sum_le_sum cover) ?_
  rw [sum_add_distrib, sum_comm]
  apply Nat.add_le_add
  · simpa using sum_le_sum vertical
  · simpa using sum_le_sum hor

/-- Each retained center can account for at most twice the lag in centers. -/
theorem capacity (h n lag levels cost : ℕ) (bad good len : ℕ → ℕ)
    (partition : ∀ t < h, n ≤ bad t + good t)
    (packing : ∀ t < h, good t ≤ (2*lag)*len t)
    (rank : ∀ t < h, len t ≤ levels)
    (charge : ∑ t ∈ range h, bad t ≤ cost) :
    h*n ≤ cost + h*(2*lag*levels) := by
  have step : ∀ t ∈ range h, n ≤ bad t + 2*lag*levels := by
    intro t ht
    have lt := mem_range.mp ht
    exact le_trans (partition t lt) (Nat.add_le_add_left
      (le_trans (packing t lt) (Nat.mul_le_mul_left _ (rank t lt))) _)
  have hs := sum_le_sum step
  rw [sum_add_distrib] at hs
  simp at hs
  exact le_trans hs (Nat.add_le_add_right charge _)

theorem cone (u : ℕ) :
    ∑ i ∈ range u, (2:ℕ)^(i+1) ≤ 2*2^u := by
  induction u with
  | zero => simp
  | succ u ih =>
    rw [sum_range_succ, pow_succ]
    omega

#print axioms compensate
#print axioms forcedTie
#print axioms increasingDigit
#print axioms variation
#print axioms capacity
#print axioms cone
end ActiveBank
