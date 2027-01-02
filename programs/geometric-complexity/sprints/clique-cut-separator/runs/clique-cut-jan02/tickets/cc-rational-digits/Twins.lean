import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace TwinOffsets

theorem negate (b t d y : ℤ) :
    (b-t*d) + (t-1-y)*d = b-y*d-d := by ring

theorem cloneReading (x z y w d : ℤ) (hx : z=x) (hy : w=y) :
    -d*x*y - d*z*w + d*x*w + d*z*y = 0 := by
  subst z
  subst w
  ring

theorem inheritedShift (h k e : ℝ) :
    k*h-k*e = k*(h-e) := by ring

#print axioms negate
#print axioms cloneReading
#print axioms inheritedShift
end TwinOffsets
