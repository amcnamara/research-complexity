import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MeanContainment
open Finset

-- P s is the old mask of positions where label s is positive.
-- Every new unanimous label contains all old hits at r.
theorem preserves (P : ℕ → Finset ℕ) (f : Finset ℕ → Prop)
    (old new : Finset ℕ) (r b : ℕ)
    (mon : ∀ u v, u ⊆ v → f u → f v)
    (pass : f (P r))
    (admit : ∀ s ∈ new, f (P s) → s ∈ old)
    (keep : ∀ s ∈ new, P r ⊆ P s)
    (short : old.card ≤ b) : new.card ≤ b := by
  have sub : new ⊆ old := by
    intro s hs
    exact admit s hs (mon _ _ (keep s hs) pass)
  exact (card_le_card sub).trans short

-- Every length not in 'close' misses a hit retained at r.
theorem hit (P : ℕ → Finset ℕ) (new close : Finset ℕ)
    (r b : ℕ) (keep : ∀ s ∈ new, P r ⊆ P s)
    (witness : ∀ s ∈ new, s ∉ close → ∃ i ∈ P r, i ∉ P s)
    (size : close.card ≤ b) : new.card ≤ b := by
  apply le_trans _ size
  apply card_le_card
  intro s hs
  by_contra hn
  obtain ⟨i, hi, h⟩ := witness s hs hn
  exact h (keep s hs hi)

-- If more than b candidates include r and its b competitors, some
-- competitor must miss a position of r on the retained event.
theorem missing (P : ℕ → Finset ℕ) (f : Finset ℕ → Prop)
    (old candidates : Finset ℕ) (r b : ℕ)
    (mon : ∀ u v, u ⊆ v → f u → f v)
    (pass : f (P r))
    (admit : ∀ s ∈ candidates, f (P s) → s ∈ old)
    (short : old.card ≤ b) (many : b < candidates.card) :
    ∃ s ∈ candidates, ∃ i ∈ P r, i ∉ P s := by
  by_contra impossible
  have keep : ∀ s ∈ candidates, P r ⊆ P s := by
    intro s hs i hi
    by_contra miss
    exact impossible ⟨s, hs, i, hi, miss⟩
  exact (not_le_of_gt many) (preserves P f old candidates r b mon pass admit keep short)

-- On every fixed set of other labels, subtract the smaller disjunction.
-- The second summand below indicates detection of r alone.
theorem isolate (S M : Finset ℕ) (r : ℕ) :
    (if (S ∩ insert r M).Nonempty then (1:ℕ) else 0) =
    (if (S ∩ M).Nonempty then 1 else 0) +
    (if r ∈ S ∧ ¬(S ∩ M).Nonempty then 1 else 0) := by
  have eq : (S ∩ insert r M).Nonempty ↔ r ∈ S ∨ (S ∩ M).Nonempty := by
    simp only [Finset.Nonempty, mem_inter, mem_insert]
    constructor
    · rintro ⟨i, hi, he | hm⟩
      · exact Or.inl (he ▸ hi)
      · exact Or.inr ⟨i, hi, hm⟩
    · rintro (hr | ⟨i, hi, hm⟩)
      · exact ⟨r, hr, Or.inl rfl⟩
      · exact ⟨i, hi, Or.inr hm⟩
  by_cases h : (S ∩ M).Nonempty
  · simp [eq, h]
  · simp [eq, h]

theorem transfer (original trial slop cut retained c : ℝ)
    (h : c ≤ original) (err : original ≤ trial + 2 * slop)
    (tail : trial ≤ retained + cut)
    (small : 2 * slop + cut ≤ c/2) :
    c/2 ≤ retained := by linarith

#print axioms preserves
#print axioms hit
#print axioms missing
#print axioms isolate
#print axioms transfer
end MeanContainment
