import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Policy
open Finset

/-- Averaging the conditional masses for a fixed reference word. -/
theorem planted {E : Type} [DecidableEq E] (F S : Finset E) (w p : ℝ) :
    (∑ i ∈ F, if i ∈ S then w / p else 0) / F.card =
    w * (((F ∩ S).card : ℝ) / (p * F.card)) := by
  have h : F.filter (fun i => i ∈ S) = F ∩ S := by ext; simp
  rw [← sum_filter, h, sum_const, nsmul_eq_mul]
  simp only [div_eq_mul_inv, mul_inv_rev]
  ring

/-- Uniform lower density on the joint exposure event. -/
theorem joint {I : Type} (s : Finset I) (R : I → ℝ) (e : ℝ)
    (he : 0 ≤ e) (hs : (s.card : ℝ)*e ≤ 1/2)
    (ok : ∀ i ∈ s, 1-e ≤ R i) : 1/2 ≤ ∏ i ∈ s, R i := by
  classical
  suffices h : 1-(s.card : ℝ)*e ≤ ∏ i ∈ s, R i by linarith
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    rw [card_insert_of_not_mem ha,Nat.cast_add,Nat.cast_one] at hs ⊢
    have hR := ok a (mem_insert_self a s)
    have ih' := ih (by linarith) (fun i hi => ok i (mem_insert_of_mem hi))
    have ep := mul_nonneg (Nat.cast_nonneg (α := ℝ) s.card) he
    have best := mul_le_mul hR ih' (by linarith) (by linarith)
    rw [prod_insert ha]
    nlinarith [mul_nonneg ep he]

/-- There is no independence assumption on the winning index given y.
The mass w has been set to zero off the reference good event. -/
theorem collect {J Y : Type} [Fintype J] [Fintype Y]
    (w : Y → ℝ) (win : Y → J) (D : J → Y → ℝ)
    (many : 1/2 ≤ ∑ y, w y) (pos : ∀ j y, 0 ≤ D j y)
    (success : ∀ y, w y ≤ 4 * D (win y) y) :
    1/8 ≤ ∑ j, ∑ y, D j y := by
  have bound (y : Y) : w y ≤ 4 * ∑ j, D j y := by
    apply le_trans (success y)
    apply mul_le_mul_of_nonneg_left _ (by norm_num)
    exact single_le_sum (fun j _ => pos j y) (mem_univ (win y))
  have total := sum_le_sum (s := univ) (fun y _ => bound y)
  rw [← mul_sum, sum_comm (f := fun y j => D j y)] at total
  linarith

#print axioms planted
#print axioms joint
#print axioms collect
end Policy
