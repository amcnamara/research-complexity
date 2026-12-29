import Mathlib.Data.Nat.Basic

namespace DependentClipping

/-- Omit a data bit at a known count to recover the opposite sign. -/
theorem otherBits (a b : ℕ) : a ≥ a + b ↔ b = 0 := by
  omega

/-- At a selected joint score, positive lower guards are equalities. -/
theorem split (row data i j : ℕ) (hr : i ≤ row) (hd : j ≤ data)
    (hs : row + data = i + j) : row = i ∧ data = j := by
  omega

/-- A controller can change the incidence count. Padding the unused slots
still contributes exactly the chosen capacity. -/
theorem reserve (capacity used bit : ℕ) (h : used ≤ capacity) :
    used * bit + (capacity - used) * bit = capacity * bit := by
  rw [← Nat.add_mul, Nat.add_sub_of_le h]

theorem splice (lo hi active hit : Bool) :
    (lo || (hi && (active && hit))) =
      (if lo then true else if hi && active then hit else false) := by
  cases lo <;> cases hi <;> cases active <;> cases hit <;> rfl

#print axioms otherBits
#print axioms split
#print axioms reserve
#print axioms splice
end DependentClipping
