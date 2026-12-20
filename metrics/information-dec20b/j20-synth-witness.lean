import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixTest
open Finset

/-- Test ties may give either sign. No continuity of the threshold is needed. -/
theorem point (x y h s : ℝ) (hh : |h| ≤ 1) (hs : |s| ≤ 1)
    (hy : y*s = |y|) : x*h ≤ x*s + 2*|x-y| := by
  have a := mul_le_mul_of_nonneg_left hh (abs_nonneg (x-y))
  have b := mul_le_mul_of_nonneg_left hs (abs_nonneg (x-y))
  rw [← abs_mul] at a b
  have d : y*h ≤ |y| :=
    (le_abs_self _).trans (by rw [abs_mul]; simpa using mul_le_mul_of_nonneg_left hh (abs_nonneg y))
  linarith [le_abs_self ((x-y)*h), neg_le_abs ((x-y)*s)]

theorem aggregate {ι : Type*} (t : Finset ι) (x y h s : ι → ℝ)
    (hh : ∀ i ∈ t, |h i| ≤ 1) (hs : ∀ i ∈ t, |s i| ≤ 1)
    (hy : ∀ i ∈ t, y i*s i = |y i|) :
    (∑ i ∈ t, x i*h i) ≤ (∑ i ∈ t, x i*s i) + 2*(∑ i ∈ t, |x i-y i|) := by
  rw [mul_sum, ← sum_add_distrib]
  exact sum_le_sum (fun i hi => point _ _ _ _ (hh i hi) (hs i hi) (hy i hi))

/-- Linear induction for the absolute error on any suffix.
Use with (N+1)*e ≤ 1/8. -/
theorem rounding (k e a b : ℝ) (he : 0 ≤ e) (h : k*e ≤ 1/2)
    (ha : a ≤ 2*k*e) (hb : b ≤ (1+e)*a+e) : b ≤ 2*(k+1)*e := by
  have h1 : a ≤ 1 := by linarith
  linarith [mul_le_mul_of_nonneg_left h1 he]

/-- Tail cost for contracting a bounded-L2 prefix direction. -/
theorem tail (z R : ℝ) (hz : 0 ≤ z) (hr : 0 ≤ R) :
    R*(z-min z R) ≤ z^2 := by
  rcases le_total z R with e|e
  · rw [min_eq_left e]
    nlinarith
  · rw [min_eq_right e]
    nlinarith [mul_le_mul_of_nonneg_left e hz]

#print axioms point
#print axioms aggregate
#print axioms rounding
#print axioms tail
end SuffixTest
