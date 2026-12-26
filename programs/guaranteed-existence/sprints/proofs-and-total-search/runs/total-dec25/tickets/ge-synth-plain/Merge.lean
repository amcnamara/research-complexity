import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Merge
open Finset
variable {I : Type} [Fintype I]

/-- The origin has been removed from the sum. Values of the test elsewhere
    only matter on nonzero coefficients. -/
theorem supportPrice [DecidableEq I] (o : I) (c p : I → ℝ) (B : ℝ) (hB : 0 ≤ B)
    (hp : p o = 1) (hsmall : ∀ i, i ≠ o → c i ≠ 0 → B * |p i| ≤ 1)
    (hm : ∑ i, c i * p i = 0) :
    (1+B) * |c o| ≤ ∑ i, |c i| := by
  have eq : ∑ i ∈ univ.erase o, c i * p i = -c o := by
    have h := add_sum_erase univ (fun i => c i * p i) (mem_univ o)
    simp only [hp, mul_one, hm] at h
    linarith
  have cost : B * |c o| ≤ ∑ i ∈ univ.erase o, |c i| := by
    calc
      B * |c o| = B * |∑ i ∈ univ.erase o, c i * p i| := by rw [eq, abs_neg]
      _ ≤ B * ∑ i ∈ univ.erase o, |c i * p i| := by
        exact mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) hB
      _ ≤ ∑ i ∈ univ.erase o, |c i| := by
        rw [mul_sum]
        refine sum_le_sum fun i hi => ?_
        by_cases h : c i = 0
        · simp [h]
        rw [abs_mul, mul_left_comm]
        exact mul_le_of_le_one_right (abs_nonneg _) (hsmall i (mem_erase.mp hi).1 h)
  rw [← add_sum_erase univ (fun i => |c i|) (mem_univ o), add_mul, one_mul]
  exact add_le_add le_rfl cost

/-- Total membership count bounds the number of frequent coordinates. -/
theorem frequent (freq : I → ℕ) (k w : ℕ) (hk : 0 < k)
    (h : ∑ i, freq i ≤ k * w) :
    (univ.filter fun i => k < 2 * freq i).card ≤ 2 * w := by
  let S := univ.filter fun i => k < 2 * freq i
  have a : k * S.card ≤ k * (2*w) := by
    calc
      k * S.card = ∑ _i ∈ S, k := by simp [mul_comm]
      _ ≤ ∑ i ∈ S, 2 * freq i :=
        sum_le_sum fun i hi => (mem_filter.mp hi).2.le
      _ ≤ ∑ i, 2 * freq i := sum_le_univ_sum_of_nonneg fun i => Nat.zero_le _
      _ ≤ k * (2*w) := by rw [← mul_sum, mul_left_comm k 2 w]; exact Nat.mul_le_mul_left 2 h
  exact le_of_mul_le_mul_left a hk

#print axioms supportPrice
#print axioms frequent
end Merge
