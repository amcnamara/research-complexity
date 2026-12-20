import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HeaderSupport

theorem circle (c t d : ℝ) (h : c^2 + t^2 = 1) :
    (1+d*(c-1))^2 + (d*t)^2 = 1+2*(1-c)*(d^2-d) := by
  nlinarith only [congrArg (fun x : ℝ => d^2*x) h]

theorem weighted (d : ℝ) :
    |1-d| + 2*|d| ≤ 1+3*|d| := by
  have h := abs_sub 1 d
  rw [abs_one] at h
  linarith

theorem exponent (c b a : ℝ) (hc : -1 ≤ c) (hc' : c ≤ 1)
    (hb : b ≤ 32/2^20) (ha : -1/8 ≤ a) :
    2*(1-c)*(b-a) ≤ 1 := by
  nlinarith only [hc, mul_nonneg (sub_nonneg.mpr hc')
    (show 0 ≤ 32/2^20+1/8-(b-a) by linarith)]

theorem trim (p e : ℝ) (hp : 7/8 ≤ p) (he : e ≤ 1/128) :
    e/p + 1/160 ≤ 1/64 := by
  have h : e / p ≤ 1/112 := (div_le_iff₀ (by linarith : 0 < p)).mpr (by linarith)
  linarith

#print axioms circle
#print axioms weighted
#print axioms exponent
#print axioms trim
end HeaderSupport
