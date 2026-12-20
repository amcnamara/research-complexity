import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BalancedSibling

theorem besselCut (C d x : ℝ) (hn : 0 ≤ d) (h : d ≤ C) :
    (d*x)^2 ≤ C*(d*x^2) := by
  nlinarith [mul_nonneg (mul_nonneg hn (sub_nonneg.mpr h)) (sq_nonneg x)]

theorem removeLarge (a b : ℝ) (hb : 0 < b) (h : b ≤ a) :
    b*a ≤ a^2 := by nlinarith

theorem normalize (x y z z' : ℝ) :
    x*z'-y = (x*z-y)+x*(z'-z) := by ring

theorem scaling (c t e b : ℝ) (hc : 0 ≤ c)
    (hd : 1 ≤ c*t) (he : 0 ≤ e) (h : t*e ≤ b) :
    e ≤ c*b := by
  nlinarith [mul_le_mul_of_nonneg_right hd he, mul_le_mul_of_nonneg_left h hc]

theorem merge (a c h : ℝ) (ha : 1 ≤ a) (hc : 1 ≤ c) (hh : 0 ≤ h) :
    a*(c*h+c*h+h) ≤ (3*a)*c*h := by
  nlinarith [mul_nonneg (mul_nonneg (show 0 ≤ a by linarith)
    (sub_nonneg.mpr hc)) hh]

#print axioms besselCut
#print axioms removeLarge
#print axioms normalize
#print axioms scaling
#print axioms merge
end BalancedSibling
