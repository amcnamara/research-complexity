import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CanonicalSlice

/-- The offset on a complemented block is returned on an edge between copies. -/
theorem offset (q L s t : ℝ) :
    2 * ((L-q)*s*t - L*s*t) = -2*q*s*t := by ring

theorem row (q L : ℝ) : q + (L-q) - L = 0 := by ring

/-- Aggregate the entries of a zero-row-sum perturbation in the
three intersection classes relative to a fixed pair. -/
theorem pairChange (p2 p3 p4 edge left right away : ℝ)
    (hl : edge + left = 0) (hr : edge + right = 0)
    (ht : edge + left + right + away = 0) :
    p2*edge + p3*(left+right) + p4*away = (p2 - 2*p3 + p4)*edge := by
  have l : left = -edge := by linarith
  have r : right = -edge := by linarith
  have a : away = edge := by linarith
  rw [l, r, a]
  ring

theorem finiteRatio (n u : ℝ) :
    (n-2)*(n-3) - 2*(u-2)*(n-3) + (u-2)*(u-3) = (n-u)*(n-u-1) := by ring

#print axioms offset
#print axioms row
#print axioms pairChange
#print axioms finiteRatio
end CanonicalSlice
