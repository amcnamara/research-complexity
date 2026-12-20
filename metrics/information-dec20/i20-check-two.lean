import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace TwoReview
open Finset

/-- Paired prefix vectors are independent if the suffix evaluations distinguish
the diagonal word but no shorter words. -/
theorem prefixBound {V : Type*} [AddCommGroup V] [Module ℝ V] [Module.Finite ℝ V]
    {m : ℕ} (v : Fin (m+1) → V) (test : Fin (m+1) → V →ₗ[ℝ] ℝ)
    (diag : ∀ i, test i (v i) ≠ 0)
    (short : ∀ i j, j < i → test i (v j) = 0) :
    m + 1 ≤ Module.finrank ℝ V := by
  classical
  have h : LinearIndependent ℝ v := by
    apply Fintype.linearIndependent_iff.mpr
    intro a s i
    by_contra hi
    let T := univ.filter (fun j => a j ≠ 0)
    have ht : T.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ i,hi⟩⟩
    let k := T.max' ht
    have hk : a k ≠ 0 := (mem_filter.mp (T.max'_mem ht)).2
    have eq := congrArg (test k) s
    simp only [map_sum, map_smul, smul_eq_mul, map_zero] at eq
    rw [sum_eq_single_of_mem k (mem_univ k)] at eq
    · exact (mul_ne_zero hk (diag k)) eq
    intro j _ hj
    by_cases ha : a j = 0
    · rw [ha, zero_mul]
    have hjk : j ≤ k := le_max' T j (mem_filter.mpr ⟨mem_univ j,ha⟩)
    rw [short k j (lt_of_le_of_ne hjk hj), mul_zero]
  simpa using h.fintype_card_le_finrank

theorem signedBudget {b : ℕ} (a : Fin b → ℝ) (h : ∑ i, a i ^ 2 ≤ (b : ℝ)) :
    ∑ i, |a i| ≤ (b : ℝ) := by
  have one (i : Fin b) : 2 * |a i| ≤ a i ^ 2 + 1 := by
    nlinarith only [sq_nonneg (|a i|-1), sq_abs (a i)]
  have bound := sum_le_sum (s := univ) fun i _ => one i
  rw [← mul_sum, sum_add_distrib] at bound
  simp at bound
  linarith

#print axioms TwoReview.prefixBound
#print axioms TwoReview.signedBudget
end TwoReview
