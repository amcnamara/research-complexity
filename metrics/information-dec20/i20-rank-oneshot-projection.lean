import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
namespace MixedRun

/-- Quadratic form of the three signed pair corrections. -/
theorem contrast (x y z : ℝ) :
    (x-y)^2+(y-z)^2+(z-x)^2 =
    3*(x^2+y^2+z^2)-(x+y+z)^2 := by ring

/-- The unsigned pair corrections pin every active indicator. -/
theorem indicator (x y z : ℝ) :
    x^2+y^2+z^2 ≤ (x+y)^2+(y+z)^2+(z+x)^2 := by
  nlinarith [sq_nonneg (x+y+z)]

/-- Absolute mass of one projected column at a digit selection. -/
theorem column (v : ℝ) :
    |2*v/3|+2*|(-v)/3|=4*|v|/3 := by
  rw [abs_div, abs_div, abs_neg, abs_mul]
  norm_num
  ring

/-- Per-slot survival alone suffices for the exponent budget. -/
theorem survival : (63/64 : ℝ)^16 > 1/2 := by norm_num

/-- Exponent gap on the good set. -/
theorem slack (t n : ℝ) (good : n/4 ≤ t) : n/48 ≤ t-n/6-n/16 := by
  linarith

#print axioms contrast
#print axioms indicator
#print axioms column
#print axioms survival
#print axioms slack
end MixedRun
