import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SeedPrefix

/-- All three conditional independence errors are paid by one divergence.
The opposite entropy gaps g and h after Bob and after Alice cancel. -/
theorem conditionalErrors (x b a z d g h u v w : ℝ)
    (chain : x + b + a + z ≤ d)
    (bob : u + g = x + b)
    (alice : v + h = g + a)
    (out : w ≤ h + z) :
    u + v + w ≤ d := by
  linarith

/-- R and F are n times the two single-site directional informations.
C1 and C are the first and final output charges at the same scale.
The inequalities use one common choice of the two transcript variables. -/
theorem seedBounds (x s o b a z d R F C1 C r f c1 c h t : ℝ)
    (chain : x + b + a + z ≤ d)
    (so : s + o ≤ d) (hz : 0 ≤ z) (hb : 0 ≤ b) (hx : 0 ≤ x)
    (reverse : R ≤ s + r + a)
    (forward : F ≤ x + b + f)
    (out1 : C1 ≤ o + c1)
    (out2 : C ≤ o + c)
    (prefixBound : r + c1 ≤ h)
    (pathBound : r + f + c ≤ t) :
    R + C1 ≤ h + 2*d ∧ R + F + C ≤ t + 2*d := by
  constructor <;> linarith

#print axioms conditionalErrors
#print axioms seedBounds
end SeedPrefix
