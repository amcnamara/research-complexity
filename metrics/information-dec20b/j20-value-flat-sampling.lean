import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace FlatSampling

theorem normalization (w a z : ℝ) (hw : 0 ≤ w) (ha : 0 < a) (hz : 0 < z) :
    |w/a-w/z| = w/a * |z-a|/z := by
  rw [show w/a-w/z = w/a*(z-a)/z by field_simp; ring]
  rw [abs_div, abs_mul, abs_of_pos hz, abs_of_nonneg (by positivity : 0 ≤ w/a)]

theorem covariance (a b c x y xy : ℝ) (h : xy ≤ x*y) :
    a*b+a*c*y+b*c*x+c^2*xy ≤ (a+c*x)*(b+c*y) := by
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg c)]

theorem precondition (r f g b : ℝ) (e : b = f-r*g) :
    1+(b-1)/8 + r*g/8 = 1+(f-1)/8 := by
  rw [e]
  ring

theorem tiltRatio (x r : ℝ) (hx : 1 ≤ x) (hx' : x ≤ 11/9)
    (hr : 1 ≤ r) (hr' : r ≤ 11/9) :
    |x/r - 1| ≤ 2/9 := by
  rw [abs_le]
  constructor
  · rw [le_sub_iff_add_le, le_div_iff₀ (by linarith : 0 < r)]
    linarith
  · rw [sub_le_iff_le_add, div_le_iff₀ (by linarith : 0 < r)]
    linarith

theorem tvMargin (a b : ℝ) (ha : a ≤ 1/144) (hb : b ≤ 1/144) :
    1/9 + a + b ≤ 1/8 := by linarith

theorem posterior (s q : ℝ) (hs : s ≤ 1/5) (hq : q ≤ 1/100) :
    1/8 < 3/4 - ((1+s)/2 + q) := by linarith

#print axioms normalization
#print axioms covariance
#print axioms precondition
#print axioms tiltRatio
#print axioms tvMargin
#print axioms posterior

end FlatSampling
