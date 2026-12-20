import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedPuri

/-- Estimate (14). Keeping the first discrepancy squared avoids an
    iterated square root loss when the number of sites grows. -/
theorem discrepancy (p t q : ℝ) (hq : 0 ≤ q) :
    (p^2-q)^2 ≤ 2*(t^2-q)^2 + 8*(p^2+q)*(p-t)^2 := by
  by_cases h : t^2 ≤ p^2+2*q
  · have hs : (p+t)^2 ≤ 4*(p^2+q) := by nlinarith only [h, sq_nonneg (p-t)]
    have hu := mul_le_mul_of_nonneg_right hs (sq_nonneg (p-t))
    nlinarith only [hu, sq_nonneg ((t^2-q)-(p^2-t^2))]
  · have ha : 0 ≤ (t^2-q)-(p^2-q) := by linarith only [h, hq]
    have hb : 0 ≤ (t^2-q)+(p^2-q) := by linarith only [h, sq_nonneg p]
    have hc := mul_nonneg (add_nonneg (sq_nonneg p) hq) (sq_nonneg (p-t))
    nlinarith only [mul_nonneg ha hb, hc, sq_nonneg (t^2-q)]

/-- The center and displaced covariance terms after summing opposite
    signs. Here u is the scaled center, v the predictor and z the step. -/
theorem symmetric (u v a b c z : ℝ) :
    ((u-v)^2 * (a+z*b+z^2*c) + (u+v)^2 * (a-z*b+z^2*c))/2 =
      u^2*a + (z*u)^2*c - 2*z*u*b*v + v^2*a + z^2*v^2*c := by
  ring

/-- From squared Hilbert-Schmidt length to weighted budget.
    C denotes the number of pins, x their sum of squared errors. -/
theorem pin (B C M x : ℝ) (h : B^2 ≤ 2*C*(x+C*M^2)) :
    B+B^2 ≤ 1+4*C*x+4*C^2*M^2 := by
  nlinarith only [h, sq_nonneg (B-1/2)]

/-- The product of a square-root term and a residual costs the
    discrepancy and the squared residual, with no square root left. -/
theorem mixed (b e L : ℝ) (h : b^2 ≤ e) :
    2*b*L ≤ e+L^2 := by
  nlinarith only [h, sq_nonneg (b-L)]

#print axioms discrepancy
#print axioms symmetric
#print axioms pin
#print axioms mixed
end FixedPuri
