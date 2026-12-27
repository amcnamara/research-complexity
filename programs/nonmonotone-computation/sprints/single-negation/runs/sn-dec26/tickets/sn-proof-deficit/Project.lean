import Mathlib.Data.Set.Basic

/- Local steps for the substitution in the fixed-encoding control.
   A clause is viewed here as a set of literals. -/
namespace ProjectClause

/-- The threshold at level j after the next two input wires x and ¬x. -/
theorem afterPair (i j : ℕ) (x : Prop) :
    (j ≤ i ∨ (x ∧ j ≤ i + 1)) ∨
        (¬ x ∧ (j ≤ i + 1 ∨ (x ∧ j ≤ i + 2))) ↔ j ≤ i + 1 := by
  have h : j ≤ i → j ≤ i + 1 := by omega
  by_cases hx : x <;> simp [hx] <;> tauto

/-- The second AND needs no new variable under substitution. -/
theorem finalAnd (i j : ℕ) (x : Prop) :
    (¬x ∧ (j ≤ i + 1 ∨ (x ∧ j ≤ i + 2))) ↔ (¬x ∧ j ≤ i + 1) := by tauto

/-- If a residual contains the opposite pivot, the other parent suffices. -/
theorem collapsed {α : Type*} {c d : Set α} {q : α} (h : q ∈ c) :
    insert q d ⊆ c ∪ d := by
  rintro x (rfl|hx)
  · exact Or.inl h
  · exact Or.inr hx

/-- Subclauses carried forward after a literal substitution allow a copy
    or a single resolution on p and its complement q. -/
theorem parents {α : Type*} (c d a b : Set α) (p q : α)
    (ha : a ⊆ insert p c) (hb : b ⊆ insert q d) :
    a ⊆ c ∪ d ∨ b ⊆ c ∪ d ∨
    (p ∈ a ∧ q ∈ b ∧ ((a \ {p}) ∪ (b \ {q})) ⊆ c ∪ d) := by
  have left : ∀ x ∈ a, x ≠ p → x ∈ c := fun _ h ne => (ha h).resolve_left ne
  have right : ∀ x ∈ b, x ≠ q → x ∈ d := fun _ h ne => (hb h).resolve_left ne
  by_cases hp : p ∈ a
  · by_cases hq : q ∈ b
    · refine Or.inr (Or.inr ⟨hp,hq,?_⟩)
      rintro x (⟨h,ne⟩ | ⟨h,ne⟩)
      · exact Or.inl (left x h ne)
      · exact Or.inr (right x h ne)
    · exact Or.inr (Or.inl fun x h => Or.inr (right x h (by rintro rfl; exact hq h)))
  · exact Or.inl fun x h => Or.inl (left x h (by rintro rfl; exact hp h))

end ProjectClause
#print axioms ProjectClause.afterPair
#print axioms ProjectClause.finalAnd
#print axioms ProjectClause.collapsed
#print axioms ProjectClause.parents
