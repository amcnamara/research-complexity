import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UnboundedDraw

theorem squareStep (x a : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1/100) :
    (a+x)^2 - (a^2+2*x*a) ≤ x/100 := by nlinarith

theorem positivePolynomial (a e b : ℝ)
    (quad : a*(a-1/100) ≤ 2*e)
    (mix : 1+(11/20)*a+e ≤ b) :
    (1+a+e)/2 ≤ (13/20)*b := by
  nlinarith [sq_nonneg (a-1)]

theorem compare (p q v w : ℝ)
    (low : 0 ≤ q)
    (target : p ≤ (13/20)*q)
    (plus : v ≤ (1011/1000)*p)
    (minus : (99/100)*q ≤ w) :
    v ≤ (2/3)*w := by
  linarith

theorem normalization (g h l t : ℝ)
    (s : g = h-3/2*t*l) : g-h = -3/2*t*l := by linarith

theorem legal (u s : ℝ)
    (lo : 54/100 ≤ u) (hi : u ≤ 56/100)
    (l : 0 ≤ s) (h : s ≤ 10) :
    4/25 ≤ 1+3/2*(s-u) ∧ 1+3/2*(s-u) ≤ 16 := by
  constructor <;> linarith

theorem gap (q z : ℝ)
    (h : 83/100 ≤ q) (k : z ≤ 2/3+1/100) :
    1/8 < q-z := by linarith

#print axioms squareStep
#print axioms positivePolynomial
#print axioms compare
#print axioms normalization
#print axioms legal
#print axioms gap

end UnboundedDraw
