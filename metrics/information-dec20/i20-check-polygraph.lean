import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PolygraphReview

/-- The sum of squared differences over matched edges is d, the uncovered
mass is u and the total mass is x. The matched dot products sum to w. -/
theorem low (x u d w t : ℝ) (ht : 0 ≤ t) (loss : u + d ≤ x / 8)
    (matched : 2 * w = x - u - d) :
    3 / 4 * t * x ≤ 4 * t * w - t * x := by
  have h : 7 * x ≤ 16 * w := by linarith
  linarith [mul_le_mul_of_nonneg_left h ht]

/-- Uniform spectral slack preserves positivity on inflating the off-site part. -/
theorem slack (x y t c : ℝ) (ht : 0 ≤ t) (hc : 44*t ≤ c) :
    t / 4 * (x^2 + y^2) ≤ 3 / 4 * t * x^2 - 6*t*x*y + (c/2 - 3*t)*y^2 := by
  linarith [mul_nonneg ht (sq_nonneg (x - 6*y)),
    mul_le_mul_of_nonneg_right hc (sq_nonneg y), mul_nonneg ht (sq_nonneg y)]

/-- Exact attenuation and residual accounting in each off-site entry. -/
theorem repair (a b δ e m r : ℝ)
    (inflate : (1-δ)^3 * a = b)
    (refresh : m = (1-δ)^2 * a + e)
    (correct : δ*r = -(1-δ)*e) :
    (1-δ)*m + δ*r = b := by
  rw [correct, refresh, ← inflate]
  ring

#print axioms low
#print axioms slack
#print axioms repair
end PolygraphReview
