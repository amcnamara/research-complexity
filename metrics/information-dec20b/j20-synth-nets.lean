import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DoublingNet

/-- Error after the second old-net approximation, coordinatewise. -/
theorem residual (x u v : ℝ) :
    x - 2*(u+v/8) = (8*(x/2-u)-v)/4 := by ring

/-- On the common denominator of a level, a single integer factor is enough. -/
theorem grid (u v : ℝ) :
    32/33*(2*(u+v/8)) = (64*u+8*v)/33 ∧
    128/133*(2*(u+v/8)) = (256*u+32*v)/133 := by
  constructor <;> ring

/-- Approximate membership keeps the required candidate and shrinking
an accepted candidate puts it in the true unit ball. -/
theorem filter (t s : ℝ) (e : |t-s| ≤ 1/256) :
    (t ≤ 1+1/32 → s ≤ 1+9/256) ∧
    (s ≤ 1+9/256 → 128/133*t ≤ 1 ∧ t-128/133*t ≤ 10/256) := by
  obtain ⟨h, k⟩ := abs_le.mp e
  constructor
  · intro; linarith
  · intro; constructor <;> linarith

/-- True distance from a retained center, or true packing distance. -/
theorem pack (t s : ℝ) (e : |t-s| ≤ 1/256) :
    (s ≤ 13/256 → 1/32+10/256+t ≤ 1/8) ∧
    (13/256 < s → 12/256 < t) := by
  obtain ⟨h, k⟩ := abs_le.mp e
  constructor <;> intro <;> linarith

#print axioms residual
#print axioms grid
#print axioms filter
#print axioms pack
end DoublingNet
