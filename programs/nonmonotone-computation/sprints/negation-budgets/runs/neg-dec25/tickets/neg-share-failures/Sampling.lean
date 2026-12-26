import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The finite sampling inequality in (5). Every k-subset is counted
once, including intersections at both endpoints of the support. -/
noncomputable section
namespace Sample
open Finset

theorem avoidance {N k d : ℕ} (hk : k ≤ N) (hd : d ≤ N) :
    ((N-d).choose k : ℝ) ≤ (N.choose k : ℝ)*(1-(k:ℝ)/N)^d := by
  induction d with
  | zero => simp
  | succ d ih =>
    let n := N-(d+1)
    have h : n+1 = N-d := by unfold n; omega
    have hn : 0 < (N:ℝ) := by exact_mod_cast (show 0 < N by omega)
    have hpos : 0 ≤ 1 - (k:ℝ)/N :=
      sub_nonneg.mpr ((div_le_one hn).mpr (by exact_mod_cast hk))
    by_cases hkn : k ≤ n
    · have h1 : (n.choose k : ℝ) * ((n:ℝ)+1) =
          ((n+1).choose k : ℝ) * ((n:ℝ)+1-k) := by
        have eq := congrArg (fun x : ℕ => (x:ℝ)) (Nat.choose_mul_succ_eq n k)
        simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_one,
          Nat.cast_sub (by omega : k ≤ n+1)] using eq
      calc
        _ = ((n+1).choose k : ℝ) * (1 - (k:ℝ) / ((n:ℝ)+1)) := by
          change (n.choose k : ℝ) = _
          field_simp
          linarith
        _ ≤ ((n+1).choose k : ℝ) * (1 - (k:ℝ)/N) := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          apply sub_le_sub_left
          exact div_le_div_of_nonneg_left (by positivity) (by positivity)
            (by exact_mod_cast (show n+1 ≤ N by omega))
        _ ≤ _ := by
          rw [h, pow_succ, ← mul_assoc]
          exact mul_le_mul_of_nonneg_right (ih (by omega)) hpos
    · rw [Nat.choose_eq_zero_of_lt (by omega : N-(d+1) < k), Nat.cast_zero]
      exact mul_nonneg (by positivity) (pow_nonneg hpos _)

variable {V : Type*} [DecidableEq V]

def miss (B : Finset V) (i : V) : ℝ := if i ∈ B then 0 else 1

theorem product (D B : Finset V) :
    (1/2:ℝ)^(D ∩ B).card =
      (∑ T ∈ D.powerset, ∏ i ∈ T, miss B i) / 2^D.card := by
  rw [← prod_one_add, ← prod_const (s := D) (2:ℝ), ← prod_div_distrib]
  have h : ∀ i, (1+miss B i)/2 = if i ∈ B then (1/2:ℝ) else 1 := by
    intro i
    by_cases hi : i ∈ B <;> norm_num [miss, hi]
  simp_rw [h]
  rw [prod_ite]
  simp [filter_mem_eq_inter]

theorem count (P T : Finset V) (k : ℕ) :
    (∑ B ∈ P.powersetCard k, ∏ i ∈ T, miss B i) =
      (((P \ T).card).choose k : ℝ) := by
  have part (B : Finset V) : (∏ i ∈ T, miss B i) =
      if Disjoint B T then (1:ℝ) else 0 := by
    split_ifs with h
    · exact prod_eq_one (fun i hi => if_neg (disjoint_right.mp h hi))
    · obtain ⟨i,hb,ht⟩ := not_disjoint_iff.mp h
      exact prod_eq_zero ht (if_pos hb)
  have sets : (P.powersetCard k).filter (fun B => Disjoint B T) =
      (P \ T).powersetCard k := by
    ext B
    simp only [mem_filter, mem_powersetCard, subset_sdiff]
    tauto
  simp_rw [part]
  rw [sum_boole, sets, card_powersetCard]

theorem half_moment (P D : Finset V) (h : D ⊆ P) (k : ℕ) (hk : k ≤ P.card) :
    (∑ B ∈ P.powersetCard k, (1/2:ℝ)^(D ∩ B).card) ≤
      (P.card.choose k : ℝ) * (1 - (k:ℝ)/(2*P.card))^D.card := by
  let b := 1 - (k:ℝ)/P.card
  calc
    _ = (∑ T ∈ D.powerset, (((P \ T).card).choose k : ℝ)) / 2^D.card := by
      simp_rw [product]
      rw [← sum_div, sum_comm]
      simp_rw [count]
    _ ≤ (∑ T ∈ D.powerset, (P.card.choose k : ℝ) * b^T.card) / 2^D.card := by
      apply div_le_div_of_nonneg_right _ (by positivity)
      refine sum_le_sum ?_
      intro T ht
      have hs := (mem_powerset.mp ht).trans h
      rw [card_sdiff hs]
      exact avoidance hk (card_le_card hs)
    _ = _ := by
      have total : (∑ T ∈ D.powerset, b^T.card) = (1+b)^D.card := by
        simpa using (prod_one_add (f := fun _ => b) D).symm
      have scalar : (1+b)/2 = 1-(k:ℝ)/(2*P.card) := by
        unfold b
        rw [div_mul_eq_div_div, div_right_comm]
        ring
      rw [← mul_sum, total, mul_div_assoc, ← div_pow, scalar]

#print axioms half_moment

end Sample
