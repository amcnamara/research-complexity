import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TiltCheck

/-- Start and end approximation use only bounded indicators of summary
events. The physical step pays for paths with small true ratios. -/
theorem shift (start finish fromMass toMass A B err1 err2 tail : ℝ)
    (ha : 0 ≤ A) (hb : 0 ≤ B)
    (ha1 : start ≤ A*fromMass + err1)
    (ha2 : A*toMass ≤ finish + err2)
    (step : fromMass ≤ B*toMass + tail) :
    start ≤ B*finish + err1 + A*tail + B*err2 := by
  nlinarith [mul_le_mul_of_nonneg_left step ha, mul_le_mul_of_nonneg_left ha2 hb]

/-- Weighted likelihood transfer first cancels an arbitrary offset.
No magnitude bound needed on the two offsets. -/
theorem residual (f g c d pred err : ℝ) (ha : |f-g-pred| ≤ err) :
    |(f-c)-(g-d)-(pred-(c-d))| ≤ err := by
  convert ha using 2
  ring

/-- A power combination keeping zero translation and multiplying the
full-height coefficient by m-2. -/
theorem amplify (m s k c : ℝ) (h : s = 0) :
    m*(k*s) - (2*k)*s = 0 ∧ m*(k*c)-(2*k)*c = k*((m-2)*c) := by
  subst s
  constructor <;> ring

#print axioms shift
#print axioms residual
#print axioms amplify
end TiltCheck
