import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EndpointReview

/-- Complete the square before any conditional averaging. Add two copies
for complex dual tests. -/
theorem conditional (b x z : ℝ) :
    (1+b)/2*(x+z)^2+(1-b)/2*(x-z)^2 =
      (z+b*x)^2+(1-b^2)*x^2 := by ring

theorem alignment (b x z : ℝ) :
    (1+b)/2*(x+z)-(1-b)/2*(x-z) = z+b*x := by ring

theorem telescope (b x z : ℝ) (hx : x^2 ≤ 1) :
    (z+b*x)^2 ≤
      (1+b)/2*(x+z)^2+(1-b)/2*(x-z)^2 - x^2 + b^2 := by
  rw [conditional]
  nlinarith [mul_le_mul_of_nonneg_left hx (sq_nonneg b)]

/-- Residual norm estimate without division by branch probabilities. -/
theorem residual (e t m u a c : ℝ) (hm : 0 < m)
    (small : e ≤ m/2) (defect : e ≤ m*t)
    (hu : u^2*(m-e) ≤ (a+c)^2) (ha : a^2 ≤ 2*e) (hc : c^2 ≤ e) :
    u^2 ≤ 12*t := by
  have h1 : u^2*(m-e) ≤ 6*e := by nlinarith [sq_nonneg (a-c)]
  apply le_of_mul_le_mul_left _ hm
  nlinarith [mul_le_mul_of_nonneg_left small (sq_nonneg u)]

#print axioms conditional
#print axioms alignment
#print axioms telescope
#print axioms residual
end EndpointReview
