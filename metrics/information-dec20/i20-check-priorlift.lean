import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace PriorLiftCheck

/-- Consequence of separating a point strictly above a hypograph. The
support inequality in horizontal direction y / r rules out that separator. -/
theorem exclude {T : Type*} (f H y : T → ℝ) (t : T) (c r b : ℝ)
    (positive : 0 < r)
    (below : ∀ x, r * f x + y x ≤ b)
    (above : b < r * (H t - c) + y t)
    (support : ∀ a : ℝ, (∀ x, f x + y x / r ≤ a) → H t + y t / r ≤ a + c) :
    False := by
  have bound : ∀ x, f x + y x / r ≤ b / r := by
    intro x
    field_simp
    rw [div_le_div_iff_of_pos_right positive]
    linarith only [below x]
  have h := support _ bound
  field_simp at h
  rw [div_le_div_iff_of_pos_right positive] at h
  linarith

#print axioms exclude
end PriorLiftCheck
