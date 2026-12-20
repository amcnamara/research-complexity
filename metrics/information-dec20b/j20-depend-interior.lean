import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace InteriorTypes

/-- Conditional mask independence kills the third log difference on a face. -/
theorem mask (a b c d e f g h : ℝ)
    (hr : (a+d)+(f+g) = (b+c)+(e+h)) :
    h-g-f+e-d+c+b-a = 0 := by linarith

/-- Both coordinates use the same toggle pair, preserving cross covariance. -/
theorem reflection (x y x' y' : ℝ) :
    (x-y)*(x'-y')/4 =
    (x*x'+y*y')/2 - ((x+y)/2)*((x'+y')/2) := by ring

/-- Simultaneous moves charged to two endpoints use the same reservoir. -/
theorem reservoir (x y outflow inflow : ℤ)
    (cap : outflow ≤ x) (move : y-x = inflow-outflow) :
    0 ≤ x-outflow ∧ x-outflow = y-inflow := by
  constructor <;> linarith

/-- Every pair in a signed exchange takes the old or the new contribution
according to equality of its two toggle bits. -/
theorem toggle (a b c d : ℝ) (u v : Bool) :
    (if u then (if v then a else b) else (if v then c else d)) +
    (if u then (if v then d else c) else (if v then b else a)) =
    (if u = v then a+d else b+c) := by
  cases u <;> cases v <;> simp [add_comm]

#print axioms mask
#print axioms reflection
#print axioms reservoir
#print axioms toggle
end InteriorTypes
