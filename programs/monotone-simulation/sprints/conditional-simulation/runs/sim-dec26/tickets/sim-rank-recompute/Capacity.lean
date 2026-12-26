import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/-! Capacity at a second main vertex in the active common set.
Use only the nonwrapping segment of its original intervals. -/
namespace Recompute
open Finset

theorem gap (d r p q : ℕ) (pos : 0 < r) (endp : p+r < d) (valid : q < d)
    (diff : p ≠ q) :
    ∃ x, x < d ∧ q ≤ x ∧ x < q+r ∧ (x < p ∨ p+r ≤ x) := by
  by_cases h : p < q ∧ q < p+r
  · exact ⟨p+r, by omega⟩
  exact ⟨q, by omega⟩

/-- 'row' is the active neighborhood of the second main q, 'L' the
common set, 'a' the observing main p. A bank is a cyclic helper list. -/
theorem room {V : Type} [DecidableEq V] (row L : Finset V) (a : V)
    (bank : Fin 9 → ℕ → V) (d r p q : ℕ) (pos : 0 < r)
    (endp : p+r < d) (valid : q < d) (diff : p ≠ q)
    (inRow : a ∈ row) (outside : a ∉ L)
    (apart : ∀ x, x < d → Function.Injective (fun i => bank i x))
    (other : ∀ i x, x < d → a ≠ bank i x)
    (sees : ∀ i x, x < d → q ≤ x → x < q+r → bank i x ∈ row)
    (fresh : ∀ i x, x < d → (x < p ∨ p+r ≤ x) → bank i x ∉ L) :
    (row ∩ L).card + 8 + 2 ≤ row.card := by
  obtain ⟨x, h, first, last, miss⟩ := gap d r p q pos endp valid diff
  let B := univ.image (fun i => bank i x)
  have nine : B.card = 9 := by
    unfold B
    rw [card_image_of_injective _ (apart x h)]
    simp
  have notIn : a ∉ B := by
    intro e
    obtain ⟨i, _, eq⟩ := mem_image.mp e
    exact other i x h eq.symm
  have sub : insert a B ⊆ row \ L := by
    intro z hz
    rcases mem_insert.mp hz with e | e
    · subst z
      exact mem_sdiff.mpr ⟨inRow, outside⟩
    obtain ⟨i, _, rfl⟩ := mem_image.mp e
    exact mem_sdiff.mpr ⟨sees i x h first last, fresh i x h miss⟩
  have size := card_le_card sub
  rw [card_insert_of_not_mem notIn, nine] at size
  have eqn := card_sdiff_add_card_inter row L
  omega

#print axioms gap
#print axioms room
end Recompute
