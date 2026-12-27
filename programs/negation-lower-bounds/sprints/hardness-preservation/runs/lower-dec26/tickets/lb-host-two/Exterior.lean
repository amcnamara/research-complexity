import Std

namespace Two.Exterior
variable {I : Type}
abbrev Word (I : Type) := I → Prop

/-- Use once on D for the visible insertions, and once on U for the mask. -/
theorem restore (old added : Word I) (fresh : ∀ i, added i → ¬old i) :
    (fun i => (old i ∨ added i) ∧ ¬added i) = old := by
  funext i
  apply propext
  constructor
  · rintro ⟨h,hn⟩
    exact h.resolve_right hn
  · exact fun h => ⟨Or.inl h,fun a => fresh i a h⟩

def candidate (j fixed : Word I) (admissible accept : Word I → Prop)
    (z : Word I) : Prop :=
  admissible z ∧ (∀ i, z i → j i ∧ ¬fixed i) ∧ accept (fun i => fixed i ∨ z i)

/-- Under rejection any alternative allowed column is impossible. -/
theorem unique (j fixed : Word I) (admissible accept : Word I → Prop)
    (t : Word I) (size : admissible t) (hidden : ∀ i, t i → j i ∧ ¬fixed i)
    (pass : accept (fun i => fixed i ∨ t i))
    (reject : ∀ z, admissible z → (∀ i, z i → j i ∧ ¬fixed i) →
      z ≠ t → ¬accept (fun i => fixed i ∨ z i)) :
    ∀ z, candidate j fixed admissible accept z ↔ z = t := by
  intro z
  constructor
  · rintro ⟨a,b,c⟩
    exact Classical.byContradiction fun h => reject z a b h c
  · rintro rfl
    exact ⟨size,hidden,pass⟩

/-- For a cut, collapse a clause into its three disjunctions. On a
    replacement the exterior disjunctions e and o do not change. -/
theorem incoming (u e o alt : I → Prop)
    (passes : ∀ i, u i ∨ e i ∨ o i)
    (skipIt : I → Prop) (exactOmit : ∀ i, skipIt i ↔ ¬u i ∧ ¬e i)
    (transfer : (∀ i, ¬skipIt i → u i ∨ e i) →
                ∀ i, ¬skipIt i → alt i ∨ e i) :
    ∀ i, alt i ∨ e i ∨ o i := by
  have shortened : ∀ i, ¬skipIt i → u i ∨ e i := by
    intro i hn
    by_cases h : u i
    · exact Or.inl h
    · exact Or.inr (Classical.byContradiction fun he => hn ((exactOmit i).mpr ⟨h,he⟩))
  intro i
  by_cases h : skipIt i
  · exact Or.inr ((passes i).resolve_left ((exactOmit i).mp h).1)
  · exact (transfer shortened i h).imp_right Or.inl

end Two.Exterior
#print axioms Two.Exterior.restore
#print axioms Two.Exterior.unique
#print axioms Two.Exterior.incoming
