import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

namespace OrderingScales
open Finset

/-- Sum the local interpolation remainder against signed coefficients.
The window factor is included in w. The polynomial Q has roots between
sign changes and the interpolation error is dominated by its magnitude.
Only on occupied coordinates is a lower bound on |Q| necessary. -/
theorem localRecovery {ι : Type*} (s : Finset ι) (w f P Q : ι → ℝ) (d : ℝ)
    (agree : ∀ i ∈ s, 0 ≤ w i * Q i)
    (error : ∀ i ∈ s, |f i - P i| ≤ |Q i|)
    (margin : ∀ i ∈ s, w i ≠ 0 → d ≤ |Q i|) :
    |∑ i ∈ s, w i * f i| ≤ |∑ i ∈ s, w i * P i| + ∑ i ∈ s, w i * Q i ∧
    d * ∑ i ∈ s, |w i| ≤ ∑ i ∈ s, w i * Q i := by
  have sign (i : ι) (hi : i ∈ s) : |w i| * |Q i| = w i * Q i := by
    rw [← abs_mul, abs_of_nonneg (agree i hi)]
  constructor
  · have h : |(∑ i ∈ s, w i * f i) - ∑ i ∈ s, w i * P i| ≤
        ∑ i ∈ s, w i * Q i := by
      rw [← sum_sub_distrib]
      apply (abs_sum_le_sum_abs _ _).trans
      apply sum_le_sum
      intro i hi
      rw [← mul_sub, abs_mul, ← sign i hi]
      exact mul_le_mul_of_nonneg_left (error i hi) (abs_nonneg _)
    exact (sub_le_iff_le_add'.mp ((abs_sub_abs_le_abs_sub _ _).trans h))
  · rw [mul_sum]
    apply sum_le_sum
    intro i hi
    by_cases hw : w i = 0
    · simp [hw]
    · rw [← sign i hi, mul_comm d]
      exact mul_le_mul_of_nonneg_left (margin i hi hw) (abs_nonneg _)

#print axioms localRecovery
end OrderingScales
