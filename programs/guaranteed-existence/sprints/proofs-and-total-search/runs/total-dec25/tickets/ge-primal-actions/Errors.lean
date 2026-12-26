import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image

namespace PermutationTest
open Finset
variable {I J : Type*} [DecidableEq I] [DecidableEq J]

/-- Every mistake off the exceptional slices is impossible. When
the slices are rows, f matches a hole to its row, and when they are
holes, f maps a used row to its matched hole. -/
theorem errors (U K Z : Finset I) (T : Finset J) (f : I → J)
    (inj : Set.InjOn f (↑(U ∪ K)))
    (occupied : ∀ i ∈ U, f i ∉ T → i ∉ Z)
    (needed : ∀ i ∈ K, f i ∉ T → i ∈ Z) :
    ((U ∩ Z) ∪ (K \ Z)).card ≤ T.card := by
  have sub : (U ∩ Z) ∪ (K \ Z) ⊆ U ∪ K := by
    intro i hi
    rcases mem_union.mp hi with p|p
    · exact mem_union_left _ (mem_inter.mp p).1
    · exact mem_union_right _ (mem_sdiff.mp p).1
  rw [← card_image_of_injOn (inj.mono (show
    (↑((U ∩ Z) ∪ (K \ Z)) : Set I) ⊆ ↑(U ∪ K) from sub))]
  apply card_le_card
  intro j hj
  obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
  by_contra no
  rcases mem_union.mp hi with p|p
  · exact occupied i (mem_inter.mp p).1 no (mem_inter.mp p).2
  · exact (mem_sdiff.mp p).2 (needed i (mem_sdiff.mp p).1 no)

/-- A row outside the completed matching may be added to the target
if its negative pattern is forced, as for the unique empty row. -/
theorem oneUnused (U K Z : Finset I) (i : I) (hi : i ∈ Z) :
    (U ∩ Z) ∪ (insert i K \ Z) = (U ∩ Z) ∪ (K \ Z) := by
  ext j
  by_cases e : j = i
  · simp [e, hi]
  · simp [e]

/-- Trim or pad Z to the cardinality of the completion set K,
independently of the occupied rows U. -/
theorem overlap (U K Z W : Finset I) (size : W.card = K.card)
    (nested : W ⊆ Z ∨ Z ⊆ W) :
    (U ∩ W).card ≤ ((U ∩ Z) ∪ (K \ Z)).card := by
  rcases nested with smaller|larger
  · apply card_le_card
    exact fun j h => mem_union_left _ (mem_inter.mpr
      ⟨(mem_inter.mp h).1, smaller (mem_inter.mp h).2⟩)
  have dis : Disjoint (U ∩ Z) (K \ Z) := by
    exact disjoint_left.mpr fun _ i j => (mem_sdiff.mp j).2 (mem_inter.mp i).2
  rw [card_union_of_disjoint dis]
  have extra : (W \ Z).card ≤ (K \ Z).card := by
    rw [card_sdiff larger, size]
    exact le_card_sdiff _ _
  have covers : U ∩ W ⊆ (U ∩ Z) ∪ (W \ Z) := by
    intro j hj
    by_cases hz : j ∈ Z
    · exact mem_union_left _ (mem_inter.mpr ⟨(mem_inter.mp hj).1, hz⟩)
    · exact mem_union_right _ (mem_sdiff.mpr ⟨(mem_inter.mp hj).2, hz⟩)
  exact (card_le_card covers).trans
    ((card_union_le _ _).trans (Nat.add_le_add_left extra _))

#print axioms errors
#print axioms oneUnused
#print axioms overlap
end PermutationTest
