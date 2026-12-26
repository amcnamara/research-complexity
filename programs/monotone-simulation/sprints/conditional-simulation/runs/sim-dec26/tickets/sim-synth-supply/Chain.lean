import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Supply.Chain
open Finset

/-- Delete one trial from the count in a high array. -/
theorem clipped (n h b : ℕ) (unit : b ≤ 1) (total : n = h + b) :
    n - 1 ≤ h := by omega

/-- The first usable slot is either the old live position or a new blank.
    In a used array, both positions lie in the hit prefix. -/
theorem firstUsable {α : Type} [DecidableEq α] (J E : Finset α)
    (u w : α) (usable : w ∉ J) (hit : w ∈ E)
    (first : u ∉ J → w = u) :
    {u} \ J ⊆ ({w} : Finset α) ∧
    ({w} : Finset α) ⊆ E \ J := by
  constructor
  · intro x hx
    obtain ⟨hux, outside⟩ := mem_sdiff.mp hx
    have he : x = u := mem_singleton.mp hux
    subst x
    exact mem_singleton.mpr (first outside).symm
  · intro x hx
    have he : x = w := mem_singleton.mp hx
    subst x
    exact mem_sdiff.mpr ⟨hit, usable⟩

/-- Every new high is at a non-guessed blank. Earlier highs survive.
    Thus any genuine completion at any such exterior prefix gives
    both required data-rail inequalities. -/
theorem rails {α : Type} [DecidableEq α] (C A J E F R : Finset α)
    (preserved : A \ J ⊆ F) (moved : F ⊆ E \ J) (exterior : R ⊆ E \ J)
    (constants : ∀ x ∈ C, x ∉ J) :
    (C ∪ A) \ J ⊆ C ∪ F ∪ R ∧
    (C ∪ F ∪ R) \ ((C ∪ A) \ J) ⊆ E \ J := by
  constructor
  · intro x hx
    obtain ⟨xa, out⟩ := mem_sdiff.mp hx
    rcases mem_union.mp xa with xc|old
    · exact mem_union_left _ (mem_union_left _ xc)
    · exact mem_union_left _ (mem_union_right _ (preserved (mem_sdiff.mpr ⟨old,out⟩)))
  · intro x hx
    obtain ⟨later, early⟩ := mem_sdiff.mp hx
    rcases mem_union.mp later with xf|extra
    · rcases mem_union.mp xf with xc|new
      · exact (early (mem_sdiff.mpr ⟨mem_union_left _ xc, constants x xc⟩)).elim
      · exact moved new
    · exact exterior extra

/-- The two independent avoidance costs can be charged before
    conditioning on any circuit event. -/
theorem cost (p q a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (p0 : 0 ≤ p) (q0 : 0 ≤ q)
    (hp : 1 - a ≤ p) (hq : 1 - b ≤ q) :
    1 - (a + b) ≤ p * q := by
  by_cases h : a ≤ 1
  · linarith only [mul_le_mul_of_nonneg_right hp q0,
      mul_le_mul_of_nonneg_left hq (sub_nonneg.mpr h), mul_nonneg ha hb]
  · linarith only [mul_nonneg p0 q0, h, hb]

#print axioms clipped
#print axioms firstUsable
#print axioms rails
#print axioms cost
end Supply.Chain
