import Std

namespace Repair

/-- One realisation after clearing probability denominators.
    a and b are left and right tolerance arrays. -/
theorem glue (h a b : Nat → Nat) (k U V : Nat) (Q : Nat → Prop)
    (complete : V ≤ U + a k) (sound : U ≤ V + b k)
    (slice : Q k ↔ h k ≤ V)
    (level : ∀ w, w < k → h k + b k + a w ≤ h w) :
    (∃ w, w ≤ k ∧ h w ≤ U + a w ∧ Q w) ↔ h k ≤ V := by
  constructor
  · rintro ⟨w, hw, hu, hq⟩
    rcases Nat.lt_or_eq_of_le hw with lt | rfl
    · have := level w lt
      omega
    · exact slice.mp hq
  · intro hv
    exact ⟨k, Nat.le_refl k, by omega, slice.mpr hv⟩

def up (y : Bool) (j : Nat) : Nat :=
  if j%2 = y.toNat then j else j+1

theorem ordered (y : Bool) {i j : Nat} (h : i ≤ j) : up y i ≤ up y j := by
  unfold up
  split <;> split <;> omega

theorem pair (y : Bool) (j : Nat) :
    up y j % 2 = y.toNat ∧ j ≤ up y j ∧ up y j ≤ j+1 := by
  cases y <;> simp [up] <;> split <;> omega

/-- A tail at i+1 can gain only mass from the bad atom at i. -/
theorem tail (y : Bool) (i j : Nat) :
    i+1 ≤ up y j ↔ i+1 ≤ j ∨ (j = i ∧ i%2 ≠ y.toNat) := by
  unfold up
  split <;> omega

/-- The only source of overflow. -/
theorem overflow (K : Nat) (y : Bool) (j : Nat) (hj : j < 2*K) :
    2*K ≤ up y j ↔ j+1 = 2*K ∧ y = false := by
  cases y <;> simp [up] <;> split <;> omega

/-- Boundaries for the repair which retains the sampled even cuts. -/
theorem active (y : Bool) (U V a b : Nat)
    (good : y = true → V ≤ U + a)
    (bad : y = false → U ≤ V + b)
    (below : y = true → U ≤ V)
    (above : y = false → V ≤ U) :
    V ≤ U + a ∧ U ≤ V + b := by
  cases y <;> simp at * <;> omega

#print axioms glue
#print axioms ordered
#print axioms pair
#print axioms tail
#print axioms overflow
#print axioms active
end Repair
