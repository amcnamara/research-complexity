import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith

namespace Paired

/-- Aggregate terms on a retired label are covered even if every
    grouped port takes the exit to its own label. -/
theorem inactive (k x z : ℤ) (cover : z ≤ k*x) :
    x ≤ (2*k+1)*x - 2*z := by
  linarith

/-- If a primary constraint fails, even a secondary reward at the
    full switch budget cannot reach a zero deficit. -/
theorem priority (q gap reward : ℤ) (hq : 0 ≤ q) (fail : 1 ≤ gap)
    (bound : reward ≤ q) : 1 ≤ (q+1)*gap - reward := by
  nlinarith

/-- The two external rows have at most one completion at the top value.
    Include both flags in the conclusion, including a zero pair price. -/
theorem toggle (x y e t a b : ℤ)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) (he : e = 0 ∨ e = 1)
    (ht : t = 0 ∨ t = 1) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (rowA : t + a = x) (rowB : t + b = y) :
    let v := if e = 1 then t-x*y else -t
    v ≤ 0 ∧ (v = 0 ↔ t = e*x*y ∧ a = x-e*x*y ∧ b = y-e*x*y) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases he with rfl | rfl <;> rcases ht with rfl | rfl <;>
    norm_num at * <;> omega

#print axioms inactive
#print axioms priority
#print axioms toggle
end Paired
