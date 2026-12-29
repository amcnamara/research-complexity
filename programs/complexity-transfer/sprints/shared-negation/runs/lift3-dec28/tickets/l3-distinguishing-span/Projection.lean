import Mathlib.Data.Nat.Basic
import Mathlib.Algebra.Group.Basic

namespace DistinguishingSpan

theorem pick {a x y u j : ℕ} (child : x+y+u = a)
    (hit : a ≤ x+(u+j)) (present : j ≤ y) :
    j = y ∧ x+(u+j) = a := by
  omega

theorem unique {r k u v : ℕ}
    (lo : u ≤ r) (hi : r ≤ u+k) (lo' : v ≤ r) (hi' : r ≤ v+k)
    (same : u % (k+1) = v % (k+1)) : u = v := by
  have hu := Nat.mod_add_div u (k+1)
  have hv := Nat.mod_add_div v (k+1)
  rcases lt_trichotomy (u/(k+1)) (v/(k+1)) with h|h|h
  · have h' := Nat.mul_le_mul_left (k+1) h
    change (k+1) * (u / (k+1) + 1) ≤ _ at h'
    rw [Nat.mul_add, Nat.mul_one] at h'
    omega
  · rw [h] at hu
    omega
  · have h' := Nat.mul_le_mul_left (k+1) h
    change (k+1) * (v / (k+1) + 1) ≤ _ at h'
    rw [Nat.mul_add, Nat.mul_one] at h'
    omega

/-- The terminal identity for deleting one distinguishing bit. -/
theorem deletion {x y a : ℕ} (_hx : x ≤ 1) (hy : y ≤ 1)
    (row : x ≤ a) :
    (a ≤ a-x ↔ x = 0) ∧ (a < a+1-y ↔ y = 0) := by
  omega

/-- Composition of two projections onto the quotient spaces.
The functions on V are the two elimination maps. -/
theorem merge {V : Type} [AddCommGroup V]
    (u₁ u₂ : V → V) (zero : u₂ 0 = 0)
    (x y : V) (a : x+u₁ x = 0)
    (b : y+u₁ y+u₂ (y+u₁ y) = 0) :
    (x + u₁ x + u₂ (x + u₁ x) = 0) ∧ (y + u₁ y + u₂ (y + u₁ y) = 0) := by
  rw [a,zero,add_zero]
  exact ⟨rfl,b⟩

#print axioms pick
#print axioms unique
#print axioms deletion
#print axioms merge

end DistinguishingSpan
