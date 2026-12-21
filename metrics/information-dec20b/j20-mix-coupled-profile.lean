import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CoupledProfile

theorem filteredOverlap (p q a b c : ℝ)
    (hp : 0 < p) (hq : q ≤ p) (hq0 : 0 < q)
    (hc : 0 ≤ c) (ha : c ≤ a) (hb : c ≤ b) :
    c/p ≤ min (a/p) (b/q) := by
  exact le_min (div_le_div_of_nonneg_right ha hp.le)
    (le_trans (div_le_div_of_nonneg_right hb hp.le)
       (div_le_div_of_nonneg_left (hc.trans hb) hq0 hq))

theorem sineProduct (h z : ℝ) :
    (1+h)*(1+h*z/2) = 1 + h*(1+z/2) + h^2*z/2 := by ring

theorem gap (x y r : ℝ) (hx : 0 ≤ x) (hu : x ≤ 64/100)
    (hy : 8/100 ≤ y) (hr : 0 ≤ r) (h : r^2 = x^2 + y^2) :
    1/1000 < (r-x)/4 := by
  by_contra! hn
  have w : r ≤ x+4/1000 := by linarith
  nlinarith [mul_nonneg (show 0 ≤ x+4/1000+r by linarith) (sub_nonneg.mpr w),
    mul_nonneg (show 0 ≤ y+8/100 by linarith) (show 0 ≤ y-8/100 by linarith)]

#print axioms filteredOverlap
#print axioms sineProduct
#print axioms gap
end CoupledProfile
