import Std

/- Ranks of a nonempty finite successor run from 0 through m.
   Use relations on Nat extended by false outside the represented set. -/
namespace SuccessorGuard

abbrev Rel := Nat → Nat → Prop

def next (m : Nat) : Rel := fun i j => i < m ∧ j = i+1

def seq (R T : Rel) : Rel := fun i j => ∃ k, R i k ∧ T k j

def Guard (m : Nat) (H : Rel) : Prop :=
  (∀ i j, H i j → ∃ k, next m i k) ∧
  (∀ i j, seq H (next m) i j → seq (next m) H i j)

variable {m : Nat} {H : Rel}

theorem shift (g : Guard m H) {i j k : Nat} (e : H i j) (b : j + k ≤ m) :
    H (i+k) (j+k) := by
  induction k with
  | zero => exact e
  | succ k ih =>
      have f := ih (by omega)
      obtain ⟨u, ⟨_, hu⟩, step⟩ :=
        g.2 (i+k) (j+k+1) ⟨j+k, f, by omega, rfl⟩
      subst u
      exact step

/-- The two local inclusions force strict increase. Neither injectivity
    nor a promise on H is needed. -/
theorem increasing (g : Guard m H) {i j : Nat} (e : H i j) : i < j := by
  by_cases h : i < j
  · exact h
  obtain ⟨_, hi, _⟩ := g.1 i j e
  have f := shift g (k := m-i) e (by omega)
  obtain ⟨_, hf, _⟩ := g.1 _ _ f
  omega

/-- With unique predecessors, even the distance is constant. -/
theorem equal_jump (g : Guard m H)
    (inj : ∀ i j k, H i k → H j k → i = j)
    (bound : ∀ i j, H i j → j ≤ m)
    {i j a b : Nat} (f : H i j) (h : H a b) : j-i = b-a := by
  have hj := bound _ _ f
  have hb := bound _ _ h
  have first := shift g (k := m-j) f (by omega)
  have second := shift g (k := m-b) h (by omega)
  rw [show j+(m-j) = m by omega] at first
  rw [show b+(m-b) = m by omega] at second
  have := inj _ _ _ first second
  omega

/-- Horizontal steps in the canonical column-major traversal skip
    exactly d blocks, where d is the positive height. -/
def jump (m d : Nat) : Rel := fun i j => j = i+d ∧ j ≤ m

theorem canonical (m d : Nat) (hd : 0 < d) : Guard m (jump m d) := by
  constructor
  · rintro i j ⟨hj, hb⟩
    exact ⟨i+1, by omega, rfl⟩
  · rintro i j ⟨k, ⟨hk, _⟩, hl, hj⟩
    exact ⟨i+1, ⟨by omega, rfl⟩, by omega, by omega⟩

#print axioms shift
#print axioms increasing
#print axioms equal_jump
#print axioms canonical
end SuccessorGuard
