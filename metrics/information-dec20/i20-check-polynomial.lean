import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace PolynomialCheck
open Finset

/-- One actual trajectory suffices. W is the reciprocal section size. -/
theorem small {n : ℕ} (F W Z : ℕ → ℝ) (C : ℝ)
    (weight : ∀ i < n, 0 < W i)
    (step : ∀ i < n, 2 * W i * Z i ≤ F i - F (i+1))
    (terminal : 0 ≤ F n)
    (total : F 0 < 2 * (∑ i ∈ range n, W i) * C) :
    ∃ i < n, Z i < C := by
  by_contra h
  have upper : ∀ i < n, 2 * W i * C ≤ F i - F (i+1) := by
    intro i hi
    have le : C ≤ Z i := le_of_not_gt fun bad => h ⟨i, hi, bad⟩
    exact (mul_le_mul_of_nonneg_left le (mul_nonneg (by norm_num) (weight i hi).le)).trans
      (step i hi)
  have charge := sum_le_sum (s := range n) fun i hi => upper i (mem_range.mp hi)
  rw [← sum_mul, ← mul_sum, sum_sub_distrib] at charge
  have tel := sum_range_sub F n
  rw [sum_sub_distrib] at tel
  linarith

/-- Two coefficients per unordered block pair with either orientation. -/
theorem skew {a u v t : ℝ} (hu : |u| ≤ a) (hv : |v| ≤ a) :
    |t * u + t * v| ≤ 2 * a * |t| := by
  rw [← mul_add, abs_mul]
  have h := (abs_add_le u v).trans (add_le_add hu hv)
  linarith only [mul_le_mul_of_nonneg_left h (abs_nonneg t)]

#print axioms small
#print axioms skew
end PolynomialCheck
