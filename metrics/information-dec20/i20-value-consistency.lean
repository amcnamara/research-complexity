import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ValueConsistency

/-- With u the empirical zero-row success and v the one-row frequency
of ones, the two pair tests force a gap between the rows. -/
theorem empirical (u v : ℝ) (l : 0 ≤ u) (r : u ≤ 1) :
    2*(7/216)*(u*v + u^2/3 - 3/8) - (7/216)^2 ≤ (v-(1-u))^2 := by
  nlinarith only [sq_nonneg (v-(1-u)-(7/216)*u),
    sq_nonneg (u-3/4), mul_nonneg (sub_nonneg.mpr r) (show 0 ≤ 1+u by linarith)]

/-- Here a,b denote means of u*v and u² and d is the mean squared gap. -/
theorem separation (a b d : ℝ) (h₁ : 2/9 ≤ a) (h₂ : 5/9 ≤ b)
    (h₃ : 2*(7/216)*(a+b/3-3/8)-(7/216)^2 ≤ d) :
    1/2000 < d/2 := by
  linarith

/-- The three disjoint tests pin down the center, without symmetry. -/
theorem unique (a b c d : ℝ) (row : a+b+c+d=1) (hd : 0 ≤ d)
    (h₁ : 5/9 ≤ a) (h₂ : 2/9 ≤ b) (h₃ : 2/9 ≤ c) :
    a=5/9 ∧ b=2/9 ∧ c=2/9 ∧ d=0 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

#print axioms empirical
#print axioms separation
#print axioms unique
end ValueConsistency
