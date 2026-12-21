import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwoStateBorn

/-- Squaring the upper right entry when adjoining a new signed term. -/
theorem flags (old contribution : ℝ) :
    ((old + contribution)^2 + (old - contribution)^2)/2 =
      old^2 + contribution^2 := by ring

/-- The two slope and translation products in homogeneous coordinates. -/
theorem compose (a b z y x : ℝ) :
    a * (b*z + y) + x = (a*b)*z + (a*y + x) := by ring

/-- Energy of a fitted tangent after eliminating the ridge normal equation. -/
theorem eliminate (u v ridge A B C : ℝ) (h : (A + ridge) * v = B * u) :
    u^2*C - 2*u*B*v + A*v^2 = u^2*C - u*B*v - ridge*v^2 := by
  nlinarith only [congrArg (fun z : ℝ => z*v) h]

/-- A complex scalar gives only two real columns in the terminal Gram test. -/
theorem scalarGram (a b c d e f : ℝ) :
    (a^2+b^2)*(c^2+d^2)*(e^2+f^2)
    + 2*(a*c+b*d)*(c*e+d*f)*(e*a+f*b)
    - (a^2+b^2)*(c*e+d*f)^2
    - (c^2+d^2)*(e*a+f*b)^2
    - (e^2+f^2)*(a*c+b*d)^2 = 0 := by ring

#print axioms flags
#print axioms compose
#print axioms eliminate
#print axioms scalarGram

end TwoStateBorn
