import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace BudgetCurve

/-- Removing one tilt factor changes the derivative multiplier by
at most a factor two, even when the cap is exponentially large. -/
theorem multiplier (a u t : ℝ) (ha : 0 < a) (hu : 0 < u) (ht : 0 < t)
    (lo : u ≤ 2*t) (hi : t ≤ 2*u) :
    a^2*t/(a+t)^2 ≤ 2*(a^2*u/(a+u)^2) := by
  have expr : t*(a+u)^2 ≤ 2*u*(a+t)^2 := by
    have z : 0 ≤ (2*u-t)*a^2 + 2*a*u*t + u*t*(2*t-u) := by
      have x := sub_nonneg.mpr lo
      have y := sub_nonneg.mpr hi
      positivity
    linarith
  rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  linarith [mul_le_mul_of_nonneg_left expr (sq_nonneg a)]

/-- Control the taper determinant at any four interior corners, even
when the plateau boundary passes through the rectangle.
The step parameter h is the reciprocal width. -/
theorem seam (a b c d h : ℝ) (ha : |a| ≤ 1)
    (hb : |b-a| ≤ 4*h) (hc : |c-a| ≤ 4*h)
    (hd : |d-b-c+a| ≤ 8*h^2) :
    |a*d-b*c| ≤ 24*h^2 := by
  rw [show a*d-b*c = a*(d-b-c+a)-(b-a)*(c-a) by ring]
  apply (abs_sub _ _).trans
  rw [abs_mul, abs_mul]
  have u := mul_le_mul ha hd (abs_nonneg _) (by norm_num)
  have v := mul_le_mul hb hc (abs_nonneg _) ((abs_nonneg _).trans hb)
  linarith

#print axioms multiplier
#print axioms seam
end BudgetCurve
