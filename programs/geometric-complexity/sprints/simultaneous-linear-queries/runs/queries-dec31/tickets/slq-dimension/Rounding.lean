import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace CommonList
open Finset

variable {ι : Type*} [DecidableEq ι]
noncomputable def mass (s : Finset ι) (p : ι → ℝ) (a : Finset ι) : ℝ :=
  (∏ i ∈ a, p i) * ∏ i ∈ s \ a, (1 - p i)

theorem marginal (s : Finset ι) (p : ι → ℝ) (t : Finset ι) (ht : t ⊆ s) :
    (∑ a ∈ s.powerset, if t ⊆ a then mass s p a else 0) = ∏ i ∈ t, p i := by
  let g := fun i => if i ∈ t then 0 else 1 - p i
  have h : (∏ i ∈ s, (p i + g i)) = ∏ i ∈ t, p i := by
    rw [← prod_sdiff ht]
    have hz : (∏ i ∈ s \ t, (p i + g i)) = 1 := prod_eq_one (fun i hi => by
      simp [g,(mem_sdiff.mp hi).2])
    rw [hz,one_mul]
    apply prod_congr rfl
    intro i hi
    simp [g,hi]
  rw [prod_add] at h
  refine Eq.trans ?_ h
  apply sum_congr rfl
  intro a _
  by_cases hta : t ⊆ a
  · rw [if_pos hta]
    unfold mass
    congr 1
    apply prod_congr rfl
    intro i hi
    exact (if_neg (fun hit => (mem_sdiff.mp hi).2 (hta hit))).symm
  · obtain ⟨i,hit,hia⟩ := Finset.not_subset.mp hta
    rw [if_neg hta,prod_eq_zero (mem_sdiff.mpr ⟨ht hit,hia⟩) (show g i = 0 by simp [g,hit]),mul_zero]

theorem totalMass (s : Finset ι) (p : ι → ℝ) :
    (∑ a ∈ s.powerset, mass s p a) = 1 := by
  simpa using marginal s p ∅ (empty_subset _)

theorem outside (s : Finset ι) (p : ι → ℝ) (t : Finset ι) (ht : t ⊆ s) :
    (∑ a ∈ s.powerset, if t ⊆ a then (↑(a \ t).card : ℝ) * mass s p a else 0)
      = (∑ i ∈ s \ t, p i) * ∏ i ∈ t, p i := by
  calc
    _ = ∑ a ∈ s.powerset, ∑ i ∈ s \ t, if insert i t ⊆ a then mass s p a else 0 := by
      apply sum_congr rfl
      intro a ha
      by_cases hta : t ⊆ a
      · rw [if_pos hta]
        simp only [insert_subset_iff,hta,and_true,← sum_filter]
        have he : {i ∈ s \ t | i ∈ a} = a \ t := by
          ext i
          simp only [mem_filter,mem_sdiff]
          exact ⟨fun h => ⟨h.2,h.1.2⟩,fun h => ⟨⟨mem_powerset.mp ha h.1,h.2⟩,h.1⟩⟩
        rw [he,sum_const,nsmul_eq_mul]
      · simp [insert_subset_iff,hta]
    _ = _ := by
      rw [sum_comm,sum_mul]
      apply sum_congr rfl
      intro i hi
      rw [marginal s p _ (insert_subset (mem_sdiff.mp hi).1 ht),prod_insert (mem_sdiff.mp hi).2]

/-- Bernoulli subsets with huge outcomes discarded retain at least half
    of every inclusion probability up to the specified support size. -/
theorem retain (s : Finset ι) (p : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ 1)
    (t : Finset ι) (ht : t ⊆ s) (r n : ℕ) (hr : t.card ≤ r) (hn : 0 < n)
    (hs : 2 * ∑ i ∈ s, p i ≤ n) :
    (∏ i ∈ t, p i) ≤ 2 * ∑ a ∈ s.powerset,
      if t ⊆ a ∧ a.card ≤ r + n then mass s p a else 0 := by
  have h1 : (0 : ℝ) < n := by exact_mod_cast hn
  have small : 2 * ∑ i ∈ s \ t, p i ≤ n := by
    apply le_trans _ hs
    exact mul_le_mul_of_nonneg_left (sum_le_sum_of_subset_of_nonneg sdiff_subset
      (fun i hi _ => (hp i hi).1)) (by norm_num)
  have hp' : 0 ≤ ∏ i ∈ t, p i := prod_nonneg fun i hi => (hp i (ht hi)).1
  have hb := mul_le_mul_of_nonneg_right small hp'
  have hx : (n : ℝ) * (∑ a ∈ s.powerset, if t ⊆ a then mass s p a else 0) ≤
      (n : ℝ) * (∑ a ∈ s.powerset, if t ⊆ a ∧ a.card ≤ r + n then mass s p a else 0) +
      ∑ a ∈ s.powerset, if t ⊆ a then (↑(a \ t).card : ℝ) * mass s p a else 0 := by
    rw [mul_sum,mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro a ha
    have hm : 0 ≤ mass s p a := mul_nonneg
      (prod_nonneg fun i hi => (hp i (mem_powerset.mp ha hi)).1)
      (prod_nonneg fun i hi => sub_nonneg.mpr (hp i (mem_sdiff.mp hi).1).2)
    by_cases ht' : t ⊆ a
    · simp only [ht',true_and,if_true]
      by_cases h : a.card ≤ r + n
      · rw [if_pos h]
        exact le_add_of_nonneg_right (mul_nonneg (by positivity) hm)
      · rw [if_neg h,mul_zero,zero_add]
        apply mul_le_mul_of_nonneg_right _ hm
        rw [card_sdiff ht']
        exact_mod_cast (show n ≤ a.card - t.card by omega)
    · simp [ht']
  rw [marginal s p t ht,outside s p t ht] at hx
  apply le_of_mul_le_mul_left _ h1
  linarith

#print axioms totalMass
#print axioms outside
#print axioms retain
end CommonList
