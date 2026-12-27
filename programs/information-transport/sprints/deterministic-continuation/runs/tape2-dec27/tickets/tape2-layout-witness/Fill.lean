import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range

namespace WitnessFill
open Finset

/-- There is a prefix containing precisely the desired number of free sites. -/
theorem cutoff (R : Finset ℕ) (n t : ℕ) (ok : t ≤ ((range n) \ R).card) :
    ∃ j ≤ n, ((range j) \ R).card = t := by
  induction n with
  | zero =>
    refine ⟨0, le_rfl, ?_⟩
    simp at ok
    simp [ok]
  | succ n ih =>
    by_cases h : t ≤ ((range n) \ R).card
    · obtain ⟨j, hj, eq⟩ := ih h
      exact ⟨j, Nat.le.step hj, eq⟩
    refine ⟨n+1, le_rfl, ?_⟩
    have sub : range (n+1) \ R ⊆ insert n (range n \ R) := by
      intro a ha
      simp only [range_succ, mem_sdiff, mem_insert] at ha ⊢
      rcases ha with ⟨eq|old, out⟩
      · exact Or.inl eq
      · exact Or.inr ⟨old, out⟩
    have bound := (card_le_card sub).trans (card_insert_le _ _)
    omega

/-- W is the actual support, R the revealed sites. Off R the new word is a prefix. -/
theorem complete (W R : Finset ℕ) (n : ℕ) (hw : W ⊆ range n) :
    ∃ (j : ℕ) (C : Finset ℕ), j ≤ n ∧ C ⊆ range n ∧ C.card = W.card ∧
      (∀ i ∈ R, i ∈ C ↔ i ∈ W) ∧ (∀ i ∉ R, i ∈ C ↔ i < j) := by
  have sub : W \ R ⊆ range n \ R := by
    intro i hi
    exact mem_sdiff.mpr ⟨hw (mem_sdiff.mp hi).1, (mem_sdiff.mp hi).2⟩
  obtain ⟨j, hj, eq⟩ := cutoff R n _ (card_le_card sub)
  refine ⟨j, (range j \ R) ∪ (W ∩ R), hj, ?_, ?_, ?_, ?_⟩
  · intro i hi
    rcases mem_union.mp hi with h|h
    · exact mem_range.mpr ((mem_range.mp (mem_sdiff.mp h).1).trans_le hj)
    · exact hw (mem_inter.mp h).1
  · have disj : Disjoint (range j \ R) (W ∩ R) :=
      disjoint_left.mpr (fun _ hi hi' => (mem_sdiff.mp hi).2 (mem_inter.mp hi').2)
    rw [card_union_of_disjoint disj, eq, card_sdiff_add_card_inter]
  · intro i h
    simp [h]
  · intro i h
    simp [h]

#print axioms cutoff
#print axioms complete
end WitnessFill
