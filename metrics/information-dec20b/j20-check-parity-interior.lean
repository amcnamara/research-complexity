import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace ParityInteriorCheck

/-- The off-diagonal derivative of the entropy difference.
    l and u stand for log r and log (1-r), d for g'. -/
theorem mixed (r l u d : ℝ) (h : (1-2*r)*d = u-l) :
    -2*(r*l+(1-r)*u)+(1-2*r*(1-r))*d + l + u =
    2*r*(1-r)*d := by
  linear_combination (1-2*r)*h

/-- The common part of the two diagonal derivatives. -/
theorem diagonal (r l u d : ℝ) (h : (1-2*r)*d = u-l) :
    -2*(r*l+(1-r)*u)-2*r*(1-r)*d = -2*u-2*r^2*d := by
  linear_combination -2*r*h

/-- Variations of the unnormalized sign table along an arbitrary direction. -/
theorem variation (m t b i j ca cu cw : ℝ) :
    ca * (6*i*t + 6*m*(-(i+j)/3)) + cu * (12*t*(-(i+j)/3))
      + 2*cw*(3*b*j/4) =
    i * (6*t*ca-2*m*ca-4*t*cu) + j * (3*b*cw/2-2*m*ca-4*t*cu) := by
  ring

/-- The retained entropy can be controlled by a secant of the original KL. -/
theorem retain (t f f₁ d : ℝ) (ht : 0 ≤ t) (hf : 0 ≤ f)
    (hs : (1-t)*d ≤ f₁-f) :
    -t*f₁ ≤ (1-t)*(f-t*d) := by
  nlinarith [mul_le_mul_of_nonneg_left hs ht]

#print axioms mixed
#print axioms diagonal
#print axioms variation
#print axioms retain

end ParityInteriorCheck
