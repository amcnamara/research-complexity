import Mathlib.Analysis.MeanInequalities
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two finite estimates used after Gaussian integration by parts in rank.md.
The weights of the row and column estimates are different.
-/

open Finset
namespace SLQRigidity

variable {I : Type*} [Fintype I]

/-- Each crossed term pairs with the term obtained by swapping singular
indices and reversing the index of the differentiated matrix power. -/
theorem reverseBound (f : I → ℝ) (r : I ≃ I) :
    ∑ i, f i * f (r i) ≤ ∑ i, f i ^ 2 := by
  have h : ∑ i, 2 * (f i * f (r i)) ≤ ∑ i, (f i ^ 2 + f (r i) ^ 2) :=
    sum_le_sum fun i _ => by nlinarith [sq_nonneg (f i - f (r i))]
  rw [← mul_sum, sum_add_distrib, r.sum_comp (fun i => f i ^ 2)] at h
  linarith

/-- Take x j equal to the singular value to power 2p-2 and t to the
fraction (p-2-k)/(p-1). This includes the endpoint t = 0. -/
theorem asymmetric (B : I → I → ℝ) (x : I → ℝ) (t L : ℝ)
    (ht : 0 ≤ t) (ht' : t ≤ 1) (hL : 0 < L)
    (hB : ∀ i j, 0 ≤ B i j) (hx : ∀ i, 0 ≤ x i)
    (row : ∀ i, ∑ j, B i j ≤ 1) (col : ∀ j, ∑ i, B i j ≤ L) :
    ∑ i, ∑ j, B i j * (x i ^ (1-t) * x j ^ t) ≤ L ^ t * ∑ i, x i := by
  have pos : 0 ≤ 1 - t := sub_nonneg.mpr ht'
  have point (i j : I) :
      x i ^ (1-t) * x j ^ t ≤ L ^ t * ((1-t) * x i + t * (x j / L)) := by
    have h := Real.geom_mean_le_arith_mean2_weighted pos ht (hx i)
      (div_nonneg (hx j) hL.le) (by ring)
    rw [Real.div_rpow (hx j) hL.le, ← mul_div_assoc] at h
    exact (div_le_iff₀ (Real.rpow_pos_of_pos hL t)).mp h |>.trans_eq (mul_comm _ _)
  have rows : ∑ i, ∑ j, B i j * x i ≤ ∑ i, x i := by
    refine sum_le_sum fun i _ => ?_
    rw [← sum_mul]
    exact (mul_le_mul_of_nonneg_right (row i) (hx i)).trans_eq (one_mul _)
  have cols : ∑ i, ∑ j, B i j * (x j / L) ≤ ∑ j, x j := by
    rw [sum_comm]
    refine sum_le_sum fun j _ => ?_
    rw [← sum_mul]
    exact (mul_le_mul_of_nonneg_right (col j) (div_nonneg (hx j) hL.le)).trans_eq
      (mul_div_cancel₀ _ hL.ne')
  refine le_trans ?_ (mul_le_mul_of_nonneg_left
    (le_trans (add_le_add (mul_le_mul_of_nonneg_left rows pos)
      (mul_le_mul_of_nonneg_left cols ht)) (le_of_eq (show
        (1-t) * (∑ i, x i) + t * (∑ i, x i) = ∑ i, x i by ring)))
    (Real.rpow_pos_of_pos hL t).le)
  simp only [mul_sum, ← sum_add_distrib]
  refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
  exact (mul_le_mul_of_nonneg_left (point i j) (hB i j)).trans_eq (by ring)

#print axioms reverseBound
#print axioms asymmetric
end SLQRigidity
