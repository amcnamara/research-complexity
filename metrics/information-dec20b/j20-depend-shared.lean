import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CommonTensor

/-- The only omitted part of a triple product around a measured point. -/
theorem residual (a b c u v w : ℝ) :
    (a+u)*(b+v)*(c+w) - a*b*c -
      (u*b*c + a*v*c + a*b*w + u*v*c + u*b*w + a*v*w) = u*v*w := by
  ring

/-- At a unit or zero change a quartic has a local quadratic substitute. -/
theorem quartic (s u : ℝ) (h : u = 0 ∨ u = 1 ∨ u = -1) :
    (s+u)^4 - s^4 = (4*s^3+4*s)*u + (6*s^2+1)*u^2 := by
  rcases h with rfl | rfl | rfl <;> ring

/-- A signed bit step multiplies the three disjoint neighbor monomials. -/
theorem star (e a b c : ℝ) (h : e = 1 ∨ e = -1) :
    (e*a)*(e*b)*(e*c) = e*(a*b*c) := by
  rcases h with rfl | rfl <;> ring

/-- The individual coordinate contribution to the correlation bound. -/
theorem compare (a b : ℝ) : 2*a*b ≤ a^2 + b^2 := by
  rw [show a^2 + b^2 = 2*a*b + (a-b)^2 by ring]
  exact le_add_of_nonneg_right (sq_nonneg _)

#print axioms residual
#print axioms quartic
#print axioms star
#print axioms compare
end CommonTensor
