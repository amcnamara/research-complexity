import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace AdaptiveScore
open Finset
variable {A : Type} [Fintype A]

/-- Center both numerators to leave a product of oscillations.
The remaining term charges only the deviation of the weight from one. -/
theorem doubleCenter (f g R : A → A → ℝ) (a b : A)
    (hf : ∀ y, ∑ x, f x y = 0) (hg : ∀ x, ∑ y, g x y = 0) :
    ∑ x, ∑ y, f x y * g x y * R x y =
    ∑ x, ∑ y, ((f x y - f x b) * (g x y - g a y) +
      f x y * g x y * (R x y - 1)) := by
  have u : ∑ x, ∑ y, f x b * g x y = 0 := by simp_rw [← mul_sum, hg, mul_zero, sum_const_zero]
  have v : ∑ x, ∑ y, f x y * g a y = 0 := by
    rw [sum_comm]; simp_rw [← sum_mul, hf, zero_mul, sum_const_zero]
  have w : ∑ x, ∑ y, f x b * g a y = 0 := by simp_rw [← mul_sum, hg, mul_zero, sum_const_zero]
  conv_lhs =>
    rw [← sub_zero (∑ x, ∑ y, f x y * g x y * R x y), ← u]
  rw [← sub_zero (_ - _), ← v, ← add_zero (_ - _), ← w]
  simp_rw [← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro x _
  apply sum_congr rfl
  intro y _
  ring

theorem cross (f g R : A → A → ℝ) (a b : A)
    (hf : ∀ y, ∑ x, f x y = 0) (hg : ∀ x, ∑ y, g x y = 0)
    (u v w : ℝ)
    (hu : ∀ x y, |f x y - f x b| ≤ u) (hv : ∀ x y, |g x y - g a y| ≤ v)
    (fu : ∀ x y, |f x y| ≤ 1) (gv : ∀ x y, |g x y| ≤ 1)
    (rwgt : ∀ x y, |R x y - 1| ≤ w) :
    |∑ x, ∑ y, f x y * g x y * R x y| ≤
      ∑ _x : A, ∑ _y : A, (u*v + w) := by
  rw [doubleCenter f g R a b hf hg]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun x _ => (abs_sum_le_sum_abs _ _).trans ?_
  refine sum_le_sum fun y _ => (abs_add_le _ _).trans ?_
  simp only [abs_mul]
  apply add_le_add
  · exact mul_le_mul (hu x y) (hv x y) (abs_nonneg _) ((abs_nonneg _).trans (hu x y))
  · simpa using mul_le_mul (mul_le_mul (fu x y) (gv x y) (abs_nonneg _) zero_le_one)
      (rwgt x y) (abs_nonneg _) (by exact mul_nonneg zero_le_one zero_le_one)

#print axioms cross
end AdaptiveScore
