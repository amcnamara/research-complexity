import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.LinearAlgebra.Trace
import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.Ring

/- The rectangular projector calculation follows the square-matrix
   construction in bit-signed-width/Cap.lean, CappedRank.traceBound
   (snapshot 4e115524d3e2a8ea9409e849668d567129e931f8).
   Here the two applications of Cauchy compare an approximant with a
   different matrix, the indicator of a selected part of one layer. -/
open Matrix Finset
open scoped Matrix
namespace Errors

noncomputable section
variable {ι κ : Type} [Fintype ι] [Fintype κ]

def mass (A : Matrix ι κ ℝ) : ℝ := ∑ i, ∑ j, A i j ^ 2

theorem proj (A : Matrix ι κ ℝ) :
    ∃ P : Matrix ι ι ℝ, Pᵀ = P ∧ P * P = P ∧ P * A = A ∧
      mass P = (A.rank : ℝ) := by
  classical
  let b := EuclideanSpace.basisFun ι ℝ
  let c := EuclideanSpace.basisFun κ ℝ
  let L := toLin c.toBasis b.toBasis
  let V := LinearMap.range (L A)
  let p := V.orthogonalProjection.toLinearMap
  let f := V.subtype.comp p
  let P := LinearMap.toMatrix b.toBasis b.toBasis f
  have hk : p.comp V.subtype = LinearMap.id := by
    apply LinearMap.ext
    intro x
    exact Submodule.orthogonalProjection_mem_subspace_eq_self x
  have hp : P * A = A := by
    apply L.injective
    change toLin _ _ _ = _
    rw [Matrix.toLin_mul c.toBasis b.toBasis b.toBasis, Matrix.toLin_toMatrix]
    apply LinearMap.ext
    intro x
    exact congrArg Subtype.val (DFunLike.congr_fun hk (⟨L A x, x, rfl⟩ : V))
  have hs : Pᵀ = P := by
    have hsymm : f.IsSymmetric := V.orthogonalProjection_isSymmetric
    have hf : LinearMap.adjoint f = f := (LinearMap.isSymmetric_iff_isSelfAdjoint _).mp hsymm
    rw [← Matrix.conjTranspose_eq_transpose_of_trivial]
    exact (LinearMap.toMatrix_adjoint b b f).symm.trans (congrArg _ hf)
  have hi : P * P = P := by
    have hff : f.comp f = f := by
      simp only [f, LinearMap.comp_assoc, ← LinearMap.comp_assoc p V.subtype p, hk,
        LinearMap.id_comp]
    exact (LinearMap.toMatrix_comp b.toBasis b.toBasis b.toBasis f f).symm.trans
      (congrArg _ hff)
  have ht : P.trace = (A.rank : ℝ) := by
    unfold P f
    rw [← LinearMap.trace_eq_matrix_trace, LinearMap.trace_comp_comm', hk,
        LinearMap.trace_id, Matrix.rank_eq_finrank_range_toLin A b.toBasis c.toBasis]
  refine ⟨P, hs, hi, hp, ?_⟩
  have eq : (Pᵀ * P).trace = mass P := by
    simp only [mass, Matrix.trace, diag_apply, mul_apply, transpose_apply, sq]
    rw [sum_comm]
  rw [← eq, hs, hi, ht]

theorem cs (A B : Matrix ι κ ℝ) :
    (Aᵀ * B).trace ^ 2 ≤ mass A * mass B := by
  have eq : (Aᵀ * B).trace = ∑ i, ∑ j, A i j * B i j := by
    simp only [Matrix.trace, diag_apply, mul_apply, transpose_apply]
    rw [sum_comm]
  rw [eq]
  have h := sum_mul_sq_le_sq_mul_sq (univ : Finset (ι × κ))
    (fun x => A x.1 x.2) (fun x => B x.1 x.2)
  simpa only [Fintype.sum_prod_type, mass] using h

theorem mass_trace (A : Matrix ι κ ℝ) : mass A = (Aᵀ * A).trace := by
  simp only [mass, Matrix.trace, diag_apply, mul_apply, transpose_apply, sq]
  rw [sum_comm]

theorem fourth (A T : Matrix ι κ ℝ) :
    (Aᵀ * T).trace ^ 4 ≤ (A.rank : ℝ) * (mass A)^2 * mass (T * Tᵀ) := by
  obtain ⟨P, hs, hi, hp, hr⟩ := proj A
  have right : Aᵀ * P = Aᵀ := by
    simpa only [transpose_mul, hs] using congrArg Matrix.transpose hp
  have cs₁ := cs A (P * T)
  rw [← Matrix.mul_assoc, right] at cs₁
  have cs₂ := cs P (T * Tᵀ)
  have eq : mass (P * T) = (Pᵀ * (T * Tᵀ)).trace := by
    rw [mass_trace, transpose_mul, hs, Matrix.mul_assoc, ← Matrix.mul_assoc P P, hi,
      Matrix.trace_mul_comm, ← Matrix.mul_assoc]
  rw [← eq, hr] at cs₂
  have sqbound := pow_le_pow_left₀ (sq_nonneg _) cs₁ 2
  calc
    _ = ((Aᵀ * T).trace ^ 2)^2 := by ring
    _ ≤ (mass A * mass (P * T))^2 := sqbound
    _ = (mass A)^2 * (mass (P * T))^2 := mul_pow _ _ _
    _ ≤ (mass A)^2 * ((A.rank : ℝ) * mass (T * Tᵀ)) :=
      mul_le_mul_of_nonneg_left cs₂ (sq_nonneg _)
    _ = _ := by ring

theorem four_entries (T : Matrix ι κ ℝ) :
    mass (T * Tᵀ) = ∑ i, ∑ k, ∑ j, ∑ l, (T i j * T k j) * (T i l * T k l) := by
  simp only [mass, Matrix.mul_apply, Matrix.transpose_apply, sq, Finset.sum_mul]
  simp only [Finset.mul_sum]

#print axioms proj
#print axioms fourth
#print axioms four_entries
end
end Errors
