import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Adversarial
open Finset

/-- The ordered cross terms are total squared minus the sum of squares.
    Bounding them by one leaves at most one unit beyond a maximum. -/
theorem block {I : Type} (U : Finset I) (w : I → ℝ) (m : ℝ) (mp : 0 ≤ m)
    (weights : ∀ i ∈ U, 0 ≤ w i ∧ w i ≤ m)
    (cross : (∑ i ∈ U, w i)^2 - ∑ i ∈ U, (w i)^2 ≤ 1) :
    ∑ i ∈ U, w i ≤ m+1 := by
  have bound : ∑ i ∈ U, (w i)^2 ≤ m * ∑ i ∈ U, w i := by
    rw [mul_sum]
    apply sum_le_sum
    intro i hi
    rw [sq]
    exact mul_le_mul_of_nonneg_right (weights i hi).2 (weights i hi).1
  by_contra! bad
  have h : 1 < ∑ i ∈ U, w i := by linarith
  have t := mul_lt_mul_of_pos_right bad (lt_trans (by norm_num : (0:ℝ) < 1) h)
  nlinarith

/-- The good lifts can be rare. Extract old words with a shared lower
    bound on their conditional success probability before amplification. -/
theorem enough (mass volume good : ℝ) (h0 : 0 ≤ mass) (h1 : 0 ≤ volume)
    (lower : mass / 2 ≤ good)
    (upper : good ≤ volume + (1-volume)*(mass/4)) :
    mass / 4 ≤ volume := by
  nlinarith [mul_nonneg h0 h1]

/-- Cost after conditioning on an erasure. -/
theorem localSum {I : Type} (S : Finset I) (w m : I → ℝ) (g : ℕ) (cap : ℝ)
    (h : ∀ i ∈ S, w i ≤ m i + 1)
    (card : S.card ≤ g) (top : ∑ i ∈ S, m i ≤ cap) :
    ∑ i ∈ S, w i ≤ cap + g := by
  apply (sum_le_sum h).trans
  rw [sum_add_distrib, sum_const, nsmul_eq_mul, mul_one]
  exact add_le_add top (Nat.cast_le.mpr card)

#print axioms block
#print axioms enough
#print axioms localSum
end Adversarial
