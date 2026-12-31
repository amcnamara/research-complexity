import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace CommonList
open Finset

variable {ι : Type*} [DecidableEq ι]

/-- Each extension by a previously chosen label uses one of the n+1
    representations of a set with n+1 labels. -/
theorem faces (s : Finset ι) (n : ℕ) (f : Finset ι → ℝ) :
    (∑ i ∈ s, ∑ T ∈ s.powersetCard n, if i ∈ T then 0 else f (insert i T)) =
    ((n : ℝ) + 1) * ∑ U ∈ s.powersetCard (n+1), f U := by
  calc
    _ = ∑ i ∈ s, ∑ U ∈ s.powersetCard (n+1), if i ∈ U then f U else 0 := by
      apply sum_congr rfl
      intro i hi
      conv_lhs =>
        arg 2
        ext T
        rw [← ite_not (i ∈ T)]
      rw [← sum_filter,← sum_filter]
      refine sum_bij' (fun T _ => insert i T) (fun U _ => U.erase i) ?_ ?_ ?_ ?_ ?_
      · intro T hT
        obtain ⟨h,h'⟩ := mem_filter.mp hT
        obtain ⟨hs,hc⟩ := mem_powersetCard.mp h
        exact mem_filter.mpr ⟨mem_powersetCard.mpr
          ⟨insert_subset hi hs,by rw [card_insert_of_not_mem h',hc]⟩,mem_insert_self _ _⟩
      · intro U hU
        obtain ⟨h,h'⟩ := mem_filter.mp hU
        obtain ⟨hs,hc⟩ := mem_powersetCard.mp h
        exact mem_filter.mpr ⟨mem_powersetCard.mpr
          ⟨(erase_subset _ _).trans hs,by rw [card_erase_of_mem h',hc,Nat.add_sub_cancel]⟩,
            not_mem_erase _ _⟩
      · intro T hT
        exact erase_insert (mem_filter.mp hT).2
      · intro U hU
        exact insert_erase (mem_filter.mp hU).2
      · intros
        rfl
    _ = _ := by
      rw [sum_comm,mul_sum]
      apply sum_congr rfl
      intro U hU
      obtain ⟨hs,hc⟩ := mem_powersetCard.mp hU
      rw [← sum_filter,show s.filter (· ∈ U) = U from by
        ext i
        exact mem_filter.trans ⟨fun h => h.2, fun h => ⟨hs h,h⟩⟩]
      simp [hc]

noncomputable def layer (s : Finset ι) (n : ℕ) (f : Finset ι → ℝ) : ℝ :=
  ∑ T ∈ s.powersetCard n, f T

theorem increment (s : Finset ι) (n : ℕ) (f : Finset ι → ℝ) (i : ι) (hi : i ∉ s) :
    layer (insert i s) (n+1) f - layer s (n+1) f =
      ∑ T ∈ s.powersetCard n, f (insert i T) := by
  unfold layer
  rw [powersetCard_succ_insert hi, sum_union, sum_image, add_sub_cancel_left]
  · intro A hA B hB h
    have a : i ∉ A := fun h' => hi ((mem_powersetCard.mp hA).1 h')
    have b : i ∉ B := fun h' => hi ((mem_powersetCard.mp hB).1 h')
    simpa only [erase_insert a, erase_insert b] using congrArg (fun T => T.erase i) h
  · apply disjoint_left.mpr
    intro T h h'
    obtain ⟨A,_,rfl⟩ := mem_image.mp h'
    exact hi ((mem_powersetCard.mp h).1 (mem_insert_self _ _))

end CommonList

namespace CommonList
open Finset

variable {ι : Type*} [DecidableEq ι]

/-- Rank mass on n-sets at least one, and on (n+1)-sets below one.
    The input hstep is the one-slot linear rank comparison capped at the
    prefix rank. A repeated index is charged the whole prefix rank. -/
