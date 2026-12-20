import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OddTransport
open Finset

/-- A finite form of the capped transport using a common full exterior.
The moved/start density ratio is r. The remaining likelihood is x.
The last sum charges small ratios to the original law. -/
theorem cappedSum {I : Type} [Fintype I] (p q r x : I → ℝ)
    (M B : ℝ) (hm : 0 ≤ M) (hb : 0 < B)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i)
    (h : ∀ i, q i = p i * r i) :
    ∑ i, p i * min (r i * x i) M ≤
      (∑ i, q i * min (x i) (M*B)) + ∑ i, if r i * B < 1 then p i * M else 0 := by
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro i _
  by_cases small : x i ≤ M * B
  · rw [min_eq_left small, h, mul_assoc]
    have hx := mul_le_mul_of_nonneg_left (min_le_left (r i * x i) M) (hp i)
    apply hx.trans
    apply le_add_of_nonneg_right
    split
    · exact mul_nonneg (hp i) hm
    · exact le_rfl
  rw [min_eq_right (le_of_not_ge small)]
  by_cases big : 1 ≤ r i * B
  · have hcut := mul_le_mul_of_nonneg_left big (mul_nonneg (hp i) hm)
    have base := mul_le_mul_of_nonneg_left (min_le_right (r i * x i) M) (hp i)
    rw [if_neg (not_lt.mpr big), h]
    nlinarith only [hcut, base]
  · have base := mul_le_mul_of_nonneg_left (min_le_right (r i * x i) M) (hp i)
    rw [if_pos (lt_of_not_ge big)]
    exact base.trans (le_add_of_nonneg_left (mul_nonneg (hq i) (mul_nonneg hm hb.le)))

/-- If a likelihood product is too small, the first ratio must be
small, or the rest is small and the starting density can be charged
to the moved density. -/
theorem lower (p q r x a b : ℝ) (ha : 0 < a)
    (h : q = p * r) (hp : 0 ≤ p) (hb : 0 ≤ b)
    (bad : r*x < a*b) : r < a ∨ (x < b ∧ p ≤ q/a) := by
  by_cases hr : r < a
  · exact Or.inl hr
  right
  have hra := le_of_not_gt hr
  have hr0 := ha.trans_le hra
  constructor
  · exact lt_of_mul_lt_mul_left (bad.trans_le (mul_le_mul_of_nonneg_right hra hb)) hr0.le
  · rw [le_div_iff₀ ha, h]
    exact mul_le_mul_of_nonneg_left hra hp

/-- Opposite shifts bound the odd principal form from either side. -/
theorem parity (H h p n e t : ℝ) (hh : 0 ≤ h)
    (plus : h*H+p ≤ t) (minus : -(h*H)+n ≤ t)
    (hp : -e ≤ p) (hn : -e ≤ n) :
    h*|H| ≤ t+e := by
  rw [← abs_of_nonneg hh, ← abs_mul]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms cappedSum
#print axioms lower
#print axioms parity
end OddTransport
