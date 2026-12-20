import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReadoutDependence

/-- Three arbitrary probabilities have a simultaneous linear dependence with
the constant row. All equal probabilities use a separate two-point difference. -/
theorem dependence (x y z : ℝ) :
    (y-z)+(z-x)+(x-y) = 0 ∧ x*(y-z)+y*(z-x)+z*(x-y) = 0 := by
  constructor <;> ring

/-- The histogram retains at least a third of the lifted difference. -/
theorem separation (a b : ℝ) :
    3*(|a|+|b|)+|a+b| ≤ 3*(|a|+|b|+|a+b|) := by
  linarith [abs_nonneg (a+b)]

/-- The central correction for the two directional devices is forced by mass. -/
theorem central (a b : ℝ) : 2*a+2*b-(a+b) = a+b := by ring

/-- After splitting into disjoint main windows, charge each lost tail twice. -/
theorem windows (total bad observed : ℝ) (h : 9*bad ≤ 2*total)
    (ht : total-bad ≤ observed+bad) :
    5*total ≤ 9*observed := by linarith

/-- For an exponential displacement moment, 1/d from clearing and at most
four further inverse powers suffice since e < 3. -/
theorem factor (t e : ℝ) (ht : 0 ≤ t) (he : e ≤ 3) :
    1-t+(1+e)*t ≤ 1+4*t := by nlinarith

#print axioms dependence
#print axioms separation
#print axioms central
#print axioms windows
#print axioms factor

end ReadoutDependence
