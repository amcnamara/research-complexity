import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PrefixCompiler
open Finset

/-- A difference of affine coordinates gives a bound on the full
absolute sum, with no bound needed on the inverse test matrix. -/
theorem coordinates {ι ν : Type*} [Fintype ι] [Fintype ν]
    (c : ι → ℝ) (B : ι → ν → ℝ)
    (basis : ∀ i, ∑ v, |B i v| ≤ 2) :
    (∑ v, |∑ i, c i * B i v|) ≤ 2 * ∑ i, |c i| := by
  apply le_trans (sum_le_sum fun v _ => abs_sum_le_sum_abs _ _)
  rw [sum_comm, mul_sum]
  apply sum_le_sum
  intro i _
  simp only [abs_mul, ← mul_sum]
  rw [mul_comm 2]
  exact mul_le_mul_of_nonneg_left (basis i) (abs_nonneg _)

/-- One layer of the a posteriori TV certificate. K sums over symbols. -/
theorem propagate {ι κ : Type*} [Fintype ι] [Fintype κ]
    (p d cost : ι → ℝ) (q e : κ → ℝ) (K : ι → κ → ℝ)
    (prob : ∀ i, 0 ≤ p i) (update : ∀ j, q j = ∑ i, p i * K i j)
    (localBound : ∀ i, d i ≤ cost i + ∑ j, K i j * e j) :
    ∑ i, p i * d i ≤ (∑ i, p i * cost i) + ∑ j, q j * e j := by
  apply le_trans (sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (localBound i) (prob i))
  simp only [mul_add, sum_add_distrib, mul_sum, update, sum_mul, mul_assoc]
  exact le_of_eq (congrArg (fun x => (∑ i, p i * cost i) + x) (sum_comm))

#print axioms coordinates
#print axioms propagate
end PrefixCompiler
