import Std

/-! Two uses of the boundary label set in (9) and (10). -/

namespace BankErrors

variable {V : Type}

def Good (E : V → V → Prop) (W : V → Prop) :=
  ∀ a b, W a → W b → E a b → False

def Both (L R : V → Prop) : V → Prop := fun a => L a ∨ R a

def Cross (E : V → V → Prop) (L R : V → Prop) :=
  ∀ a b, L a → R b → E a b → False

def Boundary (E : V → V → Prop) (part : V → Prop) (a : V) :=
  part a ∧ ∃ b, E a b ∧ ¬part b

theorem join_good (E : V → V → Prop) (symm : ∀ a b, E a b → E b a)
    (L R : V → Prop) :
    Good E (Both L R) ↔ Good E L ∧ Good E R ∧ Cross E L R := by
  constructor
  · intro h
    exact ⟨fun a b x y => h a b (.inl x) (.inl y),
           fun a b x y => h a b (.inr x) (.inr y),
           fun a b x y => h a b (.inl x) (.inr y)⟩
  · rintro ⟨hl, hr, hx⟩ a b (la | ra) (lb | rb) edge
    · exact hl a b la lb edge
    · exact hx a b la rb edge
    · exact hx b a lb ra (symm a b edge)
    · exact hr a b ra rb edge

-- A crossing from a row is seen on the boundary, even when many
-- outside count states use this gate.
theorem cross_transfer (E : V → V → Prop) (P L D R : V → Prop)
    (inside : ∀ a, D a → P a) (outside : ∀ b, R b → ¬P b)
    (same : ∀ a, Boundary E P a → D a → L a)
    (ok : Cross E L R) : Cross E D R := by
  intro a b da rb e
  exact ok a b (same a ⟨inside a da, b, e, outside b rb⟩ da) rb e

theorem same_column (E : V → V → Prop) (symm : ∀ a b, E a b → E b a)
    (P L D R : V → Prop)
    (l : ∀ a, L a → P a) (d : ∀ a, D a → P a) (r : ∀ a, R a → ¬P a)
    (gl : Good E L) (gd : Good E D)
    (same : ∀ a, Boundary E P a → (D a ↔ L a)) :
    Good E (Both L R) ↔ Good E (Both D R) := by
  rw [join_good E symm, join_good E symm]
  exact ⟨fun ⟨_, gr, h⟩ => ⟨gd, gr, cross_transfer E P L D R d r
          (fun a edge => (same a edge).mp) h⟩,
         fun ⟨_, gr, h⟩ => ⟨gl, gr, cross_transfer E P D L R l r
          (fun a edge => (same a edge).mpr) h⟩⟩

theorem boundary_child (E : V → V → Prop) (child parent : V → Prop)
    (subset : ∀ a, child a → parent a)
    (a : V) (ha : child a) (edge : Boundary E parent a) : Boundary E child a := by
  obtain ⟨_, b, e, away⟩ := edge
  exact ⟨ha, b, e, fun h => away (subset b h)⟩

#print axioms join_good
#print axioms cross_transfer
#print axioms same_column
#print axioms boundary_child

end BankErrors
