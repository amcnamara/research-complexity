import Std

namespace HallPatterns

variable {I J : Type}

/-- A word is split into two sets of positions. Use the positive patterns on
    the first part and the negative zero sets on the second part. -/
def covers {D : Type} (x y : D → Prop) : Prop := ∀ i, x i → y i

def outside {D : Type} (x zero : D → Prop) : Prop := ∃ j, zero j ∧ x j

-- The existentials defining the two tables range over constant names.
def test (A : (I → Prop) → Prop) (B : (I → Prop) → (J → Prop) → Prop)
    (x : I → Prop) (y : J → Prop) : Prop :=
  ∃ P, A P ∧ covers P x ∧ ∀ Q, B P Q → outside y Q

variable {Pos Neg : Type}
variable (p : Pos → I → Prop) (q : Pos → J → Prop)
variable (u : Neg → I → Prop) (v : Neg → J → Prop)

def yesTable (P : I → Prop) : Prop := ∃ a, p a = P

def noTable (P : I → Prop) (Q : J → Prop) : Prop :=
  ∃ b, covers P (u b) ∧ (fun j => ¬ v b j) = Q

theorem pass (incompatible : ∀ a b, covers (p a) (u b) → ¬ covers (q a) (v b))
    (a : Pos) : test (yesTable p) (noTable u v) (p a) (q a) := by
  refine ⟨p a, ⟨a, rfl⟩, fun _ h => h, ?_⟩
  rintro _ ⟨b, h, rfl⟩
  apply Classical.byContradiction
  intro fail
  exact incompatible a b h (fun j hj =>
    Classical.byContradiction fun absent => fail ⟨j, absent, hj⟩)

theorem reject (b : Neg) : ¬ test (yesTable p) (noTable u v) (u b) (v b) := by
  rintro ⟨P, _, h, all⟩
  obtain ⟨j, missing, present⟩ := all (fun j => ¬ v b j) ⟨b, h, rfl⟩
  exact missing present

#print axioms pass
#print axioms reject
end HallPatterns
