import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ExactPath

/-- Lower and upper clipping, for a residual with the sign of clipped
prediction minus reference. -/
theorem clip (lo hi h r : ℝ) (hl : lo ≤ hi)
    (down : h ≤ lo → r ≤ 0) (up : hi ≤ h → 0 ≤ r) :
    min hi (max lo h) * r ≤ h * r := by
  rcases le_total h lo with a | a
  · rw [max_eq_left a, min_eq_right hl]
    exact mul_le_mul_of_nonpos_right a (down a)
  rw [max_eq_right a]
  rcases le_total hi h with b | b
  · rw [min_eq_left b]
    exact mul_le_mul_of_nonneg_right b (up b)
  rw [min_eq_right b]

/-- Damped step for a strongly monotone Lipschitz gradient. The symbols
represent squared distance, gradient difference squared and pairing. -/
theorem contraction (x y z step reg lip : ℝ)
    (hs : 0 ≤ step) (eq : step*lip^2 = reg)
    (strong : reg*x ≤ z) (smooth : y ≤ lip^2*x) :
    x-2*step*z+step^2*y ≤ (1-step*reg)*x := by
  calc
    _ ≤ x-2*step*(reg*x)+step^2*(lip^2*x) := by
      linarith [mul_le_mul_of_nonneg_left strong hs, mul_le_mul_of_nonneg_left smooth (sq_nonneg step)]
    _ = _ := by rw [← eq]; ring

/-- Two unnormalized relative entropy costs differ by exactly the log
ratio and the mass change. -/
theorem excess (p q v lp lq lv : ℝ) (m : v-q ≤ v*(lv-lq)) :
    p*(lp-lv)-p+v ≤ (p*(lp-lq)-p+q) + v*(lv-lq) - p*(lv-lq) := by
  linarith

/-- Adding a probe whose low-eigenvalue residual is large. -/
theorem update (x err d : ℝ) (hd : 0 ≤ d) (he : err ≤ d)
    (h : 4*d ≤ (x+err)^2) (ha : 0 ≤ err) (hu : d ≤ 1) :
    d ≤ x^2 := by
  nlinarith [sq_nonneg (x-err)]

#print axioms clip
#print axioms contraction
#print axioms excess
#print axioms update
end ExactPath
