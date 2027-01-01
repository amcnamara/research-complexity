import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureCycle

/-- The removed pair of omissions splits between one tight slot and the exception. -/
theorem split_omissions (tail head : ℤ) :
    (1 - tail) + (1 - head) = (1 - (tail + head)) + 1 := by ring

/-- Only occurrence off the pin is measured, including zero mass. -/
theorem off_pin (p a b : ℝ) :
    (p * a + b) - b = p * a := by ring

/-- One unit of mismatch absorbs each signed term in its own slot. -/
theorem slot (a z c : ℝ) (ha : a = 0 ∨ a = 1) (hz : z = 0 ∨ z = 1)
    (lo : -1 ≤ c) (hi : c ≤ 1) : 0 ≤ (a - z)^2 + (a - z)*c := by
  rcases ha with rfl | rfl <;> rcases hz with rfl | rfl <;> linarith

theorem paired (a b z w c : ℝ) :
    (a-z)^2 + (a-z)*b*c + ((b-w)^2 + z*(b-w)*c) =
    (a-z)^2 + (b-w)^2 + (a*b-z*w)*c := by ring

theorem truncated (small large total power base : ℝ)
    (h : small + large = total)
    (bound : large * power ≤ total * base) :
    total * (power - base) ≤ small * power := by
  rw [← h] at bound ⊢
  nlinarith

#print axioms split_omissions
#print axioms off_pin
#print axioms slot
#print axioms paired
#print axioms truncated
end MixtureCycle
