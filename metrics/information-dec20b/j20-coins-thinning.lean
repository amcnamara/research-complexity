import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ThinnedObservation
open Finset

/-- Weighted directed flips. Each good state has d outgoing arrows,
every state at most one incoming arrow, and the mass ratio costs at most 3. -/
theorem flip {ι : Type*} (s : Finset ι) (p g : ι → ℝ) (w : ι → ι → ℝ) (d : ℝ)
    (pp : ∀ i ∈ s, 0 ≤ p i)
    (mass : ∑ i ∈ s, p i = 1)
    (rows : ∀ i ∈ s, d * g i ≤ ∑ j ∈ s, w i j)
    (cols : ∀ j ∈ s, ∑ i ∈ s, w i j ≤ 1)
    (ratio : ∀ i ∈ s, ∀ j ∈ s, p i * w i j ≤ (3*p j) * w i j) :
    d * (∑ i ∈ s, p i * g i) ≤ 3 := by
  calc
    _ = ∑ i ∈ s, p i * (d * g i) := by
      rw [mul_sum]
      exact sum_congr rfl fun i _ => by ring
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, p i * w i j := by
      apply sum_le_sum
      intro i hi
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (rows i hi) (pp i hi)
    _ ≤ ∑ i ∈ s, ∑ j ∈ s, (3*p j) * w i j :=
      sum_le_sum fun i hi => sum_le_sum fun j hj => ratio i hi j hj
    _ = ∑ j ∈ s, (3*p j) * (∑ i ∈ s, w i j) := by
      rw [sum_comm]
      exact sum_congr rfl fun j _ => (mul_sum _ _ _).symm
    _ ≤ ∑ j ∈ s, 3*p j := by
      apply sum_le_sum
      intro j hj
      exact mul_le_of_le_one_right (mul_nonneg (by norm_num) (pp j hj)) (cols j hj)
    _ = 3 := by rw [← mul_sum, mass, mul_one]

#print axioms flip
end ThinnedObservation
