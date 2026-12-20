import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace VarianceCheck
open Finset

/-- A sparse set chosen on the original record retains expected energy
    after auxiliary flagging, even with nonconstant inclusion rates. -/
theorem sparse {I : Type*} (S : Finset I) (p e : I → ℝ)
    (c : ℝ) (hp : ∀ i ∈ S, c ≤ p i) (he : ∀ i ∈ S, 0 ≤ e i) :
    c * ∑ i ∈ S, e i ≤ ∑ i ∈ S, p i * e i := by
  rw [mul_sum]
  exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hp i hi) (he i hi)

/-- Linear bound on each rare contribution by the convex excess above
    a fixed threshold plus its probability times that threshold. -/
theorem excess (z t a : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) :
    a*z ≤ a*t + max 0 (z-t) := by
  rcases le_total z t with h | h
  · linarith [mul_le_mul_of_nonneg_left h ha, le_max_left (0:ℝ) (z-t)]
  · linarith [mul_le_mul_of_nonneg_right hb (sub_nonneg.mpr h),
      le_max_right (0:ℝ) (z-t)]

/-- Subtract the old conditional covariance from the inverse-weighted one.
    p is flag probability and w1 the flagged conditional mean of W. -/
theorem removal (p r0 r1 w0 w1 raw0 raw1 : ℝ) :
    ((1-p)*raw0+p*raw1 - ((1-p)*r0+p*r1)*w1) -
      ((1-p)*(raw0-r0*w0)+p*(raw1-r1*w1)) = (1-p)*r0*(w0-w1) := by ring

#print axioms sparse
#print axioms excess
#print axioms removal
end VarianceCheck
