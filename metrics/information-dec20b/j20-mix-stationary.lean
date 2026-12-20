import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ResetSource

/-- x denotes the difference of diagonal entries of a trace-one state. -/
theorem stationary (x : ℝ) :
    x = 1/2 - 7*x/50 ↔ x = 41/57 - 16/57 := by
  constructor <;> intro h <;> linarith

theorem mix (x y : ℝ) :
    (1/2 - 7*x/50) - (1/2 - 7*y/50) = (-7/50)*(x-y) := by ring

/-- u and v are the lengths of the restricted target vectors after
    paying the conditional affinity bound, a and b the square roots
    of the competitor's two schedule probabilities. -/
theorem schedule (p c u v a b : ℝ)
    (hu : u^2 = p * (1-c^2)) (hv : v^2 = 1-p)
    (hab : a^2 + b^2 = 1) :
    (u*a + v*b)^2 ≤ 1 - p*c^2 := by
  calc
    _ ≤ (u^2 + v^2)*(a^2+b^2) := by nlinarith [sq_nonneg (u*b-v*a)]
    _ = _ := by rw [hu, hv, hab]; ring

/-- Ratio of a future word's probabilities under two pre-gap histories.
    x is the post-gap directional difference, y the reference component. -/
theorem relative (x y z : ℝ) (hy : -1 ≤ y) (hz : 0 ≤ z) (h : |x| ≤ z) :
    |x / (2 + y)| ≤ z := by
  have hp : 0 < 2 + y := by linarith
  rw [abs_div, abs_of_pos hp, div_le_iff₀ hp]
  nlinarith

#print axioms stationary
#print axioms mix
#print axioms schedule
#print axioms relative
end ResetSource
