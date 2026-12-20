import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

open Finset
namespace TriangleMix
variable {I : Type*} [Fintype I]

/-- Weighted jump identity. A is the matrix of unscaled upper block terms
and x vanishes on blocks strictly preceding jump k. -/
theorem jump (d x : I → ℝ) (A : I → I → ℝ) (k : I)
    (hd : ∀ i, 0 < d i)
    (support : ∀ i, d i < d k → x i = 0) :
    d k * (∑ i, x i * ∑ j, A i j * x j) =
    ∑ i, (min 1 (d k / d i) * x i) * ∑ j, d i * A i j * x j := by
  rw [mul_sum]
  refine sum_congr rfl fun i _ => ?_
  by_cases h : d i < d k
  · simp [support i h]
  · rw [min_eq_right ((div_le_one (hd i)).mpr (le_of_not_gt h))]
    simp_rw [mul_assoc (d i), ← mul_sum]
    have hi := (hd i).ne'
    field_simp
    ring

/-- Ordinary scaled row masses have column sums at most five.
Deleting arbitrary bad blocks loses at most six units each. -/
theorem deletion (a : I → I → ℝ) (b : I → ℝ)
    (nonneg : ∀ i j, 0 ≤ a i j)
    (hb : ∀ i, 0 ≤ b i)
    (row : ∀ i, ∑ j, a i j ≤ 1)
    (col : ∀ j, ∑ i, a i j ≤ 5) :
    (∑ i, ∑ j, a i j) - 6 * (∑ i, b i) ≤
      ∑ i, ∑ j, (1-b i)*(1-b j)*a i j := by
  have r : (∑ i, ∑ j, b i * a i j) ≤ ∑ i, b i := by
    refine sum_le_sum fun i _ => ?_
    rw [← mul_sum]
    exact mul_le_of_le_one_right (hb i) (row i)
  have c : (∑ i, ∑ j, b j * a i j) ≤ 5 * ∑ j, b j := by
    rw [sum_comm, mul_sum]
    refine sum_le_sum fun j _ => ?_
    rw [← mul_sum, mul_comm (5:ℝ)]
    exact mul_le_mul_of_nonneg_left (col j) (hb j)
  have core : (∑ i, ∑ j, (a i j - b i * a i j - b j * a i j)) ≤
      ∑ i, ∑ j, (1-b i)*(1-b j)*a i j := by
    exact sum_le_sum fun i _ => sum_le_sum fun j _ => by
      nlinarith [mul_nonneg (mul_nonneg (hb i) (hb j)) (nonneg i j)]
  simp only [sum_sub_distrib] at core
  linarith

#print axioms jump
#print axioms deletion
end TriangleMix
