import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinimalRank

/-- On span(X,Y) with det X = 1, det Y = -1, the determinant and any
quadratic have the coefficients below. Nonnegativity on determinant-zero
inputs implies the separating slope inequality. -/
theorem slope (c a b h : ℝ)
    (onNull : ∀ s t : ℝ, s^2 + c*s*t - t^2 = 0 →
      a*s^2 + h*s*t + b*t^2 ≥ 0) :
    -b ≤ a := by
  let t := (c + Real.sqrt (c^2+4))/2
  have ht : 1^2 + c*1*t - t^2 = 0 := by
    dsimp [t]
    nlinarith only [Real.sq_sqrt (show 0 ≤ c^2+4 by nlinarith [sq_nonneg c])]
  have hu : (-t)^2 + c*(-t)*1 - 1^2 = 0 := by
    linarith only [ht]
  have hp : 0 ≤ (a+b)*(1+t^2) := by
    linarith only [onNull 1 t ht, onNull (-t) 1 hu]
  have hs : 0 < 1+t^2 := by linarith only [sq_nonneg t]
  have := nonneg_of_mul_nonneg_left hp hs
  linarith only [this]

#print axioms slope
end MinimalRank
