import Mathlib.Data.Matrix.Kronecker
import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Real.Basic
open Matrix
open scoped Kronecker

namespace Threshold
open Finset

variable {X Y D K : Type} {M : Matrix X Y ℝ}

/-- Restrict the second pair of a grouped square, dividing through on the
    row side only. This needs one positive entry, not a positive matrix. -/
theorem restrictSquare [Fintype K] (i : X) (j : Y) (pos : 0 < M i j)
    (U : Matrix (X × X) K ℝ) (V : Matrix K (Y × Y) ℝ)
    (hu : ∀ x k, 0 ≤ U x k) (hv : ∀ k y, 0 ≤ V k y)
    (sq : M ⊗ₖ M = U * V) :
    ∃ (u : Matrix X K ℝ) (v : Matrix K Y ℝ),
      (∀ x k, 0 ≤ u x k) ∧ (∀ k y, 0 ≤ v k y) ∧ M = u * v := by
  refine ⟨fun x k => U (x,i) k / M i j, fun k y => V k (y,j),
    fun x k => div_nonneg (hu _ _) pos.le, fun k y => hv _ _, ?_⟩
  ext x y
  have e := congrArg (fun A : Matrix (X × X) (Y × Y) ℝ => A (x,i) (y,j)) sq
  simp only [kronecker_apply, mul_apply] at e
  simp only [mul_apply, div_mul_eq_mul_div, ← sum_div]
  exact (eq_div_iff pos.ne').mpr e

variable [Fintype X] [Fintype Y] [Fintype D] [DecidableEq D] [Fintype K]
    (A : Matrix D X ℝ) (B : Matrix Y D ℝ)

theorem width (cert : A * M * B = 1) (U : Matrix X K ℝ) (V : Matrix K Y ℝ)
    (fact : M = U * V) : Fintype.card D ≤ Fintype.card K := by
  have h : (A * U) * (V * B) = 1 := by
    rw [← Matrix.mul_assoc (A * U) V B, Matrix.mul_assoc A U V, ← fact]
    exact cert
  calc
    _ = (1 : Matrix D D ℝ).rank := rank_one.symm
    _ = ((A * U) * (V * B)).rank := by rw [h]
    _ ≤ (A * U).rank := rank_mul_le_left _ _
    _ ≤ _ := rank_le_card_width _

/-- Tensor the certificate. The factors of the square need not split. -/
theorem squareWidth (cert : A * M * B = 1)
    (U : Matrix (X × X) K ℝ) (V : Matrix K (Y × Y) ℝ)
    (fact : M ⊗ₖ M = U * V) :
    Fintype.card D ^ 2 ≤ Fintype.card K := by
  have h : (A ⊗ₖ A) * (M ⊗ₖ M) * (B ⊗ₖ B) = 1 := by
    rw [← mul_kronecker_mul, ← mul_kronecker_mul, cert, one_kronecker_one]
  simpa [Fintype.card_prod, pow_two] using width _ _ h U V fact

#print axioms restrictSquare
#print axioms width
#print axioms squareWidth
end Threshold
