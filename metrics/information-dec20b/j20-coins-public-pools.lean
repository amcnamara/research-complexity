import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PublicPools

/-- The two surviving ordered pairs in the off-diagonal second moment. -/
theorem twoSigns (si sj x y : ℝ) (hi : si^2 = 1) (hj : sj^2 = 1) :
    si*sj*((si*x)*(sj*y)+(sj*y)*(si*x)) = 2*x*y := by
  calc
    _ = 2*x*y*si^2*sj^2 := by ring
    _ = 2*x*y := by rw [hi, hj, mul_one, mul_one]

/-- Fraction r of equal record indices when expanding two averages. -/
theorem group (r x y : ℝ) : r*(2*x*y)+(1-r)*(x*y) = (1+r)*x*y := by ring

/-- Subtract the mean product after multiplying four independent estimates. -/
theorem fourGroups (r a b c d e f g h : ℝ) :
    (1+r)*a*e * ((1+r)*b*f) * ((1+r)*c*g) * ((1+r)*d*h) -
      (a*b*c*d)*(e*f*g*h) = ((1+r)^4-1)*(a*b*c*d)*(e*f*g*h) := by ring

/-- A half-gap tail bound suffices under either promise. -/
theorem test (q x : ℝ) (hq : q = 0 ∨ 1/512 ≤ q)
    (herr : |x-q| < 1/1024) : 1/1024 ≤ x ↔ 1/512 ≤ q := by
  obtain ⟨lo,hi⟩ := abs_lt.mp herr
  rcases hq with h|h <;> constructor <;> intro <;> linarith

#print axioms twoSigns
#print axioms group
#print axioms fourGroups
#print axioms test
end PublicPools
