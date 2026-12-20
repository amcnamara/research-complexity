import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Background
open Finset

/-- Inverse conditional variance control, uniform in the nonnegative weights. -/
theorem reciprocal {ι : Type*} (s : Finset ι) (w a : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (ha : ∀ i ∈ s, 0 < a i)
    (one : ∑ i ∈ s, w i = 1) (v : ℝ) (hv : 0 < v)
    (ave : ∑ i ∈ s, w i * a i = v) :
    1 / v ≤ ∑ i ∈ s, w i / a i := by
  have h : ∑ i ∈ s, (2*v*w i - w i*a i) ≤ ∑ i ∈ s, v^2 * (w i / a i) := by
    apply sum_le_sum
    intro i hi
    have ai := ha i hi
    rw [← mul_div_assoc, le_div_iff₀ ai]
    nlinarith [mul_nonneg (hw i hi) (sq_nonneg (v-a i))]
  rw [sum_sub_distrib, ← mul_sum, one, ave, ← mul_sum] at h
  rw [div_le_iff₀ hv]
  apply le_of_mul_le_mul_left _ hv
  linarith

/-- For any interaction matrix, mask signs m give coefficient zero across
    opposite fragments and twice the original inside each fragment. -/
theorem mask (x y i j a : ℝ) (hi : i^2 = 1) (hj : j^2 = 1) :
    a*x*y + a*(i*x)*(j*y) = (a/2)*(i+j)^2*x*y := by
  rw [add_sq, hi, hj]
  ring

/-- Averaging the conditional log bound with a mean-square correction
    and a separate loss on exceptional fields. -/
theorem localLoss {ι : Type*} (s : Finset ι) (w loss m err : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (B C D : ℝ) (hc : 0 ≤ C)
    (cost : ∀ i ∈ s, loss i ≤ B + C*(m i)^2 + err i)
    (one : ∑ i ∈ s, w i = 1) (v : ℝ) (var : ∑ i ∈ s, w i*(m i)^2 ≤ v)
    (tail : ∑ i ∈ s, w i*err i ≤ D) :
    ∑ i ∈ s, w i*loss i ≤ B+C*v+D := by
  calc
    _ ≤ ∑ i ∈ s, (B*w i + C*(w i*(m i)^2) + w i*err i) := by
      apply sum_le_sum
      intro i hi
      linarith [mul_le_mul_of_nonneg_left (cost i hi) (hw i hi)]
    _ ≤ _ := by
      rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, one]
      nlinarith [mul_le_mul_of_nonneg_left var hc]

#print axioms reciprocal
#print axioms mask
#print axioms localLoss
end Background
