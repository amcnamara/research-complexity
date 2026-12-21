import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OneWayClock
open Complex

/-- One Alice pair coefficient c and one conditional Bob entry r.
    d and s denote the entries of the respective adjoints. -/
theorem pair (c d r s : ℂ) :
    ((c+d)*((r+s)/2) - (-I*(c-d))*(-I*(r-s)/2))/2
       = (c*r+d*s)/2 := by
  rw [show (-I*(c-d))*(-I*(r-s)/2) = (I*I)*((c-d)*(r-s)/2) by ring,
    I_mul_I]
  ring

/-- Setting mass at least 1/(16 L²) prices each conditional TV.
    q=L². The scored expectation range has length at most four. -/
theorem scored (q t u a : ℝ) (conditional : u ≤ 16*q*t)
    (rangeBound : a ≤ 4*u) : a ≤ 64*q*t := by
  linarith

/-- Sector means combine estimates for I and Z. -/
theorem sector (u v e : ℝ) (h : u ≤ e) (h' : v ≤ e) (l' : -v ≤ e) :
    (u+v)/2 ≤ e ∧ (u-v)/2 ≤ e := by
  constructor <;> linarith

/-- Only the real part of the cross term enters the contradiction. -/
theorem incompatible (l r c a e t : ℝ)
    (hl : l ≤ 1-a+2*e+t) (hr : r ≤ 1-a+2*e+t)
    (cross : c+1 ≤ e) (cs : -2*c ≤ l+r)
    (gap : 3*e+t < a) : False := by
  linarith

#print axioms pair
#print axioms scored
#print axioms sector
#print axioms incompatible
end OneWayClock
