namespace RimProducts

variable {J V : Type}

/-- Conditions on the retained pairs only. Extra vertices may have large degree. -/
theorem query (edge : V → V → Prop) (early late : J → V)
    (pairs : ∀ i, edge (early i) (late i))
    (apart : ∀ i t, ¬ edge (early i) (early t))
    (noLoop : ∀ j, ¬ edge (late j) (late j))
    (across : ∀ i j, edge (early i) (late j) ∨ edge (late j) (early i) → i = j)
    (u : J → Bool) (j : J) :
    let active := fun v => (∃ i, early i = v ∧ u i = true) ∨ late j = v
    (∃ v w, active v ∧ active w ∧ edge v w) ↔ u j = true := by
  dsimp only
  constructor
  · rintro ⟨v, w, hv, hw, e⟩
    rcases hv with ⟨i, rfl, hi⟩ | rfl <;> rcases hw with ⟨t, rfl, ht⟩ | rfl
    · exact (apart i t e).elim
    · exact (across i j (Or.inl e)) ▸ hi
    · exact (across t j (Or.inr e)) ▸ ht
    · exact (noLoop j e).elim
  · intro h
    exact ⟨early j, late j, Or.inl ⟨j, rfl, h⟩, Or.inr rfl, pairs j⟩

def product (left right : J → V) (x : V → Bool) (i : J) := x (left i) && x (right i)
def move (left right : J → V) (x : V → Bool) (z : J → Bool) (i : J) :=
  z i ^^ product left right x i

/-- The through-mode change acts on the whole field, with controls kept intact. -/
theorem twice (left right : J → V) (x : V → Bool) (z : J → Bool) :
    move left right x (move left right x z) = z := by
  funext i
  simp [move]

theorem coincidence (left right : J → V) (x : V → Bool) (z : J → Bool) :
    move left right x z = z ↔ ∀ i, ¬(x (left i) = true ∧ x (right i) = true) := by
  rw [funext_iff]
  apply forall_congr'
  intro i
  unfold move product
  cases z i <;> cases x (left i) <;> cases x (right i) <;> decide

#print axioms query
#print axioms twice
#print axioms coincidence
end RimProducts
