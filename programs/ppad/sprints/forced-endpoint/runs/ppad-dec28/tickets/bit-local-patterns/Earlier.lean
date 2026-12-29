import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EarlierPatterns

/-- A pointwise bound on the part of the weighted sum of degree above two. -/
theorem quartic {x : ℝ} (hx : 0 ≤ x) :
    -6 ≤ x*(x-1)*(x^2-4) := by
  linarith only [hx, sq_nonneg x, sq_nonneg (x^2-x/2-9/4)]

/-- The two symmetric signs after putting a larger weight on the smaller one.
The common positive multiplier has been removed. -/
theorem weighted {x e d : ℝ} (hx : 0 ≤ x)
    (he : 0 ≤ e) (hu : e ≤ 1/4) (hd : d ≤ 3/4) :
    5*((2-x)^2+e)*(8*x^2-x^4-2+d+16*x) +
    3*((2+x)^2+e)*(8*x^2-x^4-2+d-16*x) < 0 := by
  have h₁ := mul_nonneg (sq_nonneg x) (sub_nonneg.mpr (quartic hx))
  have h₂ := mul_nonneg (sub_nonneg.mpr hd)
    (show 0 ≤ x^2-x+4+e by linarith only [sq_nonneg (x-1/2),he])
  have h₃ := mul_nonneg (sub_nonneg.mpr hu)
    (show 0 ≤ 8*x^2+4*x by linarith only [sq_nonneg x,hx])
  have h₄ := mul_nonneg he
    (show 0 ≤ x^4+5/4 by linarith only [sq_nonneg (x^2)])
  linarith only [h₁,h₂,h₃,h₄,sq_nonneg (5*x-2),sq_nonneg x,hx]

/-- Fraction of absolute weight carried by the positive part. -/
theorem portion {a b : ℝ} (hb : b < 0) (h : 5*a+3*b < 0) :
    8*max a 0 < 3*(|a|+|b|) := by
  rw [abs_of_neg hb]
  rcases le_total 0 a with ha|ha
  · rw [abs_of_nonneg ha, max_eq_left ha]
    linarith
  · rw [abs_of_nonpos ha, max_eq_right ha]
    linarith

/-- A single base remains extreme when the new part is small. -/
theorem extreme {u a y z r : ℝ} (hr : 0 < r) (hu : r ≤ |u|)
    (ha : 3/4 ≤ a) (hy : |y| < r/4) (hz : z = a*u+y) :
    r/2 < |z| := by
  have h := mul_le_mul ha hu (le_of_lt hr) (by linarith)
  have h' := abs_sub z y
  rw [show z-y = a*u by linarith, abs_mul, abs_of_pos (by linarith : 0 < a)] at h'
  linarith

#print axioms quartic
#print axioms weighted
#print axioms portion
#print axioms extreme
end EarlierPatterns
