import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CheckPanel

-- Gaussian means of h^3,h^4, centered at target variance v.
theorem normalShift (r v d : ℝ) :
    -(r^3+3*r*(v+d))/6 + v*r/2 +
    (r^4+6*r^2*(v+d)+3*(v+d)^2)/8 -
    v*(r^2+v+d)/4 - v^2/8 =
    -r^3/6 - r*d/2 + r^4/8 + r^2*(v/2+3*d/4) + v*d/2+3*d^2/8 := by ring

-- The mixed quadratic variation cancels in expectation, not pathwise.
theorem variationalGap (m2 M2 mixed a b : ℝ) :
    m2 + (mixed+M2)/2 - (a+b)/2 - (m2/2 + M2/4) =
      (m2-a)/2 + (M2-2*b)/4 + mixed/2 := by ring

-- For a later predictable step, the new centered diagonal update vanishes.
theorem oldEntry (x y dx dy a : ℝ) :
    a*(x+dx)*(y+dy)-a*x*y =
      a*(dx*y+x*dy+dx*dy) := by ring

-- The diagonal second moment on centered Gaussian forms.
theorem varianceCorrection (v d : ℝ) :
    (v+d)^2-v^2 = 2*v*d+d^2 := by ring

#print axioms normalShift
#print axioms variationalGap
#print axioms oldEntry
#print axioms varianceCorrection
end CheckPanel
