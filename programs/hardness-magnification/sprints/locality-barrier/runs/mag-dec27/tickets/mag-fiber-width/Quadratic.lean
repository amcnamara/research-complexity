import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace FiberQuadratic

/-- Every jointly external path survives resetting the two coordinates.
The remaining term can be priced in either extension order. -/
theorem reset {a b ext rest y p h : ℝ}
    (joint : y = ext + rest) (lower : 0 ≤ rest)
    (first : rest ≤ h * a) (second : rest ≤ h * b)
    (near : |ext - p| ≤ h * min a b) :
    |y - p| ≤ 2 * h * min a b := by
  have upper : rest ≤ h * min a b := by
    rcases le_total a b with u | u
    · rwa [min_eq_left u]
    · rwa [min_eq_right u]
  obtain ⟨hl, hu⟩ := abs_le.mp near
  apply abs_le.mpr
  constructor <;> linarith

/-- Collect linear terms on the diagonal, and charge each quadratic term
once in one of its rows. A relative estimate per entry suffices. -/
theorem weighted {I : Type*} (s : Finset I)
    (coef err : I → I → ℝ) (mass : I → ℝ) (h L : ℝ)
    (hn : 0 ≤ h) (nonneg : ∀ i ∈ s, 0 ≤ mass i)
    (row : ∀ i ∈ s, (∑ j ∈ s, |coef i j|) ≤ L)
    (bound : ∀ i ∈ s, ∀ j ∈ s, |err i j| ≤ h * mass i) :
    |∑ i ∈ s, ∑ j ∈ s, coef i j * err i j| ≤ L * h * ∑ i ∈ s, mass i := by
  rw [mul_sum]
  refine le_trans (abs_sum_le_sum_abs _ s) (sum_le_sum ?_)
  intro i hi
  calc
    _ ≤ ∑ j ∈ s, |coef i j * err i j| := abs_sum_le_sum_abs _ s
    _ ≤ ∑ j ∈ s, |coef i j| * (h * mass i) := by
      apply sum_le_sum
      intro j hj
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (bound i hi j hj) (abs_nonneg _)
    _ ≤ L * h * mass i := by
      rw [← sum_mul, mul_assoc L]
      exact mul_le_mul_of_nonneg_right (row i hi) (mul_nonneg hn (nonneg i hi))

#print axioms reset
#print axioms weighted
end FiberQuadratic
