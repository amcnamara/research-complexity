import Mathlib.Tactic.Linarith

namespace RankGrid

variable {V C : Type*} [Preorder V]
variable (level : V → ℕ) (cell : V → C)
variable (count : C → ℕ) (a : ℕ)

def value (v : V) := (a+1) * level v + count (cell v)

/-- Counts on incorrect cells may be arbitrary within the digit range. -/
theorem dominated (z v : V) (le : v ≤ z)
    (up : Monotone level)
    (same : ∀ x y, x ≤ y → level x = level y → cell x = cell y)
    (bound : ∀ i, count i ≤ a) :
    value level cell count a v ≤ value level cell count a z := by
  unfold value
  rcases (up le).eq_or_lt with h | h
  · rw [same v z le h, h]
  · have t := Nat.mul_le_mul_left (a+1) (show level v + 1 ≤ level z from h)
    rw [Nat.mul_add, Nat.mul_one] at t
    have d := bound (cell v)
    omega

theorem threshold (z : V) (t : ℕ)
    (up : Monotone level)
    (same : ∀ x y, x ≤ y → level x = level y → cell x = cell y)
    (bound : ∀ i, count i ≤ a) :
    (∃ v, v ≤ z ∧ t ≤ value level cell count a v) ↔
      t ≤ value level cell count a z := by
  constructor
  · rintro ⟨v, le, ok⟩
    exact ok.trans (dominated level cell count a z v le up same bound)
  · exact fun h => ⟨z, le_rfl, h⟩

theorem recover (z : V) (label : C)
    (same : ∀ x y, x ≤ y → level x = level y → cell x = cell y) :
    (∃ v, v ≤ z ∧ level v = level z ∧ cell v = label) ↔ cell z = label := by
  constructor
  · rintro ⟨v, le, eq, h⟩
    exact (same v z le eq).symm.trans h
  · exact fun h => ⟨z, le_rfl, rfl, h⟩

#print axioms dominated
#print axioms threshold
#print axioms recover

end RankGrid
