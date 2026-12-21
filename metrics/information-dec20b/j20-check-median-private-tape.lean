import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CheckPilot

-- At a slot replacement, expand the square only in the scalar contrast.
theorem squareReplacement (u h f c d e : ℝ) :
    (u+h)^2*f - (u^2*(c+d+e) + 2*u*h*(c+d) + h^2*c) =
    u^2*(f-c-d-e) + 2*u*h*(f-c-d) + h^2*(f-c) := by ring

-- Gaussian completion: v solves (I + M)v=z, so zv >= vv.
theorem contracted (zz zv vv : ℝ)
    (h : vv ≤ zv) (hsub : 0 ≤ zz - 2*zv + vv) :
    zv ≤ zz := by linarith

-- A rare independent mark keeps the diagonal and shrinks cross contributions.
theorem marked (b k x : ℝ) (hb : b*x = 1) :
    b*(x + k*x^2) = 1 + k*x := by
  calc
    b*(x+k*x^2) = (b*x)*(1+k*x) := by ring
    _ = 1+k*x := by rw [hb, one_mul]

-- Exponents after the second Gaussian menu comparison in units of 1/24.
theorem powers (x : ℝ) (hx : 1 ≤ x) :
    x^17 + x^21 + x^15 + x^21 ≤ 4*x^21 := by
  have h1 : x^17 ≤ x^21 := pow_le_pow_right₀ hx (by decide)
  have h2 : x^15 ≤ x^21 := pow_le_pow_right₀ hx (by decide)
  linarith

#print axioms squareReplacement
#print axioms contracted
#print axioms marked
#print axioms powers
end CheckPilot
