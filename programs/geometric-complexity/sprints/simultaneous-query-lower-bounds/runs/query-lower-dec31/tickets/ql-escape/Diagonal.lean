import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-!
Weighted change counts on a finite direction space. K counts all three
edge traversals, with the middle edge read in reverse. The integer-grid
translation argument and the sampling estimate are external to this file.
-/
namespace QueryDiagonal
open Finset

variable {ι : Type*} [Fintype ι]

/-- The four colors along the lifted three-edge path may live on
two different copies of the grid. -/
theorem change {α : Type*} [DecidableEq α] (a b c d : α) :
    (if a = d then (0 : ℕ) else 1) ≤ (if a = b then 0 else 1) +
      (if c = b then 0 else 1) + (if c = d then 0 else 1) := by
  split_ifs <;> first | omega | (subst_vars; contradiction)

/-- Second moment update when a fresh sign agrees with a fixed one in
two of three cases. b is the previous mean and s its second moment. -/
theorem update (s b a v : ℝ) (unit : v ^ 2 = 1) :
    (2 * (s + 2*b*(a*v) + a^2) + (s - 2*b*(a*v) + a^2)) / 3 =
      (s - b^2) + 8*a^2/9 + (b + a*v/3)^2 := by
  linear_combination -a^2 / 9 * unit

/-- Sum over directions before normalizing by their number. -/
theorem comparison (q d : ι → ℝ) (K : ι → ι → ℝ) (δ ρ : ℝ)
    (nonneg : ∀ x, 0 ≤ q x)
    (path : ∀ x, d x ≤ δ + ρ * ∑ y, K x y * d y)
    (moment : ∀ y, (∑ x, q x * K x y) = (8 + q y) / 3) :
    (3 - ρ) * (∑ x, q x * d x) ≤ 8 * ρ * (∑ x, d x) + 3 * δ * (∑ x, q x) := by
  have transport :
      (∑ x, q x * ∑ y, K x y * d y) = ∑ y, ((8 + q y) / 3) * d y := by
    simp_rw [mul_sum, ← mul_assoc]
    rw [sum_comm]
    apply sum_congr rfl
    intro y _
    rw [← sum_mul, moment y]
  have step := sum_le_sum (s := (univ : Finset ι)) fun x _ =>
    mul_le_mul_of_nonneg_left (path x) (nonneg x)
  simp_rw [mul_add (q _) δ, mul_left_comm (q _) ρ, sum_add_distrib] at step
  rw [← sum_mul, ← mul_sum, transport] at step
  have formula :
      (∑ y, ((8 + q y) / 3) * d y) =
        (8 * ∑ y, d y) / 3 + (∑ y, q y * d y) / 3 := by
    simp_rw [div_eq_mul_inv, mul_sum, sum_mul, ← sum_add_distrib]
    apply sum_congr rfl
    intro y _
    ring
  rw [formula] at step
  linarith only [step]

#print axioms change
#print axioms update
#print axioms comparison
end QueryDiagonal
