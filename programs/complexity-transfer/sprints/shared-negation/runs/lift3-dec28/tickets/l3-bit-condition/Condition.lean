import Mathlib.Algebra.Group.Hom.Basic

namespace BitCondition

variable {X Y V : Type*} [AddCommGroup X] [AddCommGroup Y] [AddCommGroup V]

/-- A branch killing the only possible nonzero difference gives the same
    normalized vector on the whole fiber. -/
theorem constantOnFiber (D : X →+ Y) (N : X →+ V) (z : X)
    (small : ∀ w, D w = 0 → w = 0 ∨ w = z) (kills : N z = 0)
    {x y : X} (h : D x = D y) : N x = N y := by
  have hd : D (x-y) = 0 := by rw [map_sub, h, sub_self]
  have hn : N (x-y) = 0 := by
    rcases small _ hd with h0 | hz
    · rw [h0, map_zero]
    · rw [hz, kills]
  rwa [map_sub, sub_eq_zero] at hn

/-- Restoring either bit in a separating branch yields a real pair.
    The bit itself and the long output label can subsequently be checked. -/
theorem restore (D : X →+ Y) (F : X →+ V) (b : X → Bool)
    (two : ∀ v : V, v + v = 0) (z x : X) (hz : D z = 0) (c : Bool) :
    ∃ w, D w = D x ∧
      F w = (F x + (if b x then F z else 0)) + (if c then F z else 0) := by
  cases h : b x <;> cases c
  · exact ⟨x, rfl, by simp⟩
  · exact ⟨x+z, by simp [hz], by simp⟩
  · exact ⟨x+z, by simp [hz], by simp⟩
  · exact ⟨x, rfl, by simp [add_assoc, two]⟩

/-- Even a deficient branch can realize the desired vector when complete.
    The extra term is an actual normalized zero-fiber record. -/
theorem offset (D : X →+ Y) (N : X →+ V) {target lift : X}
    (h : D target = D lift) :
    ∃ k, D k = 0 ∧ N lift + N k = N target := by
  exact ⟨target-lift, by rw [map_sub, h, sub_self],
    by rw [map_sub, add_comm, sub_add_cancel]⟩

#print axioms constantOnFiber
#print axioms restore
#print axioms offset
end BitCondition
