import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace UniversalCheck

/-- Cumulative first disagreement of the forward coupling is charged to the
original ideal masses, even on histories rarely reached without earlier error. -/
theorem coupling {I : Type*} [Fintype I] (n : ℕ)
    (fail : ℕ → ℝ) (live ideal split decode : ℕ → I → ℝ)
    (init : fail 0 = 0)
    (sub : ∀ t < n, ∀ i, live t i ≤ ideal t i)
    (nonneg : ∀ t < n, ∀ i, 0 ≤ split t i + decode t i)
    (step : ∀ t < n, fail (t+1) - fail t ≤
        ∑ i, live t i * (split t i + decode t i)) :
    fail n ≤ ∑ t ∈ range n, ∑ i, ideal t i * (split t i + decode t i) := by
  have add : ∀ t < n, fail (t+1) - fail t ≤
      ∑ i, ideal t i * (split t i + decode t i) := by
    intro t ht
    apply (step t ht).trans
    exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (sub t ht i) (nonneg t ht i)
  have claim := sum_le_sum (s := range n) fun i hi => add i (mem_range.mp hi)
  rw [sum_range_sub, init, sub_zero] at claim
  exact claim

/-- Rate available to replace external seed by charged transmissions. -/
theorem fund {f r s F R C d : ℝ}
    (total : F + R + C ≤ s + f + r + d)
    (forward : F ≤ f + d) (back : R ≤ r + d) (slack : 0 ≤ d) :
    max 0 (C - s) ≤ (f + d - F) + (r + d - R) := by
  apply max_le <;> linarith

#print axioms coupling
#print axioms fund
end UniversalCheck
