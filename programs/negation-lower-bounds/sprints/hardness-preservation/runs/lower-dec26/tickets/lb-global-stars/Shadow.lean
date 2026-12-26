import Mathlib.Data.Finset.Card

namespace StarsShadow

open Finset

variable {Ω : Type} [DecidableEq Ω]

/-- Exits from the smaller event along a permutation. -/
def exits (A : Finset Ω) (g : Equiv.Perm Ω) : Finset Ω :=
  A.filter fun x => g x ∉ A

/-- The larger invariant event contains every landing point of an exit. -/
theorem once (A B : Finset Ω) (ab : A ⊆ B) (g : Equiv.Perm Ω)
    (stable : ∀ x ∈ B, g x ∈ B) :
    (exits A g).card ≤ (B \ A).card := by
  apply card_le_card_of_injOn g
  · intro x hx
    obtain ⟨h, k⟩ := mem_filter.mp hx
    exact mem_sdiff.mpr ⟨stable x (ab h), k⟩
  · exact g.injective.injOn

/-- Use the first exit, or inject the surviving starts into the next exits. -/
theorem compose (A : Finset Ω) (g h : Equiv.Perm Ω) :
    (exits A (g.trans h)).card ≤ (exits A g).card + (exits A h).card := by
  let U := (exits A (g.trans h)).filter (fun x => g x ∈ A)
  have cover : exits A (g.trans h) ⊆ exits A g ∪ U := by
    intro x hx
    by_cases e : g x ∈ A
    · exact mem_union_right _ (mem_filter.mpr ⟨hx, e⟩)
    · exact mem_union_left _ (mem_filter.mpr ⟨(mem_filter.mp hx).1, e⟩)
  have le : U.card ≤ (exits A h).card := by
    apply card_le_card_of_injOn g
    · intro x hx
      obtain ⟨m, e⟩ := mem_filter.mp hx
      exact mem_filter.mpr ⟨e, (mem_filter.mp m).2⟩
    · exact g.injective.injOn
  exact (card_le_card cover).trans ((card_union_le _ _).trans (Nat.add_le_add_left le _))

/-- A word charges only the factors using the larger event. -/
inductive Word (A B : Finset Ω) : Equiv.Perm Ω → ℕ → Prop
  | old (g : Equiv.Perm Ω) (s : ∀ x ∈ A, g x ∈ A) : Word A B g 0
  | new (g : Equiv.Perm Ω) (s : ∀ x ∈ B, g x ∈ B) : Word A B g 1
  | join {g h : Equiv.Perm Ω} {i j : ℕ} :
      Word A B g i → Word A B h j → Word A B (g.trans h) (i+j)

theorem bound {A B : Finset Ω} (ab : A ⊆ B)
    {g : Equiv.Perm Ω} {i : ℕ} (w : Word A B g i) :
    (exits A g).card ≤ i * (B \ A).card := by
  induction w with
  | old g s =>
    have h := once A A (fun _ ha => ha) g s
    simpa using h
  | new g s => simpa using once A B ab g s
  | join _ _ a b =>
    rw [Nat.add_mul]
    exact (compose A _ _).trans (Nat.add_le_add a b)

#print axioms once
#print axioms compose
#print axioms bound
end StarsShadow
