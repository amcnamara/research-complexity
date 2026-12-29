import Mathlib.Data.Bool.Basic

namespace Boundary

/-- The marked and unmarked contributions of one row.
No relation between the full fiber's index and the chosen index is needed. -/
theorem replace {A B : Type} (on : A → B → Prop) (marked : A → Bool)
    (rest : B → Bool) (charge : Bool) (x : A)
    (cover : ∀ a b, on a b → Bool.xor (marked a) (rest b) = charge)
    (full : ∃ a, ∀ b, on a b) (available : ∃ b, on x b) :
    ∀ b, Bool.xor (marked x) (rest b) = charge := by
  obtain ⟨f, hf⟩ := full
  obtain ⟨y, hy⟩ := available
  intro b
  have same := (cover f b (hf b)).trans (cover f y (hf y)).symm
  have eq : rest b = rest y := by
    cases a : marked f <;> cases u : rest b <;> cases v : rest y <;>
      simp [a, u, v] at same ⊢
  rw [eq]
  exact cover x y hy

/-- One clause for each row in the star, using one shared OR. -/
theorem feasible {Pattern Row : Type} [Nonempty Row] (zero : Pattern)
    (row : Row → Pattern → Prop) (mask : Prop) :
    (∀ i, row i zero ∨ ((∃ a, a ≠ zero ∧ ∀ j, row j a) ∨ mask)) ↔
      mask ∨ (∃ a, ∀ j, row j a) := by
  classical
  constructor
  · intro h
    by_cases m : mask
    · exact .inl m
    right
    by_cases a : ∃ x, x ≠ zero ∧ ∀ i, row i x
    · obtain ⟨x, _, hx⟩ := a
      exact ⟨x, hx⟩
    exact ⟨zero, fun i => (h i).resolve_right (fun alt => a (alt.resolve_right m))⟩
  · rintro (m | ⟨x, hx⟩) i
    · exact .inr (.inr m)
    by_cases e : x = zero
    · subst x
      exact .inl (hx i)
    exact .inr (.inl ⟨x, e, hx⟩)

/-- The promoted input in the three possible states of the two shared bits. -/
theorem route (full live x : Prop) (h : full → live) :
    (full ∨ ((live ∧ ¬full) ∧ x)) ↔ (live ∧ (full ∨ x)) := by
  classical
  constructor
  · rintro (f|⟨⟨l,_⟩,u⟩)
    · exact ⟨h f, .inl f⟩
    · exact ⟨l, .inr u⟩
  · rintro ⟨l,f|u⟩
    · exact .inl f
    by_cases a : full
    · exact .inl a
    exact .inr ⟨⟨l,a⟩,u⟩

#print axioms replace
#print axioms feasible
#print axioms route

end Boundary
