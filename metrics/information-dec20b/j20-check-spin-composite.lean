import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CompositeReview

/-- Finite identity underlying predictable variation, summed over unordered pairs. -/
theorem addContribution (x a q : ℝ) :
    (x+a)^2 + 2*q = x^2 + a^2 + 2*(q+x*a) := by ring

theorem clipSquare (x y : ℝ) (h : |y| ≤ |x|) : y^2 ≤ x^2 := by
  nlinarith [abs_nonneg y, sq_abs x, sq_abs y]

/-- A two-point averaging bound for the stopped density. -/
theorem opposite (u v a k : ℝ)
    (hp : u ≤ 1+2*a+k*a^2) (hn : v ≤ 1-2*a+k*a^2) :
    (u+v)/2 ≤ 1+k*a^2 := by linarith

/-- Unnormalized Gram eigenvalue after removing the constant column and appending b copies. -/
theorem smallMode (s b : ℝ) :
    (s*(s-1)+b)+(s-1)*(b-s)=s*b := by ring

/-- Triple-chaos diagonal subtraction. -/
theorem trace (x : ℝ) :
    (x^3-3*x)^2 = x^6-6*x^4+9*x^2 := by ring

#print axioms addContribution
#print axioms clipSquare
#print axioms opposite
#print axioms smallMode
#print axioms trace
end CompositeReview
