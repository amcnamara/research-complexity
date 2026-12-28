import Trace

/-! Project pasts onto cells missing from a length interval. Bracket a
pivot by long exits, allowing the start and end of the entire path. -/
namespace Revisit.Gap
open Finset
open scoped Classical
noncomputable section

variable {I V G : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n k : ℕ} {P : Paths R x n k}

variable (P) (S : Scan P G)

def proj (J : Finset I) (i : I) (s : ℕ) := R.past (P.row i s) ∩ J

lemma inc (J : Finset I) (i : I) {s t : ℕ} (le : s ≤ t) :
    proj P J i s ⊆ proj P J i t :=
  inter_subset_inter (P.grow i s t le) (Subset.refl _)

lemma projectSub (J : Finset I) (i : I) (s t : ℕ) :
    proj P J i t \ proj P J i s = (R.past (P.row i t) \ R.past (P.row i s)) ∩ J := by
  ext j
  simp only [proj,mem_inter,mem_sdiff]
  tauto

def interval [Fintype G] (L U : ℕ) :=
  univ.filter fun g => L ≤ S.len g ∧ S.len g < U
def absent [Fintype G] (L U : ℕ) :=
  univ \ (interval P S L U).biUnion S.head

lemma misses [Fintype G] (L U : ℕ) :
    Fintype.card I ≤ (absent P S L U).card + (interval P S L U).card := by
  have e := card_sdiff_add_card_eq_card
    (subset_univ ((interval P S L U).biUnion S.head))
  have h := card_biUnion_le (s := interval P S L U) (t := S.head)
  have top := sum_le_sum (s := interval P S L U) fun g _ => S.one g
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,mul_one] at top
  rw [card_univ] at e
  unfold absent
  omega

include S in
lemma jump (J : Finset I) (i : I) (s : ℕ) (hs : s < 2^n) :
    (proj P J i (s+1) \ proj P J i s).card ≤ 1 := by
  rw [projectSub]
  exact (card_le_card (inter_subset_left.trans (S.step i s hs))).trans (S.one _)

lemma silent [Fintype G] (i : I) (s L U : ℕ) (hs : s < 2^n)
    (lo : L ≤ P.run (P.row i s)) (hi : P.run (P.row i s) < U) :
    proj P (absent P S L U) i (s+1) \ proj P (absent P S L U) i s = ∅ := by
  rw [projectSub]
  apply not_nonempty_iff_eq_empty.mp
  rintro ⟨j,hj⟩
  obtain ⟨hd,hj⟩ := mem_inter.mp hj
  rw [S.time] at lo hi
  exact (mem_sdiff.mp hj).2 (mem_biUnion.mpr
    ⟨_,mem_filter.mpr ⟨mem_univ _,lo,hi⟩,S.step i s hs hd⟩)

include S in
lemma attain (J : Finset I) (i : I) {r w t : ℕ} (rw' : r ≤ w) (hw : w ≤ 2^n)
    (lo : (proj P J i r).card ≤ t) (hi : t < (proj P J i w).card) :
    ∃ s, r ≤ s ∧ s < w ∧ (proj P J i s).card = t := by
  induction w with
  | zero => obtain rfl : r = 0 := by omega
            omega
  | succ w ih =>
    have lt : r < w+1 := lt_of_le_of_ne rw' (by rintro rfl; omega)
    by_cases small : t < (proj P J i w).card
    · obtain ⟨s,a,b,c⟩ := ih (by omega) (by omega) small
      exact ⟨s,a,by omega,c⟩
    have := jump P S J i w hw
    have := card_sdiff_add_card_eq_card (inc P J i (show w ≤ w+1 by omega))
    exact ⟨w,by omega,by omega,by omega⟩

variable [Fintype V]

def cuts (J : Finset I) (i : I) (U : ℕ) :=
  insert 0 ((mark P i).filter fun a => proj P J i a ∈ catalog R x J U)

lemma selected (J : Finset I) (i : I) (a U : ℕ) (ha : a ∈ cuts P J i U) :
    proj P J i a ∈ catalog R x J U := by
  rcases mem_insert.mp ha with rfl|h
  · have z : R.past (P.row i 0) = ∅ := card_eq_zero.mp (by rw [P.rank]; simp)
    simp [proj,z,catalog]
  exact (mem_filter.mp h).2

include S in
lemma bracket (J : Finset I) (i : I) (U : ℕ) (size : Fintype.card I = 2^n) :
    ∃ r w, r ≤ P.pivot i ∧ P.pivot i < w ∧ w ≤ 2^n ∧ w ∈ mark P i ∧
      proj P J i w \ proj P J i r ∈ diffs (catalog R x J U) ∧
      ∀ s, r ≤ s → s < w → stop P i s < w → P.run (P.row i s) < U := by
  let A := (cuts P J i U).filter fun a => a ≤ P.pivot i
  let B := (cuts P J i U).filter fun a => P.pivot i < a
  have full : R.past (P.row i (2^n)) = univ :=
    eq_of_subset_of_card_le (subset_univ _) (by rw [P.rank,card_univ,size,min_self])
  have endcut : 2^n ∈ cuts P J i U := by
    refine mem_insert_of_mem (mem_filter.mpr ⟨mem_insert_self _ _,?_⟩)
    simp [proj,full,catalog]
  have a : A.Nonempty :=
    ⟨0,mem_filter.mpr ⟨mem_insert_self _ _,Nat.zero_le _⟩⟩
  have b : B.Nonempty := ⟨_,mem_filter.mpr ⟨endcut,P.target i⟩⟩
  let r := A.max' a
  let w := B.min' b
  have ⟨hr,rp⟩ := mem_filter.mp (A.max'_mem a)
  have ⟨hw,pw⟩ := mem_filter.mp (B.min'_mem b)
  have wm : w ∈ mark P i := (mem_filter.mp
    ((mem_insert.mp hw).resolve_left (by omega))).1
  have wn : w ≤ 2^n :=
    B.min'_le _ (mem_filter.mpr ⟨endcut,P.target i⟩)
  refine ⟨r,w,rp,pw,wn,wm,mem_image.mpr ⟨(_, _),mem_product.mpr
    ⟨selected P J i _ U hr,selected P J i _ U hw⟩,rfl⟩,?_⟩
  intro s rs sw ew
  by_contra! far
  have hs := sw.trans_le wn
  have ec : stop P i s ∈ cuts P J i U :=
    mem_insert_of_mem (mem_filter.mpr ⟨boundary P S i s hs,mem_insert_of_mem
      (mem_insert_of_mem (mem_image.mpr ⟨_,long P S i s U hs far,rfl⟩))⟩)
  rcases le_or_gt (stop P i s) (P.pivot i) with h|h
  · have er : stop P i s ≤ r := A.le_max' _ (mem_filter.mpr ⟨ec,h⟩)
    exact not_le_of_gt (rs.trans_lt (forward P i s hs)) er
  exact not_le_of_gt ew (B.min'_le _ (mem_filter.mpr ⟨ec,h⟩))

#print axioms bracket
end
end Revisit.Gap
