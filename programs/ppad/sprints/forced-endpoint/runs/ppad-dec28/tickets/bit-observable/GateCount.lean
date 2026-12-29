import Mathlib.Data.Finset.Card

/- Physical two-input gates with free edge signs. The input cone has been
   trimmed to one syntactically live root. "fixed" includes gates whose
   entire input cone has been fixed, and the fixed input vertices. -/
namespace GateCount

open Finset

variable {V : Type} [DecidableEq V]

theorem charge (gates fixed : Finset V) (left right : V → V)
    (closed : ∀ g ∈ gates, g ∈ fixed ↔ left g ∈ fixed ∧ right g ∈ fixed)
    (used : ∀ v ∈ fixed, ∃ g ∈ gates, left g = v ∨ right g = v) :
    (fixed \ gates).card +
      (gates.filter (fun g => left g ∉ fixed ∧ right g ∉ fixed)).card ≤
      gates.card := by
  let A := gates.filter (fun g => left g ∈ fixed)
  let B := gates.filter (fun g => right g ∈ fixed)
  have cover : fixed ⊆ A.image left ∪ B.image right := by
    intro v hv
    obtain ⟨g, hg, h | h⟩ := used v hv
    · exact mem_union_left _ (mem_image.mpr ⟨g, mem_filter.mpr ⟨hg, h ▸ hv⟩, h⟩)
    · exact mem_union_right _ (mem_image.mpr ⟨g, mem_filter.mpr ⟨hg, h ▸ hv⟩, h⟩)
  have bound : fixed.card ≤ A.card + B.card := by
    exact (card_le_card cover).trans ((card_union_le _ _).trans
      (Nat.add_le_add card_image_le card_image_le))
  have both : A ∩ B = fixed ∩ gates := by
    ext g
    by_cases h : g ∈ gates
    · simp [A, B, h, closed g h]
    · simp [A, B, h]
  have rest : gates.filter (fun g => left g ∉ fixed ∧ right g ∉ fixed) =
      gates \ (A ∪ B) := by
    ext g
    by_cases h : g ∈ gates <;> simp [A, B, h]
  have sub : A ∪ B ⊆ gates := union_subset (filter_subset _ _) (filter_subset _ _)
  have hf := card_sdiff_add_card_inter fixed gates
  have hg := card_sdiff_add_card_eq_card sub
  have total := card_union_add_card_inter A B
  rw [both] at total
  rw [rest]
  omega

#print axioms charge
end GateCount
