import Std

/- One new guard (none), old inputs (some (inl i)) and one or more
   spare inputs (some (inr j)). No oracle for the support of f. -/
namespace Guard

variable {A B : Type}
abbrev Input (A B : Type) := Option (A ⊕ B)
def original (v : Input A B → Prop) (i : A) := v (some (.inl i))
def wrap (f : (A → Prop) → Prop) (v : Input A B → Prop) :=
  f (original v) ∨ (v none ∧ ∃ j, v (some j))
def insert (x : A → Prop) : Input A B → Prop
  | some (.inl i) => x i
  | _ => False

def essential {I : Type} (g : (I → Prop) → Prop) (k : I) :=
  ∃ x y : I → Prop, (∀ i, i ≠ k → (x i ↔ y i)) ∧ ¬g x ∧ g y
def increasing {I : Type} (g : (I → Prop) → Prop) :=
  ∀ x y : I → Prop, (∀ i, x i → y i) → g x → g y

variable {f : (A → Prop) → Prop}

theorem restrict (B : Type) (x : A → Prop) :
    wrap f (insert (B := B) x) ↔ f x := by
  change f x ∨ (False ∧ _) ↔ f x
  simp

theorem preserves (hf : increasing f) : increasing (wrap (B := B) f) := by
  intro x y h accepted
  rcases accepted with h1 | ⟨hg, j, hj⟩
  · exact Or.inl (hf (original x) (original y) (fun i => h (some (.inl i))) h1)
  · exact Or.inr ⟨h none hg, j, h (some j) hj⟩

/-- Correctness of any single trial on the original data suffices. -/
theorem trial (g : (A → Prop) → Prop) (v : Input A B → Prop)
    (h : g (original v) ↔ f (original v)) : wrap g v ↔ wrap f v := by
  unfold wrap
  rw [h]

theorem every_input (h0 : ¬ f (fun _ => False)) (spare : B)
    (k : Input A B) : essential (wrap f) k := by
  cases k with
  | none =>
    let j : A ⊕ B := .inr spare
    let x : Input A B → Prop := fun i => i = some j
    let y : Input A B → Prop := fun i => i = some j ∨ i = none
    refine ⟨x, y, ?_, ?_, Or.inr ⟨Or.inr rfl, j, Or.inl rfl⟩⟩
    · intro i hi
      simp [x, y, hi]
    · have hx : original x = (fun _ => False) := by
        funext i
        simp [original, x, j]
      simp [wrap, hx, h0, x]
  | some j =>
    let x : Input A B → Prop := fun i => i = none
    let y : Input A B → Prop := fun i => i = none ∨ i = some j
    refine ⟨x, y, ?_, ?_, Or.inr ⟨Or.inl rfl, j, Or.inr rfl⟩⟩
    · intro i hi
      simp [x, y, hi]
    · have hx : original x = (fun _ => False) := by
        funext i
        simp [original, x]
      simp [wrap, hx, h0, x]

#print axioms restrict
#print axioms preserves
#print axioms trial
#print axioms every_input
end Guard
