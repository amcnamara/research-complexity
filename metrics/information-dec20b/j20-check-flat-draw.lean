import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FlatDrawCheck

/-- Contribution of the two changed indices after replacing one sample. -/
theorem replace (m c x y : ℝ) :
    (c / m * x - c / m * y)^2 ≤ 2*(c/m)^2*(x^2+y^2) := by
  nlinarith [sq_nonneg (c / m * x + c / m * y)]

/-- Weighting the batch law by the total tilts the output exactly. -/
theorem bias (p z v t : ℝ) (ht : 0 < t) (hz : 0 < z) :
    (p * (t / z)) * (v / t) = p * v / z := by
  field_simp
  ring

/-- Absolute error against a binary sign equals a clipped correlation loss
when the candidate deviation has already been clipped. -/
theorem correlation (x s a : ℝ) (sign : s = -1 ∨ s = 1)
    (low : -a ≤ x) (high : x ≤ a) :
    |x - a * s| = a - x*s := by
  rcases sign with hs | hs
  · rw [hs, abs_of_nonneg (by linarith)]
    ring
  · rw [hs, abs_of_nonpos (by linarith)]
    ring

#print axioms replace
#print axioms bias
#print axioms correlation
end FlatDrawCheck
