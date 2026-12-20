import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace WindowAudit

/-- h is the running minimum of path costs. An interval load is its increment. -/
theorem load (h : ℕ → ℝ) (left width : ℕ) :
    (∑ j ∈ Finset.range width, (h (left+j+1) - h (left+j))) =
      h (left+width) - h left := by
  induction width with
  | zero => simp
  | succ w ih =>
    rw [Finset.sum_range_succ, ih, ← Nat.add_assoc]
    ring

/-- The active starts crossing a cut lie in one interval.
f is the cost of arriving at the cut, alpha is its allowance. -/
theorem cap (h : ℕ → ℝ) (left width : ℕ) (f alpha : ℝ)
    (step : f = alpha + h left) (inside : h (left+width) ≤ f) :
    (∑ j ∈ Finset.range width, (h (left+j+1) - h (left+j))) ≤ alpha := by
  rw [load]
  linarith

#print axioms WindowAudit.load
#print axioms WindowAudit.cap
end WindowAudit