theorem advance (L s : Finset ι) (hs : s ⊆ L) (n : ℕ)
    (w : Finset ι → ℝ) (hw : ∀ T, 0 ≤ w T) (p : ι → ℝ)
    (b : ℝ) (hb : 0 ≤ b) (hp : ∀ i ∈ L, 0 ≤ p i ∧ p i ≤ b)
    (hsmall : (2*(n:ℝ)+1)*b ≤ 1/2)
    (hprev : 1 ≤ layer s n w) (hcur : layer s (n+1) w < 1)
    (hstep : ∀ T ∈ s.powersetCard n, w T ≤
      ∑ i ∈ L, p i * min (w T) (w (insert i T))) :
    1/2 ≤ ∑ i ∈ L, p i * min 1 (layer (insert i s) (n+1) w - layer s (n+1) w) := by
  let A := layer s n w
  let inc := fun i => layer (insert i s) (n+1) w - layer s (n+1) w
  let g := fun i => ∑ T ∈ s.powersetCard n, min (w T) (w (insert i T))
  have hg : ∀ i, 0 ≤ g i := fun i =>
    sum_nonneg (fun T _ => le_min (hw T) (hw _))
  have ha : 1 ≤ A := hprev
  have ha' : 0 < A := lt_of_lt_of_le zero_lt_one ha
  have low : A ≤ ∑ i ∈ L, p i * g i := by
    dsimp only [g]
    simp only [mul_sum]
    rw [sum_comm]
    exact sum_le_sum hstep
  have inside : ∑ i ∈ s, g i ≤ (2*(n:ℝ)+1)*A := by
    calc
      _ ≤ ∑ i ∈ s, ∑ T ∈ s.powersetCard n,
          ((if i ∈ T then w T else 0) + (if i ∈ T then 0 else w (insert i T))) := by
        apply sum_le_sum
        intro i _
        apply sum_le_sum
        intro T _
        by_cases h : i ∈ T
        · simp [h]
        · simp [h]
      _ = (n:ℝ)*A + ((n:ℝ)+1)*layer s (n+1) w := by
        simp only [sum_add_distrib]
        rw [faces,sum_comm]
        congr 1
        dsimp only [A,layer]
        rw [mul_sum]
        apply sum_congr rfl
        intro T hT
        obtain ⟨ht,hc⟩ := mem_powersetCard.mp hT
        rw [← sum_filter,show s.filter (· ∈ T) = T from by
          ext i
          exact mem_filter.trans ⟨fun h => h.2, fun h => ⟨ht h,h⟩⟩]
        simp [hc]
      _ ≤ _ := by
        have hc : layer s (n+1) w ≤ A := hcur.le.trans ha
        linarith [mul_le_mul_of_nonneg_left hc (show 0 ≤ (n:ℝ)+1 by positivity)]
  have paid : ∑ i ∈ s, p i * g i ≤ A / 2 := by
    calc
      _ ≤ b * ∑ i ∈ s, g i := by
        rw [mul_sum]
        exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hp i (hs hi)).2 (hg i)
      _ ≤ b * ((2*(n:ℝ)+1)*A) := mul_le_mul_of_nonneg_left inside hb
      _ ≤ _ := by linarith [mul_le_mul_of_nonneg_right hsmall ha'.le]
  have gain : ∀ i ∈ L \ s, g i ≤ A * min 1 (inc i) := by
    intro i hi
    have hi' := (mem_sdiff.mp hi).2
    have incge : g i ≤ inc i := by
      dsimp only [inc]
      rw [increment s n w i hi']
      exact sum_le_sum fun T _ => min_le_right _ _
    rcases le_total 1 (inc i) with h|h
    · rw [min_eq_left h, mul_one]
      exact sum_le_sum fun T _ => min_le_left _ _
    · rw [min_eq_right h]
      exact incge.trans (le_mul_of_one_le_left ((hg i).trans incge) ha)
  have bound : ∑ i ∈ L \ s, p i * g i ≤ A * ∑ i ∈ L, p i * min 1 (inc i) := by
    rw [← sum_sdiff hs]
    have z : ∑ i ∈ s, p i * min 1 (inc i) = 0 :=
      sum_eq_zero fun i hi => by simp [inc,insert_eq_of_mem hi]
    rw [z,add_zero,mul_sum]
    apply sum_le_sum
    intro i hi
    rw [mul_left_comm A]
    exact mul_le_mul_of_nonneg_left (gain i hi) (hp i (mem_sdiff.mp hi).1).1
  rw [← sum_sdiff hs] at low
  apply le_of_mul_le_mul_left _ ha'
  change A * (1/2) ≤ A * ∑ i ∈ L, p i * min 1 (inc i)
  linarith

#print axioms faces
#print axioms increment
#print axioms advance
end CommonList
