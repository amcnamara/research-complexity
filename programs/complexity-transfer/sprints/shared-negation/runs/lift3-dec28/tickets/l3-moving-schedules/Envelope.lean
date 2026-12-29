import Mathlib.Data.Set.Basic

namespace Envelope

/-- A nonempty list inside one equivalence class recovers the
entire class by taking all classes that it meets. -/
theorem recover {α : Type} (r : α → α → Prop) (eqv : Equivalence r)
    (p : α) (s : Set α) (has : s.Nonempty)
    (sub : ∀ a ∈ s, r a p) (b : α) :
    (∃ a ∈ s, r a b) ↔ r b p := by
  constructor
  · rintro ⟨a,ha,h⟩
    exact eqv.trans (eqv.symm h) (sub a ha)
  · intro h
    obtain ⟨a,ha⟩ := has
    exact ⟨a,ha,eqv.trans (sub a ha) (eqv.symm h)⟩

theorem unchanged {α : Type} (r : α → α → Prop) (eqv : Equivalence r)
    (x y : α) (same : r x y) : ∀ z, r z x ↔ r z y := by
  intro z
  exact ⟨fun h => eqv.trans h same, fun h => eqv.trans h (eqv.symm same)⟩

#print axioms recover
#print axioms unchanged
end Envelope
