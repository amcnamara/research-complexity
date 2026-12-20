import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace HalfOverlapCheck

/-- A threshold on the two conditional context masses bounds missed requests
    and transports decoding errors, including contexts of zero mass. -/
theorem transfer {ι : Type} [Fintype ι] (u v e : ι → ℝ) (τ : ℝ)
    (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i) (he : ∀ i, 0 ≤ e i)
    (unit : ∑ i, u i = 1) (ht : 0 ≤ τ) :
    (∑ i, if v i < τ*u i then v i else 0) ≤ τ ∧
    τ * (∑ i, if v i < τ*u i then 0 else u i * e i) ≤ ∑ i, v i * e i := by
  constructor
  · calc
      _ ≤ ∑ i, τ*u i := by
        refine Finset.sum_le_sum fun i _ => ?_
        split
        · exact le_of_lt (by assumption)
        · exact mul_nonneg ht (hu i)
      _ = τ := by rw [← Finset.mul_sum, unit, mul_one]
  · rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    split
    · rw [mul_zero]
      exact mul_nonneg (hv i) (he i)
    · rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (le_of_not_gt (by assumption)) (he i)

/-- Common deficit cancellation for the three conditional kernels. -/
theorem leakage (x b a z D E u v w d : ℝ) (input : x+b+a+z ≤ d)
    (left : u = x+b-D) (middle : v = D+a-E) (right : w ≤ E+z) :
    u+v+w ≤ d := by
  linarith only [input, left, middle, right]

#print axioms transfer
#print axioms leakage
end HalfOverlapCheck
