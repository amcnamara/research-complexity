import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SummaryCheck
open Finset Real

/-- A correction selected after seeing the array is charged at its
information price. p is its joint law with the array, q the product of
the two marginals and w the positive phase test. -/
theorem pay {ι : Type} [Fintype ι] (p q w : ι → ℝ) (c : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 < q i) (hw : ∀ i, 0 < w i)
    (mass : ∑ i, p i = 1) (small : ∑ i, q i * w i ≤ exp (-c)) :
    c ≤ ∑ i, p i * (log (p i / q i) - log (w i)) := by
  have step (i : ι) : p i*c - p i*(log (p i / q i) - log (w i)) ≤
      exp c * (q i * w i) - p i := by
    have t := mul_pos (exp_pos c) (mul_pos (hq i) (hw i))
    rcases (hp i).eq_or_lt with h|h
    · rw [← h, zero_mul, zero_mul, sub_zero, sub_zero]
      exact t.le
    have b := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos t h)) h.le
    rw [sub_mul, div_mul_cancel₀ _ h.ne', one_mul, log_div t.ne' h.ne',
      log_mul (exp_pos c).ne' (mul_pos (hq i) (hw i)).ne', log_exp,
      log_mul (hq i).ne' (hw i).ne'] at b
    rw [log_div h.ne' (hq i).ne']
    linarith
  have u := sum_le_sum (s := univ) (fun i _ => step i)
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, ← mul_sum, mass, one_mul] at u
  have v := mul_le_mul_of_nonneg_left small (exp_pos c).le
  rw [← exp_add, add_neg_cancel, exp_zero] at v
  linarith

theorem lazy (x : ℝ) (h : 0 ≤ x) (h' : x ≤ 4) :
    0 < 1 - 3*x/16 ∧ -log (1-3*x/16) ≤ 3*x/4 := by
  have p : 0 < 1-3*x/16 := by linarith
  refine ⟨p, ?_⟩
  have b := log_le_sub_one_of_pos (inv_pos.mpr p)
  rw [log_inv] at b
  apply b.trans
  rw [inv_eq_one_div, sub_le_iff_le_add, div_le_iff₀ p]
  nlinarith

#print axioms pay
#print axioms lazy
end SummaryCheck
