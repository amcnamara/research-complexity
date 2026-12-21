import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace AdaptiveGaussian

-- The new direction has variance v and residual mean gap z.
-- a is squared shift norm still available after earlier orthogonal projections.
theorem spend (a b z v : ℝ) (hv : 0 < v)
    (projection : v*b = v*a - z^2) :
    z^2/(2*v) + b/2 = a/2 := by
  field_simp
  linarith

theorem duplicate (a z v : ℝ) (h : z^2 ≤ v*a) (hv : v = 0) :
    z = 0 := by
  subst v
  nlinarith

theorem increment (z v x : ℝ) (hv : 0 < v) :
    ((x+z)^2-x^2)/(2*v) = z^2/(2*v) + x*(z/v) := by
  field_simp
  ring

#print axioms spend
#print axioms duplicate
#print axioms increment
end AdaptiveGaussian
