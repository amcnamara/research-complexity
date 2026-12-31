import Mathlib.Data.Fintype.Powerset
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open Finset Real

/-! Independent check of simultaneous selection of a time and a space.
The counted labels may depend on the entire history. Average a generating
function over a *new* independent split of the labels. -/

namespace ResidualCheck
variable {α : Type*} [DecidableEq α] [Fintype α]

private theorem split_average (A : Finset α) :
    (∑ T ∈ (univ : Finset α).powerset, (4/3:ℝ)^(A \ T).card) =
    (2:ℝ)^(Fintype.card α) * (7/6:ℝ)^A.card := by
  let w (i : α) := if i ∈ A then (4/3:ℝ) else 1
  calc
    _ = ∑ T ∈ (univ : Finset α).powerset, (∏ _i ∈ T, (1:ℝ)) *
        ∏ i ∈ univ \ T, w i := by
      refine sum_congr rfl fun T _ => ?_
      unfold w
      rw [prod_const_one, one_mul, prod_ite_mem, sdiff_inter_right_comm,
          univ_inter, prod_const]
    _ = ∏ i, ((1:ℝ) + w i) := (prod_add (fun _ => (1:ℝ)) w univ).symm
    _ = ∏ i, (2 * (if i ∈ A then (7/6:ℝ) else 1)) := by
      refine prod_congr rfl fun i _ => ?_
      unfold w
      split <;> norm_num
    _ = _ := by rw [prod_mul_distrib, prod_const, card_univ, prod_ite_mem, univ_inter, prod_const]

private theorem disjoint_cost (A : Finset α) :
    (∑ T ∈ (univ : Finset α).powerset,
      if Disjoint T A then (4/3:ℝ)^A.card else 0) ≤ (2:ℝ)^(Fintype.card α) := by
  have eq : (univ : Finset α).powerset.filter (fun T => Disjoint T A) = (univ \ A).powerset := by
    ext T
    simp [subset_sdiff]
  rw [← sum_filter, eq, sum_const, card_powerset, nsmul_eq_mul]
  push_cast
  apply le_trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 4/3) (by norm_num : (4:ℝ)/3 ≤ 2) A.card)
    (by positivity))
  rw [← pow_add, card_sdiff_add_card_eq_card (subset_univ A), card_univ]

/-- For a fixed history, Z T is the largest held-out count at a drop
seen in T. The hypothesis is needed only when T meets the counted labels. -/
theorem split (A : Finset α) (Z : Finset α → ℕ)
    (h : ∀ T, ¬Disjoint T A → (A \ T).card ≤ Z T) :
    (2:ℝ)^(Fintype.card α) * (7/6:ℝ)^A.card ≤
      (2:ℝ)^(Fintype.card α) +
        ∑ T ∈ (univ : Finset α).powerset, (4/3:ℝ)^(Z T) := by
  rw [← split_average]
  apply le_trans _ (add_le_add (disjoint_cost A) le_rfl)
  rw [← sum_add_distrib]
  refine sum_le_sum fun T _ => ?_
  split
  · next hd =>
      rw [sdiff_eq_self_of_disjoint hd.symm]
      exact le_add_of_nonneg_right (by positivity)
  · next hd =>
      rw [zero_add]
      exact pow_le_pow_right₀ (by norm_num) (h T hd)

variable {Ω K : Type*} [Fintype Ω] [Fintype K]

