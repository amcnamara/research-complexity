import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NoisyCounts

/-- One-bit channel followed by signed inverse numerator. -/
theorem inverse (q x y : ℝ) :
    (1-q)*((1-q)*x+q*y)-q*(q*x+(1-q)*y) = (1-2*q)*x := by ring

/-- Complementary noise contracts the biased standardized linear mode
no less than it contracts the uniform mode. -/
theorem variance (q p : ℝ) (hq : 0 ≤ q) (hu : q ≤ 1) :
    let v := q+(1-2*q)*p
    p*(1-p) ≤ v*(1-v) := by
  dsimp
  have hn := mul_nonneg (mul_nonneg hq (sub_nonneg.mpr hu)) (sq_nonneg (1-2*p))
  linarith

/-- Alternating likelihood ratio: conditional second moment, cleared. -/
theorem alternating (q p : ℝ) :
    let v := q+(1-2*q)*p
    (1-2*p)^2*v*(1-v) + 4*(p*(1-p))^2*(1-2*q)^2 =
      v*(1-v)-4*p*(1-p)*q*(1-q) := by
  dsimp
  ring

/-- Pair-opposition probabilities with and without an already used pair.
Clears denominators of their difference 1/((r-1)(r-3)). -/
theorem opposition (r : ℝ) :
    (r-2)*(r-1) - r*(r-3) = 2 := by ring

#print axioms inverse
#print axioms variance
#print axioms alternating
#print axioms opposition
end NoisyCounts
