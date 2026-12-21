import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace DirectionOracle

theorem attenuation (u a b : ℝ) (hz : a^2+b^2 = 1) :
    (1-u+u*a)^2 + (u*b)^2 = 1-u*(1-u)*((a-1)^2+b^2) := by
  linear_combination u * hz

theorem floor (u c : ℝ) (h : c ≤ u) (k : c ≤ 1-u) (hc : 0 ≤ c) :
    c^2 ≤ u*(1-u) := by
  rw [sq]
  exact mul_le_mul h k hc (hc.trans h)

theorem positivePart (p y : ℝ) (hp : 0 ≤ p) :
    |max y 0 - p| ≤ |y-p| := by
  rcases le_total y 0 with h | h
  · rw [max_eq_right h, abs_of_nonpos (by linarith : 0-p ≤ 0),
        abs_of_nonpos (by linarith : y-p ≤ 0)]
    linarith
  · rw [max_eq_left h]

#print axioms attenuation
#print axioms floor
#print axioms positivePart
end DirectionOracle
