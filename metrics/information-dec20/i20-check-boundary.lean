import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MaskReview
open Finset

/-- x includes all but the fine component on the fine blank set.
The coarse success depends only on x after the message and tapes are fixed. -/
theorem crossed {X Y : Type*} [Fintype X] [Fintype Y]
    (a : X → ℝ) (b : X → Y → ℝ) (A B : ℝ)
    (h : ∀ x, 0 ≤ a x) (pos : 0 ≤ B)
    (ha : ∑ x, a x ≤ A) (hb : ∀ x, ∑ y, b x y ≤ B) :
    ∑ x, ∑ y, a x * b x y ≤ A*B := by
  apply le_trans _ (mul_le_mul_of_nonneg_right ha pos)
  rw [sum_mul]
  refine sum_le_sum fun x _ => ?_
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left (hb x) (h x)

/-- First target hit in a cyclic list. There are m+1 slots per cycle.
This bounds the odds after clearing both positive denominators. -/
theorem odds (t b : ℝ) (m : ℕ) (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hb : 1-t ≤ b) :
    ((m:ℝ)+1)*(1-t)*(t^m*(b-(1-t))) ≤
      (1-t^(m+1))*(b-(1-t)) := by
  have h (k : ℕ) : ((k:ℝ)+1)*(1-t)*t^k ≤ 1-t^(k+1) := by
    induction k with
    | zero => simp
    | succ k ih =>
      have inc := mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one ht ht'
        (Nat.le_succ k)) (show 0 ≤ ((k:ℝ)+1)*(1-t) by
          exact mul_nonneg (by positivity) (sub_nonneg.mpr ht'))
      rw [Nat.succ_eq_add_one] at inc
      push_cast
      rw [pow_succ t (k+1)]
      linarith only [ih, inc]
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right (h m) (sub_nonneg.mpr hb)

#print axioms crossed
#print axioms odds
end MaskReview
