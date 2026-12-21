import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CheckMedianBatch

theorem skewEnergy (a b c d u v : ℝ) :
    (u*a + v*(d-b))^2 + (u*b + v*(a-c))^2 +
    (u*c + v*(b-d))^2 + (u*d + v*(c-a))^2 =
    u^2*(a^2+b^2+c^2+d^2) + v^2*2*((a-c)^2+(b-d)^2) := by
  ring

theorem contrastSlack (a b c d : ℝ) :
    4*(a^2+b^2+c^2+d^2) - 2*((a-c)^2+(b-d)^2) =
    2*((a+c)^2+(b+d)^2) := by
  ring

theorem pilotLoss (u w : ℝ) (hu : 0 ≤ u) (h : u + 1 ≤ w) :
    u^2 + 4 / 25 ≤ w^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h)
    (show 0 ≤ w + (u + 1) by linarith)]

theorem suffixRecursion (uv u v rhs r t : ℝ)
    (mixed : uv = t*v + r*rhs) (first : u = t + r*v) :
    uv - u*v = r*(rhs - v^2) := by
  rw [mixed, first]
  ring

#print axioms skewEnergy
#print axioms contrastSlack
#print axioms pilotLoss
#print axioms suffixRecursion
end CheckMedianBatch
