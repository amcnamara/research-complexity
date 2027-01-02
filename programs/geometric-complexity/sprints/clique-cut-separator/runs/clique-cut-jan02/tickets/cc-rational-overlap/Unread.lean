import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlapUnread

/-- The alternating change on four edges against the selected-label indicators. -/
theorem cycle (x y f g : ℝ) : x*y - y*f + f*g - g*x = (x-f)*(y-g) := by ring

/-- A change can use just one unsigned side when the common padding bit
    has been placed on the correct side of the change. -/
theorem oneField (p n u : ℝ) :
    ((p+u)-n = (p-n)+u) ∧ ((p-u)-n = (p-n)-u) ∧
    (p-(n+u) = (p-n)-u) ∧ (p-(n-u) = (p-n)+u) := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

/-- In a graph without four-cycles, the average degree is below sqrt(n)+1.
    Here a is the average degree and x the second moment. -/
theorem codegree (n a x t : ℝ) (variance : a^2 ≤ x)
    (paths : x-a ≤ n-1) (root : t^2 = n) (ht : 0 ≤ t) : a < t+1 := by
  by_contra! ha
  nlinarith [mul_nonneg (show 0 ≤ a-(t+1) by linarith) (show 0 ≤ a+t by linarith)]

#print axioms cycle
#print axioms oneField
#print axioms codegree
end OverlapUnread
