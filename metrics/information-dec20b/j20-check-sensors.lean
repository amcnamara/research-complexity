import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace SensorCheck

/-- Rescale the two inverse rows by d. -/
theorem inverse (a d : ℝ) :
    (1-a) * (-a) + a * (1-a) = 0 ∧
    (1-a-d) * (-a) + (a+d) * (1-a) = d := by
  constructor <;> ring

/-- Total variations of the rows of the inverse after rescaling by d^2. -/
theorem signedCost (a d : ℝ) (ha : 0 ≤ a) (hu : a + d ≤ 1) (hd : 0 ≤ d) :
    d * (d + 2*a) ≤ 1 ∧ d * (2 - 2*a - d) ≤ 1 := by
  constructor <;> nlinarith [sq_nonneg (1-d)]

/-- The squared norm of a weighted signed count vector. -/
theorem weight (d u : ℝ) (hu : 0 ≤ u) (hc : d^2 * u ≤ 1) :
    (d^4 * u)^2 ≤ d^4 := by
  have hs : (d^2*u)^2 ≤ 1 := by
    nlinarith [mul_nonneg (sq_nonneg d) hu]
  nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ d^4 by positivity)]

/-- The two parity likelihood ratios average to one, and either one
has this second moment under the fair record law. -/
theorem weakFlip (a : ℝ) : ((1+a)^2+(1-a)^2)/2 = 1+a^2 := by ring

#print axioms inverse
#print axioms signedCost
#print axioms weight
#print axioms weakFlip
end SensorCheck
