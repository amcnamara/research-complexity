import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HeaderProbe

/-- Negative log curvature on one observation in a direction chosen after
seeing the reply. The directional derivative is v. -/
theorem curvature (v r : ℝ) (h : 1/2 ≤ r) :
    (v/r)^2 ≤ 4*v^2 := by
  rw [div_pow, div_le_iff₀ (by nlinarith : 0 < r^2)]
  have z : 1 ≤ 4*r^2 := by nlinarith
  nlinarith only [mul_le_mul_of_nonneg_left z (sq_nonneg v)]

/-- A single normalization pays for the pilot and the chosen menu. -/
theorem cost (x y z : ℝ) (hz : 0 ≤ z) (h : x+y+z = 1) :
    10 + 4*(2*x+1) + 8*y ≤ 22 := by linarith

/-- Cauchy after averaging the data-dependent probe. -/
theorem risk (w s r t : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (h : s/2 ≤ w) (hcs : w^2 ≤ r*t) (ht : t ≤ 22) :
    s^2 ≤ 88*r := by
  nlinarith only [hcs, mul_le_mul_of_nonneg_left ht hr,
    mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ w+s/2 by linarith)]

#print axioms curvature
#print axioms cost
#print axioms risk
end HeaderProbe
