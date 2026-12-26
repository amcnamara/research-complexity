import Mathlib.Data.Matrix.Block
import Mathlib.Data.Matrix.Kronecker
import Mathlib.Data.Real.Basic

/-! Pointwise identities used by the scaled orthogonal matrix construction. -/
open Matrix Kronecker

namespace NormLift
variable {ι κ : Type} [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
variable {a b : ℝ}

def Scales (A : Matrix ι ι ℝ) (x : ℝ) : Prop :=
  Aᵀ * A = x • (1 : Matrix ι ι ℝ) ∧ A * Aᵀ = x • (1 : Matrix ι ι ℝ)

theorem product {A B : Matrix ι ι ℝ} (ha : Scales A a) (hb : Scales B b) :
    Scales (A * B) (a*b) := by
  constructor
  · rw [transpose_mul, ← Matrix.mul_assoc, Matrix.mul_assoc Bᵀ, ha.1,
      Matrix.mul_smul, Matrix.mul_one, Matrix.smul_mul, hb.1, smul_smul]
  · rw [transpose_mul, ← Matrix.mul_assoc, Matrix.mul_assoc A, hb.2,
      Matrix.mul_smul, Matrix.mul_one, Matrix.smul_mul, ha.2, smul_smul, mul_comm b]

omit [Fintype ι] in
private theorem scalar_block (x : ℝ) :
    fromBlocks (x • (1 : Matrix ι ι ℝ)) 0 0 (x • (1 : Matrix ι ι ℝ)) =
      x • (1 : Matrix (ι ⊕ ι) (ι ⊕ ι) ℝ) := by
  simpa only [smul_zero, fromBlocks_one] using
    (fromBlocks_smul x (1 : Matrix ι ι ℝ) 0 0 (1 : Matrix ι ι ℝ)).symm

noncomputable def mix (X Y : Matrix ι ι ℝ) :=
  fromBlocks X Y (-Yᵀ) Xᵀ

theorem block {X Y : Matrix ι ι ℝ} (hx : Scales X a) (hy : Scales Y b)
    (c₁ : Xᵀ * Y = Y * Xᵀ) (c₂ : X * Yᵀ = Yᵀ * X)
    (c₃ : X * Y = Y * X) (c₄ : Xᵀ * Yᵀ = Yᵀ * Xᵀ) :
    Scales (mix X Y) (a+b) := by
  unfold Scales mix
  simp only [fromBlocks_transpose, transpose_neg, transpose_transpose,
    fromBlocks_multiply, Matrix.neg_mul, Matrix.mul_neg, neg_neg,
    hx.1, hx.2, hy.1, hy.2, c₁, c₂, c₃, c₄, add_neg_cancel, neg_add_cancel]
  rw [add_comm (b • (1 : Matrix ι ι ℝ)), ← add_smul, scalar_block]
  exact ⟨rfl, rfl⟩

omit [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ] in
private theorem tr (A : Matrix ι ι ℝ) (B : Matrix κ κ ℝ) :
    (A ⊗ₖ B)ᵀ = Aᵀ ⊗ₖ Bᵀ := rfl

theorem overlap {A : Matrix ι ι ℝ} {B : Matrix κ κ ℝ}
    (ha : Scales A a) (hb : Scales B b) :
    Scales (mix (A ⊗ₖ (1 : Matrix κ κ ℝ)) ((1 : Matrix ι ι ℝ) ⊗ₖ B)) (a+b) := by
  apply block
  · simp only [Scales, tr, transpose_one, ← mul_kronecker_mul, Matrix.mul_one,
      ha.1, ha.2, smul_kronecker, one_kronecker_one, and_self]
  · simp only [Scales, tr, transpose_one, ← mul_kronecker_mul, Matrix.mul_one,
      hb.1, hb.2, kronecker_smul, one_kronecker_one, and_self]
  all_goals simp only [tr, transpose_one, ← mul_kronecker_mul, Matrix.mul_one, Matrix.one_mul]

end NormLift

#print axioms NormLift.product
#print axioms NormLift.overlap
