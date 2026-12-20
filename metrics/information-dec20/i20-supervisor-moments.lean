import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace MomentAudit

/-- Three arms from the bitwise median. Move along the long arm. -/
theorem radius (a b c d : ℕ) (h : d < a)
    (h₁ : a + b ≤ 2*d) (h₂ : a + c ≤ 2*d) :
    a - (a-d) ≤ d ∧ b + (a-d) ≤ d ∧ c + (a-d) ≤ d := by
  omega

/-- Zero squared residual when composing two signed unit inner products. -/
theorem compose {x y z : ℝ} (hx : x*x = 1) (hy : y*y = 1)
    (lower : 0 ≤ 1 + 2*x*y*z - x*x - y*y - z*z) : z = x*y := by
  have h : (x*y)*(x*y) = 1 := by
    rw [show x*y*(x*y) = x*x*(y*y) by ring, hx, hy, one_mul]
  nlinarith [sq_nonneg (z-x*y)]

#print axioms radius
#print axioms compose
end MomentAudit
