/- One restriction step for the partial promise. There is no constraint on
   the continuation outside the two specified sets. -/
import Std

namespace EditCheck
variable {X Z : Type}

def separates {A : Type} (P N : A → Prop) (f : A → Bool) : Prop :=
  (∀ a, P a → f a = true) ∧ (∀ a, N a → f a = false)

/-- A circuit with no NOTs restricts directly to the raw generator pair. -/
theorem rawSlice
    (P N : X → Prop) (A B : Z → Prop)
    (hi lo : X) (pos : P hi) (neg : N lo) (c : X → X → Z → Bool)
    (accept : ∀ x y z, P x → (P y ∨ A z) → c x y z = true)
    (reject : ∀ x y z, (N x ∨ (N y ∧ B z)) → c x y z = false) :
    separates A B (c hi lo) :=
  ⟨fun z az => accept hi lo z pos (.inr az),
   fun z bz => reject hi lo z (.inr ⟨neg,bz⟩)⟩

/-- The two branches use the same producer and one continuation. The extremal
    properties for g follow from monotonicity of the first NOT's input.
    The raw error hypothesis follows from the physical monotone size bound. -/
theorem partialSlice
    (P N : X → Prop) (A B : Z → Prop)
    (hi lo : X) (pos : P hi)
    (g : X → X → Z → Bool) (f : X → X → Z → Bool → Bool)
    (up : ∀ z, g hi lo z = true → ∀ y, g hi y z = true)
    (down : ∀ z, g hi lo z = false → ∀ x, g x lo z = false)
    (err : ¬ separates A B (g hi lo))
    (accept : ∀ x y z, P x → (P y ∨ A z) → f x y z (!(g x y z)) = true)
    (reject : ∀ x y z, (N x ∨ (N y ∧ B z)) → f x y z (!(g x y z)) = false) :
    (∃ z, B z ∧ (∀ y, g hi y z = true) ∧ separates P N (fun y => f hi y z false)) ∨
    (∃ z, A z ∧ (∀ x, g x lo z = false) ∧ separates P N (fun x => f x lo z true)) := by
  classical
  by_cases first : ∃ z, B z ∧ g hi lo z = true
  · obtain ⟨z, bz, one⟩ := first
    refine .inl ⟨z, bz, up z one, ?_, ?_⟩
    · intro y py
      simpa only [up z one y, Bool.not_true] using accept hi y z pos (.inl py)
    · intro y ny
      simpa only [up z one y, Bool.not_true] using reject hi y z (.inr ⟨ny,bz⟩)
  · have second : ∃ z, A z ∧ g hi lo z = false := by
      apply Classical.byContradiction
      intro noneA
      apply err
      constructor
      · intro z az
        cases e : g hi lo z with
        | true => rfl
        | false => exact (noneA ⟨z,az,e⟩).elim
      · intro z bz
        cases e : g hi lo z with
        | true => exact (first ⟨z,bz,e⟩).elim
        | false => rfl
    obtain ⟨z, az, zero⟩ := second
    refine .inr ⟨z, az, down z zero, ?_, ?_⟩
    · intro x px
      simpa only [down z zero x, Bool.not_false] using accept x lo z px (.inr az)
    · intro x nx
      simpa only [down z zero x, Bool.not_false] using reject x lo z (.inl nx)

#print axioms rawSlice
#print axioms partialSlice
end EditCheck
