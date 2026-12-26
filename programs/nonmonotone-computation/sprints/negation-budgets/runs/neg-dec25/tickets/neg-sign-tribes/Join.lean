import Std

/- Reuse the same complemented guard in two one-output examples. -/
namespace Join

variable {X Y : Type}

structure Source (X : Type) where
  A : X → Prop
  B : X → Prop
  G : X → Prop
  ordered : ∀ x, A x → B x

def bit (f : Source X) (x : X) := f.A x ∨ (f.B x ∧ ¬ f.G x)

variable (f : Source X) (g : Source Y)

def shared (x : X) (y : Y) :=
  ((f.A x ∨ g.G y) ∧ (g.A y ∨ f.G x)) ∨
  ((f.B x ∧ g.B y) ∧ ¬ (f.G x ∨ g.G y))

theorem identifies (x : X) (y : Y) :
    shared f g x y ↔ (bit f x ∨ g.G y) ∧ (bit g y ∨ f.G x) := by
  unfold shared bit
  constructor
  · rintro (⟨u,v⟩ | ⟨⟨a,b⟩,no⟩)
    · exact ⟨u.imp_left Or.inl,v.imp_left Or.inl⟩
    · exact ⟨Or.inl (Or.inr ⟨a,fun h => no (.inl h)⟩),
             Or.inl (Or.inr ⟨b,fun h => no (.inr h)⟩)⟩
  · rintro ⟨h,k⟩
    by_cases u : f.G x
    · apply Or.inl
      exact ⟨h.imp_left (fun t => t.elim id (fun p => (p.2 u).elim)),.inr u⟩
    by_cases v : g.G y
    · apply Or.inl
      exact ⟨.inr v,k.imp_left (fun t => t.elim id (fun p => (p.2 v).elim))⟩
    apply Or.inr
    exact ⟨⟨(h.resolve_right v).elim (f.ordered _) And.left,
            (k.resolve_right u).elim (g.ordered _) And.left⟩,fun t => t.elim u v⟩

theorem rises {x x' : X} {y y' : Y}
    (b : bit f x → bit f x') (d : bit g y → bit g y')
    (p : f.G x → f.G x') (q : g.G y → g.G y') :
    shared f g x y → shared f g x' y' := by
  rw [identifies,identifies]
  exact fun h => ⟨h.1.imp b q,h.2.imp d p⟩

theorem left (y : Y) (yes : bit g y) (low : ¬ g.G y) (x : X) :
    shared f g x y ↔ bit f x := by simp [identifies,yes,low]

theorem right (x : X) (yes : bit f x) (low : ¬ f.G x) (y : Y) :
    shared f g x y ↔ bit g y := by simp [identifies,yes,low]

#print axioms identifies
#print axioms rises
#print axioms left
#print axioms right
end Join
