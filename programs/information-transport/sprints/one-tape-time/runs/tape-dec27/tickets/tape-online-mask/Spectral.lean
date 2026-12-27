import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A signed rectangle estimate with repeated orthogonal rows.
The row mass of the Gram matrix is the product of the number of columns
and the multiplicity of the given row for a bilinear character matrix. -/

namespace TapeMask
open Finset
variable {I J : Type} [Fintype I] [Fintype J]

def gram (H : I → J → ℝ) (i k : I) : ℝ := ∑ j, H i j * H k j

private theorem expand (H : I → J → ℝ) (a : I → ℝ) :
    (∑ j, (∑ i, a i * H i j)^2) =
    ∑ i, ∑ k, gram H i k * (a i * a k) := by
  simp only [sq, sum_mul, mul_sum, gram]
  rw [sum_comm]
  refine sum_congr rfl fun i _ ↦ ?_
  rw [sum_comm]
  exact sum_congr rfl fun k _ ↦ sum_congr rfl fun j _ ↦ by ring

private theorem gram_bound (H : I → J → ℝ) (a : I → ℝ) (R : ℝ)
    (nonneg : ∀ i k, 0 ≤ gram H i k)
    (rows : ∀ i, ∑ k, gram H i k ≤ R) :
    (∑ j, (∑ i, a i * H i j)^2) ≤ R * ∑ i, (a i)^2 := by
  rw [expand]
  have symm (i k : I) : gram H i k = gram H k i := by simp [gram, mul_comm]
  have one : (∑ i, ∑ k, gram H i k * (a i)^2) ≤ R * ∑ i, (a i)^2 := by
    rw [mul_sum]
    refine sum_le_sum fun i _ ↦ ?_
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (rows i) (sq_nonneg _)
  have two : (∑ i, ∑ k, gram H i k * (a k)^2) ≤ R * ∑ i, (a i)^2 := by
    rw [sum_comm]
    simpa only [symm] using one
  have h : 2 * (∑ i, ∑ k, gram H i k * (a i * a k)) ≤
      (∑ i, ∑ k, gram H i k * (a i)^2) + (∑ i, ∑ k, gram H i k * (a k)^2) := by
    simp only [mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun i _ ↦ sum_le_sum fun k _ ↦ ?_
    nlinarith [mul_nonneg (nonneg i k) (sq_nonneg (a i - a k))]
  linarith

theorem signed_rectangle (H : I → J → ℝ) (a : I → ℝ) (b : J → ℝ) (R : ℝ)
    (nonneg : ∀ i k, 0 ≤ gram H i k)
    (rows : ∀ i, ∑ k, gram H i k ≤ R) :
    (∑ j, (∑ i, a i * H i j) * b j)^2 ≤
      (R * ∑ i, (a i)^2) * ∑ j, (b j)^2 := by
  apply (sum_mul_sq_le_sq_mul_sq univ (fun j ↦ ∑ i, a i * H i j) b).trans
  exact mul_le_mul_of_nonneg_right (gram_bound H a R nonneg rows)
    (sum_nonneg fun _ _ ↦ sq_nonneg _)

#print axioms signed_rectangle
end TapeMask
