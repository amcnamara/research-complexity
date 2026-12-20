import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ScopeReview
open Finset
variable {I : Type*} [Fintype I]

/-- At one reveal, take c to be an increment vector. Only simultaneous
nonzero increments along nonzero weights count towards the local cap. -/
theorem charge (K : I → I → ℝ) (c r : I → ℝ) (d : ℝ)
    (hd : 0 ≤ d) (hr : ∀ i, 0 ≤ r i)
    (sym : ∀ i j, K i j = K j i)
    (norm : ∀ i, ∑ j, K i j ^ 2 ≤ r i ^ 2)
    (live : I → Finset I)
    (cap : ∀ i, ((live i).card : ℝ) ≤ d^2)
    (support : ∀ i j, K i j * c i * c j ≠ 0 → j ∈ live i) :
    |∑ i, ∑ j, K i j * c i * c j| ≤ d * ∑ i, r i * c i ^ 2 := by
  let w i j := if K i j * c i * c j = 0 then 0 else |K i j|
  have ws (i j) : w i j = w j i := by
    dsimp [w]
    rw [sym i j, mul_right_comm (K j i)]
  have row (i : I) : ∑ j, w i j ≤ d * r i := by
    have aux : (∑ j ∈ live i, |K i j|)^2 ≤ d^2 * r i ^2 := by
      have h := sum_mul_sq_le_sq_mul_sq (live i) (fun _ => (1:ℝ)) (fun j => |K i j|)
      simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one, sq_abs] at h
      apply le_trans h
      apply mul_le_mul (cap i) _ (sum_nonneg (fun j _ => sq_nonneg _)) (sq_nonneg _)
      exact le_trans (sum_le_sum_of_subset_of_nonneg (subset_univ _)
        (fun j _ _ => sq_nonneg _)) (norm i)
    rw [← sum_subset (subset_univ (live i)) (f := w i) (by
      intro j _ hj
      exact if_pos (by by_contra h; exact hj (support i j h)))]
    refine le_trans (sum_le_sum (fun j _ => show w i j ≤ |K i j| by
      dsimp [w]; split <;> simp)) ?_
    nlinarith only [aux, mul_nonneg hd (hr i)]
  have pair (i j : I) : |K i j * c i * c j| ≤
      w i j * (c i ^ 2 / 2) + w j i * (c j ^ 2 / 2) := by
    rw [ws j i]
    dsimp [w]
    split
    · rename_i h
      simp [h]
    · rw [abs_mul, abs_mul]
      have diff := sq_nonneg (|c i|-|c j|)
      rw [sub_sq, sq_abs, sq_abs] at diff
      linarith only [mul_nonneg (abs_nonneg (K i j)) diff]
  refine le_trans (abs_sum_le_sum_abs _ _) ?_
  refine le_trans (sum_le_sum fun i _ => le_trans (abs_sum_le_sum_abs _ _)
    (sum_le_sum fun j _ => pair i j)) ?_
  simp only [sum_add_distrib]
  rw [sum_comm (f := fun i j => w j i * (c j ^ 2 / 2)), mul_sum]
  rw [← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  rw [← sum_mul]
  linarith only [mul_le_mul_of_nonneg_right (row i) (sq_nonneg (c i))]

#print axioms charge
end ScopeReview
