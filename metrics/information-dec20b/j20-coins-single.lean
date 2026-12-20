import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SingleInput
open Finset

/-- The polynomial map has small fibers. The law of its input need
only have a pointwise cap for this step. -/
theorem weighted_fibers {I J : Type*} [Fintype I] [Fintype J] [DecidableEq J]
    (p : I → ℝ) (f : I → J) (w : J → ℝ) (M : ℝ) (d : ℕ)
    (mass : ∀ i, p i ≤ M) (nonneg : 0 ≤ M) (hw : ∀ j, 0 ≤ w j)
    (fibers : ∀ j, #{i | f i = j} ≤ d) :
    ∑ i, p i * w (f i) ≤ d * M * ∑ j, w j := by
  rw [← Finset.sum_fiberwise univ f (fun i => p i * w (f i)), mul_sum]
  refine sum_le_sum ?_
  intro j _
  calc
    _ ≤ ∑ _i ∈ univ.filter (fun i => f i = j), M * w j := by
      apply sum_le_sum
      intro i hi
      rw [(mem_filter.mp hi).2]
      exact mul_le_mul_of_nonneg_right (mass i) (hw j)
    _ ≤ _ := by
      rw [sum_const, nsmul_eq_mul, mul_assoc]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (fibers j)) (mul_nonneg nonneg (hw j))

/-- Paying the full orbit cost handles canonicalization after conditioning. -/
theorem selected {I G : Type*} [Fintype I] [Fintype G] [DecidableEq G]
    (p : I → ℝ) (T : G → I → ℝ) (pick : I → G) (K : ℝ)
    (hp : ∀ i, 0 ≤ p i) (ht : ∀ g i, 0 ≤ T g i)
    (bound : ∀ g, ∑ i, p i * T g i ≤ K) :
    ∑ i, p i * T (pick i) i ≤ Fintype.card G * K := by
  calc
    _ ≤ ∑ i, ∑ g, p i * T g i := by
      apply sum_le_sum
      intro i _
      exact single_le_sum (f := fun g => p i * T g i)
        (fun g _ => mul_nonneg (hp i) (ht g i)) (mem_univ (pick i))
    _ ≤ _ := by
      rw [sum_comm]
      simpa using (sum_le_sum (s := univ) (fun g _ => bound g))

#print axioms weighted_fibers
#print axioms selected
end SingleInput
