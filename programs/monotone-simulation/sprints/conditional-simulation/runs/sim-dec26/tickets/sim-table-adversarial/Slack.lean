import Mathlib.Data.Finset.Card

namespace Adversarial
open Finset
variable {A B : Type} [DecidableEq A] [DecidableEq B]

/-- A separated pair of sets cannot both have few labels left outside
    a challenge. The factor eight keeps this over natural numbers. -/
theorem separated (X Y I : Finset A) (n : ℕ)
    (far : 3*n ≤ 2*(X ∪ Y).card) (small : 4*I.card ≤ 5*n)
    (first : 8*(X \ I).card < n) (second : 8*(Y \ I).card < n) : False := by
  have sub : X ∪ Y ⊆ I ∪ ((X \ I) ∪ (Y \ I)) := by
    intro i hi
    by_cases h : i ∈ I
    · exact mem_union_left _ h
    apply mem_union_right
    rcases mem_union.mp hi with hx | hy
    · exact mem_union_left _ (mem_sdiff.mpr ⟨hx,h⟩)
    · exact mem_union_right _ (mem_sdiff.mpr ⟨hy,h⟩)
  have u := (card_le_card sub).trans (card_union_le _ _)
  have v := card_union_le (X \ I) (Y \ I)
  omega

/-- A tail with one colour and a prefix of g-1 labels is covered by
    at most g colours, regardless of the assignment on the prefix. -/
theorem collapse (f : A → B) (S T : Finset A) (b : B) (g : ℕ)
    (short : S.card < g) (same : ∀ i ∈ T, f i = b) :
    ∃ U : Finset B, U.card ≤ g ∧ ∀ i ∈ S ∪ T, f i ∈ U := by
  refine ⟨insert b (S.image f), ?_, ?_⟩
  · have size : (S.image f).card ≤ S.card := card_image_le
    by_cases h : b ∈ S.image f
    · rw [insert_eq_of_mem h]
      omega
    · rw [card_insert_of_not_mem h]
      omega
  · intro i hi
    rcases mem_union.mp hi with hs | ht
    · exact mem_insert_of_mem (mem_image_of_mem _ hs)
    · rw [same i ht]
      exact mem_insert_self _ _

#print axioms separated
#print axioms collapse
end Adversarial
