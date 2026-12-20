import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PathAccess
open Finset

/-- One prefix coordinate of a group. z is its posterior for each column,
and a is any comparison center. Multiplying by column mass clears ratios. -/
theorem grouping {ι : Type*} [Fintype ι] (w z : ι → ℝ) (a b : ℝ)
    (hw : ∀ i, 0 ≤ w i)
    (avg : (∑ i, w i) * b = ∑ i, w i * z i) :
    ∑ i, w i * |z i - b| ≤ 2 * ∑ i, w i * |z i - a| := by
  have tri (i : ι) : w i * |z i - b| ≤ w i * |z i - a| + w i * |a - b| := by
    rw [← mul_add]
    apply mul_le_mul_of_nonneg_left _ (hw i)
    exact abs_sub_le (z i) a b
  have h := sum_le_sum (s := univ) (fun i _ => tri i)
  rw [sum_add_distrib, ← sum_mul] at h
  have gap : (∑ i, w i) * |a - b| ≤ ∑ i, w i * |z i - a| := by
    have mass := sum_nonneg (s := univ) (fun i _ => hw i)
    rw [abs_sub_comm, ← abs_of_nonneg mass, ← abs_mul, mul_sub, avg,
        sum_mul, ← sum_sub_distrib]
    apply le_trans (abs_sum_le_sum_abs _ _)
    apply sum_le_sum
    intro i _
    rw [← mul_sub, abs_mul, abs_of_nonneg (hw i)]
  linarith

/-- An accepted comparison controls the true distance, even with a
negative squared-distance estimate. S ≥ 1 is the true scale. -/
theorem near (d f s u t : ℝ)
    (ht : 0 < t) (hs : 1 ≤ s) (hu : 1 ≤ u) (scale : u ≤ (5/4)*s)
    (error : d^2 ≤ f+t^2) (test : f ≤ 4*t^2*u^2) :
    d ≤ 4*t*s := by
  have a : 1 ≤ s^2 := by nlinarith
  have b : u^2 ≤ (25/16)*s^2 := by nlinarith
  have c : 4*u^2+1 ≤ 16*s^2 := by linarith
  have pos : 0 ≤ t*s := mul_nonneg ht.le (by linarith)
  by_contra! h
  nlinarith [mul_le_mul_of_nonneg_left c (sq_nonneg t),
    mul_pos (sub_pos.mpr h) (show 0 < d + 4*t*s by linarith)]

/-- A new center is separated at its own scale. -/
theorem far (d f s u t : ℝ)
    (hd : 0 ≤ d) (hs : 1 ≤ s) (hu : 1 ≤ u)
    (scale : s ≤ (5/4)*u) (error : f ≤ d^2+t^2)
    (test : 4*t^2*u^2 < f) :
    t*s < d := by
  have a : 1 ≤ u^2 := by nlinarith
  have b : s^2 ≤ (25/16)*u^2 := by nlinarith
  have c : s^2+1 ≤ 4*u^2 := by linarith
  by_contra! h
  nlinarith [mul_le_mul_of_nonneg_left c (sq_nonneg t),
    mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ t*s + d by linarith)]

#print axioms grouping
#print axioms near
#print axioms far
end PathAccess
