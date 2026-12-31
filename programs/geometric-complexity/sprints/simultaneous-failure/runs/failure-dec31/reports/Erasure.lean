import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local steps for the current-face charge and its full-list obstruction. -/
namespace FaceErasure
theorem flip (m x y : ℝ) (hx : x = 0 ∨ x = 1)
    (h : m - x*y = 0) (k : m - (1-x)*y = 0) : y = 0 := by
  rcases hx with rfl | rfl <;> linarith

theorem both_readings (d b e : ℝ) (he : 0 < e) (hb : b ≠ 0) :
    d + e*b ≠ 0 ∨ d - e*b ≠ 0 := by
  by_contra! h
  have hz : e*b = 0 := by linarith
  exact (mul_ne_zero he.ne' hb) hz

theorem sample (p : ℕ) : 8*p + 42*p + 5*p = 55*p := by omega

theorem cap (u p r : ℝ) (hp : 0 < p) (hr : 0 < r)
    (h : 8*p*r*u ≤ 256*p*r) : u ≤ 32 := by
  by_contra! hu
  have hh := mul_lt_mul_of_pos_left hu (show 0 < 8*p*r by positivity)
  linarith

theorem budget (s h target : ℝ) (h1 : target ≤ h) (h2 : h ≤ 2*s) :
    target / 2 ≤ s := by linarith
end FaceErasure

#print axioms FaceErasure.flip
#print axioms FaceErasure.both_readings
#print axioms FaceErasure.sample
#print axioms FaceErasure.cap
#print axioms FaceErasure.budget
