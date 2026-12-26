import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Tactic.Linarith

/-! Stability of the rank test for log values on a line.
    Endpoints may be shared by successive intervals. -/

open Matrix Finset

namespace SwitchDistance

variable {X A : Type} [Fintype X] [Fintype A]

/-- Take row and column differences on the same intervals. -/
theorem difference_rank (H : Matrix X X ℝ) (l r : A → X) :
    (of fun i j => H (r i) (r j) - H (l i) (r j) -
      (H (r i) (l j) - H (l i) (l j))).rank ≤ H.rank := by
  classical
  let D := (1 : Matrix X X ℝ).submatrix r (Equiv.refl X) -
    (1 : Matrix X X ℝ).submatrix l (Equiv.refl X)
  have h := (rank_mul_le_left (D * H) Dᵀ).trans (rank_mul_le_right D H)
  dsimp only [D] at h
  rw [Matrix.sub_mul, one_submatrix_mul, one_submatrix_mul, transpose_sub,
    transpose_submatrix, transpose_submatrix, transpose_one, Matrix.mul_sub,
    mul_submatrix_one, mul_submatrix_one] at h
  exact h

/-- Scale by the large exponent first. A log approximation then has
    small absolute error relative to the unit gaps. -/
theorem distance_rank (H : Matrix X X ℝ) (a : X → ℝ) (l r : A → X)
    (ε : ℝ) (he : 0 ≤ ε)
    (budget : ((Fintype.card A : ℝ) + 1) * (4 * ε) < 2)
    (gaps : ∀ i, a (l i) + 1 ≤ a (r i))
    (sep : ∀ i j, j ≠ i → a (r i) ≤ a (l j) ∨ a (r j) ≤ a (l i))
    (err : ∀ x y, |H x y - (|a x - a y|)| ≤ ε) :
    Fintype.card A ≤ H.rank := by
  classical
  let G : Matrix A A ℝ := of fun i j => H (r i) (r j) - H (l i) (r j) -
    (H (r i) (l j) - H (l i) (l j))
  have bounds (i j : A) :
      |G i j - (|a (r i) - a (r j)| - |a (l i) - a (r j)| -
        (|a (r i) - a (l j)| - |a (l i) - a (l j)|))| ≤ 4 * ε := by
    dsimp only [G, of_apply]
    rw [abs_le]
    constructor <;> linarith only [abs_le.mp (err (r i) (r j)),
      abs_le.mp (err (l i) (r j)), abs_le.mp (err (r i) (l j)),
      abs_le.mp (err (l i) (l j))]
  have hd (i : A) : 2 - 4 * ε ≤ ‖G i i‖ := by
    have b := (abs_le.mp (bounds i i)).2
    have gi := gaps i
    rw [sub_self, sub_self, abs_zero, abs_of_nonpos (by linarith : a (l i) - a (r i) ≤ 0),
      abs_of_nonneg (by linarith : 0 ≤ a (r i) - a (l i))] at b
    rw [Real.norm_eq_abs]
    exact le_trans (by linarith : 2 - 4 * ε ≤ -G i i) (neg_le_abs _)
  have ho (i j : A) (hj : j ≠ i) : ‖G i j‖ ≤ 4 * ε := by
    have b := bounds i j
    have gi := gaps i
    have gj := gaps j
    rw [Real.norm_eq_abs, abs_le]
    rcases sep i j hj with hij | hji
    · rw [abs_of_nonpos (by linarith : a (r i) - a (r j) ≤ 0),
        abs_of_nonpos (by linarith : a (l i) - a (r j) ≤ 0),
        abs_of_nonpos (by linarith : a (r i) - a (l j) ≤ 0),
        abs_of_nonpos (by linarith : a (l i) - a (l j) ≤ 0)] at b
      constructor <;> linarith only [abs_le.mp b]
    · rw [abs_of_nonneg (by linarith : 0 ≤ a (r i) - a (r j)),
        abs_of_nonneg (by linarith : 0 ≤ a (l i) - a (r j)),
        abs_of_nonneg (by linarith : 0 ≤ a (r i) - a (l j)),
        abs_of_nonneg (by linarith : 0 ≤ a (l i) - a (l j))] at b
      constructor <;> linarith only [abs_le.mp b]
  have hn : G.det ≠ 0 := by
    apply det_ne_zero_of_sum_row_lt_diag
    intro i
    calc
      _ ≤ ∑ _j ∈ univ.erase i, 4 * ε :=
        sum_le_sum fun j hj => ho i j (mem_erase.mp hj).1
      _ = ((univ.erase i).card : ℝ) * (4 * ε) := by rw [sum_const, nsmul_eq_mul]
      _ ≤ (Fintype.card A : ℝ) * (4 * ε) :=
        mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_univ _)) (by linarith)
      _ < 2 - 4 * ε := by linarith only [budget]
      _ ≤ _ := hd i
  have hr := G.rank_of_isUnit (G.isUnit_iff_isUnit_det.mpr (isUnit_iff_ne_zero.mpr hn))
  rw [← hr]
  exact difference_rank H l r

#print axioms difference_rank
#print axioms distance_rank

end SwitchDistance
