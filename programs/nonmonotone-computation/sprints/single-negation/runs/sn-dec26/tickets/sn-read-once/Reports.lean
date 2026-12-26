import Std

/-! Local splice arguments in (20) and (21).
I and O indicate visits, and may simultaneously be true.
Each j stands for one cut incidence in the same all-one rectangle group. -/

namespace ReadOnce.Reports

variable {J V B : Type}

-- Opposite endpoints suffice for (20) when all splices occupy both vertices.
theorem agree (I O : J → V → Prop) (word : J → B)
    (r : J) (x y : V) (left : I r x) (right : O r y)
    (cover : ∀ a b v, I a v ∨ O b v)
    (xy : ∀ a b, (a = r ∨ b = r) → I a x → O b y → word a = word b)
    (yx : ∀ a b, (a = r ∨ b = r) → I a y → O b x → word a = word b)
    (j : J) : word r = word j := by
  rcases cover r j y with h | h
  · rcases cover j j x with k | k
    · exact (xy j r (.inr rfl) k right).symm
    · exact yx r j (.inl rfl) h k
  · exact xy r j (.inl rfl) left h

-- The bank has both kinds of tests, including disagreement at one vertex.
theorem both (I O : J → Prop) (word : J → B)
    (r : J) (left : I r) (right : O r)
    (cover : ∀ a, I a ∨ O a)
    (conflict : ∀ a b, (a = r ∨ b = r) → I a → O b → word a = word b)
    (j : J) : word r = word j := by
  rcases cover j with h | h
  · exact (conflict j r (.inr rfl) h right).symm
  · exact conflict r j (.inl rfl) left h

-- For a fixed vertex choose an always-present side.
theorem owner (I O : J → Prop) (cover : ∀ a b, I a ∨ O b) :
    (∀ a, I a) ∨ (∀ b, O b) := by
  by_cases h : ∀ a, I a
  · exact .inl h
  · right
    intro b
    exact Classical.byContradiction fun n => h fun a => (cover a b).resolve_right n

-- x and y are the two ports of a single retained pair. If their
-- vertices are both rich, each port appears at least once. i and o
-- encode the chosen sides of the two vertices, with true for inside.
theorem glued (Ix Ox Iy Oy : J → Prop) (i o : Bool)
    (x : (i = true → ∃ a, Ix a) ∧ (i = false → ∃ a, Ox a))
    (y : (o = true → ∃ a, Iy a) ∧ (o = false → ∃ a, Oy a))
    (xy : ∀ a b, Ix a → Oy b → False)
    (yx : ∀ a b, Iy a → Ox b → False) :
    i = o ∧ (∀ a, Ix a → i = true) ∧ (∀ a, Ox a → i = false) := by
  have pinI : ∀ a, Ix a → o = true := by
    intro a ha
    cases h : o with
    | false =>
      obtain ⟨b, hb⟩ := y.2 h
      exact False.elim (xy a b ha hb)
    | true => rfl
  have pinO : ∀ a, Ox a → o = false := by
    intro a ha
    cases h : o with
    | true =>
      obtain ⟨b, hb⟩ := y.1 h
      exact False.elim (yx b a hb ha)
    | false => rfl
  have equal : i = o := by
    cases h : i with
    | true =>
      obtain ⟨a, ha⟩ := x.1 h
      exact (pinI a ha).symm
    | false =>
      obtain ⟨a, ha⟩ := x.2 h
      exact (pinO a ha).symm
  exact ⟨equal, fun a ha => equal.trans (pinI a ha),
         fun a ha => equal.trans (pinO a ha)⟩

#print axioms agree
#print axioms both
#print axioms owner
#print axioms glued

end ReadOnce.Reports
