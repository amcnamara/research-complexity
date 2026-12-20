import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace BlockCaps

/-- z = exp(x h) for the ternary conditional score h y. -/
theorem curvature (z : ℝ) (hz : 0 < z) :
    (2/z - 2 + z/2) / (1/z + 1 + z) =
    (z-2)^2 / (2*(1+z+z^2)) := by
  field_simp
  ring

theorem wrong (z : ℝ) (hz : 0 < z) (bad : z ≤ 1) :
    1/6 ≤ (z-2)^2 / (2*(1+z+z^2)) := by
  apply (le_div_iff₀ (by positivity)).mpr
  nlinarith [mul_nonneg (sub_nonneg.mpr bad) hz.le]

/-- Alignment in a good history. z = x F and b = x times the
conditional sign mean. -/
theorem aligned (z b L : ℝ) (hl : 0 ≤ L) (hz : L ≤ z) (hb : b ≤ 1/2) :
    L/2 ≤ (1-b)*z := by nlinarith

/-- Quadratic cancellation on the five-value alphabet. -/
theorem approximation (x y t : ℝ) (hx : x^2 = 1) (ht : 0 < t) :
    t/2*(x+y/t - x*y^2/(2*t^2))^2 =
    t/2+x*y-x*y^3/(2*t^2)+y^4/(8*t^3) := by
  field_simp
  ring_nf
  rw [hx]
  ring

#print axioms curvature
#print axioms wrong
#print axioms aligned
#print axioms approximation
end BlockCaps
