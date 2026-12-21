import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContinuousPools

/-- Symmetrized kernel for the derivative of the ratio of short-time slopes. -/
theorem kernel (s t : ℝ) :
    (t-s)*((1-s)*(2-t)-(1-t)*(2-s)) = (t-s)^2 := by ring

/-- One polynomial monomial after imposing vanishing at y=1. -/
theorem monomial (y z : ℝ) (j k : ℕ) :
    (1-y)*y^j*z^k = (1-y^(j+1)*z^k)-(1-y^j*z^k) := by
  rw [pow_succ]
  ring

/-- The approximation error charged to one site scales with its mass. -/
theorem mass (y x c e v : ℝ) (hc : 1-y ≤ c*x) (hy : y ≤ 1)
    (he : |v| ≤ e) : |(1-y)*v| ≤ c*x*e := by
  rw [abs_mul, abs_of_nonneg (sub_nonneg.mpr hy)]
  exact mul_le_mul hc he (abs_nonneg _) (le_trans (sub_nonneg.mpr hy) hc)

/-- Multiplicative spacing is affordable even after a square-root degree loss. -/
theorem absorb (b d x : ℝ) (hd : d^2 ≤ x) :
    2*b*d ≤ b^2+x := by nlinarith [sq_nonneg (b-d)]

#print axioms kernel
#print axioms monomial
#print axioms mass
#print axioms absorb
end ContinuousPools
