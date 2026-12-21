import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OneDependentRate

/-- Conditional second moment of the centered state, after clearing the
positive denominator on histories with both branches possible. -/
theorem branch (b : ℝ) : (1+b^2)*(1-b^2) ≤ 1 := by
  nlinarith [sq_nonneg (b^2)]

/-- In (5), a lower bound for persistence converts the weighted prediction
energy into a bound on the stationary bias. -/
theorem energy (u m e t : ℝ) (hm : 0 < m) (he : e ≤ m*t)
    (half : e ≤ m/2) (h : u^2*(m-e)/4 ≤ 3*e) :
    u^2 ≤ 24*t := by
  apply le_of_mul_le_mul_right _ hm
  nlinarith [mul_le_mul_of_nonneg_left half (sq_nonneg u)]

/-- Pointwise contribution to the endpoint inequality. Here g is a real
component of the fair test, z its sign coefficient, b the true bias. -/
theorem step (g z b : ℝ) (hg : g^2 ≤ 1) :
    z^2 ≤ 2*((1+b)/2*(g+z)^2+(1-b)/2*(g-z)^2-g^2) + 4*b^2 := by
  nlinarith [sq_nonneg (z+2*g*b), mul_le_mul_of_nonneg_right hg (sq_nonneg b)]

/-- Accounting for the two endpoint energies using one geometric sum. -/
theorem cancel (m n t l : ℝ) (hn : 0 ≤ n) (hm : 0 ≤ m)
    (hl : l ≤ n) (gap : t*l ≤ 1) :
    (n+n^2*(2*m*t))*l ≤ (1+2*m)*n^2 := by
  nlinarith [mul_le_mul_of_nonneg_left hl hn,
    mul_le_mul_of_nonneg_left gap (mul_nonneg hm (sq_nonneg n))]

/-- The positive dummy makes the absolute-sum test applicable to a
signed output with arbitrary signed total. -/
theorem screen (v g h : ℝ) (hh : 1 ≤ h)
    (hg : 1+2*v ≤ g) (accepted : g ≤ 2+12*h) :
    v ≤ 7*h := by linarith

#print axioms branch
#print axioms energy
#print axioms step
#print axioms cancel
#print axioms screen

end OneDependentRate
