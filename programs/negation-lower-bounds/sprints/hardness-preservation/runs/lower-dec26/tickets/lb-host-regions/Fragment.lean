import Std

namespace Region.Fragment

abbrev Family (P : Type) := (P → Prop) → Prop
variable {P : Type}

/-- Minimality in the finite ground set. No proper subset of the
    fragment can complete the exposed set to any edge. -/
def minimal (edges : Family P) (w t : P → Prop) :=
  ∀ s : P → Prop, (∀ i, s i → t i) →
    (∃ e, edges e ∧ ∀ i, e i → w i ∨ s i) →
    ∀ i, t i → s i

/-- An edge selected solely from the enlarged set contains every
    point of the fragment. This bounds the number of possible records. -/
theorem decode (edges : Family P) (w t selected : P → Prop)
    (small : minimal edges w t) (edge : edges selected)
    (sub : ∀ i, selected i → w i ∨ t i) :
    ∀ i, t i → selected i := by
  let s := fun i => t i ∧ selected i
  have h : ∀ i, t i → s i :=
    small s (fun _ m => m.1) ⟨selected,edge,fun i hi =>
        (sub i hi).imp_right (fun a => ⟨a,hi⟩)⟩
  exact fun i a => (h i a).2

def cover (edges cert : Family P) :=
  ∀ s, edges s → ∃ t, cert t ∧ ∀ i, t i → s i

/-- A cover of the residual family lifts through a successful round. -/
theorem lift (old dropped next cert : Family P)
    (step : ∀ s, old s → ∃ t, (dropped t ∨ next t) ∧ ∀ i, t i → s i)
    (later : cover next cert) :
    cover old (fun t => dropped t ∨ cert t) := by
  intro s h
  obtain ⟨t, h₁ | h₂, sub⟩ := step s h
  · exact ⟨t,Or.inl h₁, sub⟩
  · obtain ⟨u, a, b⟩ := later t h₂
    exact ⟨u, Or.inr a, fun i ui => sub i (b i ui)⟩

/-- For a singleton obstruction, a cover without the empty member
    must pay for that very singleton. -/
theorem forced (edges cert : Family P)
    (h : cover edges cert) (nonempty : ∀ s, cert s → ∃ i, s i)
    (x : P) (hx : edges (fun i => i = x)) : cert (fun i => i = x) := by
  obtain ⟨s, a, b⟩ := h _ hx
  obtain ⟨i, hi⟩ := nonempty s a
  have eq : s = fun j => j = x := by
    funext j
    apply propext
    constructor
    · exact b j
    · intro e
      rw [e, ← b _ hi]
      exact hi
  rw [← eq]
  exact a

#print axioms decode
#print axioms lift
#print axioms forced
end Region.Fragment
