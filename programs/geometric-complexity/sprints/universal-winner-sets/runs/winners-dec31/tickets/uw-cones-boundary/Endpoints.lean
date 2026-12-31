import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace BoundaryEndpoints

/-- A tie on either of the two reading segments is allowed.
Even selecting both at weak signs is impossible on the guard face. -/
theorem excluded (a x y s : ℝ) (margin : 0 < s)
    (guard : 0 ≤ a - x - y - s) (hx : 0 ≤ 2*x-a) (hy : 0 ≤ 2*y-a) :
    False := by linarith

def level (selected : Bool) : ℝ := if selected then 5 else 1

theorem strictSigns (i : Bool) :
    (i = true → 0 < 2*level i-8) ∧ (i = false → 2*level i-8 < 0) := by
  cases i <;> norm_num [level]

theorem strictGuard (i j : Bool) (ok : ¬ (i = true ∧ j = true)) :
    0 < 8 - level i - level j - 1 := by
  cases i <;> cases j <;> norm_num [level] at *

/-- Pair losses are independently prescribable while keeping every
nonconstant raw coefficient of the price strictly negative. -/
theorem prescribe (p ε : ℝ) (hm : 2*ε < p) :
    2*ε-p < 0 ∧ -(-ε - ε + (2*ε-p)) = p := by
  constructor <;> linarith

/-- Pointwise sandwich for a slack in the scaled selected hull.
h is its actual support, t the limiting one. Both endpoints may move. -/
theorem sandwich (a b h t err : ℝ)
    (near : -err ≤ a - b ∧ a - b ≤ err)
    (nearSupport : -err ≤ h - t ∧ h - t ≤ err) :
    -2*err ≤ (h-a) - (t-b) ∧ (h-a) - (t-b) ≤ 2*err := by
  constructor <;> linarith [near.1,near.2,nearSupport.1,nearSupport.2]

#print axioms excluded
#print axioms strictSigns
#print axioms strictGuard
#print axioms prescribe
#print axioms sandwich
end BoundaryEndpoints
