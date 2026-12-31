import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Column charges can have either sign. A draw selects one row
    per retained price map. The surviving columns avoid all its zeros. -/
namespace Survival
open Finset

theorem mask {J S : Type} [Fintype J] [Fintype S]
    (a : J → ℝ) (p : S → ℝ) (keep : S → J → ℝ) (b : ℝ)
    (prob : ∀ s, 0 ≤ p s) (total : ∑ s, p s = 1)
    (cover : ∀ j, 2 ≤ 3 * ∑ s, p s * keep s j)
    (cap : ∀ s, ∑ j, keep s j * max (a j) 0 ≤ b) :
    2 * ∑ j, a j ≤ 3 * b := by
  calc
    _ ≤ 3 * ∑ j, (∑ s, p s * keep s j) * max (a j) 0 := by
        rw [mul_sum, mul_sum]
        apply sum_le_sum
        intro j _
        have h := mul_le_mul_of_nonneg_right (cover j) (le_max_right (a j) 0)
        rw [mul_assoc] at h
        exact le_trans (mul_le_mul_of_nonneg_left (le_max_left _ _) (by norm_num)) h
    _ = 3 * ∑ s, p s * (∑ j, keep s j * max (a j) 0) := by
        simp_rw [sum_mul, mul_sum, mul_assoc]
        rw [sum_comm]
    _ ≤ 3 * ∑ s, p s * b := by
        exact mul_le_mul_of_nonneg_left
          (sum_le_sum fun s _ => mul_le_mul_of_nonneg_left (cap s) (prob s)) (by norm_num)
    _ = _ := by rw [← sum_mul, total, one_mul]

/-- The allowance for the exceptional rows and the masked challenge
    fits inside the separate cost at the padded pair. -/
theorem room (z b f m r : ℝ) (hz : 5 ≤ z) (hb : 4 * z ≤ b)
    (hf : f ≤ b) (hm : m ≤ f + 1) (hr : b + f - 1 ≤ r) :
    3 * (m + z) ≤ 2 * r := by linarith

theorem score (rows rest beta z m r t : ℝ) (hb : 0 ≤ beta)
    (he : 2 * rows ≤ 3 * (beta * z + t))
    (hk : 2 * rest ≤ 3 * (beta * m)) (hr : 3 * (m + z) ≤ 2 * r) :
    2 * (rows + rest - beta * r) ≤ 3 * t := by
  linarith [mul_le_mul_of_nonneg_left hr hb]

theorem single (rows rest beta z m r t : ℝ) (hb : 0 ≤ beta)
    (he : 2 * rows ≤ 3 * (beta * z) + 2 * t)
    (hk : 2 * rest ≤ 3 * (beta * m)) (hr : 3 * (m + z) ≤ 2 * r) :
    rows + rest - beta * r ≤ t := by
  linarith [mul_le_mul_of_nonneg_left hr hb]

#print axioms mask
#print axioms room
#print axioms score
#print axioms single
end Survival
