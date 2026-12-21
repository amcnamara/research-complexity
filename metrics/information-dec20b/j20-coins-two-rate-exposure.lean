import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwoRateExposure

theorem assignments :
    (64:ℝ)*4-20*16+64 = 0 ∧ (64:ℝ)*4^2-20*16^2+64^2 = 0 := by
  norm_num

theorem bridges (f g h a : ℝ) :
    -a/2*(64*4*f-20*16*g+64*h)
    + (-128*a)*(g-f)+(32*a)*(h-g) = 0 := by ring

/-- Replace a removed factor by a removed background factor. -/
theorem replace (X b q p : ℝ) :
    X*(1+b*X)*p = X*(1+q*X)*p + (b-q)*X^2*p := by ring

/-- The linear and quadratic contributions to the second coefficient combine. -/
theorem combine (b m dot sq p₂ : ℝ) (h : p₂ = 2*dot+sq) :
    b*m-dot+(m^2-sq)/2 = b*m+(m^2-p₂)/2 := by
  rw [h]
  ring

/-- Second power minus the doubled time extracts the amplitude. -/
theorem variance (z : ℝ) :
    1-4*((1-z)/2)*(1-(1-z)/2) = z^2 := by ring

theorem split (f g : ℝ) :
    2*(f+g/2)-(f+g) = f ∧ 2*((f+g)-(f+g/2)) = g := by
  constructor <;> ring

#print axioms assignments
#print axioms bridges
#print axioms replace
#print axioms combine
#print axioms variance
#print axioms split
end TwoRateExposure
