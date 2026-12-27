import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Matrix.Block
import Mathlib.LinearAlgebra.Basis.VectorSpace

namespace ZeroCorner
open Matrix

variable {K X Y : Type} [Field K] [AddCommGroup X] [Module K X] [AddCommGroup Y] [Module K Y]

theorem inner (f : X →ₗ[K] Y) : ∃ g : Y →ₗ[K] X, (f.comp g).comp f = f := by
  obtain ⟨s, hs⟩ := f.rangeRestrict.exists_rightInverse_of_surjective f.range_rangeRestrict
  obtain ⟨p, hp⟩ := (LinearMap.range f).subtype.exists_leftInverse_of_injective
    (LinearMap.range f).ker_subtype
  refine ⟨s.comp p, ?_⟩
  apply LinearMap.ext
  intro x
  have h₁ : p (f x) = f.rangeRestrict x := LinearMap.congr_fun hp (f.rangeRestrict x)
  have h₂ : f.rangeRestrict (s (f.rangeRestrict x)) = f.rangeRestrict x :=
    LinearMap.congr_fun hs (f.rangeRestrict x)
  simp only [LinearMap.comp_apply, h₁]
  exact congrArg Subtype.val h₂

variable {m n o p : Type} [Fintype m] [Fintype n] [Fintype o] [Fintype p]

theorem matrix_inner (B : Matrix m n K) : ∃ G : Matrix n m K, B * G * B = B := by
  classical
  obtain ⟨g, hg⟩ := inner (Matrix.toLin' B)
  refine ⟨LinearMap.toMatrix' g, Matrix.toLin'.injective ?_⟩
  rw [Matrix.toLin'_mul, Matrix.toLin'_mul, Matrix.toLin'_toMatrix', hg]

theorem erase (B : Matrix m n K) (C : Matrix o p K) (D : Matrix o n K) :
    (fromBlocks 0 B C (0 : Matrix o n K)).rank ≤ (fromBlocks 0 B C D).rank := by
  classical
  obtain ⟨G,h⟩ := matrix_inner B
  let L := fromBlocks (1 : Matrix m m K) 0 (-(D * G)) (1 : Matrix o o K)
  let R := fromBlocks (1 : Matrix p p K) 0 0 (G * B)
  let T := fromBlocks 0 B C D
  have eq : L * (T * R) = fromBlocks 0 B C (0 : Matrix o n K) := by
    have hB : B * (G * B) = B := by rw [← Matrix.mul_assoc, h]
    simp [L, R, T, Matrix.fromBlocks_multiply, hB, Matrix.mul_assoc]
  rw [← eq]
  exact (rank_mul_le_right L (T * R)).trans (rank_mul_le_left T R)

#print axioms inner
#print axioms matrix_inner
#print axioms erase
end ZeroCorner
