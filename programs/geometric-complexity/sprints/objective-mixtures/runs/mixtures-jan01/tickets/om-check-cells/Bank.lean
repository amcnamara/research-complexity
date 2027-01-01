import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! One label bank suffices for a uniform rectangle bound. -/
namespace CellReview
open Finset
open scoped Classical

/-- Condition on all colors outside a largest bank of good labels.
The target bit at each label may be any prescribed outside color. -/
theorem uniform {I : Type*} [Fintype I] (t : I → Bool) :
    let m := Fintype.card I
    let T := univ.filter (fun x : I → Bool => 8*(univ.filter fun i => x i ≠ t i).card ≤ m)
    (T.card : ℝ) ≤ (2:ℝ)^m * (27/32:ℝ)^m := by
  classical
  intro m T
  let g (i : I) (b : Bool) := if b ≠ t i then (1/2:ℝ) else 1
  have val (i : I) : ∑ b, g i b = 3/2 := by
    rw [Fintype.sum_bool]
    unfold g
    cases t i <;> norm_num
  have prod : ∑ x : I → Bool, ∏ i, g i (x i) = (3/2:ℝ)^m := by
    rw [← Fintype.prod_sum (κ := fun _ : I => Bool) g]
    simp only [val,prod_const,card_univ,m]
  have point (x : I → Bool) (hx : x ∈ T) : (1:ℝ) ≤ (9/8:ℝ)^m * ∏ i, g i (x i) := by
    let y := (univ.filter fun i => x i ≠ t i).card
    have hy : 8*y ≤ m := (mem_filter.mp hx).2
    have h : (2:ℝ)^y ≤ (9/8:ℝ)^m := by
      refine le_trans ?_ (pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 9/8) hy)
      rw [pow_mul]
      exact pow_le_pow_left₀ (by norm_num) (by norm_num) _
    have w : ∏ i, g i (x i) = (1/2:ℝ)^y := by
      unfold g
      rw [prod_ite,prod_const,prod_const_one,mul_one]
    rw [w,one_div,inv_pow,← div_eq_mul_inv]
    exact (one_le_div (by positivity)).mpr h
  have bd := sum_le_sum (s := T) point
  rw [sum_const,nsmul_eq_mul,mul_one,← mul_sum] at bd
  refine le_trans bd ?_
  have fd : ∑ x ∈ T, ∏ i, g i (x i) ≤ ∑ x : I → Bool, ∏ i, g i (x i) := by
    refine sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun x _ _ =>
      prod_nonneg fun i _ => ?_)
    unfold g
    split <;> norm_num
  apply le_trans (mul_le_mul_of_nonneg_left fd (by positivity))
  rw [prod,← mul_pow,← mul_pow]
  norm_num

theorem decay (m : ℕ) : (m:ℝ)^3*(27/32:ℝ)^m ≤ 8000 := by
  induction m with
  | zero => norm_num
  | succ m ih =>
    by_cases low : m+1 ≤ 20
    · have h := pow_le_pow_left₀ (Nat.cast_nonneg (α := ℝ) (m+1))
        (show ((m+1:ℕ):ℝ) ≤ 20 by exact_mod_cast low) 3
      have p := pow_le_one₀ (n := m+1) (by norm_num : (0:ℝ) ≤ 27/32) (by norm_num)
      linarith [mul_le_mul_of_nonneg_left p (show 0 ≤ ((m+1:ℕ):ℝ)^3 by positivity)]
    have h : 20 ≤ (m:ℝ) := by exact_mod_cast (show 20 ≤ m by omega)
    have ratio := pow_le_pow_left₀ (Nat.cast_nonneg (α := ℝ) (m+1))
      (show ((m+1:ℕ):ℝ) ≤ (21/20)*m by push_cast; linarith) 3
    rw [pow_succ (27/32:ℝ)]
    linarith [mul_le_mul_of_nonneg_right ratio (show 0 ≤ (27/32:ℝ)^m by positivity)]

/-- For an arbitrary term, nonuniform colors are allowed. It suffices that
each comparison disagrees on at most a sixteenth of the column mass. -/
theorem half {I X : Type*} [Fintype I] [Fintype X] (c : X → ℝ) (d : I → X → Prop)
    (hc : ∀ x, 0 ≤ c x) (pos : 0 < Fintype.card I)
    (hit : ∀ i, 16*(∑ x, if d i x then c x else 0) ≤ ∑ x, c x) :
    let m := Fintype.card I
    let T := univ.filter fun x => 8*(univ.filter fun i => d i x).card ≤ m
    ∑ x, c x ≤ 2 * ∑ x ∈ T, c x := by
  classical
  intro m T
  let A (i : I) (x : X) := if d i x then c x else 0
  have total : 16*(∑ x, ∑ i, A i x) ≤ (m:ℝ)*∑ x, c x := by
    rw [sum_comm,mul_sum]
    simpa only [sum_const,card_univ,nsmul_eq_mul,m,A] using
      (sum_le_sum (s := univ) fun i _ => hit i)
  have pt (x : X) : (m:ℝ)*c x ≤ 8*(∑ i, A i x) + (m:ℝ)*(if x ∈ T then c x else 0) := by
    by_cases h : x ∈ T
    · rw [if_pos h]
      have h' : 0 ≤ ∑ i, A i x := sum_nonneg fun i _ => by
        unfold A
        split
        · exact hc x
        · exact le_rfl
      linarith
    · rw [if_neg h,mul_zero,add_zero]
      have ht : m ≤ 8*(univ.filter fun i => d i x).card :=
        le_of_not_ge (fun he => h (mem_filter.mpr ⟨mem_univ _,he⟩))
      have ht' : (m:ℝ) ≤ 8*((univ.filter fun i => d i x).card:ℝ) := by exact_mod_cast ht
      unfold A
      rw [← sum_filter,sum_const,nsmul_eq_mul,← mul_assoc]
      exact mul_le_mul_of_nonneg_right ht' (hc x)
  have h := sum_le_sum (s := univ) (fun x _ => pt x)
  rw [← mul_sum,sum_add_distrib,← mul_sum,← mul_sum,← sum_filter,filter_mem_eq_inter,univ_inter] at h
  have mp : 0 < (m:ℝ) := by exact_mod_cast pos
  apply le_of_mul_le_mul_left _ mp
  linarith

#print axioms uniform
#print axioms decay
#print axioms half

end CellReview
