import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GradientReview

/-- x is the squared directional response, a is the conditional
third moment times the reciprocal squared floor. -/
theorem transfer {ι : Type*} (s : Finset ι) (q d x a : ι → ℝ) (h : ℝ)
    (hq : ∀ i, 0 ≤ q i) (hd : ∀ i, 0 ≤ d i) (hx : ∀ i, 0 ≤ x i)
    (bound : ∀ i, d i ^ 3 * x i ≤ a i) :
    2*h*(∑ i ∈ s, q i * (d i ^ 2 * x i)) ≤
    h^2*(∑ i ∈ s, q i * (d i * x i)) + ∑ i ∈ s, q i * a i := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  have step : 2*h*(d i ^ 2 * x i) ≤ h^2*(d i * x i) + a i := by
    nlinarith [bound i, mul_nonneg (mul_nonneg (hd i) (hx i)) (sq_nonneg (h - d i))]
  linarith only [mul_le_mul_of_nonneg_left step (hq i)]

theorem absorb (loss err op nuc pairing : ℝ)
    (h : pairing ≤ op*nuc + loss*err) :
    -loss^2 + 2*pairing ≤ 2*op*nuc + err^2 := by
  nlinarith [sq_nonneg (loss - err)]

#print axioms transfer
#print axioms absorb
end GradientReview
