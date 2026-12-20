import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace BiasedTables

/-- Two equal halves independently complemented. The bit pattern
on the first half initially consists only of ones. -/
theorem toggle (w u v : ℝ) :
    w*(1-u)*(1-v)+w*u*v = w*(1-u-v+2*u*v) := by ring

/-- The antithetic coupling recovers the full second moment
except for the squared displacement of its midpoint. -/
theorem antithetic (x y c : ℝ) :
    (x-y)^2/4 = ((x-c)^2+(y-c)^2)/2 - ((x+y)/2-c)^2 := by ring

/-- Precision matrix quadratic form for an intersection change z.
Diagonal cells have the opposite direction to the others. -/
theorem precision (a b c d z : ℝ) :
    z^2/a + (-z)^2/b + (-z)^2/c + z^2/d =
      z^2*(1/a + 1/b + 1/c + 1/d) := by ring

/-- Keep a target submass after tempering a labeled competitor
using a pointwise arithmetic-geometric lower estimate. -/
theorem retain (p q v r t : ℝ) (hp : v ≤ p) (hq : v ≤ q)
    (hr : v*(1-t) ≤ r) (hv : 0 ≤ v) (ht : 0 ≤ t) :
    v-v*t ≤ min p r ∧ v ≤ min p q := by
  constructor
  · apply le_min
    · nlinarith
    · linarith
  · exact le_min hp hq

#print axioms toggle
#print axioms antithetic
#print axioms precision
#print axioms retain
end BiasedTables
