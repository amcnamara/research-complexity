import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace GroupReview

/-- The truncated gate contrast controls a genuine event.
a is its probability, b the retained probability of the other sign. -/
theorem event (a b : ℝ) (mass : a+b ≤ 1) (contrast : a-b ≤ 1/2) :
    a ≤ 3/4 := by linarith

/-- The two-coordinate Cauchy inequality, useful first at the gate
and then over the exceptional and common prefixes. -/
theorem overlap (u v x y : ℝ) (h : x^2+y^2=1) :
    (u*x+v*y)^2 ≤ u^2+v^2 := by
  linarith only [congrArg (fun r : ℝ => (u^2+v^2)*r) h, sq_nonneg (u*y-v*x)]

/-- An event gap of 1/8 gives conditional squared affinity at most
(127/128)^2, then optimization over gate and prefix masses. -/
theorem block (d h a : ℝ) (hd : 0 ≤ d) (hh : h ≤ 1/2)
    (cert : a^2 ≤ h+(1-h)*(1-d+d*(127/128)^2)) :
    a^2 ≤ 1-d/256 := by
  linarith only [cert,hd,mul_le_mul_of_nonneg_left hh hd]

#print axioms event
#print axioms overlap
#print axioms block
end GroupReview
