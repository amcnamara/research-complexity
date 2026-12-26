import Std

namespace HallProjection

variable {I J A B W : Type}

/-- A chosen core rectangle extends through an oriented outside bijection.
    Indices on the two shores are separate. -/
def lift (x : I → J → Prop) (R : A → Prop) (C : B → Prop) :
    (I ⊕ A) → (J ⊕ B) → Prop
  | .inl i, .inl j => x i j
  | .inl i, .inr b => (∃ j, x i j) ∧ C b
  | .inr a, .inl j => R a ∧ (∃ i, x i j)
  | .inr a, .inr b => R a ∧ C b

theorem plant (U : I → Prop) (V : J → Prop) (R : A → Prop) (C : B → Prop)
    (hi : ∃ i, U i) (hj : ∃ j, V j) (s : I ⊕ A) (t : J ⊕ B) :
    lift (fun i j => U i ∧ V j) R C s t ↔ Sum.elim U R s ∧ Sum.elim V C t := by
  obtain ⟨i, hi⟩ := hi
  obtain ⟨j, hj⟩ := hj
  cases s <;> cases t <;> simp [lift, Sum.elim, hi, hj]
  · exact fun _ _ => ⟨j, hj⟩
  · exact fun _ _ => ⟨i, hi⟩

theorem missing (pi : I → J) (sigma : A → B) (R : A → Prop) (C : B → Prop)
    (compatible : ∀ a, R a → ¬ C (sigma a)) (s : I ⊕ A) :
    ¬lift (fun i j => pi i ≠ j) R C s (Sum.map pi sigma s) := by
  cases s with
  | inl i => simp [lift]
  | inr a => exact fun h => compatible a h.1 h.2

-- The OR may use different lifts, but they all obey the same upper graph.
theorem rejectOr {F : (W → Prop) → Prop} {Y : W → Prop}
    (mono : ∀ x y, (∀ w, x w → y w) → F x → F y)
    (no : ¬ F Y) (menu : A → W → Prop) (contained : ∀ a w, menu a w → Y w) :
    ¬∃ a, F (menu a) := by
  rintro ⟨a, pass⟩
  exact no (mono _ _ (contained a) pass)

#print axioms plant
#print axioms missing
#print axioms rejectOr
end HallProjection
