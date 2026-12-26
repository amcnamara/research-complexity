import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace ForestTest
open Finset
variable {E : Type} [DecidableEq E]

/-- Survival above the promised slice forces every deleted label to be
    a positive leaf. Only rejection on these single deletions is needed. -/
theorem pivot (f : Finset E → Prop) (Y D X P T : Finset E)
    (positive : P ⊆ Y) (negative : Disjoint Y T) (spare : Disjoint D T)
    (proof : ∀ Z, P ⊆ Z → Disjoint Z T → f Z)
    (reject : ∀ e ∈ X, ¬ f ((Y ∪ D).erase e)) :
    f (Y ∪ D) ∧ X ⊆ P := by
  have available : P ⊆ Y ∪ D := positive.trans (subset_union_left)
  have clear : Disjoint (Y ∪ D) T := disjoint_union_left.mpr ⟨negative, spare⟩
  refine ⟨proof _ available clear, ?_⟩
  intro e he
  by_contra hp
  apply reject e he
  apply proof
  · intro i hi
    exact mem_erase.mpr ⟨by rintro rfl; exact hp hi, available hi⟩
  · exact clear.mono_left (erase_subset _ _)

/-- The tested upper graph has exactly the desired weight. -/
theorem upperWeight (Y D : Finset E) (e : E) (g : ℕ)
    (outside : Disjoint Y D) (hi : e ∈ Y) (size : D.card = g+1) :
    ((Y ∪ D).erase e).card = Y.card + g := by
  rw [card_erase_of_mem (mem_union_left _ hi), card_union_of_disjoint outside, size]
  omega

/-- Mismatch cost of a prefix Q. A negative read in Q is either paid
    in T or bypassed. Required unread highs must be in the positive leaves. -/
theorem mismatch (X Q P T : Finset E) (forced : X ⊆ P) :
    (Q \ X).card + (X \ Q).card ≤
      T.card + ((Q \ X) \ T).card + (P \ Q).card := by
  have h : Q \ X ⊆ T ∪ ((Q \ X) \ T) := by
    intro i hi
    by_cases ht : i ∈ T
    · exact mem_union_left _ ht
    · exact mem_union_right _ (mem_sdiff.mpr ⟨hi, ht⟩)
  have k : X \ Q ⊆ P \ Q := by
    intro i hi
    obtain ⟨hx, hq⟩ := mem_sdiff.mp hi
    exact mem_sdiff.mpr ⟨forced hx, hq⟩
  exact Nat.add_le_add ((card_le_card h).trans (card_union_le _ _)) (card_le_card k)

#print axioms pivot
#print axioms upperWeight
#print axioms mismatch
end ForestTest
