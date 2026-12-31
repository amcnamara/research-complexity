import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

namespace UDisjColors

/-- Corrections when at least the first index is fixed. -/
theorem fixedPair (a b c d : ℝ) :
    a * b - c * d = (a - c) * b + c * (b - d) := by
  ring

/-- Two varying labels cost a product correction with just one sign. -/
theorem freePair (x y p q u v : ℝ) :
    4 * (((1 - x) / 2) * ((1 - y) / 2) -
      ((1 - u * p) / 2) * ((1 - v * q) / 2)) =
    -(x - u * p) - (y - v * q) + (x * y - (u * v) * (p * q)) := by
  ring

/-- With a single varying label, the product of fixed signs decodes it. -/
theorem recover (s x y : ℝ) (hs : s * s = 1) (hy : y = s * x) :
    s * y = x := by
  rw [hy, ← mul_assoc, hs, one_mul]

/-- Binomial union bound on a 3r-set, after clearing powers. -/
theorem occupancy : (4 ^ 11 : ℕ) ^ 5 * 2 ^ 6 < (5 ^ 10 : ℕ) ^ 5 := by
  norm_num

/-- Cost after discarding terms o(n^2 log n). -/
theorem margin : 14 * (2 / 8 + 8 / 512 : ℝ) = 119 / 32 ∧
    (119 / 32 : ℝ) < 4 := by
  norm_num

#print axioms fixedPair
#print axioms freePair
#print axioms recover
#print axioms occupancy
#print axioms margin

end UDisjColors
