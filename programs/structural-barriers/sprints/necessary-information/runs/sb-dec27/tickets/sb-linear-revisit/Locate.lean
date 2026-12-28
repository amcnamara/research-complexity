import Project

/-! Find a physical suffix for each charged distance. Only ranks in
short windows can contribute before the pivot or before the last run. -/
namespace Revisit.Gap
open Finset
open scoped Classical
noncomputable section

variable {I V G : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n k : ℕ} {P : Paths R x n k}

omit [Fintype I] in
lemma steps (F : ℕ → Finset I) (Z : Finset ℕ) (r s : ℕ) (rs : r ≤ s)
    (change : ∀ u, r ≤ u → u < s → (F (u+1) \ F u).card ≤ 1 ∧
      (u ∉ Z → F (u+1) \ F u = ∅)) :
    (F s \ F r).card ≤ Z.card := by
  let add (u : ℕ) := F (u+1) \ F u
  let active := (Ico r s).filter fun u => u ∈ Z
  have cover : F s \ F r ⊆ active.biUnion add := by
    intro j hj
    obtain ⟨yes,no⟩ := mem_sdiff.mp hj
    have ex : ∃ u, r ≤ u ∧ u < s ∧ j ∈ F (u+1) \ F u := by
      clear change hj
      induction s with
      | zero => obtain rfl : r = 0 := by omega
                exact False.elim (no yes)
      | succ s ih =>
        have lt : r < s+1 := lt_of_le_of_ne rs (by rintro rfl; exact no yes)
        by_cases old : j ∈ F s
        · obtain ⟨u,a,b,c⟩ := ih (by omega) old
          exact ⟨u,a,by omega,c⟩
        exact ⟨s,by omega,by omega,mem_sdiff.mpr ⟨yes,old⟩⟩
    obtain ⟨u,a,b,c⟩ := ex
    have hz : u ∈ Z := by
      apply Classical.byContradiction
      intro notIn
      have e := (change u a b).2 notIn
      rw [e] at c
      simp at c
    exact mem_biUnion.mpr ⟨u,mem_filter.mpr ⟨mem_Ico.mpr ⟨a,b⟩,hz⟩,c⟩
  have total := (card_le_card cover).trans card_biUnion_le
  have one (u : ℕ) (hu : u ∈ active) : (add u).card ≤ 1 :=
    (change u (mem_Ico.mp (mem_filter.mp hu).1).1 (mem_Ico.mp (mem_filter.mp hu).1).2).1
  have cap := total.trans (sum_le_sum one)
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,mul_one] at cap
  exact cap.trans (card_le_card fun _ h => (mem_filter.mp h).2)

variable (P) (S : Scan P G)

def windows (i : I) (L : ℕ) :=
  (mark P i).biUnion (fun a => Ico (a-L) a) ∪
    Ico (P.pivot i-spanSize (n+k)) (P.pivot i)

lemma windowsSize (i : I) (L : ℕ) :
    (windows P i L).card ≤ (2*n+k+1)*L + spanSize (n+k) := by
  unfold windows
  apply (card_union_le _ _).trans
  apply Nat.add_le_add
  · have small (a : ℕ) (_ : a ∈ mark P i) : (Ico (a-L) a).card ≤ L := by
      rw [Nat.card_Ico]; omega
    have cost := sum_le_sum small
    rw [sum_const,nsmul_eq_mul,Nat.cast_id] at cost
    exact (card_biUnion_le.trans cost).trans (Nat.mul_le_mul_right _
      ((card_insert_le _ _).trans (Nat.succ_le_succ (P.count i))))
  rw [Nat.card_Ico]
  generalize P.pivot i = p
  generalize spanSize (n+k) = f
  omega

variable [Fintype G]

