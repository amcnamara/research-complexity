import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The compatibility calculation behind the matching argument. -/
namespace MatchingPrice
open Finset
variable {I : Type*} [DecidableEq I]

/-- A surviving pair identifies every prescribed color with the
    membership bits on both sides at that letter. -/
def Keeps (color : I → Prop × Prop) (A X : Finset I) : Prop :=
  ∀ i ∈ A ∪ X, color i = (i ∈ A, i ∈ X)

variable {A X B Y : Finset I} {color : I → Prop × Prop}

theorem sharedColor (ha : Keeps color A X) (hb : Keeps color B Y)
    {i : I} (hi : i ∈ A ∪ X) (hj : i ∈ B ∪ Y) :
    (i ∈ A ↔ i ∈ B) ∧ (i ∈ X ↔ i ∈ Y) := by
  have h := (ha i hi).symm.trans (hb i hj)
  exact ⟨Iff.of_eq (congrArg Prod.fst h), Iff.of_eq (congrArg Prod.snd h)⟩

theorem cross (ha : Keeps color A X) (hb : Keeps color B Y) :
    A ∩ Y = (A ∩ X) ∩ (B ∩ Y) := by
  ext i
  simp only [mem_inter]
  constructor
  · rintro ⟨h1, h2⟩
    have h := sharedColor ha hb (mem_union_left _ h1) (mem_union_right _ h2)
    exact ⟨⟨h1, h.2.mpr h2⟩, ⟨h.1.mp h1, h2⟩⟩
  · exact fun h => ⟨h.1.1, h.2.2⟩

theorem repeated (ha : Keeps color A X) (hb : Keeps color B Y) :
    (A ∪ X) ∩ (B ∪ Y) ⊆ (A ∩ B) ∪ (X ∩ Y) := by
  intro i hi
  obtain ⟨h1, h2⟩ := mem_inter.mp hi
  have h := sharedColor ha hb h1 h2
  rcases mem_union.mp h1 with h3 | h3
  · exact mem_union_left _ (mem_inter.mpr ⟨h3, h.1.mp h3⟩)
  · exact mem_union_right _ (mem_inter.mpr ⟨h3, h.2.mp h3⟩)

/-- The cardinality inequality that gives the exponent in (4). -/
theorem jointExponent (ha : Keeps color A X) (hb : Keeps color B Y) :
    (A ∪ X).card + (B ∪ Y).card ≤
    ((A ∪ X) ∪ (B ∪ Y)).card + ((A ∩ B).card + (X ∩ Y).card) := by
  rw [← card_union_add_card_inter (A ∪ X) (B ∪ Y)]
  exact Nat.add_le_add_left ((card_le_card (repeated ha hb)).trans
    (card_union_le (A ∩ B) (X ∩ Y))) _

theorem pure (j d : ℝ) :
    ((j-1)*(j-2)/2+d)*(j+d) = d+d^2+d*(j*(j-1)/2)+3*(j*(j-1)*(j-2)/6) := by
  ring

theorem crossBound (p r q w gap : ℝ) (hq : 0 < q)
    (hl : |p|/(2*q) ≤ r) (hr : r ≤ w*gap) :
    |p| ≤ 2*q*w*gap := by
  have h := (div_le_iff₀ (by linarith : 0 < 2*q)).mp (hl.trans hr)
  linarith

#print axioms sharedColor
#print axioms cross
#print axioms repeated
#print axioms jointExponent
#print axioms pure
#print axioms crossBound
end MatchingPrice
