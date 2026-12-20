import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace DirectSlots
open Finset
variable {X : Type*} [Fintype X]

/-- Posterior normalization for the positive part of the log ratio. -/
theorem normalization (p r : X → ℝ) (q : ℝ) (hq : 0 < q)
    (hr : ∀ x, 0 ≤ r x) (hp : ∀ x, 0 ≤ p x) (hn : ∑ x, p x = 1)
    (h : ∑ x, p x * r x ≤ 2 * q) :
    ∑ x, p x * max 1 (r x / q) ≤ 3 := by
  calc
    _ ≤ ∑ x, (p x + p x * r x / q) := by
      refine sum_le_sum fun x _ => ?_
      rw [mul_div_assoc, ← mul_one_add]
      apply mul_le_mul_of_nonneg_left _ (hp x)
      exact max_le (le_add_of_nonneg_right (div_nonneg (hr x) hq.le))
        (le_add_of_nonneg_left zero_le_one)
    _ ≤ 3 := by
      simp_rw [sum_add_distrib, hn, div_eq_mul_inv, ← sum_mul, ← div_eq_mul_inv]
      have aux : (∑ x, p x * r x) / q ≤ 2 := (div_le_iff₀ hq).mpr h
      linarith

/-- Averaging costs inside a profile group preserves its total charge. -/
theorem pooling (p c : X → ℝ) (h : 0 < ∑ x, p x) :
    ∑ x, p x * ((∑ y, p y * c y) / ∑ y, p y) = ∑ y, p y * c y := by
  rw [← sum_mul, mul_div_cancel₀ _ h.ne']

theorem payment (R t C : ℝ) (hr : 0 ≤ R) (ht : t ≤ 1/2)
    (h : C ≤ R + 2*t*R) : (1-2*t)*C ≤ R := by
  have g : 0 ≤ 1-2*t := by linarith
  nlinarith [mul_le_mul_of_nonneg_left h g,
    mul_nonneg (sq_nonneg t) hr]

#print axioms normalization
#print axioms pooling
#print axioms payment
end DirectSlots
