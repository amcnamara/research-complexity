import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeakReplies

/-- The first and second derivatives are unforced first
and ordered second factorial moments. -/
theorem curvature (z a b c s w v : ℝ)
    (h1 : (1-s)*a = z*w) (h2 : (1-s)^2*b = z*(v-c)) :
    (1-s)^2*(z*b-a^2) = z^2*(v-w^2-c) := by
  calc
    _ = z*((1-s)^2*b) - ((1-s)*a)^2 := by ring
    _ = z*(z*(v-c)) - (z*w)^2 := by rw [h1,h2]
    _ = _ := by ring

/-- A fixed part cancels from the variance. -/
theorem fixed (u a b : ℝ) :
    (u^2+2*u*a+b)-(u+a)^2 = b-a^2 := by ring

/-- The conditional-variance term gives a lower bound despite
changing centers between pieces. -/
theorem center (x y mu : ℝ) :
    x-y^2 ≤ x-2*mu*y+mu^2 := by nlinarith [sq_nonneg (y-mu)]

/-- Fixes charged by density growth, including an exceptional tail allowance. -/
theorem fixes (h b t : ℝ) (hh : 1 ≤ h) (ht : 0 ≤ t)
    (hx : h*t ≤ b+t/2) : h*t ≤ 2*b := by
  nlinarith [mul_le_mul_of_nonneg_right hh ht]

/-- The midpoint inequality after adding the quadratic curvature correction. -/
theorem interpolate (q a b s u : ℝ)
    (hc : 2*(a+u*s^2/2) ≤ q+(b+u*(2*s)^2/2)) :
    2*a ≤ q+b+u*s^2 := by linarith

/-- Applying a squared inequality to a rectangle prefix. -/
theorem combine (a b u v : ℝ) (h1 : a^2 ≤ u) (h2 : b^2 ≤ v) :
    (a*b)^2 ≤ u*v := by
  rw [mul_pow]
  exact mul_le_mul h1 h2 (sq_nonneg _) ((sq_nonneg _).trans h1)

#print axioms curvature
#print axioms fixed
#print axioms center
#print axioms fixes
#print axioms interpolate
#print axioms combine
end WeakReplies
