import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairVariance

/-- Conditional on a transcript, the less likely input parity is no
more probable than disagreement with an independent report parity. -/
theorem parity (p q : ℝ) (hq : 0 ≤ q) (hq' : q ≤ 1) :
    min p (1-p) ≤ p*(1-q)+(1-p)*q := by
  rcases le_total p (1-p) with h|h
  · rw [min_eq_left h]
    nlinarith
  · rw [min_eq_right h]
    nlinarith

/-- A heavy conditional report on a likely transcript can overlap
only a small amount of target mass. -/
theorem trim {a b x y r t : ℝ}
    (ha : 0 ≤ a) (hy : 0 ≤ y)
    (wire : x ≤ a) (report : y ≤ b)
    (scale : x*y = r) (atom : a*b ≤ t) : r ≤ t := by
  rw [← scale]
  exact (mul_le_mul wire report hy ha).trans atom

/-- Two sparse one-sided changes and the two-sided residual. -/
theorem expand (x y z w : ℝ) :
    x = w + (y-w) + (z-w) + (x-y-z+w) := by ring

/-- A replica pair shares a short description. The mean squared
magnitude identity when the comparison value is real. -/
theorem replica (x y a : ℝ) :
    (x-a)^2+y^2 = x^2+y^2 - 2*a*x + a^2 := by ring

#print axioms parity
#print axioms trim
#print axioms expand
#print axioms replica
end PairVariance
