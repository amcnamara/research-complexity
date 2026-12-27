import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar certificates for resampling.md. The law and the spectral
    representation in the argument are hypotheses outside this file. -/
namespace Reversal

theorem score (a e : ℝ) (he : e ≤ 84/1000000)
    (h : 613/3000 * (a-e) - 4/3 * e ≤ 1/6) : a < 5/6 := by
  linarith

theorem step (t : ℝ) (h : t ≤ 1) :
    9*t*(1-4*t/3)^2 ≤ 1 := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (1-4*t))]

theorem series (t : ℝ) (ht : 0 ≤ t) (h : t ≤ 1) :
    10*t^2*(1-t) ≤ 1+t := by
  have hc : 5*t*(1-t^2) ≤ 2 := by
    have m : 0 ≤ (5*t+6)*(t-3/5)^2 :=
      mul_nonneg (by linarith) (sq_nonneg _)
    nlinarith
  have q : 4*t^2*(1-t) ≤ t*(1-t^2)*(1+t) := by
    nlinarith only [mul_nonneg (mul_nonneg ht (sub_nonneg.mpr h)) (sq_nonneg (1-t))]
  nlinarith only [q, mul_le_mul_of_nonneg_right hc (show 0 ≤ 1+t by linarith)]

theorem bounded_sum (t : ℝ) (ht : 0 ≤ t) (h : t ≤ 1)
    (k : ℕ) : 10 * (∑ i ∈ Finset.range k, (t^(i+1)-t^(i+2))^2) + (t^k)^2 ≤ 1 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ]
    have a : 10*(t-t^2)^2 + t^2 ≤ 1 := by
      nlinarith only [mul_le_mul_of_nonneg_right (series t ht h) (sub_nonneg.mpr h)]
    rw [show t^(k+2) = t^k*t*t by ring, show t^(k+1) = t^k*t by ring]
    nlinarith only [ih, mul_le_mul_of_nonneg_right a (sq_nonneg (t^k))]

#print axioms score
#print axioms step
#print axioms series
#print axioms bounded_sum
end Reversal
