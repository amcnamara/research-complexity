import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Final obstruction on one common positive exterior. The row M need
only charge atoms where both reference probabilities are positive.
No logarithm of zero is used in a cancellation. -/
noncomputable section
namespace OrientationReview
open Real Finset

variable {X : Type} [Fintype X]

def divergence (m p : X → ℝ) := ∑ x, m x * (log (m x) - log (p x))

theorem bound (m p q : X → ℝ) (a : ℝ) (ha : 0 < a)
    (hm : ∀ x, 0 ≤ m x) (mass : ∑ x, m x = 1)
    (support : ∀ x, 0 < m x → 0 < p x ∧ 0 < q x)
    (small : ∑ x, √(p x * q x) ≤ a) :
    -2 * log a ≤ divergence m p + divergence m q := by
  have atom (x : X) :
      m x * (-2 * log a) + 2 * (m x - √(p x * q x) / a) ≤
      m x * (log (m x) - log (p x)) + m x * (log (m x) - log (q x)) := by
    rcases (hm x).eq_or_lt with zero | pos
    · simp only [← zero, zero_mul, zero_add]
      linarith only [div_nonneg (sqrt_nonneg (p x * q x)) ha.le]
    obtain ⟨hp, hq⟩ := support x pos
    have hpq := mul_pos hp hq
    have frac := div_pos (sqrt_pos.mpr hpq) ha
    have h := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos frac pos)) pos.le
    rw [log_div frac.ne' pos.ne', log_div (sqrt_pos.mpr hpq).ne' ha.ne',
        log_sqrt hpq.le, log_mul hp.ne' hq.ne', mul_sub (m x) (_ / m x),
        mul_div_cancel₀ _ pos.ne'] at h
    linarith only [h]
  have sum_div (f : X → ℝ) : (∑ x, f x) / a = ∑ x, f x / a := by
    simp only [div_eq_mul_inv, sum_mul]
  have total := sum_le_sum (s := univ) fun x _ => atom x
  rw [sum_add_distrib, ← sum_mul, ← mul_sum, sum_sub_distrib, ← sum_div,
      mass, one_mul, sum_add_distrib] at total
  have h := (div_le_one ha).mpr small
  unfold divergence
  linarith only [h, total]

#print axioms OrientationReview.bound
end OrientationReview
