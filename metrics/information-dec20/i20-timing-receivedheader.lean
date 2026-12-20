import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BoundaryHeader

/-- Saturation on both sides of any non-negligible event. The ordinary
weighted average is at most the optimum, hence both lower bounds bind. -/
theorem saturate (p a b r : ℝ) (hp : 0 < p) (hq : p < 1)
    (ha : r ≤ a) (hb : r ≤ b) (h : p*a+(1-p)*b ≤ r) :
    a = r ∧ b = r := by
  have h1 := mul_nonneg hp.le (sub_nonneg.mpr ha)
  have h2 := mul_nonneg (sub_nonneg.mpr hq.le) (sub_nonneg.mpr hb)
  constructor
  · by_contra e
    have he := lt_of_le_of_ne ha (Ne.symm e)
    nlinarith only [h,h2,mul_pos hp (sub_pos.mpr he)]
  · by_contra e
    have he := lt_of_le_of_ne hb (Ne.symm e)
    nlinarith only [h,h1,mul_pos (sub_pos.mpr hq) (sub_pos.mpr he)]

/-- The local reverse price is in [0,1]. A lower tail of mass l
below r-delta and an upper tail of mass u above r+epsilon are incompatible
with a mean cap r unless the upper mass is small. -/
theorem tails (l u r d e value : ℝ) (hl : 0 ≤ l) (hr : r ≤ 1) (hd : 0 ≤ d)
    (low : u*(r+e)+(1-u-l)*(r-d) ≤ value) (cap : value ≤ r) (hu : 0 ≤ u) :
    u*e ≤ d + l := by
  nlinarith only [low, cap, mul_nonneg hl (sub_nonneg.mpr hr), mul_nonneg hl hd,
    mul_nonneg hu hd]

theorem independent (a g q : ℝ) (ha : 0 ≤ a) (hg : 1/20 < g)
    (budget : 100000*((a+g)/2+(1-(a+g)/2)*(1+1/2)+((a+g)/2)*q) ≤ 2*75503) :
    q < 903/1000 := by
  by_contra! h
  have hu : 1/40 < (a+g)/2 := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hu.le) (sub_nonneg.mpr h)]

/-- The difference between the two type laws detects an unmarked
mass confined to nonrequests. -/
theorem detect (a g z : ℝ) (hag : a < g) (hz : 0 < z) :
    ((a+g)/2)*z < g*z := by
  nlinarith [mul_pos (sub_pos.mpr hag) hz]

#print axioms saturate
#print axioms tails
#print axioms independent
#print axioms detect
end BoundaryHeader
