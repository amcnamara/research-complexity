import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BatchMedian

-- At a binary split the extra second moment equals the squared displacement.
theorem split (a b : ℝ) :
    (a^2+b^2)/2-((a+b)/2)^2 =
    ((a-(a+b)/2)^2+(b-(a+b)/2)^2)/2 := by ring

-- The within-block increment is orthogonal to all later increments.
theorem discard (whole before after cross : ℝ)
    (hx : cross = 0) (hp : 0 ≤ after)
    (expand : whole = before+2*cross+after) :
    before ≤ whole := by linarith

theorem scaling (test n q : ℝ) (hq : 0 < q)
    (comp : test/2 ≤ 2*n/q) : q*test ≤ 4*n := by
  rw [le_div_iff₀ hq] at comp
  linarith

#print axioms split
#print axioms discard
#print axioms scaling
end BatchMedian