/-- Use a sum over the selected system-time pairs. The conditional
moment for each selected pair suffices, without any joint independence. -/
theorem selected [DecidableEq K] (S : Ω → Finset K) (C : Ω → K → ℕ) (Z : Ω → ℕ)
    (L d : ℕ) (size : ∀ w, (S w).card ≤ L*d)
    (chosen : ∀ w, Z w = 0 ∨ ∃ k ∈ S w, Z w ≤ C w k)
    (conditional : ∀ k,
      (∑ w, if k ∈ S w then (4/3:ℝ)^(C w k) else 0) ≤
      ∑ w, if k ∈ S w then (2:ℝ)^d else 0) :
    ∑ w, (4/3:ℝ)^(Z w) ≤ (Fintype.card Ω : ℝ) * (1 + L*d*(2:ℝ)^d) := by
  have step (w : Ω) :
      (4/3:ℝ)^(Z w) ≤ 1 + ∑ k ∈ S w, (4/3:ℝ)^(C w k) := by
    rcases chosen w with h|⟨k,hk,h⟩
    · rw [h, pow_zero]
      exact le_add_of_nonneg_right (sum_nonneg fun _ _ => by positivity)
    · have h' := pow_le_pow_right₀ (show (1:ℝ) ≤ 4/3 by norm_num) h
      apply h'.trans
      apply le_add_of_nonneg_of_le (by norm_num)
      exact single_le_sum (f := fun l => (4/3:ℝ)^(C w l)) (fun _ _ => by positivity) hk
  have left (f : Ω → K → ℝ) :
      (∑ w, ∑ k ∈ S w, f w k) = ∑ k, ∑ w, if k ∈ S w then f w k else 0 := by
    rw [sum_comm (s := (univ : Finset K))]
    simp [sum_ite_mem]
  have cmp : (∑ w, ∑ k ∈ S w, (4/3:ℝ)^(C w k)) ≤ ∑ w, ∑ _k ∈ S w, (2:ℝ)^d := by
    rw [left (fun w k => (4/3:ℝ)^(C w k)), left (fun _ _ => (2:ℝ)^d)]
    exact sum_le_sum fun k _ => conditional k
  calc
    _ ≤ ∑ w, (1 + ∑ k ∈ S w, (4/3:ℝ)^(C w k)) := sum_le_sum fun w _ => step w
    _ ≤ ∑ w, (1 + ∑ _k ∈ S w, (2:ℝ)^d) := by
      rw [sum_add_distrib, sum_add_distrib]
      exact add_le_add le_rfl cmp
    _ ≤ ∑ _w : Ω, (1 + L*d*(2:ℝ)^d) := by
      apply sum_le_sum
      intro w _
      rw [sum_const, nsmul_eq_mul]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_right (by exact_mod_cast size w)
        (by positivity))
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]

private theorem cutoff (L d : ℕ) (hl : 1 ≤ L) (hd : 1 ≤ d) :
    2 + L*d*(2:ℝ)^d ≤ (L:ℝ) * 2^(2*d) := by
  have a : ∀ n : ℕ, (n:ℝ) + 1 ≤ 2^n := by
    intro n
    induction n with
    | zero => norm_num
    | succ n ih =>
      rw [pow_succ, Nat.cast_succ]
      linarith [Nat.cast_nonneg (α := ℝ) n]
  have b : (1:ℝ) ≤ L := by exact_mod_cast hl
  have c : (1:ℝ) ≤ d := by exact_mod_cast hd
  have dd : (2:ℝ) ≤ (L:ℝ) * 2^d := by
    have e : (2:ℝ) ≤ 2^d := by linarith [a d]
    exact e.trans (le_mul_of_one_le_left (by positivity) b)
  rw [two_mul, pow_add]
  linarith only [dd, mul_le_mul_of_nonneg_left (a d) (show 0 ≤ (L:ℝ) * 2^d by positivity)]

