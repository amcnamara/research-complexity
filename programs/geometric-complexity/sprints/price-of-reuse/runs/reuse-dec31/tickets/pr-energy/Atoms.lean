import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A fractional sum of dominated products controls the clipped energy.
Coefficients may be smaller than one. -/

namespace RegisterAtoms
open Finset

variable {I J : Type*} [Fintype J]
    (A : I → I → ℝ) (U : J → I → I → ℝ) (c : J → ℝ)
    (hc : ∀ j, 0 ≤ c j) (hu : ∀ j i k, 0 ≤ U j i k)
    (dom : ∀ j i k, U j i k ≤ A i k)
    (total : ∀ i k, ∑ j, c j * U j i k = A i k)
    (cross : ∀ j i k, U j i i * U j k k = U j i k * U j k i)

include hc hu dom total cross in
theorem pair (i k : I) :
    (∑ j, c j * (U j i i * U j k k)) ≤ min (A i i * A k k) (A i k * A k i) := by
  have bound (r s t u : I) :
      ∑ j, c j * (U j r s * U j t u) ≤ A r s * A t u := by
    rw [← total r s, sum_mul]
    refine sum_le_sum fun j _ => ?_
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_left (dom j t u) (mul_nonneg (hc j) (hu j r s))
  refine le_min (bound i i k k) ?_
  apply le_trans _ (bound i k k i)
  exact le_of_eq (sum_congr rfl fun j _ => congrArg (c j * ·) (cross j i k))

variable [Fintype I]

include hc hu dom total cross in
/-- Take y_i = x_i / A_ii on the positive selected diagonals. -/
theorem energy (y : I → ℝ) (hy : ∀ i, 0 ≤ y i) :
    (∑ i, y i * A i i)^2 ≤
      (∑ j, c j) * ∑ i, ∑ k, (y i * y k) * min (A i i * A k k) (A i k * A k i) := by
  let d := fun j => ∑ i, y i * U j i i
  have mass : ∑ i, y i * A i i = ∑ j, c j * d j := by
    simp only [d, ← total, mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => by ring
  rw [mass]
  have cs : (∑ j, c j * d j)^2 ≤ (∑ j, c j) * ∑ j, c j * (d j)^2 :=
    sum_sq_le_sum_mul_sum_of_sq_eq_mul univ (fun j _ => hc j)
      (fun j _ => mul_nonneg (hc j) (sq_nonneg (d j))) (fun j _ => by ring)
  apply cs.trans
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg fun j _ => hc j)
  simp only [d, pow_two, sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun i _ => ?_
  rw [sum_comm]
  refine sum_le_sum fun k _ => ?_
  apply le_trans _ (mul_le_mul_of_nonneg_left (pair A U c hc hu dom total cross i k)
    (mul_nonneg (hy i) (hy k)))
  rw [mul_sum]
  exact le_of_eq (sum_congr rfl fun j _ => by ring)

/-- Scaling down a two-sided approximation leaves small nonnegative error. -/
theorem residual {a b e : ℝ} (ha : 0 ≤ a) (he : 0 ≤ e)
    (lo : (1 - e) * a ≤ b) (hi : b ≤ (1 + e) * a) :
    0 ≤ a - b / (1 + e) ∧ a - b / (1 + e) ≤ 2 * e * a := by
  have hp : 0 < 1 + e := by linarith
  constructor
  · rw [sub_nonneg, div_le_iff₀ hp]
    linarith
  · rw [sub_le_comm, le_div_iff₀ hp]
    nlinarith only [lo, mul_nonneg (sq_nonneg e) ha]

#print axioms energy
#print axioms residual
end RegisterAtoms
