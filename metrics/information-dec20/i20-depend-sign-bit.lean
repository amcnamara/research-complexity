import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace BitReview
open Finset

/-- At fixed partners and pins the true Bernoulli probability is q.
The two reported scores straddle it since the diagonal is nonnegative. -/
theorem cov (q u h left right : ℝ)
    (h0 : 0 ≤ q) (h1 : q ≤ 1) (hu : h ≤ u) (hv : h ≤ 1-u)
    (low : left ≤ q) (high : q ≤ right) :
    (q-u)^2 + u*(q-u) + h*((1-q)*(q-left)+q*(right-q)) ≤
      (1-q)*(-u)*left + q*(1-u)*right := by
  have a := mul_nonneg (mul_nonneg (sub_nonneg.mpr h1)
    (sub_nonneg.mpr hu)) (sub_nonneg.mpr low)
  have b := mul_nonneg (mul_nonneg h0 (sub_nonneg.mpr hv)) (sub_nonneg.mpr high)
  linarith

/-- Removing the mean term by conditional expectation. -/
theorem mean {X : Type} [Fintype X] (w q v err : X → ℝ) (u h : ℝ)
    (cancel : ∑ x, w x * (q x-u) = 0)
    (point : ∀ x, w x * (q x-u)^2 + u*(w x*(q x-u)) + h*err x ≤ v x) :
    (∑ x, w x * (q x-u)^2) + h*(∑ x, err x) ≤ ∑ x, v x := by
  have hl := sum_le_sum (s := univ) fun x _ => point x
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, cancel] at hl
  simpa using hl

/-- Cross-term estimate after commuting the two local projections. -/
theorem cross (a b t C : ℝ) (bound : t ≤ C^2*a*b) :
    2*t ≤ C^2*a^2 + C^2*b^2 := by
  linarith [sq_nonneg (C*(a-b))]

#print axioms cov
#print axioms mean
#print axioms cross
end BitReview
