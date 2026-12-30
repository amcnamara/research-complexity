import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith

namespace Availability

/-- A must consume one of the two complementary rows whenever it is free.
   The other two rows have one fallback apiece. -/
theorem read (x y a d b c : ℤ)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (ha : 0 ≤ a) (hd : 0 ≤ d) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (ra : a + d = x) (rb : a + b = y) (rc : d + c = 1-y) :
    a = x*y ∧ d = x-x*y ∧ b = y-x*y ∧ c = 1-x-y+x*y := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    norm_num <;> omega

/-- Among the legal choices at most one inactive port exits to its own label.
    A further own exit costs a forbidden row. -/
theorem idle (x flags bad : ℤ) (hx : x = 0 ∨ x = 1)
    (cost : 0 ≤ bad) (h : flags ≤ 1+bad) :
    x + bad ≤ 3*bad + 3*x - 2*x*flags := by
  rcases hx with rfl | rfl <;> linarith

/-- This loss estimate fails on two legal own fallbacks. -/
theorem collision : (3:ℤ) - 2*2 < 0 := by decide

#print axioms read
#print axioms idle
#print axioms collision
end Availability