lemma locate (i : I) (L U r w s : ℕ) (recent : i ∈ P.early)
    (rs : r ≤ s) (sw : s < w) (pw : P.pivot i < w) (wn : w ≤ 2^n) (wm : w ∈ mark P i)
    (inside : ∀ u, r ≤ u → u < w → stop P i u < w → P.run (P.row i u) < U)
    (large : (2*n+k+1)*L + spanSize (n+k) <
      (proj P (absent P S L U) i s \ proj P (absent P S L U) i r).card) :
    P.pivot i < s ∧ stop P i s = w := by
  have last := next P S i s w wm sw
  by_contra bad
  have need : s ≤ P.pivot i ∨ stop P i s < w := by omega
  apply not_le_of_gt large
  refine (steps (proj P (absent P S L U) i) (windows P i L) r s rs ?_).trans
    (windowsSize P i L)
  intro u ru us
  have un := (us.trans sw).trans_le wn
  refine ⟨jump P S _ _ _ un,fun outside => ?_⟩
  have far : L ≤ P.run (P.row i u) := by
    by_contra! short
    have f := forward P i u un
    apply outside
    refine mem_union.mpr (Or.inl (mem_biUnion.mpr ⟨_,boundary P S i u un,mem_Ico.mpr ⟨?_,f⟩⟩))
    unfold stop
    omega
  apply silent P S i u L U un far
  apply inside u ru (us.trans sw)
  have atEnd := monotone P S i us.le (sw.trans_le wn)
  rcases need with near|before
  · by_contra! late
    apply outside
    refine mem_union.mpr (Or.inr (mem_Ico.mpr ⟨?_,us.trans_le near⟩))
    rcases (mem_filter.mp recent).2 with first|⟨a,ha,ap,pa⟩
    · omega
    by_cases ua : u < a
    · have bound := next P S i u a (mem_insert_of_mem ha) ua
      omega
    omega
  exact atEnd.trans_lt before

variable [Fintype V]

lemma witness (i : I) (L U q z : ℕ) (size : Fintype.card I = 2^n)
    (recent : i ∈ P.early) (missing : i ∈ absent P S L U)
    (room : (2*n+k+1)*L + spanSize (n+k) < 2^q) :
    ∃ D ∈ diffs (catalog R x (absent P S L U) U), i ∈ D ∧
      (2^z ≤ D.card → offer (fun g => S.tail g ∩ absent P S L U) q z i D) := by
  let J := absent P S L U
  let F := proj P J i
  obtain ⟨r,w,rp,pw,wn,wm,ref,inside⟩ := bracket P S J i U size
  have own : i ∈ F w \ F r := mem_sdiff.mpr
    ⟨mem_inter.mpr ⟨(P.seen i w).mpr pw,missing⟩,
      fun hi => not_lt_of_ge rp ((P.seen i r).mp (mem_inter.mp hi).1)⟩
  refine ⟨_,ref,own,fun big => ⟨own,big,?_⟩⟩
  intro l ll lh
  have diff (a c : ℕ) (ac : a ≤ c) : (F c \ F a).card + (F a).card = (F c).card :=
    card_sdiff_add_card_eq_card (inc P J i ac)
  have total := diff r w (rp.trans pw.le)
  change 2^z ≤ (F w \ F r).card at big
  obtain ⟨s,rs,sw,eq⟩ := attain P S J i (t := (F r).card+l) (rp.trans pw.le) wn
    (Nat.le_add_right _ _) (show (F r).card + l < (F w).card by omega)
  change (F s).card = (F r).card+l at eq
  have a := diff r s rs
  have b := diff s w sw.le
  obtain ⟨ps,ends⟩ := locate P S i L U r w s recent rs sw pw wn wm inside
    (show (2*n+k+1)*L + spanSize (n+k) < (F s \ F r).card by omega)
  have actual : S.tail (S.gate (P.row i s)) ∩ J = F w \ F s := by
    rw [← S.ends i s (sw.trans_le wn)]
    change (R.past (P.row i (stop P i s)) \ _) ∩ J = _
    rw [ends,← projectSub]
  refine ⟨S.gate (P.row i s),?_⟩
  change S.tail (S.gate (P.row i s)) ∩ J ⊆ F w \ F r ∧
    (S.tail (S.gate (P.row i s)) ∩ J).card + l = (F w \ F r).card ∧
    i ∉ S.tail (S.gate (P.row i s)) ∩ J
  rw [actual]
  exact ⟨sdiff_subset_sdiff (Subset.refl _) (inc P J i rs),by omega,fun hi =>
    (mem_sdiff.mp hi).2 (mem_inter.mpr ⟨(P.seen i s).mpr ps,missing⟩)⟩

#print axioms witness
end
end Revisit.Gap
