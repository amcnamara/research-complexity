import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CovarianceRounding
open Finset

/-- Taylor remainders over independent replacement blocks.
B i j is the squared norm of row i restricted to block j. -/
theorem remainder {ι κ : Type*} [Fintype ι] [Fintype κ]
    (B : ι → κ → ℝ) (x : ι → ℝ) (r c : ℝ)
    (nonneg : ∀ i j, 0 ≤ B i j) (hc : 0 ≤ c)
    (rows : ∀ i, ∑ j, B i j ≤ r) (cols : ∀ j, ∑ i, B i j ≤ c) :
    ∑ j, (∑ i, B i j * x i) ^ 2 ≤ c * r * ∑ i, x i ^ 2 := by
  have each (j : κ) : (∑ i, B i j * x i) ^ 2 ≤ c * ∑ i, B i j * x i ^ 2 := by
    have hs : ∀ i ∈ (univ : Finset ι), 0 ≤ B i j * x i ^ 2 :=
      fun i _ => mul_nonneg (nonneg i j) (sq_nonneg _)
    refine (sum_sq_le_sum_mul_sum_of_sq_eq_mul univ
      (fun i _ => nonneg i j) hs (r := fun i => B i j * x i) ?_).trans
        (mul_le_mul_of_nonneg_right (cols j) (sum_nonneg hs))
    intros
    ring
  refine (sum_le_sum (fun j _ => each j)).trans ?_
  rw [← mul_sum, mul_assoc, sum_comm]
  refine mul_le_mul_of_nonneg_left ?_ hc
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (rows i) (sq_nonneg _)

/-- A pair with rare marginal cannot have large negative covariance. -/
theorem rare (a b : ℝ) (ha : a = 1 / 10) (hb : 0 ≤ b) :
    -(1 / 2 : ℝ) * a * (1 - a) < b - a^2 := by
  rw [ha]
  linarith

#print axioms remainder
#print axioms rare
end CovarianceRounding
