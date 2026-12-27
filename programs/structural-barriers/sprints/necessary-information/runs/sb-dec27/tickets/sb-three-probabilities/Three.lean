import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! Separate the third-order comparison from the three multiplicities. -/
namespace ThreePowers

/-- d is the number of extra g*h factors used in the AM-GM bound. -/
theorem weighted (a b c : ℕ) (d : ℝ)
    (hd : 0 ≤ d) (hg : 0 ≤ (a:ℝ)-b-d) (hh : 0 ≤ (a:ℝ)-c-d)
    (hu : 0 ≤ (b:ℝ)+c-a+d-1)
    (x y z : ℝ) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) :
    (a:ℝ)*x*y*z ≤ x^a*y^b*z^c + d*y*z + ((a:ℝ)-b-d)*y + ((a:ℝ)-c-d)*z +
      ((b:ℝ)+c-a+d-1) := by
  let t := x*y*z
  have ht : 0 < t := by unfold t; positivity
  have w (s : ℝ) (hs : 0 < s) :
      t*(Real.log s - (Real.log x + Real.log y + Real.log z)) ≤ s-t := by
    have h := Real.log_le_sub_one_of_pos (div_pos hs ht)
    have l : Real.log t = Real.log x + Real.log y + Real.log z := by
      unfold t
      rw [Real.log_mul (mul_pos hx hy).ne' hz.ne', Real.log_mul hx.ne' hy.ne']
    rw [Real.log_div hs.ne' ht.ne', l] at h
    apply (mul_le_mul_of_nonneg_left h ht.le).trans
    rw [mul_sub, mul_div_cancel₀ _ ht.ne', mul_one]
  have A := w (x^a*y^b*z^c) (by positivity)
  have B := mul_le_mul_of_nonneg_left (w (y*z) (by positivity)) hd
  have C := mul_le_mul_of_nonneg_left (w y hy) hg
  have D := mul_le_mul_of_nonneg_left (w z hz) hh
  have E := mul_le_mul_of_nonneg_left (w 1 zero_lt_one) hu
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity)
    (by positivity), Real.log_pow, Real.log_pow, Real.log_pow] at A
  rw [Real.log_mul hy.ne' hz.ne'] at B
  rw [Real.log_one] at E
  have q := add_le_add (add_le_add (add_le_add A B) (add_le_add C D)) E
  have main : (a:ℝ)*t ≤ x^a*y^b*z^c + d*y*z + ((a:ℝ)-b-d)*y + ((a:ℝ)-c-d)*z +
      ((b:ℝ)+c-a+d-1) := by
    linarith only [q]
  simpa only [t,mul_assoc] using main

#print axioms weighted
end ThreePowers
