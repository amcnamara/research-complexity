import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SampleCompiler
open Finset

/-- Zero estimated denominator is allowed. Both vectors are specified
by cross multiplication, and the estimated posterior may have mass zero. -/
theorem posterior {ι : Type*} [Fintype ι]
    (p q z w : ι → ℝ) (s t : ℝ)
    (ps : ∑ i, p i = s) (qt : ∑ i, q i = t)
    (hs : 0 ≤ s) (hw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i ≤ 1)
    (a : ∀ i, s * z i = p i) (b : ∀ i, t * w i = q i) :
    s * ∑ i, |z i - w i| ≤ 2 * ∑ i, |p i-q i| := by
  have one (i : ι) : s * |z i-w i| ≤ |p i-q i| + |t-s| * w i := by
    rw [← abs_of_nonneg hs, ← abs_mul]
    have id : s * (z i - w i) = (p i-q i) + (t-s) * w i := by
      linarith [a i, b i]
    rw [id]
    have h : |(t-s) * w i| = |t-s| * w i := by rw [abs_mul, abs_of_nonneg (hw i)]
    rw [abs_of_nonneg hs, ← h]
    exact abs_add_le (p i-q i) ((t-s)*w i)
  have total : |t-s| ≤ ∑ i, |p i-q i| := by
    rw [abs_sub_comm, ← ps, ← qt, ← sum_sub_distrib]
    exact abs_sum_le_sum_abs _ _
  rw [mul_sum]
  apply le_trans (sum_le_sum fun i _ => one i)
  rw [sum_add_distrib, ← mul_sum]
  nlinarith [mul_le_mul_of_nonneg_left mass (abs_nonneg (t-s))]

/-- Normalized support deficits tolerate an earlier stale support
estimate, provided the latter costs no more than half the gap. -/
theorem separate (d z D gap loss : ℝ)
    (hz : 0 < z)
    (budget : 2*loss ≤ gap) (scale : 2*d^2 ≤ gap)
    (sep : z^2+gap-loss ≤ D*z) :
    2*d ≤ D := by
  apply le_of_mul_le_mul_right _ hz
  nlinarith [sq_nonneg (z-d)]

#print axioms posterior
#print axioms separate
end SampleCompiler
