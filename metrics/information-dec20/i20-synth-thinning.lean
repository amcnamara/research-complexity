import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ThinnedMoves

/-- The adverse third moment is paid using the spare quadratic and quartic
terms when contracting a single standardized Bernoulli variable. -/
theorem fourth (x y u : ℝ) :
    x^4 + 6*x^2*y^2 + 4*x*y^3*u + y^4*u^2 ≤
      x^4 + 8*x^2*y^2 + 3*y^4*u^2 := by
  linarith only [sq_nonneg (x*y-u*y^2)]

/-- s is the second moment and t is its contribution above threshold.
The last assumption follows from Cauchy and the fourth-moment bound. -/
theorem absorb (s t M : ℝ) (hs : 0 ≤ s) (ht : s ≤ M^2+t)
    (hc : 4*t^2 ≤ s^2) : s ≤ 2*M^2 := by
  by_contra! h
  have h1 : 0 < 2*t-s := by linarith
  have h2 : 0 < 2*t+s := by linarith
  linarith [mul_pos h1 h2]

/-- Central count, new weight stratum and row separation. -/
theorem drift (p u v : ℝ) (hp : 98/100 ≤ p) (hu : 1/2 ≤ u)
    (hv : 98/100 ≤ v) : 12/25 ≤ p*u*v := by
  have hp0 : 0 ≤ p := by linarith
  have hpu : 49/100 ≤ p*u := by linarith [mul_le_mul_of_nonneg_left hu hp0]
  have hpu0 : 0 ≤ p*u := by linarith
  linarith [mul_le_mul_of_nonneg_left hv hpu0]

#print axioms fourth
#print axioms absorb
#print axioms drift
end ThinnedMoves
