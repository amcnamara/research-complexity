import Std

/- Local crossing and the interpretation of accepting product rectangles.
   Both sides may be predicates on the same state type. This allows a
   fixed overlap assignment or a restriction to a weight slice. -/
namespace ResidualCount

variable {X I J : Type}

/-- Once all row failures in the active universe are confined to a
    subuniverse, checking intersections there suffices. -/
theorem restrictUniverse (active small row col : J → Prop)
    (sub : ∀ j, small j → active j)
    (inside : ∀ j, active j → row j → small j) :
    (∀ j, active j → row j → ¬col j) ↔
    (∀ j, small j → row j → ¬col j) := by
  constructor
  · exact fun h j hj => h j (sub j hj)
  · exact fun h j hj hr => h j (inside j hj hr) hr

/-- Accepting on the full product of the two factors implies crossing
    for the original mixed clauses, even with different failure labels. -/
theorem liftFailures (short : I → Prop) (r p : I → X → Prop)
    (row col : J → X → Prop) (left right : X → Prop)
    (labels : ∀ x y, left x → right y →
      (∃ i, short i ∧ ¬r i x ∧ ¬p i y) → ∃ j, row j x ∧ col j y)
    (pass : ∀ x y, left x → right y → ∀ j, row j x → ¬col j y) :
    ∀ x y, left x → right y → ∀ i, short i → r i x ∨ p i y := by
  intro x y hx hy i hi
  by_cases hr : r i x
  · exact Or.inl hr
  right
  apply Classical.byContradiction
  intro hp
  obtain ⟨j, hrj, hcj⟩ := labels x y hx hy ⟨i, hi, hr, hp⟩
  exact pass x y hx hy j hrj hcj

def covered (slice : X → Prop) (r p : I → X → Prop) (chosen : I → Prop)
    (x : X) : Prop :=
  (∀ i, chosen i → r i x) ∧
    ∀ i, ¬(∀ y, slice y → (∀ j, chosen j → r j y) → r i y) → p i x

/-- The subcollection is fixed before the input. All force clauses
    must be raw-true at the point to be covered. Remaining non-short
    clauses outside force must be regionally true there. -/
theorem boxIdentifier (slice left right : X → Prop) (r p : I → X → Prop)
    (short force : I → Prop)
    (cross : ∀ x y, left x → right y → ∀ i, short i → r i x ∨ p i y) :
    ∃ chosen : I → Prop, ∀ x, slice x → left x → right x →
      (∀ i, force i → r i x) →
      (∀ i, ¬short i → ¬force i → p i x) →
      covered slice r p chosen x := by
  let chosen := fun i => force i ∨ (short i ∧ ∀ y, left y → r i y)
  refine ⟨chosen, ?_⟩
  intro x _ hl hr hf hp
  constructor
  · intro i hi
    exact hi.elim (hf i) (fun h => h.2 x hl)
  intro i no
  have skip : ¬chosen i := fun hi => no (fun _ _ yes => yes i hi)
  by_cases hs : short i
  · apply Classical.byContradiction
    intro off
    exact skip (Or.inr ⟨hs, fun y hy => (cross y x hy hr i hs).resolve_right off⟩)
  · exact hp i hs (fun hi => skip (Or.inl hi))

#print axioms restrictUniverse
#print axioms liftFailures
#print axioms boxIdentifier
end ResidualCount
