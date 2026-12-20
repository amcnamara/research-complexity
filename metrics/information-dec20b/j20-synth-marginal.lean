import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ShiftPrice

/-- A common subgradient makes the mass transfer unprofitable. -/
theorem common (a b c d u v z : ℝ) (h : a + z*u ≤ c)
    (k : b + z*v ≤ d) (e : u+v = 0) : a + b ≤ c + d := by
  linarith [congrArg (fun x : ℝ => z*x) e]

/-- Strictly separated one-sided slopes certify a profitable exchange. -/
theorem move (a b c d u v h : ℝ) (he : c-a ≤ u*h)
    (hf : b-d ≥ v*h) (hp : 0 < h) (hl : u < v) : c+d < a+b := by
  linarith [mul_lt_mul_of_pos_right hl hp]

theorem interpolate (x y : ℝ) (h : x < y) :
    x + ((1-x)/(y-x))*(y-x) = 1 := by
  rw [div_mul_cancel₀ _ (sub_ne_zero.mpr h.ne')]
  ring

theorem twoCells :
    ((1:ℝ)/2)*((1/4)*(11/8-1)+(3/4)*(9/8-1)) = 3/32 ∧
    ((1:ℝ)/2)*((1/4)*(11/8-7/8)) = 1/16 ∧
    (7/8+9/8 : ℝ)/2 = 1 ∧ (1:ℝ)/16 < 3/32 := by norm_num

#print axioms common
#print axioms move
#print axioms interpolate
#print axioms twoCells
end ShiftPrice
