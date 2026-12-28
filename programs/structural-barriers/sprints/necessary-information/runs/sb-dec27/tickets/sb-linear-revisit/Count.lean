import Locate

/-! Sum the exceptional targets, those belonging to a small difference
and the targets charged to actual gate suffixes. -/
namespace Revisit.Gap
open Finset
open scoped Classical
noncomputable section

variable {I V G : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n k : ℕ} {P : Paths R x n k}

def tiny (C : Finset (Finset I)) (H : ℕ) :=
  (C.filter fun D => D.card < H).biUnion id

omit [Fintype I] in
lemma tinySize (C : Finset (Finset I)) (H : ℕ) : (tiny C H).card ≤ C.card * H := by
  let small := C.filter fun D => D.card < H
  have h (D : Finset I) (hD : D ∈ small) : (id D).card ≤ H := (mem_filter.mp hD).2.le
  have total := sum_le_sum h
  rw [sum_const,nsmul_eq_mul,Nat.cast_id] at total
  exact (card_biUnion_le.trans total).trans (Nat.mul_le_mul_right _ (card_le_card (filter_subset _ _)))

variable [Fintype V] [Fintype G] (P) (S : Scan P G)

theorem estimate (L U q z : ℕ) (size : Fintype.card I = 2^n)
    (room : (2*n+k+1)*L + spanSize (n+k) < 2^q)
    (price : ℕ) (priced : ((many R x U).card+2)^2 * 2^z ≤ price) :
    (z-q)*(absent P S L U).card ≤ 2*(Fintype.card G + price) + (z-q)*(P.late.card + price) := by
  let J := absent P S L U
  let C := diffs (catalog R x J U)
  let loss := P.late ∪ tiny C (2^z)
  let good := J \ loss
  have pay : C.card * 2^z ≤ price :=
    (Nat.mul_le_mul_right _ (countDiff R x J U)).trans priced
  have short : loss.card ≤ P.late.card + price :=
    (card_union_le _ _).trans (Nat.add_le_add_left ((tinySize _ _).trans pay) _)
  have sum : J.card ≤ good.card + (P.late.card + price) := by
    have cover : J ⊆ good ∪ loss := by
      intro i hi
      by_cases hl : i ∈ loss
      · exact mem_union_right _ hl
      exact mem_union_left _ (mem_sdiff.mpr ⟨hi,hl⟩)
    exact ((card_le_card cover).trans (card_union_le _ _)).trans (Nat.add_le_add_left short _)
  have use (i : I) (hi : i ∈ good) :
      ∃ D ∈ C, offer (fun g => S.tail g ∩ J) q z i D := by
    obtain ⟨miss,no⟩ := mem_sdiff.mp hi
    have early : i ∈ P.early :=
      mem_filter.mpr ⟨mem_univ _,Classical.byContradiction fun h =>
        no (mem_union_left _ (mem_filter.mpr ⟨mem_univ _,h⟩))⟩
    obtain ⟨D,hd,own,works⟩ := witness P S i L U q z size early miss room
    refine ⟨D,hd,works (le_of_not_gt fun small => ?_)⟩
    exact no (mem_union_right _ (mem_biUnion.mpr ⟨D,mem_filter.mpr ⟨hd,small⟩,own⟩))
  have high := Nat.mul_le_mul_left (z-q) sum
  rw [Nat.mul_add] at high
  exact high.trans (Nat.add_le_add_right ((charge _ _ _ _ _ use).trans
    (Nat.mul_le_mul_left _ (Nat.add_le_add_left pay _))) _)

#print axioms estimate
end
end Revisit.Gap
