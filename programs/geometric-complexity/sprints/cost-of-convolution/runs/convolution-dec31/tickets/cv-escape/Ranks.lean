import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Block

/-! Rank convention in the two-terminal control. The geometric embedding
and the coloring identity for the diagonal coefficients are hand arguments. -/
namespace TerminalRanks
open Matrix Finset
open scoped Matrix

variable {ι K : Type*} [Fintype ι] [LinearOrder ι] [Field K] [DecidableEq K]

/-- The rank counts nonzero coefficients in a unit triangular factorization. -/
theorem zetaRank (Z : Matrix ι ι K) (tri : Z.BlockTriangular id)
    (unit : ∀ i, Z i i = 1) (a : ι → K) :
    (Z * diagonal a * Zᵀ).rank = (univ.filter fun i => a i ≠ 0).card := by
  have hu : IsUnit Z.det := by
    rw [det_of_upperTriangular tri]
    simp [unit]
  have ht : IsUnit Zᵀ.det := by rwa [det_transpose]
  rw [rank_mul_eq_left_of_isUnit_det _ _ ht, rank_mul_eq_right_of_isUnit_det _ _ hu,
    rank_diagonal, Fintype.card_subtype]

/-- If the top column is all ones but its coefficient is zero,
complementing against the all-ones matrix adds exactly one to the rank. -/
theorem rankComplement (Z : Matrix ι ι K) (tri : Z.BlockTriangular id)
    (unit : ∀ i, Z i i = 1) (t : ι) (top : ∀ i, Z i t = 1)
    (a : ι → K) (zero : a t = 0) :
    ((of fun _ _ => (1 : K)) - Z * diagonal a * Zᵀ).rank =
    (Z * diagonal a * Zᵀ).rank + 1 := by
  let d := fun i => if i = t then (1 : K) else 0
  have allOnes : (of fun _ _ => (1 : K)) = Z * diagonal d * Zᵀ := by
    ext i j
    rw [mul_apply]
    simp [mul_diagonal, d, top]
  have supports : (univ.filter fun i => (d - a) i ≠ 0) =
      insert t (univ.filter fun i => a i ≠ 0) := by
    ext i
    by_cases h : i = t
    · simp [h, zero, d]
    · simp [h, d]
  have hdiag : diagonal d - diagonal a = diagonal (d - a) := diagonal_sub d a
  rw [allOnes, ← sub_mul, ← mul_sub, hdiag, zetaRank Z tri unit,
    zetaRank Z tri unit, supports, card_insert_of_not_mem]
  simp [zero]

#print axioms zetaRank
#print axioms rankComplement

end TerminalRanks
