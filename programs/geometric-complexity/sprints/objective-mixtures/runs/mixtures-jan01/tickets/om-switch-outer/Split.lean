import Weighted

/-! Discharge the remaining ordinary-leaf condition for the weighted depth. -/
namespace SwitchWeighted

open Finset SwitchCover
open scoped Classical

variable {k : ℕ}

theorem pair_cut (m n : ℕ) : pairs m + pairs n ≤ pairs (m+n) := by
  simp only [pairs, Nat.cast_add]
  nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) m) (Nat.cast_nonneg (α := ℝ) n)]

theorem num_cut {S A : Labels k} (hs : S ⊆ A) (W : Labels k) :
    num W (A \ S) + num W S = num W A := by
  have hd : Disjoint (W ∩ (A \ S)) (W ∩ S) := by
    rw [disjoint_left]
    intro i hi hm
    exact (mem_sdiff.mp (mem_inter.mp hi).2).2 (mem_inter.mp hm).2
  unfold num
  rw [← card_union_of_disjoint hd, ← inter_union_distrib_left, sdiff_union_of_subset hs]

/-- Split a trace into blocks. Only the aggregate effect on each word
    matters. A short trace is charged at most one copy of its weight. -/
theorem partition (s : ℕ) (hs : 0 < s) (v : ℝ) (hv : 0 ≤ v)
    (D A : Labels k) (ha : A ⊆ D) :
    ∃ l : Law k, (∀ S, 0 ≤ l S) ∧ (∀ S, l S ≠ 0 → S ⊆ D ∧ S.card ≤ s) ∧
      s*(∑ S, l S) ≤ s*v + (if s < A.card then v*A.card else 0) ∧
      (∀ W, v*num W A = ∑ S, l S * num W S) ∧
      (∀ W, (∑ S, l S * pairs (num W S)) ≤ v*pairs (num W A)) := by
  induction A using Finset.strongInductionOn with
  | _ A ih =>
    by_cases hsmall : A.card ≤ s
    · refine ⟨fun S => if S = A then v else 0, ?_, ?_, ?_, ?_, ?_⟩
      · intro S
        change 0 ≤ if S = A then v else 0
        split
        · exact hv
        · exact le_rfl
      · intro S hz
        by_cases he : S = A
        · exact he.symm ▸ And.intro ha hsmall
        · simp [he] at hz
      · simp [not_lt.mpr hsmall]
      · intro W
        simp [ite_mul]
      · intro W
        simp [ite_mul]
    have hbig := lt_of_not_ge hsmall
    obtain ⟨B,hb,hsize⟩ := exists_subset_card_eq hbig.le
    have smaller : A \ B ⊂ A := by
      apply ssubset_iff_subset_ne.mpr
      refine ⟨sdiff_subset, ?_⟩
      intro h
      have hcard := card_sdiff_add_card_eq_card hb
      rw [h] at hcard
      omega
    obtain ⟨l,pos,sub,wt,one,two⟩ := ih _ smaller (Subset.trans sdiff_subset ha)
    refine ⟨fun S => l S + (if S = B then v else 0), ?_, ?_, ?_, ?_, ?_⟩
    · intro S
      apply add_nonneg (pos S)
      split
      · exact hv
      · exact le_rfl
    · intro S hz
      by_cases he : S = B
      · subst S
        exact ⟨Subset.trans hb ha, hsize.le⟩
      · exact sub S (by simpa [he] using hz)
    · rw [sum_add_distrib, if_pos hbig]
      simp only [sum_ite_eq', mem_univ, if_true]
      have hc : ((A \ B).card : ℝ) + s = A.card := by
        exact_mod_cast (show (A \ B).card + s = A.card by
          rw [← hsize, card_sdiff_add_card_eq_card hb])
      have x : (if s < (A \ B).card then v*(A \ B).card else 0) ≤ v*(A \ B).card := by
        split
        · exact le_rfl
        · exact mul_nonneg hv (Nat.cast_nonneg _)
      nlinarith [congrArg (fun z : ℝ => v*z) hc]
    · intro W
      simp only [add_mul, ite_mul, zero_mul, sum_add_distrib, sum_ite_eq', mem_univ, if_true]
      rw [← one W, ← mul_add, ← Nat.cast_add, num_cut hb]
    · intro W
      simp only [add_mul, ite_mul, zero_mul, sum_add_distrib, sum_ite_eq', mem_univ, if_true]
      apply le_trans (add_le_add (two W) le_rfl)
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left
        (by simpa only [num_cut hb W] using pair_cut (num W (A \ B)) (num W B)) hv

theorem ge_three {j : ℕ} (hj : 3 ≤ j) : 1 ≤ loss j := by
  have h : 3 ≤ (j:ℝ) := by exact_mod_cast hj
  unfold loss pairs
  nlinarith

theorem one_mask (s : ℕ) (hs : 0 < s) (w : Law k) (hw : ∀ A, 0 ≤ w A)
    (U D A : Labels k) :
    ∃ l : Law k, (∀ S, 0 ≤ l S) ∧ (∀ S, l S ≠ 0 → S ⊆ D ∧ S.card ≤ s) ∧
      s*(∑ S, l S) + s*(if num U A < 3 then 0 else w A) ≤
        s*(w A * loss (num U A)) + large s w U D A * num D A ∧
      (∀ W ⊆ D, w A * ((num W A : ℝ)*(1-num U A)) ≤ ∑ S, l S*num W S) ∧
      (∀ W ⊆ D, (∑ S, l S*pairs (num W S)) ≤ w A*pairs (num W A)) := by
  by_cases miss : num U A = 0
  · obtain ⟨l,pos,sub,wt,one,two⟩ :=
      partition s hs (w A) (hw A) D (D ∩ A) inter_subset_left
    have cut : ∀ W ⊆ D, num W (D ∩ A) = num W A := by
      intro W hW
      unfold num
      rw [← inter_assoc, inter_eq_left.mpr hW]
    refine ⟨l,pos,sub,?_,?_,?_⟩
    · simpa [large,miss,loss,pairs,ite_mul] using wt
    · intro W hW
      simpa only [cut W hW,miss,Nat.cast_zero,sub_zero,mul_one] using (one W).le
    · intro W hW
      simpa only [cut W hW] using two W
  · refine ⟨fun _ => 0, fun _ => le_rfl, fun _ h => False.elim (h rfl), ?_,?_,?_⟩
    · simp only [sum_const_zero,mul_zero,zero_add,large,miss,false_and,if_false,zero_mul,add_zero]
      apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
      split
      · exact mul_nonneg (hw A) (loss_nn _)
      · rename_i hn
        exact le_mul_of_one_le_right (hw A) (ge_three (le_of_not_gt hn))
    · intro W _
      simp only [zero_mul,sum_const_zero]
      have d := SwitchCone.demand (num U A) (num W A)
      rw [if_neg miss] at d
      exact mul_nonpos_of_nonneg_of_nonpos (hw A) d
    · intro W _
      simp only [zero_mul,sum_const_zero]
      exact mul_nonneg (hw A) (pairs_nn _)

theorem fits (s : ℕ) (hs : 0 < s) (w : Law k) (hw : ∀ A, 0 ≤ w A)
    (U D : Labels k) (cap : total s w U D ≤ s*third w U) :
    Budget s D (baseLoss univ w U) (demand univ w U) (available univ w) := by
  choose l pos sub wt one two using one_mask s hs w hw U D
  refine ⟨fun S => ∑ A, l A S, fun S => sum_nonneg (fun A _ => pos A S), ?_,?_,?_,?_⟩
  · intro S hn
    by_contra hh
    apply hn
    apply sum_eq_zero
    intro A _
    exact Classical.byContradiction fun hz => hh (sub A S hz)
  · apply le_of_mul_le_mul_left _ (show 0 < (s:ℝ) by exact_mod_cast hs)
    have b := sum_le_sum (s := univ) (fun A _ => wt A)
    simp only [sum_add_distrib, ← mul_sum] at b
    rw [sum_comm]
    exact le_of_add_le_add_right (b.trans (add_le_add le_rfl cap))
  · intro W hW
    simp only [sum_mul]
    rw [sum_comm (f := fun S A => l A S * ((W ∩ S).card:ℝ))]
    exact sum_le_sum fun A _ => one A W hW
  · intro W hW
    simp only [sum_mul]
    rw [sum_comm (f := fun S A => l A S * pairs (W ∩ S).card)]
    exact sum_le_sum fun A _ => two A W hW

/-- Acceptance for all scaled supporting laws, with no support count. -/
theorem atExposure {s : ℕ} (leaf : Test k) (w : Law k) (hw : ∀ A, 0 ≤ w A)
    (adm : ∀ V E, Disjoint V E →
      Budget s E (baseLoss univ w V) (demand univ w V) (available univ w) → leaf V E)
    (hk : 0 < k) (hs : 0 < s) (n : ℕ) (depth : 7*k ≤ s*n) :
    test leaf n ∅ univ :=
  SwitchWeighted.root hw hk hs (fun V E hd h => adm V E hd (fits s hs w hw V E h)) n depth

#print axioms pair_cut
#print axioms num_cut
#print axioms partition
#print axioms ge_three
#print axioms one_mask
#print axioms fits
#print axioms atExposure
end SwitchWeighted
