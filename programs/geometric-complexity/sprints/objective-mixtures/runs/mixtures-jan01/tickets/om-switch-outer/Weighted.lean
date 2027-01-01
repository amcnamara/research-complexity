import Budgets

/-! Weighted depth for the simultaneous-removal test in charges.md.
The state records the charge at the first hit, even after the third hit.
The area inequality allows silent deletions before and after a hit. -/
namespace SwitchWeighted

open Finset SwitchCover
open scoped Classical

variable {k : ℕ}
abbrev Law (k : ℕ) := Labels k → ℝ
variable (s : ℕ) (w : Law k) (U D : Labels k)

def num (V A : Labels k) := (V ∩ A).card

noncomputable def large (A : Labels k) : ℝ :=
  if num U A = 0 ∧ s < num D A then w A else 0

noncomputable def total : ℝ := ∑ A, large s w U D A * num D A

noncomputable def third : ℝ := ∑ A, if num U A < 3 then 0 else w A

noncomputable def atLabel (c : Law k) (i : Fin k) : ℝ :=
  ∑ A, if i ∈ A then c A else 0

noncomputable def live (V : Labels k) (c : Law k) (A : Labels k) : ℝ :=
  if num V A < 3 then c A else 0

noncomputable def score (c : Law k) : ℝ :=
  ∑ A, c A * (min (num U A) 3 : ℕ)

noncomputable def gap (A : Labels k) : ℝ :=
  max 0 ((s : ℝ)+1-num D A)

noncomputable def area (c : Law k) : ℝ :=
  ∑ A, live U c A * gap s D A

structure Bound (c : Law k) : Prop where
  pos : ∀ A, 0 ≤ c A
  paid : ∀ A, c A * total s w U D ≤ k*w A
  load : ∀ i ∈ D, atLabel (live U c) i ≤ 2
  left : area s U D c + 2*D.card ≤ 2*(k : ℝ)

def unhit (c : Law k) : Prop := ∀ A, num U A = 0 → c A = 0

theorem num_le {V E : Labels k} (h : V ⊆ E) (A : Labels k) :
    num V A ≤ num E A := card_le_card (inter_subset_inter h Subset.rfl)

theorem num_up {i : Fin k} (hi : i ∉ U) (A : Labels k) :
    num (insert i U) A = num U A + if i ∈ A then 1 else 0 := by
  unfold num
  by_cases ha : i ∈ A
  · rw [insert_inter_of_mem ha, card_insert_of_not_mem (by simp [hi]), if_pos ha]
  · rw [insert_inter_of_not_mem ha, if_neg ha, add_zero]

theorem num_drop {i : Fin k} (hi : i ∈ D) (A : Labels k) :
    num D A = num (D.erase i) A + if i ∈ A then 1 else 0 := by
  have h := num_up (D.erase i) (not_mem_erase i D) A
  rw [insert_erase hi] at h
  exact h

theorem large_pos (hw : ∀ A, 0 ≤ w A) (A : Labels k) :
    0 ≤ large s w U D A := by
  unfold large
  split
  · exact hw A
  · exact le_rfl

theorem total_mono (hw : ∀ A, 0 ≤ w A) {V E : Labels k}
    (hv : U ⊆ V) (he : E ⊆ D) : total s w V E ≤ total s w U D := by
  apply sum_le_sum
  intro A _
  have h : large s w V E A ≤ large s w U D A := by
    unfold large
    have hu := num_le hv A
    have hd := num_le he A
    split
    · rename_i ok
      rw [if_pos (by omega)]
    · split
      · exact hw A
      · exact le_rfl
  exact mul_le_mul h (by exact_mod_cast num_le he A) (Nat.cast_nonneg _)
    (large_pos s w U D hw A)

theorem incidence (c : Law k) :
    ∑ i ∈ D, atLabel c i = ∑ A, c A * num D A := by
  unfold atLabel
  rw [sum_comm]
  apply sum_congr rfl
  intro A _
  rw [← sum_filter, filter_mem_eq_inter, sum_const, nsmul_eq_mul, mul_comm]
  rfl

