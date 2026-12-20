import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PrefixReview

/-- Direct row event after excluding designated matching cells. -/
theorem missing (target actual e z j p wt h t m : ℝ)
    (law : target = 2/5-z-2*j+2*p*wt)
    (tv : target-actual ≤ 2/5+e)
    (upper : actual ≤ 2*e+4*h^2+8*h*m)
    (tol : e = h*t) :
    2*p*wt ≤ z+2*j+4*h^2+8*h*m+3*h*t := by
  linarith

/-- The smallest missing weight dominates all errors for every m ≥ 2. -/
theorem gap (m t : ℝ) (hm : 2 ≤ m) (size : t*(1000000*m^4) = 1) :
    (12+20*m+800*m^2)*t < 1.8/(5*m) := by
  have mp : 0 < m := by linarith
  have tp : 0 < t := by
    by_contra! h
    have hh := mul_nonpos_of_nonpos_of_nonneg h (by positivity : 0 ≤ 1000000*m^4)
    linarith
  rw [lt_div_iff₀ (by positivity : 0 < 5*m)]
  have poly : (12+20*m+800*m^2)*(5*m) < 1.8*(1000000*m^4) := by
    have l1 : m ≤ m^2 := by nlinarith
    have l2 : m^2 ≤ m^3 := by nlinarith [mul_le_mul_of_nonneg_right l1 mp.le]
    have l3 : m^3 ≤ m^4 := by nlinarith [mul_le_mul_of_nonneg_right l2 mp.le]
    linarith
  linarith [mul_lt_mul_of_pos_left poly tp]

#print axioms missing
#print axioms gap
end PrefixReview
