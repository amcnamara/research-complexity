import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeightedProjection

theorem gramBound (x l y : ℝ) (hx : 0 ≤ x) (hl : 0 ≤ l) (hy : y ≤ l) :
    x*(x+y) ≤ (x+l)^2 := by
  nlinarith [mul_le_mul_of_nonneg_left hy hx]

theorem increase (t b z : ℝ) (ht : 0 < t) (hb : t*b ≤ 1)
    (hz : 39/4 ≤ z) :
    t ≤ t*(z-1)-t^2*b := by
  nlinarith [mul_le_mul_of_nonneg_left hb ht.le, mul_le_mul_of_nonneg_left hz ht.le]

theorem step (u t w : ℝ) :
    (1-t)*w+t*(1+u)/4 = w + t*((1+u)/4-w) := by ring

theorem splitTransfer (z q err b c r : ℝ) (h : q*err ≤ b+c*r)
    (hq : z-q ≤ r) (herr : err ≤ 2*c) (hp : 0 ≤ err) (hr : 0 ≤ r) :
    z*err ≤ b+3*c*r := by
  nlinarith [mul_le_mul_of_nonneg_right hq hp, mul_le_mul_of_nonneg_right herr hr]

#print axioms gramBound
#print axioms increase
#print axioms step
#print axioms splitTransfer
end WeightedProjection
