import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeightError
open Finset

variable {X F : Type} [Fintype X] [Fintype F]

/-- The closed origin observation and the signed errors on a partition
    of the boxed height slice. All cell dimensions are allowed. -/
theorem slice (v ε : ℝ) (w e : X → ℝ)
    (origin : |v| ≤ ε) (unit : ∀ x, |w x| = 1) (err : ∀ x, |e x| ≤ ε) :
    |v - ∑ x, w x * e x| ≤ (1 + (Fintype.card X : ℝ)) * ε := by
  have t : |∑ x, w x * e x| ≤ (Fintype.card X : ℝ) * ε := by
    calc
      _ ≤ ∑ x, |w x * e x| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ _x : X, ε := by
        apply sum_le_sum
        intro x _
        simpa [abs_mul, unit] using err x
      _ = _ := by simp
  have h := abs_sub v (∑ x, w x * e x)
  linarith

/-- Exact finite inversion using the interval cancellation hypothesis.
    Works with the zeta matrix or the matrix of join tests. -/
theorem recover [DecidableEq F] (Z M : F → F → ℝ)
    (left : ∀ f i, (∑ g, M f g * Z g i) = if f = i then 1 else 0)
    (δ : F → ℝ) (f : F) :
    ∑ g, M f g * (∑ i, Z g i * δ i) = δ f := by
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [← sum_mul, left]
  simp

/-- Each absolute containment error contributes only on the lower
    interval of the requested face, independently of the other groups. -/
theorem amplification [DecidableEq F] (Z M : F → F → ℝ)
    (left : ∀ f i, (∑ g, M f g * Z g i) = if f = i then 1 else 0)
    (δ A : F → ℝ) (ε : ℝ)
    (control : ∀ g, |∑ i, Z g i * δ i| ≤ A g * ε) (f : F) :
    |δ f| ≤ (∑ g, |M f g| * A g) * ε := by
  conv_lhs => rw [← recover Z M left δ f]
  refine le_trans (abs_sum_le_sum_abs _ _) ?_
  rw [sum_mul]
  apply sum_le_sum
  intro g _
  rw [abs_mul, mul_assoc]
  exact mul_le_mul_of_nonneg_left (control g) (abs_nonneg _)

theorem force (mass sign B : ℝ) (unit : |sign| = 1)
    (small : |mass - sign| ≤ B) (pay : B < 1) : mass ≠ 0 := by
  intro h
  rw [h, zero_sub, abs_neg, unit] at small
  linarith

end WeightError

#print axioms WeightError.slice
#print axioms WeightError.recover
#print axioms WeightError.amplification
#print axioms WeightError.force
