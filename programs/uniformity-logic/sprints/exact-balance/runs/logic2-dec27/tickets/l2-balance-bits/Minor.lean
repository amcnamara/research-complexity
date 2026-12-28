import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Tactic.Linarith

/-! Only the active minor of the short-prefix inequalities is used. -/
namespace BalanceBits
open Matrix
variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem projectMinor (A : Matrix ι ι ℤ) (b : ι → ℤ) (x : ι → ℝ)
    (eq : (A.map (Int.castRingHom ℝ)) *ᵥ x = (Int.castRingHom ℝ) ∘ b) (i : ι) :
    ((A.updateCol i b).det : ℝ) = (A.det : ℝ) * x i := by
  let f := Int.castRingHom ℝ
  have change (B : Matrix ι ι ℤ) : (B.det : ℝ) = (B.map f).det := f.map_det B
  rw [change, change, Matrix.map_updateCol]
  change ((A.map f).updateCol i (f ∘ b)).det = _
  rw [← eq, ← Matrix.cramer_apply, Matrix.cramer_eq_adjugate_mulVec,
      Matrix.mulVec_mulVec, Matrix.adjugate_mul, Matrix.smul_mulVec_assoc, Matrix.one_mulVec]
  rfl

/-- Any positive slack in a nonsingular integral active system is at
least the reciprocal of its absolute determinant. -/
theorem slackBound (A : Matrix ι ι ℤ) (b : ι → ℤ) (x : ι → ℝ)
    (eq : (A.map (Int.castRingHom ℝ)) *ᵥ x = (Int.castRingHom ℝ) ∘ b) (i : ι)
    (nz : A.det ≠ 0) (pos : 0 < x i) :
    1 ≤ |(A.det : ℝ)| * x i := by
  rw [← abs_of_pos pos, ← abs_mul, ← projectMinor A b x eq i]
  have num : (A.updateCol i b).det ≠ 0 := by
    have h : ((A.updateCol i b).det : ℝ) ≠ 0 := by
      rw [projectMinor A b x eq i]
      exact mul_ne_zero (by exact_mod_cast nz) pos.ne'
    exact_mod_cast h
  exact_mod_cast Int.one_le_abs num

/-- Apply the relative slack bound to absolute errors without any
lower bound on the mass of the observation. -/
theorem paySlack (det slack mass err : ℝ) (hd : 0 ≤ det)
    (hm : 0 ≤ mass) (hs : 1 ≤ det * slack) (he : slack * mass ≤ err) :
    mass ≤ det * err := by
  calc
    mass = 1 * mass := (one_mul _).symm
    _ ≤ det * slack * mass := mul_le_mul_of_nonneg_right hs hm
    _ ≤ det * err := by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left he hd

#print axioms projectMinor
#print axioms slackBound
#print axioms paySlack
end BalanceBits
