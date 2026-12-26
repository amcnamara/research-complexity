import Std

namespace Boundary

/-- Boundaries p and q of a block of old ranks.  The odd comparison
    uses the same positive default T for every merged pair. -/
def oddCut (p q z : Nat) (T : Prop) : Prop :=
  2*q ≤ z+1 ∨ (2*p+1 ≤ z ∧ T)

theorem nest (p q z : Nat) (hp : p < q) (T : Prop) :
    (2*q ≤ z → oddCut p q z T) ∧ (oddCut p q z T → 2*p ≤ z) := by
  unfold oddCut
  constructor
  · intro h
    exact Or.inl (by omega)
  · rintro (h | ⟨h, _⟩) <;> omega

theorem endpoints (p q : Nat) (hp : p < q) (T : Prop) :
    ¬ oddCut p q (2*p) T ∧ oddCut p q (2*q-1) T := by
  unfold oddCut
  constructor
  · rintro (h | ⟨h, _⟩) <;> omega
  · exact Or.inl (by omega)

theorem interior (p q z : Nat) (hl : 2*p < z) (hr : z+1 < 2*q) (T : Prop) :
    oddCut p q z T ↔ T := by
  unfold oddCut
  constructor
  · rintro (h | ⟨_, h⟩)
    · omega
    · exact h
  · exact fun h => Or.inr ⟨hl, h⟩

/-- The separate positive counters of even and odd cuts. -/
theorem cell (u y l w e : Nat) (yes : Prop)
    (low : l ≤ u) (high : u < l+w)
    (pos : yes → e+w ≤ y) (neg : ¬yes → y ≤ e) :
    (l+w ≤ u ∨ (l ≤ u ∧ l+w+e ≤ u+y)) ↔ yes := by
  constructor
  · intro pass
    apply Classical.byContradiction
    intro hn
    have := neg hn
    omega
  · intro hp
    have := pos hp
    omega

#print axioms nest
#print axioms endpoints
#print axioms interior
#print axioms cell
end Boundary
