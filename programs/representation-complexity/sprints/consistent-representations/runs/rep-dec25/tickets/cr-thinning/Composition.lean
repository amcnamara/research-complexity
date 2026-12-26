import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace ClusterNorm

/-- The actions on the same incoming vector have a common energy on
    the diagonal and zero cross inner products. No uniform input is assumed. -/
theorem compose {I J : Type*} [Fintype I] [Fintype J] [DecidableEq J]
    (v : J → ℝ) (G : J → I → ℝ) (E : ℝ)
    (orth : ∀ j k, ∑ i, G j i * G k i = if j = k then E else 0) :
    ∑ i, (∑ j, v j * G j i)^2 = (∑ j, (v j)^2) * E := by
  calc
    _ = ∑ j, ∑ k, v j * v k * ∑ i, G j i * G k i := by
      simp_rw [sq, Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro j _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro k _
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by simp [orth, Finset.sum_mul, sq]

/-- The polynomial need only approximate the square root relatively on
    the support. Both order bounds apply also at a vanished eigenvalue. -/
theorem squareBudget (p z u : ℝ) (hz : 0 ≤ z) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (h₁ : (1-u/3)*z ≤ p) (h₂ : p ≤ (1+u/3)*z) :
    (1-u)*z^2 ≤ p^2 ∧ p^2 ≤ (1+u)*z^2 := by
  have hl : 0 ≤ (1-u/3)*z := mul_nonneg (by linarith) hz
  have a := mul_self_le_mul_self hl h₁
  have b := mul_self_le_mul_self (hl.trans h₁) h₂
  have c := mul_nonneg hu (sq_nonneg z)
  have d := mul_nonneg (sq_nonneg u) (sq_nonneg z)
  have e := mul_nonneg (sub_nonneg.mpr hu') c
  constructor <;> linarith only [a, b, c, d, e]

#print axioms compose
#print axioms squareBudget
end ClusterNorm