theorem live_pos {c : Law k} (hc : ∀ A, 0 ≤ c A) (A : Labels k) :
    0 ≤ live U c A := by
  unfold live
  split
  · exact hc A
  · exact le_rfl

theorem zero (hw : ∀ A, 0 ≤ w A) : Bound s w U D (fun _ => 0) := by
  refine ⟨fun _ => le_rfl, ?_, ?_, ?_⟩
  · intro A
    simp only [zero_mul]
    exact mul_nonneg (Nat.cast_nonneg _) (hw A)
  · intro i _
    simp [atLabel, live]
  · simp only [area, live, ite_self, zero_mul, sum_const_zero, zero_add]
    exact mul_le_mul_of_nonneg_left
      (by exact_mod_cast (show D.card ≤ k by simpa using card_le_univ D))
      (by norm_num)

variable {s w U D} {c : Law k}

theorem Bound.erase (h : Bound s w U D c) (hw : ∀ A, 0 ≤ w A)
    {i : Fin k} (hi : i ∈ D) : Bound s w U (D.erase i) c := by
  refine ⟨h.pos, ?_, fun j hj => h.load j (mem_erase.mp hj).2, ?_⟩
  · intro A
    exact (mul_le_mul_of_nonneg_left
      (total_mono s w U D hw Subset.rfl (erase_subset i D)) (h.pos A)).trans (h.paid A)
  · have a : area s U (D.erase i) c ≤ area s U D c + atLabel (live U c) i := by
      unfold area atLabel
      rw [← sum_add_distrib]
      apply sum_le_sum
      intro A _
      have hg := num_drop D hi A
      unfold gap
      rw [hg]
      by_cases hm : i ∈ A
      · rw [if_pos hm, if_pos hm, Nat.cast_add, Nat.cast_one]
        have le : max (0:ℝ) ((s:ℝ)+1-num (D.erase i) A) ≤
            max (0:ℝ) ((s:ℝ)+1-((num (D.erase i) A : ℝ)+1)) + 1 := by
          apply max_le
          · exact add_nonneg (le_max_left _ _) zero_le_one
          · linarith [le_max_right (0:ℝ) ((s:ℝ)+1-((num (D.erase i) A : ℝ)+1))]
        simpa only [mul_add, mul_one] using mul_le_mul_of_nonneg_left le (live_pos U h.pos A)
      · simp [hm]
    have size : ((D.erase i).card : ℝ)+1 = D.card := by
      exact_mod_cast card_erase_add_one hi
    linarith [h.left, h.load i hi]

