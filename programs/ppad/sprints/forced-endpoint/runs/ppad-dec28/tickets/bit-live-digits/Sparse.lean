import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace LiveSparse
open Finset
variable {I J : Type} [DecidableEq I] [DecidableEq J]

-- J indexes name fields, including ignored names (the empty read set).
-- The input names in rows outside R cost two positions per such row.
def rows (fields : Finset J) (row : J → I) (S : Finset I) :=
  fields.filter fun j => row j ∈ S

theorem perturb (fields kept bad : Finset J) (row : J → I)
    (read : J → Finset I) (R rare : Finset I) (k : ℕ)
    (two : ∀ S, (rows fields row S).card ≤ 2*S.card)
    (one : ∀ j, (read j).card ≤ 1)
    (few : bad.card ≤ 4*k)
    (outer : ∀ j ∈ fields, j ∉ bad → read j ⊆ R)
    (inner : ∀ j ∈ kept, j ∉ bad → read j ⊆ rare) :
    ∃ S D : Finset I, fields.biUnion read ⊆ S ∧
      (rows fields row S).biUnion read ⊆ D ∧
      D.card + (rows fields row R ∩ kept).card ≤ 2*R.card + rare.card + 12*k := by
  let E := bad.biUnion read
  let T := rows fields row R
  let A := (T \ kept).biUnion read
  let B := (rows fields row E).biUnion read
  have readbound : ∀ s : Finset J, (s.biUnion read).card ≤ s.card := by
    intro s
    simpa only [mul_one] using card_biUnion_le_card_mul s read 1 (fun j _ => one j)
  refine ⟨R ∪ E, ((A ∪ rare) ∪ E) ∪ B, ?_, ?_, ?_⟩
  · intro i hi
    obtain ⟨j,hj,readj⟩ := mem_biUnion.mp hi
    by_cases e : j ∈ bad
    · exact mem_union_right _ (mem_biUnion.mpr ⟨j,e,readj⟩)
    · exact mem_union_left _ (outer j hj e readj)
  · intro i hi
    obtain ⟨j,hj,readj⟩ := mem_biUnion.mp hi
    obtain ⟨has,pos⟩ := mem_filter.mp hj
    rcases mem_union.mp pos with r|e
    · apply mem_union_left
      by_cases b : j ∈ bad
      · exact mem_union_right _ (mem_biUnion.mpr ⟨j,b,readj⟩)
      apply mem_union_left
      by_cases c : j ∈ kept
      · exact mem_union_right _ (inner j c b readj)
      · exact mem_union_left _ (mem_biUnion.mpr
          ⟨j,mem_sdiff.mpr ⟨mem_filter.mpr ⟨has,r⟩,c⟩,readj⟩)
    · exact mem_union_right _ (mem_biUnion.mpr ⟨j,mem_filter.mpr ⟨has,e⟩,readj⟩)
  · have he : E.card ≤ 4*k := (readbound bad).trans few
    have ha : A.card ≤ (T \ kept).card := readbound _
    have hb : B.card ≤ 2*E.card := (readbound _).trans (two E)
    have ht : T.card ≤ 2*R.card := two R
    have sub := card_sdiff_add_card_inter T kept
    have union₁ := card_union_le A rare
    have union₂ := card_union_le (A ∪ rare) E
    have union₃ := card_union_le ((A ∪ rare) ∪ E) B
    change _ + (T ∩ kept).card ≤ _
    omega

#print axioms perturb
end LiveSparse
