import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WalshTruncation
open Finset

theorem relativeTerm {d k j : ℕ} (t : Fin d → ℝ) (h : ∀ i, 0 ≤ t i)
    (R : ℝ) (cap : ∀ i, t i ≤ R)
    (sum : ∑ i, t i ^ k = R ^ k) :
    ∑ i, t i ^ (k + j) ≤ R ^ k * R ^ j := by
  calc
    _ ≤ ∑ i, t i ^ k * R ^ j := by
      apply sum_le_sum
      intro i _
      rw [pow_add]
      exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (h i) (cap i) j)
        (pow_nonneg (h i) k)
    _ = _ := by rw [← sum_mul, sum]

theorem batch (A c g u v : ℝ) (ha : 0 ≤ A) (hc : 0 ≤ c) (hu : 0 ≤ u)
    (h : v ≤ u*g) : (A+c*g)^2 + c^2*v ≤ (A+c*g)^2 + (c*u)*(A+c*g) := by
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg c),
    mul_nonneg (mul_nonneg hc hu) ha]

theorem clipTail (b T : ℝ) :
    T * (b - T) ≤ b^2 := by
  nlinarith [sq_nonneg (b-T), sq_nonneg (b+T)]

#print axioms relativeTerm
#print axioms batch
#print axioms clipTail
end WalshTruncation
