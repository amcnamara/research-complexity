import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ProfileCost
open Finset

/-- One witness edge per charge. Each draw can only fall there when
    it pays that charge. The edges need not belong to one chain. -/
theorem charge {I D : Type*} [Fintype I] [Fintype D]
    (w : D → ℝ) (left right paid : I → D → ℝ) (base : I → ℝ)
    {p e : ℝ} (hw : ∀ d, 0 ≤ w d)
    (hp : ∀ i d, 0 ≤ paid i d)
    (fall : ∀ i d, left i d - right i d ≤ paid i d)
    (hl : ∀ i, base i + p - e ≤ ∑ d, w d * left i d)
    (hr : ∀ i, (∑ d, w d * right i d) ≤ base i + e) :
    (Fintype.card I : ℝ) * max 0 (p - 2 * e) ≤ ∑ d, w d * ∑ i, paid i d := by
  have each (i : I) : max 0 (p - 2 * e) ≤ ∑ d, w d * paid i d := by
    apply max_le
    · exact sum_nonneg fun d _ => mul_nonneg (hw d) (hp i d)
    calc
      p - 2 * e ≤ (∑ d, w d * left i d) - ∑ d, w d * right i d := by
        linarith [hl i, hr i]
      _ ≤ ∑ d, w d * paid i d := by
        rw [← sum_sub_distrib]
        apply sum_le_sum
        intro d _
        rw [← mul_sub]
        exact mul_le_mul_of_nonneg_left (fall i d) (hw d)
  simp_rw [mul_sum]
  rw [sum_comm]
  simpa only [sum_const, card_univ, nsmul_eq_mul] using
    (sum_le_sum (s := univ) (fun i _ => each i))

/-- Mixing F, the complemented guard and the two constants.
    The final three equations and b are the four acceptance entries. -/
theorem attain {p t : ℝ} (small : 2*p ≤ 1) (ht : 0 ≤ t) (cap : t ≤ p) :
    let r := max 0 (p - 2*t)
    let b := p - t - r
    let a := 1 - r - 2*b
    0 ≤ r ∧ 0 ≤ b ∧ b ≤ t ∧ b ≤ p - t ∧ 0 ≤ a ∧
    a + r + b + b = 1 ∧ r + b = p - t ∧ a + b = 1 - p + t ∧
    a + r + b = 1 - b := by
  have lo : 0 ≤ max 0 (p - 2*t) := le_max_left _ _
  have hi : p - 2*t ≤ max 0 (p - 2*t) := le_max_right _ _
  have ub : max 0 (p - 2*t) ≤ p - t := max_le (by linarith) (by linarith)
  dsimp only
  refine ⟨lo, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

#print axioms charge
#print axioms attain
end ProfileCost
