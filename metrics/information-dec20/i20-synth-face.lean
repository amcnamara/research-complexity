import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CircuitRefresh
open Finset

/-- Conditional independence reduces each centered two-site entry to
the product of these local means. -/
theorem cross (a b t : ℝ) :
    ((1-t)*a + t*0) * ((1-t)*b + t*0) = (1-t)^2 * (a*b) := by
  ring

/-- A nonzero null-direction evaluation with positive probability
strictly increases the second moment along that direction. -/
theorem outside {ι : Type*} [Fintype ι] (p h : ι → ℝ) (x : ι)
    (nonneg : ∀ i, 0 ≤ p i) (mass : 0 < p x) (witness : h x ≠ 0) :
    0 < ∑ i, p i * h i^2 := by
  exact lt_of_lt_of_le (mul_pos mass (sq_pos_of_ne_zero witness))
    (single_le_sum (f := fun i => p i*h i^2)
      (fun i _ => mul_nonneg (nonneg i) (sq_nonneg _)) (mem_univ x))

/-- The score term only needs an upper bound on the old trace.
H and L are new and old entropy, M and N sums of marginal entropies. -/
theorem gain (H L M N V B t u : ℝ) (contraction : M-H ≤ N-L)
    (entropy : u ≤ M-N) (ht : 0 ≤ t) (small : t ≤ 1)
    (hb : 0 ≤ B) (score : V ≤ B) :
    u - t*B ≤ (H-L) + ((1-t)^2-1)*V/2 := by
  have pos : 0 ≤ 2*t-t^2 := by nlinarith [mul_nonneg ht (sub_nonneg.mpr small)]
  nlinarith [mul_le_mul_of_nonneg_left score pos, mul_nonneg (sq_nonneg t) hb]

#print axioms cross
#print axioms outside
#print axioms gain
end CircuitRefresh
