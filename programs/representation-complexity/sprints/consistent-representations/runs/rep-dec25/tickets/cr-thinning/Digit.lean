import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace DigitRoot

/-- One choice of orientation supplies both sets of free physical digits. -/
theorem orient (a b x y : ℕ) (hx : a+x = 3*b) (hp : y ≤ 3*b)
    (ha : 2*b ≤ a+(3*b-y)) (hb : 2*b ≤ x+y) :
    (b ≤ a ∧ b ≤ y) ∨ (b ≤ x ∧ b ≤ 3*b-y) := by
  omega

/-- Applying the second row difference to the distance matrix gives
    twice the coordinate row, over the integers before any normalization. -/
theorem difference (i j : ℤ) :
    |i-1-j| - 2*|i-j| + |i+1-j| = if i = j then 2 else 0 := by
  rcases lt_trichotomy i j with h | h | h
  · rw [abs_of_nonpos (by omega : i-1-j ≤ 0), abs_of_nonpos (by omega : i-j ≤ 0),
      abs_of_nonpos (by omega : i+1-j ≤ 0), if_neg h.ne]
    omega
  · subst j
    simp
  · rw [abs_of_nonneg (by omega : 0 ≤ i-1-j), abs_of_nonneg (by omega : 0 ≤ i-j),
      abs_of_nonneg (by omega : 0 ≤ i+1-j), if_neg h.ne']
    omega

/-- When all remaining observations are fixed, a uniform loss in squared
    linear overlap charges the entire squared norm of the tensor. -/
theorem contract {X Y : Type*} [Fintype X] [Fintype Y]
    (P : X → ℝ) (f : Y → X → ℝ) (c : ℝ)
    (fiber : ∀ y, (∑ x, P x * f y x)^2 ≤ c * ∑ x, (f y x)^2) :
    ∑ y, (∑ x, P x * f y x)^2 ≤ c * ∑ y, ∑ x, (f y x)^2 := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun y _ => fiber y

#print axioms orient
#print axioms difference
#print axioms contract
end DigitRoot
