import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PowerPublicBudget

/-- Pointwise increment bound before Jensen in the source letter. -/
theorem increment (x y : ℝ) (h : 0 ≤ x) (h' : x ≤ y) :
    (y-x)^2 ≤ y^2-x^2 := by nlinarith

/-- Once averaged over indices, each row/column sum costs b times
the whole-table mean. -/
theorem table (b left right cap : ℝ) (hb : 0 ≤ b)
    (hx : left ≤ 2*cap) (hy : right ≤ 2*cap) :
    b*left+b*right ≤ 4*b*cap := by nlinarith

/-- Constant in the midpoint test before rounding the seed distribution. -/
theorem margin (risk err t : ℝ) (hr : risk*t ≤ 1/8192)
    (he : err ≤ 256*(risk*t)) : err + 1/32 + 1/16 < 1/4 := by linarith

#print axioms increment
#print axioms table
#print axioms margin

end PowerPublicBudget
