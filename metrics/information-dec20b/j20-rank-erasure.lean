import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TerminalErasure

theorem quadratic (d a b c e : ℝ) :
    ((1-d)*a+d*b)*((1-d)*c+d*e)-d^2*(b-a)*(e-c) =
      (1-2*d)*a*c+d*b*c+d*a*e := by ring

theorem prefixLoss (p q x y : ℝ) :
    p*q*(1-x*y) = p*q-p*x*(q*y) := by ring

theorem twoGroups (a b c d : ℝ) :
    (a*c+b*d)^2 ≤ (a^2+b^2)*(c^2+d^2) := by
  nlinarith [sq_nonneg (a*d-b*c)]

theorem deficit (v x : ℝ) (h : v^2 ≤ 1-x) : v ≤ 1-x/2 := by
  nlinarith [sq_nonneg (v-1)]

theorem history (p q w : ℝ) (hw : min p q ≤ w) :
    q ≤ w + max (q-p) 0 := by
  rcases le_total p q with h | h
  · rw [min_eq_left h] at hw
    linarith [le_max_left (q-p) 0]
  · rw [min_eq_right h] at hw
    linarith [le_max_right (q-p) 0]

#print axioms quadratic
#print axioms prefixLoss
#print axioms twoGroups
#print axioms deficit
#print axioms history
end TerminalErasure