theorem Bound.shrink (h : Bound s w U D c) (hw : ∀ A, 0 ≤ w A)
    {E : Labels k} (he : E ⊆ D) : Bound s w U E c := by
  induction D using Finset.strongInductionOn with
  | _ D ih =>
    by_cases h' : D ⊆ E
    · rwa [Subset.antisymm he h']
    obtain ⟨i, hi, hn⟩ := not_subset.mp h'
    exact ih (D.erase i) (erase_ssubset hi) (h.erase hw hi) (subset_erase.mpr ⟨he, hn⟩)

theorem Bound.require (h : Bound s w U D c) (hw : ∀ A, 0 ≤ w A)
    (i : Fin k) : Bound s w (insert i U) D c := by
  have le : ∀ A, live (insert i U) c A ≤ live U c A := by
    intro A
    have hA := num_le (subset_insert i U) A
    unfold live
    split
    · rw [if_pos (by omega)]
    · exact live_pos U h.pos A
  refine ⟨h.pos, ?_, ?_, ?_⟩
  · intro A
    exact (mul_le_mul_of_nonneg_left (total_mono s w U D hw (subset_insert i U)
      Subset.rfl) (h.pos A)).trans (h.paid A)
  · intro j hj
    apply le_trans _ (h.load j hj)
    apply sum_le_sum
    intro A _
    split
    · exact le A
    · exact le_rfl
  · apply le_trans _ h.left
    refine add_le_add ?_ le_rfl
    apply sum_le_sum
    intro A _
    exact mul_le_mul_of_nonneg_right (le A) (le_max_left _ _)

theorem score_step (V : Labels k) (c : Law k) {i : Fin k} (hi : i ∉ V) :
    score (insert i V) c = score V c + atLabel (live V c) i := by
  unfold score atLabel
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro A _
  rw [num_up V hi A]
  by_cases ha : i ∈ A
  · rw [if_pos ha, if_pos ha]
    by_cases h : num V A < 3
    · simp only [live, if_pos h, min_eq_left (show num V A + 1 ≤ 3 by omega),
        min_eq_left h.le, Nat.cast_add, Nat.cast_one, mul_add, mul_one]
    · simp [live, h, min_eq_right (show 3 ≤ num V A + 1 by omega),
        min_eq_right (show 3 ≤ num V A by omega)]
  · simp [ha]

theorem Bound.limit (h : Bound s w U D c) (hw : ∀ A, 0 ≤ w A)
    (hk : 0 < k) (hs : 0 < s)
    (reject : (s : ℝ)*third w U < total s w U D) :
    (s : ℝ)*score U c < 7*(k : ℝ) := by
  let P := ∑ A, live U c A
  let R := ∑ A, if num U A < 3 then (0:ℝ) else c A
  have g : 0 ≤ third w U := by
    apply sum_nonneg
    intro A _
    split
    · exact le_rfl
    · exact hw A
  have hs' : 0 ≤ (s : ℝ) := (show (0:ℝ) < s by exact_mod_cast hs).le
  have ht := lt_of_le_of_lt (mul_nonneg hs' g) reject
  have v : ∑ A, live U c A * num D A ≤ 2*(D.card : ℝ) := by
    rw [← incidence]
    apply le_trans (sum_le_sum h.load)
    simp [mul_comm]
  have p : (s : ℝ)*P ≤ 2*(k : ℝ) := by
    have le : (s : ℝ)*P ≤ area s U D c + ∑ A, live U c A * num D A := by
      unfold P area
      rw [mul_sum, ← sum_add_distrib]
      apply sum_le_sum
      intro A _
      rw [mul_comm (s : ℝ), ← mul_add]
      apply mul_le_mul_of_nonneg_left _ (live_pos U h.pos A)
      unfold gap
      linarith [le_max_right (0:ℝ) ((s:ℝ)+1-num D A)]
    linarith [h.left]
  have r : (s : ℝ)*R < (k : ℝ) := by
    have paid : R * total s w U D ≤ k*third w U := by
      unfold R third
      rw [sum_mul, mul_sum]
      apply sum_le_sum
      intro A _
      split
      · simp
      · exact h.paid A
    apply lt_of_mul_lt_mul_right _ ht.le
    rw [mul_assoc]
    apply lt_of_le_of_lt (mul_le_mul_of_nonneg_left paid hs')
    rw [mul_left_comm]
    exact mul_lt_mul_of_pos_left reject (by exact_mod_cast hk)
  have scoreBound : score U c ≤ 2*P + 3*R := by
    unfold score P R
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro A _
    unfold live
    by_cases hj : num U A < 3
    · rw [if_pos hj, if_pos hj, mul_zero, add_zero, mul_comm (2:ℝ)]
      apply mul_le_mul_of_nonneg_left _ (h.pos A)
      exact_mod_cast (show min (num U A) 3 ≤ 2 by omega)
    · rw [if_neg hj, if_neg hj, mul_zero, zero_add, mul_comm (3:ℝ)]
      apply mul_le_mul_of_nonneg_left _ (h.pos A)
      exact_mod_cast min_le_right (num U A) 3
  linarith [mul_le_mul_of_nonneg_left scoreBound hs']

theorem maximum (s : ℕ) (w : Law k) (U D : Labels k) (hw : ∀ A, 0 ≤ w A)
    (ht : 0 < total s w U D) :
    ∃ i ∈ D, total s w U D ≤ k * atLabel (large s w U D) i := by
  let g := large s w U D
  have h : ∑ i ∈ D, atLabel g i = total s w U D := incidence D g
  have ne : D.Nonempty := by
    by_contra hh
    rw [← h, not_nonempty_iff_eq_empty.mp hh, sum_empty] at ht
    exact lt_irrefl _ ht
  obtain ⟨i, hi, hmax⟩ := exists_max_image D (atLabel g) ne
  refine ⟨i, hi, ?_⟩
  have pos : 0 ≤ atLabel g i := by
    apply sum_nonneg
    intro A _
    split
    · exact large_pos s w U D hw A
    · exact le_rfl
  rw [← h]
  apply le_trans (sum_le_sum hmax)
  rw [sum_const, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right
    (by exact_mod_cast (show D.card ≤ k by simpa using card_le_univ D)) pos

/-- Either an outstanding load already suffices, or assign a total
    of one over the large missed masks containing a common label. -/
theorem Bound.choose (h : Bound s w U D c) (hw : ∀ A, 0 ≤ w A)
    (hu : unhit U c) (ht : 0 < total s w U D) :
    ∃ i ∈ D, ∃ e : Law k, Bound s w U D e ∧ unhit (insert i U) e ∧
                 score U e = score U c ∧ 1 ≤ atLabel (live U e) i := by
  by_cases heavy : ∃ i ∈ D, 1 ≤ atLabel (live U c) i
  · obtain ⟨i, hi, one⟩ := heavy
    exact ⟨i,hi,c,h,fun A hA => hu A (Nat.eq_zero_of_le_zero
      ((num_le (subset_insert i U) A).trans hA.le)),rfl,one⟩
  push_neg at heavy
  obtain ⟨i, hi, bound⟩ := maximum s w U D hw ht
  let L := atLabel (large s w U D) i
  have hL : 0 < L := by
    by_contra! non
    exact (not_le.mpr (lt_of_lt_of_le ht bound)) (mul_nonpos_of_nonneg_of_nonpos
      (Nat.cast_nonneg _) non)
  let z : Law k := fun A => (if i ∈ A then large s w U D A else 0) / L
  have pos : ∀ A, 0 ≤ z A := by
    intro A
    apply div_nonneg _ hL.le
    split
    · exact large_pos s w U D hw A
    · exact le_rfl
  have sum : ∑ A, z A = 1 := by
    unfold z
    simp only [div_eq_mul_inv, ← sum_mul]
    exact mul_inv_cancel₀ hL.ne'
  have nz : ∀ A, z A ≠ 0 → i ∈ A ∧ num U A = 0 ∧ s < num D A := by
    intro A ha
    apply Classical.byContradiction
    intro hn
    by_cases hmem : i ∈ A
    · have nope : ¬ (num U A = 0 ∧ s < num D A) := fun h' => hn ⟨hmem,h'⟩
      exact ha (by simp [z,large,nope])
    · exact ha (by simp [z,hmem])
  let e := fun A => c A + z A
  have liveEq : ∀ A, live U e A = live U c A + z A := by
    intro A
    by_cases hz : z A = 0
    · simp [live,e,hz]
    · simp [live,e,(nz A hz).2.1]
  refine ⟨i,hi,e,⟨fun A => add_nonneg (h.pos A) (pos A),?_,?_,?_⟩,?_,?_,?_⟩
  · intro A
    by_cases hz : z A = 0
    · simpa only [e,hz,add_zero] using h.paid A
    obtain ⟨hm,hU,hD⟩ := nz A hz
    change (c A + z A) * _ ≤ _
    rw [hu A hU, zero_add]
    have he : z A * L = w A := by
      simp [z,hm,large,hU,hD, hL.ne']
    apply le_trans (mul_le_mul_of_nonneg_left bound (pos A))
    rw [mul_left_comm, he]
  · intro j hj
    have use : atLabel (live U e) j ≤ atLabel (live U c) j + ∑ A, z A := by
      unfold atLabel
      rw [← sum_add_distrib]
      apply sum_le_sum
      intro A _
      by_cases hm : j ∈ A
      · simp [hm,liveEq]
      · simpa [hm] using pos A
    linarith [heavy j hj]
  · have eq : area s U D e = area s U D c := by
      apply sum_congr rfl
      intro A _
      rw [liveEq]
      by_cases hz : z A = 0
      · rw [hz, add_zero]
      · have hd : (s:ℝ)+1 ≤ num D A := by
          exact_mod_cast (show s+1 ≤ num D A from (nz A hz).2.2)
        simp [gap, max_eq_left (sub_nonpos.mpr hd)]
    rw [eq]
    exact h.left
  · intro A hA
    have z0 : z A = 0 := by
      apply Classical.byContradiction
      intro hn
      have hm := (nz A hn).1
      have hp : 0 < num (insert i U) A :=
        card_pos.mpr ⟨i,mem_inter.mpr ⟨mem_insert_self _ _, hm⟩⟩
      omega
    have zeroU := Nat.eq_zero_of_le_zero ((num_le (subset_insert i U) A).trans hA.le)
    simp [e,hu A zeroU,z0]
  · apply sum_congr rfl
    intro A _
    by_cases hz : z A = 0
    · simp [e,hz]
    · simp [(nz A hz).2.1]
  · rw [← sum]
    apply sum_le_sum
    intro A _
    by_cases hm : i ∈ A
    · rw [if_pos hm, liveEq]
      exact le_add_of_nonneg_left (live_pos U h.pos A)
    · simp [z,hm]

/-- Rejection is incompatible with the accumulated score plus the remaining
    depth. The ordinary leaf only needs the split-weight implication. -/
theorem Bound.accept {leaf : Test k} (hw : ∀ A, 0 ≤ w A) (hk : 0 < k) (hs : 0 < s)
    (good : ∀ V E, Disjoint V E → total s w V E ≤ s*third w V → leaf V E)
    (n : ℕ) (h : Bound s w U D c) (hu : unhit U c) (hd : Disjoint U D)
    (time : 7*(k : ℝ) ≤ (s : ℝ)*(score U c + n)) : test leaf n U D := by
  induction n generalizing U D c with
  | zero =>
    simp only [Nat.cast_zero, add_zero] at time
    rw [test]
    apply good U D hd
    exact le_of_not_gt fun neg => (not_le.mpr (h.limit hw hk hs neg)) time
  | succ n ih =>
    let E := (pass (test leaf n) U)^[k] D
    have sub : E ⊆ D := shrinking _ _ _ _
    have hE := h.shrink hw sub
    have dis : Disjoint U E := Disjoint.mono_right sub hd
    rw [test]
    apply good U E dis
    by_contra! neg
    have g : 0 ≤ third w U := by
      apply sum_nonneg
      intro A _
      split
      · exact le_rfl
      · exact hw A
    have ht := lt_of_le_of_lt (mul_nonneg (Nat.cast_nonneg _) g) neg
    obtain ⟨i,hi,e,base,rest,eq,one⟩ := hE.choose hw hu ht
    have nh : i ∉ U := fun hin => disjoint_left.mp dis hin hi
    have hd' : Disjoint (insert i U) (E.erase i) :=
      disjoint_insert_left.mpr ⟨not_mem_erase i E, Disjoint.mono_right (erase_subset i E) dis⟩
    have ban : ¬ test leaf n (insert i U) (E.erase i) :=
      finished (test leaf n) U D i hi
    apply ban
    apply ih ((base.require hw i).erase hw hi) rest hd'
    rw [score_step U e nh, eq]
    apply le_trans time
    apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
    rw [Nat.cast_succ]
    linarith

theorem root {leaf : Test k} (hw : ∀ A, 0 ≤ w A) (hk : 0 < k) (hs : 0 < s)
    (good : ∀ V E, Disjoint V E → total s w V E ≤ s*third w V → leaf V E)
    (n : ℕ) (time : 7*k ≤ s*n) : test leaf n ∅ univ := by
  apply Bound.accept hw hk hs good n (zero s w ∅ univ hw)
    (fun _ _ => rfl) (by simp)
  simp only [score, zero_mul, sum_const_zero, zero_add]
  exact_mod_cast time

#print axioms Bound.erase
#print axioms Bound.shrink
#print axioms Bound.require
#print axioms score_step
#print axioms Bound.limit
#print axioms maximum
#print axioms Bound.choose
#print axioms Bound.accept
#print axioms root
end SwitchWeighted
