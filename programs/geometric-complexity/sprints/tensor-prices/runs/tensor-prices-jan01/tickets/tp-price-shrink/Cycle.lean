import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MarkedCycle

/-- The two diagonal contributions at each vertex of the cycle and
    either of the off-diagonal readings. All entries share a denominator. -/
theorem cycle (t : ℝ) :
    (1+t)^2 + 1 = 2*(1+t+t^2)-t^2 ∧
    1+t = (1+t+t^2)-t^2 ∧
    ((1+t)-1)*((1+t)-1) = t^2 := by
  constructor
  · ring
  constructor <;> ring

/-- Old zeros may turn positive. Near a complementary pair these new
    entries cannot increase trace minus the sum off the diagonal. -/
theorem contrast (a b c x y z : ℝ) (hc : 0 ≤ c) (hz : 0 ≤ z)
    (hab : c ≤ a+b) (hxy : 0 ≤ x+y) :
    a*x + b*y + c*z - (a*y + b*x + a*z + b*z + c*x + c*y) ≤
      (a-b)*(x-y) := by
  linarith [mul_le_mul_of_nonneg_right hab hz, mul_nonneg hc hxy]

/-- If the additional atoms have too little diagonal mass, one
    product contrast must already be large. -/
theorem large (a b c e r : ℝ) (h : 3*e ≤ a+b+c+r) :
    e-r/3 ≤ a ∨ e-r/3 ≤ b ∨ e-r/3 ≤ c := by
  by_cases ha : e-r/3 ≤ a
  · exact Or.inl ha
  by_cases hb : e-r/3 ≤ b
  · exact Or.inr (Or.inl hb)
  exact Or.inr (Or.inr (by linarith))

#print axioms cycle
#print axioms contrast
#print axioms large
end MarkedCycle
