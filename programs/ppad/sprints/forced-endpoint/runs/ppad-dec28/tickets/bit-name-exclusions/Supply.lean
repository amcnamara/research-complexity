import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin

namespace NameExclusions
open Finset

variable {α : Type} [DecidableEq α]

/-- A permissible alphabet larger than half the field realizes each
    desired one-bit toggle. Use the permutation flipping that bit. -/
theorem paired [Fintype α] (allowed : Finset α) (flip : α ≃ α)
    (large : Fintype.card α < 2 * allowed.card) :
    ∃ x ∈ allowed, flip x ∈ allowed := by
  by_contra! h
  have dis : Disjoint (allowed.map flip.toEmbedding) allowed := by
    rw [disjoint_left]
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_map.mp hy
    exact h x hx
  have bound := card_le_univ (allowed.map flip.toEmbedding ∪ allowed)
  rw [card_union_of_disjoint dis, card_map] at bound
  omega

/-- Each output position of the two maps reads at most six names.
    Immediate dependencies already lie in the two inner layers. -/
theorem closure (anchors middle pins : Finset α) (reads : α → Finset α)
    (width : ∀ i, (reads i).card ≤ 6)
    (step : ∀ i, reads i ⊆ anchors ∪ middle)
    (inner : ∀ i ∈ anchors ∪ middle, reads i ⊆ anchors) :
    ∃ closed : Finset α, anchors ⊆ closed ∧ pins ⊆ closed ∧
      (∀ i ∈ closed, reads i ⊆ closed) ∧
      closed.card ≤ anchors.card + 7 * pins.card := by
  let s := (anchors ∪ pins) ∪ pins.biUnion reads
  have ha : anchors ⊆ s := fun _ h => mem_union_left _ (mem_union_left _ h)
  have hp : pins ⊆ s := fun _ h => mem_union_left _ (mem_union_right _ h)
  refine ⟨s, ha, hp, ?_, ?_⟩
  · intro i hi j hj
    rcases mem_union.mp hi with hap | hu
    · rcases mem_union.mp hap with h | h
      · exact ha (inner i (mem_union_left _ h) hj)
      · exact mem_union_right _ (mem_biUnion.mpr ⟨i, h, hj⟩)
    · obtain ⟨k, _, hk⟩ := mem_biUnion.mp hu
      exact ha (inner i (step k hk) hj)
  · have hb : (pins.biUnion reads).card ≤ pins.card * 6 :=
      card_biUnion_le_card_mul _ _ _ (fun i _ => width i)
    have h₁ := card_union_le anchors pins
    have h₂ := card_union_le (anchors ∪ pins) (pins.biUnion reads)
    unfold s
    omega

end NameExclusions
#print axioms NameExclusions.paired
#print axioms NameExclusions.closure
