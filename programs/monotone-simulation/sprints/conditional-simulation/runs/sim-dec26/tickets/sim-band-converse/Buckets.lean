import Std

namespace SparseBuckets

variable {I V U H C : Type}

/-- Fixed slots, unary marks, pair compatibility, required common neighbors. -/
def realized (eligible : I → V → Prop) (edge : I → I → V → V → Prop)
    (covers : I → V → U → Prop) (enough : (U → Prop) → Prop) :=
  ∃ x : I → V, (∀ i, eligible i (x i)) ∧
    (∀ i j, edge i j (x i) (x j)) ∧ enough (fun u => ∀ i, covers i (x i) u)

/-- A separate witness for each occurrence of a slot is allowed. -/
def projected (eligible : I → V → Prop) (edge : I → I → V → V → Prop)
    (covers : I → V → U → Prop) (enough : (U → Prop) → Prop)
    (color : I → V → C) :=
  ∃ label : I → C,
    let ok := fun i v => eligible i v ∧ color i v = label i
    (∀ i, ∃ a, ok i a) ∧
    (∀ i j, ∃ a b, ok i a ∧ ok j b ∧ edge i j a b) ∧
    enough (fun u => ∀ i, ∃ a, ok i a ∧ covers i a u)

theorem allColors (eligible : I → V → Prop) (edge : I → I → V → V → Prop)
    (covers : I → V → U → Prop) (enough : (U → Prop) → Prop)
    (mono : ∀ a b : U → Prop, (∀ u, a u → b u) → enough a → enough b)
    (color : H → I → V → C)
    (good : ∃ h, ∀ i a b, eligible i a → eligible i b →
       color h i a = color h i b → a = b) :
    realized eligible edge covers enough ↔
      ∀ h, projected eligible edge covers enough (color h) := by
  constructor
  · rintro ⟨x, hx, he, hu⟩ h
    refine ⟨fun i => color h i (x i), fun i => ⟨x i, hx i, rfl⟩,
      fun i j => ⟨x i, x j, ⟨hx i, rfl⟩, ⟨hx j, rfl⟩, he i j⟩, ?_⟩
    exact mono _ _ (fun u hu' i => ⟨x i, ⟨hx i, rfl⟩, hu' i⟩) hu
  · intro all
    obtain ⟨h, inj⟩ := good
    obtain ⟨label, nonempty, pairwise, count⟩ := all h
    let x := fun i => Classical.choose (nonempty i)
    have hx : ∀ i, eligible i (x i) ∧ color h i (x i) = label i :=
      fun i => Classical.choose_spec (nonempty i)
    have unique : ∀ i a, (eligible i a ∧ color h i a = label i) → a = x i :=
      fun i a ha => inj i a (x i) ha.1 (hx i).1 (ha.2.trans (hx i).2.symm)
    refine ⟨x, fun i => (hx i).1, ?_, ?_⟩
    · intro i j
      obtain ⟨a, b, ha, hb, he⟩ := pairwise i j
      rw [unique i a ha, unique j b hb] at he
      exact he
    · refine mono _ _ ?_ count
      intro u hu i
      obtain ⟨a, ha, hc⟩ := hu i
      rw [unique i a ha] at hc
      exact hc

#print axioms allColors
end SparseBuckets
