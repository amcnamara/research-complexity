import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PinRemainder

/-- Centered inclusion weight for one omitted block. -/
theorem mean (p : ℝ) (h : p < 1) :
    p*(-1) + (1-p)*(p/(1-p)) = 0 := by
  have hn : 1-p ≠ 0 := by linarith
  field_simp

theorem second (p : ℝ) (h : p < 1) :
    p*(-1)^2 + (1-p)*(p/(1-p))^2 = p/(1-p) := by
  have hn : 1-p ≠ 0 := by linarith
  field_simp
  ring

/-- Missing count mean x. Cauchy on the upper half gives a uniform
probability floor for conditioning on covering the actual free set. -/
theorem cover (x a : ℝ) (hx : 2 ≤ x)
    (h : (x/2)^2 ≤ (x^2+x)*a) : 1 ≤ 6*a := by
  by_contra! hh
  have h0 : 0 < x^2+x := by nlinarith
  nlinarith [mul_lt_mul_of_pos_left hh h0]

theorem quartic (x : ℝ) :
    (x+1)^4 - 2*x^4 + (x-1)^4 = 12*x^2+2 := by ring

theorem obstruction (x c : ℝ) (hc : 0 ≤ c) :
    2*c ≤ c*((x+1)^4 - 2*x^4 + (x-1)^4) := by
  rw [quartic]
  nlinarith [mul_nonneg hc (sq_nonneg x)]

#print axioms mean
#print axioms second
#print axioms cover
#print axioms quartic
#print axioms obstruction
end PinRemainder
