import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Tactic.Ring

namespace AlignedColumns
open Matrix

/-- After fixing a pivot minor, changing the one unknown diagonal
entry in its border changes the determinant by the pivot times
the increment. The row and column sets need not be the same. -/
theorem border {ι : Type*} [Fintype ι] [DecidableEq ι]
    (P : Matrix ι ι ℝ) [Invertible P]
    (B : Matrix ι (Fin 1) ℝ) (C : Matrix (Fin 1) ι ℝ)
    (a d : ℝ) :
    (fromBlocks P B C !![a + d]).det =
    (fromBlocks P B C !![a]).det + d * P.det := by
  rw [det_fromBlocks₁₁, det_fromBlocks₁₁, det_fin_one, det_fin_one]
  change P.det * ((a + d) - (C * ⅟ P * B) 0 0) =
    P.det * (a - (C * ⅟ P * B) 0 0) + d * P.det
  ring

/-- In (11) the bordered minor vanishes. When the product of the
response determinants and the pivot are nonzero, the zero pattern
with the diagonal bit suppressed tells whether that bit was zero. -/
theorem decode {ι : Type*} [Fintype ι] [DecidableEq ι]
    (P : Matrix ι ι ℝ) [Invertible P]
    (B : Matrix ι (Fin 1) ℝ) (C : Matrix (Fin 1) ι ℝ)
    (a Δ e : ℝ) (hp : P.det ≠ 0) (hΔ : Δ ≠ 0)
    (h : (fromBlocks P B C !![a + e * Δ]).det = 0) :
    (fromBlocks P B C !![a]).det = 0 ↔ e = 0 := by
  rw [border] at h
  constructor
  · intro h0
    rw [h0, zero_add] at h
    exact (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hp)).resolve_right hΔ
  · intro he
    simpa [he] using h

#print axioms border
#print axioms decode
end AlignedColumns
