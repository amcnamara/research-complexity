import Mathlib.Data.Finset.Card

namespace OrbitPins
open Finset

/-- A row with all columns excluded from the live relation is a
    positive certificate for that row. -/
theorem permission {R C : Type} (live : R → C → Prop)
    (L R' : R → C → Prop) (a : R) (b : C)
    (left : ∀ j, ¬live a j → L a j)
    (right : ∀ i, ¬live i b → ¬R' i b) :
    (∃ i, ∀ j, ¬live i j → L i j) ∧
    ((∃ i, ∀ j, ¬live i j → R' i j) → ∃ i, live i b) := by
  refine ⟨⟨a, left⟩, ?_⟩
  rintro ⟨i, good⟩
  exact ⟨i, Classical.byContradiction (fun h => right i h (good b h))⟩

/-- Clearing all already pinned gains leaves only unpinned
    gains to account for any feasible card. -/
theorem remaining {V : Type} [DecidableEq V] (y pinned allowed z : Finset V)
    (t d : ℕ) (size : y.card = t + d) (known : pinned ⊆ y)
    (chosen : z ⊆ y \ pinned) (weight : z.card = t)
    (control : ∀ i ∈ y, i ∉ pinned → i ∉ z → i ∈ allowed) :
    ((y \ pinned) \ z) ⊆ allowed ∧
    pinned.card + ((y \ pinned) \ z).card = d := by
  constructor
  · intro i h
    obtain ⟨h1, h2⟩ := mem_sdiff.mp h
    exact control i (mem_sdiff.mp h1).1 (mem_sdiff.mp h1).2 h2
  · have small := card_le_card chosen
    have smaller := card_le_card known
    rw [card_sdiff chosen, card_sdiff known]
    rw [card_sdiff known] at small
    omega

#print axioms permission
#print axioms remaining
end OrbitPins
