import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Ring

namespace EndpointCheck
open Finset

/-- The weighted gradient modulo row constants pairs only with the
residual from any column reweighting, including ratios equal to zero. -/
theorem dual {X Y : Type} [Fintype X] [Fintype Y]
    (K D G : X → Y → ℝ) (l : X → ℝ) (b : Y → ℝ)
    (row : ∀ x, (∑ y, D x y) = ∑ y, K x y)
    (col : ∀ y, (∑ x, (G x y - l x) * K x y) = 0) :
    (∑ x, ∑ y, G x y * (D x y - K x y)) =
    ∑ x, ∑ y, (G x y - l x) * (D x y - b y * K x y) := by
  have a : (∑ x, ∑ y, l x * (D x y - K x y)) = 0 := by
    apply sum_eq_zero
    intro x _
    rw [← mul_sum, sum_sub_distrib, row x, sub_self, mul_zero]
  have c : (∑ x, ∑ y, (b y - 1) * ((G x y - l x) * K x y)) = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro y _
    rw [← mul_sum, col y, mul_zero]
  apply sub_eq_zero.mp
  refine Eq.trans ?_ ((congrArg₂ (· + ·) a c).trans (add_zero _))
  rw [← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro x _
  rw [← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro y _
  ring

/-- After subtracting the tangent, the unnormalised reference factor
cancels from a column whenever the aggregate mass is correct. -/
theorem refChange {X : Type} [Fintype X]
    (k d : X → ℝ) (a b l : ℝ) (hk : ∑ x, k x = a) (hd : ∑ x, d x = b)
    (t : ℝ) :
    (∑ x, (k x * (t - 1) - d x * l)) - (a * (t - 1) - b*l) = 0 := by
  rw [sum_sub_distrib, ← sum_mul, ← sum_mul, hk, hd, sub_self]

#print axioms dual
#print axioms refChange
end EndpointCheck
