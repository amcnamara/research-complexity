import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace WordReview
open Finset

/-- Excess rate of clocks competing with a fixed winner. -/
theorem excess {ι : Type*} (s : Finset ι) (p q : ι → ℝ) (r : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (total : ∑ i ∈ s, q i = 1) (hr : 0 ≤ r) :
    (∑ i ∈ s, max 0 (r*q i - p i)) ≤ r := by
  calc
    _ ≤ ∑ i ∈ s, r*q i := by
      apply sum_le_sum
      intro i hi
      exact max_le (mul_nonneg hr (hq i hi)) (sub_le_self _ (hp i hi))
    _ = r := by rw [← mul_sum, total, mul_one]

theorem survival (N rate ratio : ℝ) (hN : 0 < N) (hr : 0 ≤ rate)
    (cap : rate ≤ ratio) : 1 - N/(N+rate) ≤ ratio/N := by
  rw [sub_div' (by linarith : N+rate ≠ 0)]
  apply (div_le_div_iff₀ (by linarith : 0 < N+rate) hN).mpr
  nlinarith [mul_le_mul_of_nonneg_right cap hN.le,
    mul_nonneg (hr.trans cap) hr]

theorem step (N good j : ℝ) (hj : 0 ≤ j) (h : j < N) (hg : 10*good ≤ 9*N) :
    (good-j)/(N-j) ≤ 9/10 := by
  apply (div_le_iff₀ (sub_pos.mpr h)).mpr
  linarith

theorem gaps : (10:ℕ)^10 < 2^5*9^9 ∧ 2*9^8 < (10:ℕ)^8 := by norm_num

#print axioms excess
#print axioms survival
#print axioms step
#print axioms gaps
end WordReview
