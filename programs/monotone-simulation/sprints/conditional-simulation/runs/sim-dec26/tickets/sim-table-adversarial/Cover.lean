import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Adversarial
open Finset
variable {A I : Type}

/-- Weight each sample by its probability times its response survival.
    The pointwise product estimate is retained in Tree.lean. When the new
    positions would remove half the weight, they carry a full cover unit
    in the scaled measure. -/
theorem cover (samples : Finset A) (fresh : Finset I)
    (s : A → ℝ) (z : A → I → ℝ)
    (positive : ∀ x ∈ samples, 0 ≤ s x)
    (keep : ∀ x ∈ samples, 1 - ∑ i ∈ fresh, z x i ≤ ∏ i ∈ fresh, (1 - z x i))
    (loss : 2 * ∑ x ∈ samples, s x * ∏ i ∈ fresh, (1 - z x i)
          ≤ ∑ x ∈ samples, s x) :
    ∑ x ∈ samples, s x ≤ ∑ i ∈ fresh, 2 * ∑ x ∈ samples, s x * z x i := by
  have h := sum_le_sum (s := samples) (fun x hx =>
    mul_le_mul_of_nonneg_left (keep x hx) (positive x hx))
  simp only [mul_sub, mul_one, mul_sum, sum_sub_distrib] at h
  rw [← mul_sum, sum_comm]
  linarith

/-- Control the scaled cost by the survival-weighted cost. -/
theorem cost (samples : Finset A) (labels : Finset I)
    (s : A → ℝ) (z : A → I → ℝ) (W : ℝ)
    (price : ∑ x ∈ samples, s x * ∑ i ∈ labels, z x i ≤ W * ∑ x ∈ samples, s x) :
    ∑ i ∈ labels, 2 * ∑ x ∈ samples, s x * z x i ≤ (2*W) * ∑ x ∈ samples, s x := by
  rw [← mul_sum, sum_comm, mul_assoc]
  simpa only [mul_sum] using mul_le_mul_of_nonneg_left price (show (0:ℝ) ≤ 2 by norm_num)

#print axioms cover
#print axioms cost
end Adversarial
