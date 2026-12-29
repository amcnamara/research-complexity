import Std

/-! Pointwise law for the literal and guarded tag paddings in padding.md. -/
namespace CrossingPadding

variable {X Z : Type}

def edge {V : Type} (S P : V → V) (u v : V) : Prop := S u = v ∧ P v = u

def endpoint {V : Type} (S P : V → V) (u : V) : Prop :=
  ¬ (P (S u) = u ↔ S (P u) = u)

-- At a non-flipping tag, both proposals reset the tag.
def layer (A : X → X) (zero : Z) (on : Z → Bool) (flip : X → X)
    (u : X × Z) : X × Z :=
  if on u.2 then (flip u.1, u.2) else (A u.1, zero)

variable (S P : X → X) (zero : Z) (on : Z → Bool) (flip : X → X)

theorem layers (hz : on zero = false) (hf : ∀ x, flip (flip x) = x)
    (x y : X) (i j : Z) :
    edge (layer S zero on flip) (layer P zero on flip) (x,i) (y,j) ↔
      (i = zero ∧ j = zero ∧ edge S P x y) ∨
      (on i = true ∧ i = j ∧ flip x = y) := by
  by_cases hi : on i = true
  · have h0 : i ≠ zero := by intro h; rw [h, hz] at hi; contradiction
    constructor
    · rintro ⟨h, _⟩
      simp [layer, hi] at h
      exact .inr ⟨hi, h.2, h.1⟩
    · rintro (⟨e, _⟩ | ⟨_, rfl, rfl⟩)
      · contradiction
      · simp [edge, layer, hi, hf]
  · constructor
    · rintro ⟨u, v⟩
      simp [layer, hi] at u
      obtain ⟨u, rfl⟩ := u
      simp [layer, hz] at v
      exact .inl ⟨v.2.symm, rfl, u, v.1⟩
    · rintro (⟨rfl, rfl, u, v⟩ | ⟨h, _⟩)
      · simp [edge, layer, hz, u, v]
      · contradiction

theorem endpoints (hz : on zero = false) (x : X) (i : Z) :
    endpoint (layer S zero on flip) (layer P zero on flip) (x,i) ↔
      i = zero ∧ endpoint S P x := by
  by_cases h : i = zero
  · subst i
    simp [endpoint, layer, hz]
  · have h' := Ne.symm h
    cases hi : on i <;> simp [endpoint, layer, hi, hz, h, h']

-- An OR over r tags is forced already on the all-zero blue slice.
theorem all_essential {r : Nat} (Pcolour : (Fin r → Bool) → Bool)
    (zero : Pcolour (fun _ => false) = false)
    (flip : ∀ z, z ≠ (fun _ => false) → Pcolour z = true)
    (i : Fin r) :
    ∃ z, (∀ j, j ≠ i → z j = false) ∧ Pcolour z ≠ Pcolour (fun _ => false) := by
  let z := fun j => decide (j = i)
  have h : z ≠ (fun _ => false) := by
    intro h
    have e := congrFun h i
    simp [z] at e
  exact ⟨z, by intro j hj; simp [z, hj], by rw [flip z h, zero]; decide⟩

#print axioms layers
#print axioms endpoints
#print axioms all_essential
end CrossingPadding
