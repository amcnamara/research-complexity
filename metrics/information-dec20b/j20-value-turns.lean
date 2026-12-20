import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountTurns

/-- For either orientation a clipped exponential has positive signed
drift outside the inner band, even at its end. -/
theorem outward (x a b f e u : ℝ)
    (hf : 0 ≤ f) (ha : 0 ≤ a)
    (hx : 3*u ≤ x)
    (hba : a*b ≤ 2*u) (he : -b*f ≤ e) :
    u*f ≤ x*f + a*e := by
  nlinarith [mul_le_mul_of_nonneg_right hx hf, mul_le_mul_of_nonneg_left he ha,
             mul_le_mul_of_nonneg_right hba hf]

/-- Multiplying the transformed drift by the count generating variable
gives the binomial differential operator in centered coordinates. -/
theorem transformed (q z t : ℂ) :
    (1-q)*t - q*(1-t)*z =
      (1-q+q*z)*(t-q) + q*(1-q)*(1-z) := by
  ring

/-- Error in the drift has the same integrating factor for both
the original and the reading-weighted distributions. -/
theorem wronskian (a b y y' z z' e : ℂ)
    (hz : a*z' + b*z = 0) (hy : a*y' + b*y = e) :
    a*(y'*z-y*z') = e*z := by
  rw [← hy]
  linear_combination -y * hz

/-- Building a lower bound for an interval indicator. -/
theorem minorant (u w : ℝ) (hw : 0 ≤ w) (hw' : w ≤ 1) :
    (1-u^2)*w ≤ if |u| ≤ 1 then (1 : ℝ) else 0 := by
  split
  · nlinarith [mul_nonneg (sq_nonneg u) hw]
  · rename_i h
    have hx : 1 ≤ u^2 := by nlinarith [sq_abs u]
    exact mul_nonpos_of_nonpos_of_nonneg (by linarith) hw

#print axioms outward
#print axioms transformed
#print axioms wronskian
#print axioms minorant
end CountTurns
