import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RelativeReview

/-- Count degree-two centers and centers marked at both edges together. -/
theorem wedge (l b : ℕ) (hl : l ≤ 3) (hb : b ≤ 1) (need : 2*b ≤ l) :
    3*(l*(l-1) + 2*b) ≤ 8*l := by
  interval_cases l <;> interval_cases b <;> norm_num at *

/-- Weighted quadratic bound at one likelihood cell.
a absorbs the test value and the chosen dual price. -/
theorem dual (a z w h : ℝ) (hw : 0 < w) (hz : z^2 ≤ 2*w*h) :
    a*z ≤ h+a^2*w/2 := by
  by_contra! hh
  have hbad := mul_lt_mul_of_pos_left hh hw
  nlinarith only [hbad, hz, sq_nonneg (z-a*w)]

/-- Recover the core block from its centered tests and two row totals. -/
theorem core (h row col a b t u : ℝ) (hu : u ≠ 0) (ht : t = 0)
    (center : h-a/u*col-b/u*row+a/u*(b/u)*t = 0) :
    u*h = a*col+b*row := by
  simp only [ht, mul_zero, add_zero] at center
  field_simp at center
  linarith

/-- Cancel a possibly very small branch weight before summing. -/
theorem tiny (w cap v t : ℝ) (h : w*v ≤ cap) (ht : 0 ≤ t) :
    w*(v*t) ≤ cap*t := by
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right h ht

#print axioms wedge
#print axioms dual
#print axioms core
#print axioms tiny
end RelativeReview
