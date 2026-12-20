import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace InnovationCheck

/-- All variables are conditional L² norms of nonnegative variables,
except t = reciprocal noise exponent. -/
theorem tangent (t F W K d : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 1/100)
    (hf : 0 ≤ F) (hw : 0 ≤ W) (hk : 0 ≤ K)
    (h : K ≤ 2*F+6*W+12*t*K) (hd : d ≤ W+2*t*K) :
    4*d ≤ 8*W+24*t*F := by
  have h1 : K ≤ 3*F+7*W := by
    nlinarith [mul_le_mul_of_nonneg_right ht' hk]
  nlinarith [mul_le_mul_of_nonneg_left h1 ht, mul_le_mul_of_nonneg_right ht' hw]

theorem slots (F r W : ℝ) (hr : 0 ≤ r) (hw : 0 ≤ W)
    (h : F ≤ 8*r*W+24*F/100) : F ≤ 11*r*W := by
  nlinarith [mul_nonneg hr hw]

/-- Each complex linear factor in the density polynomial. -/
theorem factor (a b : ℝ) : (1+a)^2+b^2 = 1+2*a+(a^2+b^2) := by ring

/-- Bound a cubic tail with a common image and small leverage. -/
theorem tail (t r a : ℝ) (ha : t ≤ a) (hr : 0 ≤ r) :
    (t*r)^3 ≤ t^2*a*r^3 := by
  have hs := mul_le_mul_of_nonneg_left ha
    (mul_nonneg (sq_nonneg t) (pow_nonneg hr 3))
  convert hs using 1 <;> ring

end InnovationCheck

#print axioms InnovationCheck.tangent
#print axioms InnovationCheck.slots
#print axioms InnovationCheck.factor
#print axioms InnovationCheck.tail
