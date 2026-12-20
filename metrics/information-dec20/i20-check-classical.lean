import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace CapAverage
open Finset

/-- t is the squared displacement threshold. The target cap probability
is bounded by c, the TV error by e. Sum observable tests over time. -/
theorem average (T : ℕ) (a cap : ℕ → ℝ) (t l c e : ℝ)
    (ht : 0 ≤ t) (hend : a 0 - a T ≤ 1)
    (mon : ∀ j < T, a T ≤ a j)
    (detect : ∀ j < T, (a j - l - cap j)*t ≤ a j - a (j+1))
    (transfer : ∀ j < T, cap j ≤ c + e) :
    T * ((a T - l - c - e)*t) ≤ 1 := by
  have step (j : ℕ) (hj : j ∈ range T) :
      (a T - l - c - e)*t ≤ a j - a (j+1) := by
    have h := mem_range.mp hj
    apply le_trans _ (detect j h)
    apply mul_le_mul_of_nonneg_right _ ht
    linarith only [mon j h, transfer j h]
  have h := sum_le_sum step
  rw [sum_const, card_range, nsmul_eq_mul, sum_range_sub'] at h
  exact h.trans hend

#print axioms average
end CapAverage
