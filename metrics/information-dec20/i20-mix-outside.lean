import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Outside
open Finset

/-- The diagonal of the squared sum is an allowed field. -/
theorem score (a s x diag off : ℝ) (h : x^2 = diag+2*off) :
    -a*(x-s)^2 = -a*diag - 2*a*off + 2*a*s*x - a*s^2 := by
  linear_combination -a * h

/-- With the desired term copied once, control the unnormalized table
uniformly by summing a bound for each other label. -/
theorem excess {ι : Type} (labels : Finset ι) (f : ι → ℝ)
    (p err : ℝ) (j : ι) (hj : j ∈ labels)
    (he : f j = p) (pos : ∀ i ∈ labels, 0 ≤ f i)
    (upper : ∀ i ∈ labels, i ≠ j → f i ≤ p*err) :
    p ≤ ∑ i ∈ labels, f i ∧
    ∑ i ∈ labels, f i ≤ p + (labels.card-1 : ℕ)*(p*err) := by
  classical
  constructor
  · rw [← he]
    exact Finset.single_le_sum pos hj
  · rw [← Finset.add_sum_erase labels f hj, he]
    apply add_le_add le_rfl
    have h : ∑ i ∈ labels.erase j, f i ≤ ∑ _i ∈ labels.erase j, p*err := by
      apply sum_le_sum
      intro i hi
      exact upper i (mem_erase.mp hi).2 (mem_erase.mp hi).1
    simpa only [sum_const, nsmul_eq_mul, card_erase_of_mem hj] using h

#print axioms score
#print axioms excess
end Outside
