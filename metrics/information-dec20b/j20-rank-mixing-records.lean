import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixingRecords

/-- A lower bound for the squared cone slack after expanding both squares.
    p=β², z=‖Az_in‖², pos is the retained square, t is the signed cross term. -/
theorem cone (u p a z pos t E : ℝ)
    (hz : z ≤ a^2*u^2) (hp : 0 ≤ pos) (ht : -E*u^2 ≤ t)
    (slack : a^2+E ≤ 1-p) :
    0 ≤ (1-p)*u^2-z+pos+t := by
  nlinarith [mul_le_mul_of_nonneg_right slack (sq_nonneg u)]

/-- In the noisy recursion p=1/n. Clear the lower bound on the denominator. -/
theorem filter (l K p : ℝ) (hK : K*(1-l) = 2)
    (small : l*K^2*p ≤ 1) :
    1+l*K ≤ K*(1-l*K*p) := by
  linarith

/-- The three index classes after sorting four cumulative signs. -/
theorem fourth (a b c n : ℝ)
    (distinct : a ≤ n^2) (two : b ≤ 6*n^2) (even : c ≤ 3*n^2) :
    a+b+c ≤ 10*n^2 := by linarith

/-- Truncation transfers the unbounded mean difference to a TV witness. -/
theorem clip (x y u v g : ℝ)
    (gap : g ≤ x-y) (tail : x-u ≤ g/2) (cut : v ≤ y) :
    g/2 ≤ u-v := by linarith

/-- The change in a single product after replacing its first factor. -/
theorem telescoping (a b x y : ℝ) :
    a*x-b*y = (a-b)*x+b*(x-y) := by ring

#print axioms cone
#print axioms filter
#print axioms fourth
#print axioms clip
#print axioms telescoping
end MixingRecords
