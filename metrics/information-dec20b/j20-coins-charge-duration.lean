import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ChargeDuration
open Real

/-- Integer-time growth, without a monotonicity assumption on the rotation. -/
theorem rotation (t : ℕ) (x : ℝ) :
    |sin (t*x)| ≤ t*|sin x| := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [Nat.cast_succ, add_mul, one_mul, sin_add]
    calc
      _ ≤ |sin (t*x)*cos x| + |cos (t*x)*sin x| := abs_add_le _ _
      _ ≤ |sin (t*x)| * 1 + 1 * |sin x| := by
          rw [abs_mul, abs_mul]
          exact add_le_add (mul_le_mul_of_nonneg_left (abs_cos_le_one _) (abs_nonneg _))
            (mul_le_mul_of_nonneg_right (abs_cos_le_one _) (abs_nonneg _))
      _ ≤ _ := by linarith

theorem occupation (t : ℕ) (x : ℝ) :
    sin (t*x)^2 ≤ (t:ℝ)^2 * sin x^2 := by
  have h := pow_le_pow_left₀ (abs_nonneg _) (rotation t x) 2
  rwa [sq_abs, mul_pow, sq_abs] at h

/-- The second difference yields the power-series bound in the converse. -/
theorem secondDifference (y x : ℝ) :
    sin (y+x)^2 - 2*sin y^2 + sin (y-x)^2 =
      2*sin x^2 - 4*sin x^2*sin y^2 := by
  rw [sin_add, sin_sub]
  have hy : cos y ^ 2 = 1 - sin y ^ 2 := by linarith [sin_sq_add_cos_sq y]
  have hx : cos x ^ 2 = 1 - sin x ^ 2 := by linarith [sin_sq_add_cos_sq x]
  ring_nf
  rw [hy, hx]
  ring

#print axioms rotation
#print axioms occupation
#print axioms secondDifference
end ChargeDuration
