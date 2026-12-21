import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace VertexReadout

/-- The normalized classical and mixed-sector scores are strictly below one. -/
theorem hybrid (classical pure mixed : ℝ)
    (h1 : classical ≤ 2) (h2 : 2 < pure)
    (h3 : mixed < pure) : max classical mixed < pure := by
  exact max_lt (lt_of_le_of_lt h1 h2) h3

/-- Comparing signed expectations even when the two powers do not commute. -/
theorem difference (a b secondA secondB : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ua : a ≤ secondA) (ub : b ≤ secondB) :
    -secondB ≤ a-b ∧ a-b ≤ secondA := by
  constructor <;> linarith

/-- A binary two-setting parent from symmetric noisy Pauli effects. -/
theorem parent (w x z : ℝ) :
    (w+x+z)/4 + (w+x-z)/4 = (w+x)/2 := by ring

/-- Error bound after local code projection. -/
theorem projected (e s : ℝ) (he : e ≤ 1/64) (hs : s^2 ≤ 1/64) :
    e + s < 1/2 := by
  nlinarith only [he, hs, sq_nonneg (s - 1/8)]

#print axioms hybrid
#print axioms difference
#print axioms parent
#print axioms projected
end VertexReadout
