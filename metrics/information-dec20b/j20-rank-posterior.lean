import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ResidualRegression

theorem improve (c d k : ℝ) (h : k ≤ 1) :
    c - d*d + k*(d/2)^2 + (d/2)^2 ≤ c - d^2/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg d)]

theorem decompose (b d g p z : ℝ) :
    b*g-z = d*(g-p)+(b-d)*g+(d*p-z) := by ring

theorem comparison (a b c : ℝ) (h : b ≤ 2*a) (hc : 0 ≤ c) :
    b*c ≤ 2*(a*c) := by
  nlinarith [mul_le_mul_of_nonneg_right h hc]

theorem refine (p q d : ℝ) (a : q-p ≤ d) :
    p+q ≤ d + 2*p := by linarith

theorem total (c e r terminal extra : ℝ) (h : terminal ≤ c)
    (hi : r ≤ c) (hr : extra ≤ 2*(r+e)) :
    (terminal+extra)/2 ≤ 3*c/2+e := by linarith

#print axioms improve
#print axioms decompose
#print axioms comparison
#print axioms refine
#print axioms total
end ResidualRegression
