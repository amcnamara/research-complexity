import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ProjectedLaw

/-- Any added probability in the chosen cell only increases excess. -/
theorem excess (t v d p : ℝ) (ht : 0 ≤ t) (hv : 1/2 ≤ v)
    (hd : t/16 ≤ d) (hp : (v+d)^2/3 ≤ p) :
    v^2/3 + t/48 ≤ p := by
  have hd0 : 0 ≤ d := by linarith
  linarith [mul_nonneg (sub_nonneg.mpr hv) hd0, sq_nonneg d]

/-- A negative third component of the rejected normal forces an excess
in row 1, column 2 or row 2, column 1 of the measured output. -/
theorem obstruction (t c a b x y z v w p q : ℝ) (ht : 0 ≤ t)
    (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (hx : 1/4 ≤ x) (hy : y ≤ -1/4)
    (hz : z ≤ -1/2) (h : b = c*a + t*z) (hv : 1/2 ≤ v) (hw : 1/2 ≤ w)
    (hp : (v-a*y)^2/3 ≤ p) (hq : (w-b*x)^2/3 ≤ q) :
    v^2/3 + t/48 ≤ p ∨ w^2/3 + t/48 ≤ q := by
  by_cases ha : t/4 ≤ a
  · left
    apply excess t v (-(a*y)) p ht hv
    · have ha0 : 0 ≤ a := by linarith
      linarith [mul_le_mul_of_nonneg_left hy ha0]
    · exact hp
  · right
    have hb : b ≤ -t/4 := by
      linarith [mul_le_mul_of_nonneg_left (le_of_not_ge ha) hc0,
        mul_le_mul_of_nonneg_left hz ht, mul_le_mul_of_nonneg_right hc1 ht]
    apply excess t w (-(b*x)) q ht hw
    · have hb0 : b ≤ 0 := by linarith
      linarith [mul_le_mul_of_nonpos_left hx hb0]
    · exact hq

#print axioms obstruction
end ProjectedLaw
