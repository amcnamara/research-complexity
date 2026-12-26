import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Average

open Finset
variable {I X : Type*} [Fintype I] [Fintype X]

/-- Positive and negative perturbations of the constrained quadratic cost.
    The linear price cancels. The variable t is the step along a direction. -/
theorem perturb (a b : X → ℝ) (d u z : I → ℝ) (t L D : ℝ)
    (plus : L ≤ (∑ x, (a x + t * b x)^2) +
      2 * (∑ i, d i * ((u i + t * z i) * (1 - (u i + t * z i)))) + t * D)
    (minus : L ≤ (∑ x, (a x - t * b x)^2) +
      2 * (∑ i, d i * ((u i - t * z i) * (1 - (u i - t * z i)))) - t * D)
    (base : L = (∑ x, (a x)^2) + 2 * (∑ i, d i * (u i * (1-u i))))
    (pos : 0 < t) :
    2 * (∑ i, d i * (z i)^2) ≤ ∑ x, (b x)^2 := by
  have hs : (∑ x, (a x + t * b x)^2) + (∑ x, (a x - t * b x)^2) =
      2 * (∑ x, (a x)^2) + 2 * t^2 * (∑ x, (b x)^2) := by
    simp only [mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro x _
    ring
  have hd : (∑ i, d i * ((u i + t * z i) * (1 - (u i + t * z i)))) +
      (∑ i, d i * ((u i - t * z i) * (1 - (u i - t * z i)))) =
      2 * (∑ i, d i * (u i * (1-u i))) - 2 * t^2 * (∑ i, d i * (z i)^2) := by
    simp only [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    ring
  apply le_of_mul_le_mul_left _ (pow_pos pos 2)
  linarith only [plus, minus, base, hs, hd]

/-- The final expectations bound a single list's error and normalized price. -/
theorem joint (H R r err price : ℝ) (h : 0 < H)
    (tail : 1024 * R ≤ H) (rank : 1024^2 * r ≤ H^2)
    (he : 0 ≤ err) (hp : 0 ≤ price)
    (budget : H^2 * (err/4 + price/256) ≤
       2 * H * R + r/2 + H^2 * (1/256 + 1/1024)) :
    err < 1/16 ∧ price < 4 := by
  have hs : 0 < H^2 := pow_pos h 2
  have small : err/4 + price/256 < 1/64 := by
    apply lt_of_mul_lt_mul_left _ hs.le
    linarith only [budget, rank, hs, mul_le_mul_of_nonneg_left tail h.le]
  constructor <;> linarith only [small, he, hp]

#print axioms perturb
#print axioms joint
end Average
