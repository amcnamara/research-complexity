import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Block

namespace TreeJoinRank

open Matrix

variable {I : Type} [Fintype I]

/-- A common-coarsening sum with nonzero weights. Ordering the partitions
    from fine to coarse gives an upper triangular incidence matrix. -/
theorem full [LinearOrder I] (M Z : Matrix I I ℝ) (c : I → ℝ)
    (upper : ∀ i j, j < i → Z i j = 0)
    (unit : ∀ i, Z i i = 1) (nz : ∀ i, c i ≠ 0)
    (join : ∀ i j, M i j = ∑ a, Z i a * c a * Z j a) :
    M.rank = Fintype.card I := by
  have factor : M = Z * diagonal c * Zᵀ := by
    ext i j
    rw [join, Matrix.mul_apply]
    simp only [Matrix.mul_diagonal, Matrix.transpose_apply]
  have tr : Z.BlockTriangular id := fun i j h => upper i j h
  have dz : Z.det = 1 := by simp [Matrix.det_of_upperTriangular tr, unit]
  apply Matrix.rank_of_isUnit
  rw [Matrix.isUnit_iff_isUnit_det, factor, Matrix.det_mul, Matrix.det_mul,
    Matrix.det_transpose, dz, Matrix.det_diagonal, one_mul, mul_one]
  exact isUnit_iff_ne_zero.mpr (Finset.prod_ne_zero_iff.mpr fun i _ => nz i)

/-- The full matrix may include separable corrections for unused vertices
    and the price level. Charge both groups of products only once. -/
theorem charge {J K : Type} [Fintype J] [Fintype K]
    (M : Matrix I I ℝ) (r : M.rank = Fintype.card I)
    (x y : I → J → ℝ) (u v : I → K → ℝ)
    (value : ∀ i j, M i j =
      (∑ a, x i a * y j a) + ∑ b, u i b * v j b) :
    Fintype.card I ≤ Fintype.card J + Fintype.card K := by
  let X : Matrix I (J ⊕ K) ℝ := fun i => Sum.elim (x i) (u i)
  let Y : Matrix (J ⊕ K) I ℝ := fun a j => Sum.elim (y j) (v j) a
  have eq : M = X * Y := by
    ext i j
    rw [value, Matrix.mul_apply, Fintype.sum_sum_type]
    rfl
  rw [← r, eq, ← Fintype.card_sum]
  exact le_trans (Matrix.rank_mul_le_left _ _) (Matrix.rank_le_card_width _)

#print axioms full
#print axioms charge

end TreeJoinRank
