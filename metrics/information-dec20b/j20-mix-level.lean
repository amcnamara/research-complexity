import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LevelMask

/-- Crossed edge for 0/1 spins, with a an agreeing coordinate. -/
theorem split (a d w : ℝ) :
    w*a*d + w*a*(1-d) = w*a ∧ w*a*d - w*a*(1-d) = w*a*(2*d-1) := by
  constructor <;> ring

/-- Sum of squared moduli after applying the transposed, normalized phase matrix.
    Input a+ib, x+iy. The two phases are c±is. -/
theorem contraction (a b x y c s : ℝ) (unit : c^2+s^2=1) :
    ((a+c*x-s*y)^2 + (b+c*y+s*x)^2 + (a+c*x+s*y)^2 + (b+c*y-s*x)^2) / 4
    ≤ ((1+|c|)/2) * (a^2+b^2+x^2+y^2) := by
  rcases le_total 0 c with h|h
  · rw [abs_of_nonneg h]
    nlinarith only [congrArg (fun t : ℝ => t * (x^2+y^2)) unit,
      mul_nonneg h (sq_nonneg (a-x)), mul_nonneg h (sq_nonneg (b-y))]
  · rw [abs_of_nonpos h]
    nlinarith only [congrArg (fun t : ℝ => t * (x^2+y^2)) unit,
      mul_nonpos_of_nonpos_of_nonneg h (sq_nonneg (a+x)),
      mul_nonpos_of_nonpos_of_nonneg h (sq_nonneg (b+y))]

#print axioms split
#print axioms contraction
end LevelMask
