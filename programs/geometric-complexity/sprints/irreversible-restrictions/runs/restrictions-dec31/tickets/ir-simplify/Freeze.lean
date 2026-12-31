import Mathlib.RingTheory.AlgebraicIndependent.Defs
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace FrozenSlopes
open MvPolynomial

/-- Apply separately to each square minor of the raw discrepancy matrix.
Only the coefficients of the frozen masks belong to the base field. -/
theorem minor {F σ n : Type*} [Field F] [Algebra F ℝ] [Fintype n] [DecidableEq n]
    (z : σ → ℝ) (hz : AlgebraicIndependent F z) (M : Matrix n n (MvPolynomial σ F))
    (h : ((aeval z : MvPolynomial σ F →ₐ[F] ℝ).mapMatrix M).det = 0)
    (w : σ → ℝ) : ((aeval w : MvPolynomial σ F →ₐ[F] ℝ).mapMatrix M).det = 0 := by
  rw [← AlgHom.map_det] at h ⊢
  have ident : M.det = 0 := by
    apply algebraicIndependent_iff_injective_aeval.mp hz
    rw [h, map_zero]
  rw [ident, map_zero]

variable {I : Type*} [Fintype I]

theorem mean (p d : I → ℝ) (x y : ℝ)
    (hn : ∀ i, 0 ≤ p i) (hp : ∑ i, p i = 1) (hd : ∑ i, p i * d i = 0) :
    max x 0 ≤ ∑ i, p i * max (x + d i * y) 0 := by
  apply max_le
  · calc
      x = ∑ i, p i * (x + d i * y) := by
        simp_rw [mul_add, ← mul_assoc]
        rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul, hp, hd]
        simp
      _ ≤ _ := Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (le_max_left _ _) (hn i)
  · exact Finset.sum_nonneg fun i _ => mul_nonneg (hn i) (le_max_right _ _)

/-- One exceptional row is harmless. Every other omission still gives
an upper bound. The premise here specifies which row may err. -/
theorem omitRow (rows : I → ℝ) (h : ℝ) (p : I → I → ℝ)
    (hn : ∀ i j, 0 ≤ p i j) (diag : ∀ i, p i i = 0)
    (hp : ∀ i, ∑ j, p i j = 1) (lower : ∀ i, h ≤ rows i)
    (r : I) (tight : ∀ j, j ≠ r → rows j = h) :
    IsLeast (Set.range (fun i => ∑ j, p i j * rows j)) h := by
  constructor
  · refine ⟨r, ?_⟩
    calc
      _ = ∑ j, p r j * h := Finset.sum_congr rfl fun j _ => by
        by_cases hj : j = r
        · simp [hj, diag]
        · rw [tight j hj]
      _ = _ := by rw [← Finset.sum_mul, hp, one_mul]
  · rintro _ ⟨i, rfl⟩
    calc
      h = ∑ j, p i j * h := by rw [← Finset.sum_mul, hp, one_mul]
      _ ≤ _ := Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (lower j) (hn i j)

#print axioms minor
#print axioms mean
#print axioms omitRow
end FrozenSlopes