private theorem logarithm (M : Ω → ℕ) (L d : ℕ) (hl : 1 ≤ L)
    (h : ∑ w, (7/6:ℝ)^(M w) ≤ (Fintype.card Ω:ℝ) * (L * (2:ℝ)^(2*d))) :
    ∑ w, (M w:ℝ) ≤ (Fintype.card Ω:ℝ) * (25*d + 12*logb 2 L) := by
  let a := log (7/6)
  let b := log ((L:ℝ)*2^(2*d))
  have hr : 0 < (L:ℝ) := by exact_mod_cast hl
  have hb : 0 < (L:ℝ)*2^(2*d) := by positivity
  have ha : 0 < a := log_pos (by norm_num)
  have step (w : Ω) : ((M w:ℝ)*a - b + 1) * ((L:ℝ)*2^(2*d)) ≤ (7/6:ℝ)^(M w) := by
    have g := mul_le_mul_of_nonneg_right (add_one_le_exp ((M w:ℝ)*a - b)) hb.le
    have h₁ : exp b = (L:ℝ)*2^(2*d) := exp_log hb
    rw [exp_sub, h₁, div_mul_cancel₀ _ hb.ne', ← log_pow, exp_log (by positivity), log_pow] at g
    exact g
  have s := (sum_le_sum (s := univ) (fun w _ => step w)).trans h
  rw [← sum_mul] at s
  have z := le_of_mul_le_mul_right s hb
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, sum_const, sum_const,
      card_univ, nsmul_eq_mul, nsmul_eq_mul] at z
  have logtwo := log_pos (show (1:ℝ) < 2 by norm_num)
  have h6 : log 2 ≤ 12*a := by
    have h' := log_le_log (show (0:ℝ) < 2 by norm_num)
      (show (2:ℝ) ≤ (7/6)^12 by norm_num)
    rw [log_pow] at h'
    simpa [a] using h'
  have hb' : b ≤ (25*d + 12*logb 2 L)*a := by
    unfold b
    rw [log_mul hr.ne' (by positivity), log_pow]
    have he : logb 2 L * log 2 = log L := div_mul_cancel₀ _ logtwo.ne'
    have hn : 0 ≤ logb 2 L := logb_nonneg (by norm_num) (by exact_mod_cast hl)
    push_cast
    linarith only [he, mul_le_mul_of_nonneg_left h6 hn,
      mul_le_mul_of_nonneg_left h6 (Nat.cast_nonneg (α := ℝ) d),
      mul_nonneg (Nat.cast_nonneg (α := ℝ) d) ha.le]
  apply le_of_mul_le_mul_right _ ha
  linarith only [z, mul_le_mul_of_nonneg_left hb' (Nat.cast_nonneg (α := ℝ) (Fintype.card Ω))]

/-- The maximum may be chosen after all words have been seen. A w is the
set counted at the maximizing pair. For a fixed split T, use 'selected'
to supply the held-out moment. Handles systems of dimension zero
by the hypothesis that no label can then escape. -/
theorem menu (A : Ω → Finset α) (Z : Ω → Finset α → ℕ) (L d : ℕ)
    (hl : 1 ≤ L) (zero : d = 0 → ∀ w, A w = ∅)
    (detected : ∀ w T, ¬Disjoint T (A w) → (A w \ T).card ≤ Z w T)
    (heldOut : ∀ T, ∑ w, (4/3:ℝ)^(Z w T) ≤
      (Fintype.card Ω:ℝ) * (1 + L*d*(2:ℝ)^d)) :
    ∑ w, ((A w).card:ℝ) ≤ (Fintype.card Ω:ℝ) * (25*d + 12*logb 2 L) := by
  have hl' : 0 ≤ logb 2 L := logb_nonneg (by norm_num) (by exact_mod_cast hl)
  by_cases h0 : d = 0
  · simp only [zero h0, card_empty, Nat.cast_zero, sum_const_zero]
    positivity
  apply logarithm (fun w => (A w).card) L d hl
  let k := (2:ℝ)^(Fintype.card α)
  have sk : ((univ : Finset α).powerset.card:ℝ) = k := by
    rw [card_powerset, card_univ]
    unfold k
    push_cast
    rfl
  have b : ∑ T ∈ (univ : Finset α).powerset, ∑ w, (4/3:ℝ)^(Z w T) ≤
      k * ((Fintype.card Ω:ℝ) * (1 + L*d*(2:ℝ)^d)) := by
    apply (sum_le_sum fun T _ => heldOut T).trans
    rw [sum_const, nsmul_eq_mul, sk]
  have e := sum_le_sum (s := univ) fun w _ => split (A w) (Z w) (detected w)
  rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul, card_univ,
      sum_comm (s := (univ : Finset Ω)) (t := (univ : Finset α).powerset)] at e
  apply le_of_mul_le_mul_left _ (show 0 < k by unfold k; positivity)
  have hk : 0 ≤ k * (Fintype.card Ω:ℝ) := by unfold k; positivity
  have g := mul_le_mul_of_nonneg_left (cutoff L d hl (by omega)) hk
  unfold k at *
  linarith only [e, b, g]

#print axioms ResidualCheck.split
#print axioms ResidualCheck.selected
#print axioms ResidualCheck.menu

end ResidualCheck
