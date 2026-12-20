import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Finset
namespace GraphRows

variable {I K : Type*} [Fintype I] [Fintype K]

/-- Cauchy on the intersection of a pair of row supports. -/
lemma sparseDot (f g : K → ℝ) (b : ℝ) (s : Finset K)
    (hs : (s.card : ℝ) ≤ b) (hz : ∀ j ∉ s, f j * g j = 0) :
    (∑ j, f j * g j)^2 ≤ b * ∑ j, f j ^ 2 * g j ^ 2 := by
  have eq : (∑ j ∈ s, f j * g j) = ∑ j, f j * g j :=
    sum_subset (subset_univ _) (fun j _ hj => hz j hj)
  have cs := sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) (fun j => f j * g j)
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one, mul_pow, eq] at cs
  have pos := fun j => mul_nonneg (sq_nonneg (f j)) (sq_nonneg (g j))
  refine cs.trans (mul_le_mul hs ?_ (sum_nonneg fun j _ => pos j)
    ((Nat.cast_nonneg _).trans hs))
  exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun j _ _ => pos j)

/-- Fourth moment bound in one row. Up to two rows occupy the same block.
R and C are upper bounds on squared row and column norms. -/
theorem fourth (B : I → K → ℝ) (i : I) (same : Finset I)
    (R C b : ℝ) (hb : 0 ≤ b)
    (rows : ∀ j, (∑ k, B j k ^ 2) ≤ R)
    (cols : ∀ k, (∑ j, B j k ^ 2) ≤ C)
    (small : (same.card : ℝ) ≤ 2)
    (overlap : ∀ j ∉ same, ∃ s : Finset K, (s.card : ℝ) ≤ b ∧
      ∀ k ∉ s, B i k * B j k = 0) :
    (∑ j, (∑ k, B i k * B j k)^2) ≤
       2 * (∑ k, B i k ^ 2) * R + b * (∑ k, B i k ^ 2) * C := by
  classical
  let a := ∑ k, B i k ^ 2
  have ha : 0 ≤ a := sum_nonneg fun _ _ => sq_nonneg _
  have hR := ha.trans (rows i)
  have h (j : I) : (∑ k, B i k * B j k)^2 ≤
      (if j ∈ same then a*R else 0) + b * ∑ k, B i k ^ 2 * B j k ^ 2 := by
    by_cases hj : j ∈ same
    · rw [if_pos hj]
      exact (sum_mul_sq_le_sq_mul_sq univ (B i) (B j)).trans
        ((mul_le_mul_of_nonneg_left (rows j) ha).trans
        (le_add_of_nonneg_right (mul_nonneg hb
         (sum_nonneg fun _ _ => mul_nonneg (sq_nonneg _) (sq_nonneg _)))))
    · obtain ⟨s, hs, hz⟩ := overlap j hj
      rw [if_neg hj, zero_add]
      exact sparseDot (B i) (B j) b s hs hz
  refine (sum_le_sum (s := univ) fun j _ => h j).trans ?_
  rw [sum_add_distrib, ← sum_filter, ← mul_sum univ _ b, sum_comm (f :=
    fun j k => B i k ^ 2 * B j k ^ 2)]
  simp only [filter_mem_eq_inter, univ_inter, sum_const, nsmul_eq_mul]
  apply add_le_add
  · rw [mul_assoc (2 : ℝ)]
    exact mul_le_mul_of_nonneg_right small (mul_nonneg ha hR)
  · rw [mul_assoc b, sum_mul]
    simp_rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left
      (sum_le_sum fun k _ => mul_le_mul_of_nonneg_left (cols k) (sq_nonneg _)) hb

#print axioms fourth
end GraphRows
