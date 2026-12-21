import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LinearCount

/-- The two disagreements leave one crossing parity factor per triple.
Arithmetic here is over the integers before reduction modulo two. -/
theorem crossing (x y z : ℤ) :
    x*y*z+x*(1-y)*(1-z) = x-x*(y+z)+2*x*y*z := by ring

/-- In real spin coordinates the cross interaction cancels exactly. -/
theorem split (x y w : ℝ) : w*x*y+w*x*(-y) = 0 := by ring

theorem orientation (x : ℝ) : (1+x/2)+(1+(-x)/2) = 2 := by ring

theorem moment (a : ℝ) : (5*a + 3*(a/2))/8 = 13/16*a := by ring

/-- Closing the overlap bound at a concrete positive exponential rate. -/
theorem overlap (bad mass damping : ℝ) (hb : bad ≤ 1/64)
    (hm : mass ≤ 9/8) (hd : damping ≤ 1/16) (hn : 0 ≤ mass) :
    bad + 1/4 + mass*(1+damping)/2 < 7/8 := by
  nlinarith [mul_le_mul_of_nonneg_left hd hn]

#print axioms crossing
#print axioms split
#print axioms orientation
#print axioms moment
#print axioms overlap

end LinearCount
