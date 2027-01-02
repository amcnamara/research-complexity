import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixSwitch

/-- Scaled loss of an r-clique on hitting j times. -/
theorem score (r j : ℝ) :
    r*(r-1) - r*((r-1)*j) + r*(r-1)*(j*(j-1)/2)
      = r*(r-1)*((j-1)*(j-2)/2) := by ring

/-- If the ordinary edge completion always uses the pin, its loss is just
the indicator of the designated edge. -/
theorem pinned (a b : ℝ) (ha : a^2 = a) (hb : b^2 = b) :
    (1+a+b-1)*(1+a+b-2)/2 = a*b := by
  nlinarith

/-- One replacement changes a three-hit clique into a two-hit clique. -/
theorem transfer (x : ℝ) :
    x + ((2:ℝ)-1)*(2-2)/2 - (3-1)*(3-2)/2 = x-1 := by ring

/-- After factoring off the prefix sign both words have the same
coefficient on the common tail. -/
theorem interval (a b pre tail s t : ℝ) (hs : s^2 = 1) :
    ((pre+s*(a+t*tail))-(pre+s*(b+t*tail)))^2 = (a-b)^2 := by
  rw [show pre+s*(a+t*tail)-(pre+s*(b+t*tail))=s*(a-b) by ring, mul_pow, hs, one_mul]

#print axioms score
#print axioms pinned
#print axioms transfer
#print axioms interval
end SuffixSwitch
