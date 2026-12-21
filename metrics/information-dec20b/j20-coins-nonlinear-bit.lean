import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace NonlinearReadout
open Real

/-- In the box lift coordinate i drops out of its own input. -/
theorem omitted (u a x y z : ℝ) :
    u - a*x + a*(x+y+z) = u+a*(y+z) := by ring

/-- A shot's normalized variance equals the normalized mean at double time. -/
theorem doubleTime (x : ℝ) :
    sin x^2*(1-sin x^2) = sin (2*x)^2/4 := by
  rw [sin_two_mul]
  have h : 1-sin x^2 = cos x^2 := by linarith [sin_sq_add_cos_sq x]
  rw [h]
  ring

/-- The reservoir offset absorbs the low-side plateaus exactly. -/
theorem reservoir (u s m k low high b : ℝ) :
    u*low+(1-u-s*m)*high+s*(k+b) =
    high+(low-high)*(u+s*k)+s*(b+k*(1-low)-(m-k)*high) := by ring

/-- A signed atom density scaled by R cubed retains its second moment. -/
theorem scale (R x a : ℝ) (hr : R ≠ 0) :
    (x/R)^2 * (R^3*a) / R = x^2*a := by field_simp; ring

/-- Even perfect reconstruction on the exceptional probes is insufficient. -/
theorem contradiction_bound (failure exceptional : ℝ)
    (he : exceptional ≤ 1/20)
    (lower : (1-exceptional)/2-1/100 ≤ failure)
    (upper : failure ≤ 1/3+1/20) : False := by linarith

#print axioms omitted
#print axioms doubleTime
#print axioms reservoir
#print axioms scale
#print axioms contradiction_bound
end NonlinearReadout
