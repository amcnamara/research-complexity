import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DotProfile

/-- The first-order term rotates in only one plane after cancellation. -/
theorem axes (t v w : ℝ) :
    (t/4*v + t/2*v + t/4*v, t/4*w + t/2*(-w) + t/4*w) =
    (t*v, 0) := by
  apply Prod.ext <;> dsimp <;> ring

/-- The algebraic cancellation in a triple jump of a symmetric splitting. -/
theorem jump (m : ℕ) (r a b : ℝ) (hr : r^(2*m+1) = 2)
    (ha : (2-r)*a = 1) (hb : b = 1-2*a) :
    2*a + b = 1 ∧ 2*a^(2*m+1) + b^(2*m+1) = 0 := by
  constructor
  · linarith
  have h : b = -(r*a) := by linarith
  rw [h, pow_succ (-(r*a)), pow_mul, neg_sq, ← pow_mul,
    mul_neg, ← pow_succ, mul_pow, hr]
  ring

/-- Order versus the precision of the labels.
    2^b * alpha^23 ≤ 2^(23 - 7*b/200) at the given integer rounding. -/
theorem bound (a b : ℝ) (ha : 9*b/200-1 ≤ a) :
    b-23*a ≤ 23-7*b/200 := by
  linarith

theorem budget : 32*9*3^10 = (17006112 : ℕ) ∧
    32*9*3^10 + 1 ≤ (20000001 : ℕ) := by
  norm_num

#print axioms axes
#print axioms jump
#print axioms bound
#print axioms budget
end DotProfile
