import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReadoutCheck
open Finset

/-- One history's children in a likelihood comparison. -/
theorem children {I : Type*} (s : Finset I) (r t : I → ℝ)
    (p q d : ℝ) (hp : 0 ≤ p) (ht : ∀ i ∈ s, 0 ≤ t i)
    (h : ∑ i ∈ s, t i = 1)
    (hd : ∑ i ∈ s, |r i - t i| ≤ d) :
    ∑ i ∈ s, |p * r i - q * t i| ≤ p*d + |p-q| := by
  calc
    _ ≤ ∑ i ∈ s, (p * |r i - t i| + |p-q| * t i) := by
      apply sum_le_sum
      intro i hi
      rw [show p*r i - q*t i = p*(r i-t i)+(p-q)*t i by ring]
      apply (abs_add_le _ _).trans
      rw [abs_mul, abs_mul, abs_of_nonneg hp, abs_of_nonneg (ht i hi)]
    _ ≤ _ := by
      rw [sum_add_distrib, ← mul_sum, ← mul_sum, h, mul_one]
      exact add_le_add_right (mul_le_mul_of_nonneg_left hd hp) _

/-- The real part of the four character sum is the residue filter. -/
theorem phase (l : ℕ) :
    1 + (if l % 4 = 0 then 2 else if l % 4 = 2 then -2 else (0:ℤ))
      + (if l % 2 = 0 then 1 else -1) = (if l % 4 = 0 then 4 else 0) := by
  split_ifs <;> omega

#print axioms children
#print axioms phase
end ReadoutCheck
