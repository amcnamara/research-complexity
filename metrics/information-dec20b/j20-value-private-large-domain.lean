import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrivateLargeDomain

/-- r is the reciprocal root of two, a the intersection fraction. -/
theorem midpoint (a r : ℝ) (ha : 2*a ≤ 1) (hr : 2*r^2 = 1) :
    a+(1-a)*r ≤ 7/8 := by
  have h : r ≤ 3/4 := by nlinarith [sq_nonneg (r-3/4)]
  nlinarith [mul_nonneg (show 0 ≤ 1-a by linarith) (sub_nonneg.mpr h)]

/-- Scale the squared error by the support size before testing. -/
theorem error (risk err : ℝ) (hr : risk < 1/4096)
    (ht : err ≤ 256*risk) : err < 1/16 := by linarith

/-- After squaring, the leakage upper and lower bounds are incompatible.
Here b includes all constants in the squared upper bound and
the reciprocal of the lower constant. -/
theorem cubic (d t l b n : ℝ) (hd : t*l ≤ d)
    (hupper : t^2*d ≤ b*n^2) (hlower : b*n^2 < t^3*l) : False := by
  nlinarith [mul_le_mul_of_nonneg_left hd (sq_nonneg t)]

/-- Rounding the nominal support size x up costs a factor of at most two
relative to its floor of one. -/
theorem rounding (x t : ℝ) (ht : t ≤ x+1) :
    t ≤ 2*max 1 x := by
  linarith [le_max_left (1:ℝ) x, le_max_right (1:ℝ) x]

#print axioms midpoint
#print axioms error
#print axioms cubic
#print axioms rounding

end PrivateLargeDomain
