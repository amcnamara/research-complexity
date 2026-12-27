import Mathlib.Data.Matrix.Basic
import Mathlib.Algebra.Field.ZMod

/-! A table substitution supported only on ignored cells. Use subtraction in
the identities so that cancellation does not depend on characteristic. -/
namespace DensePivot
open Matrix

variable {H C R K : Type*} [Fintype R] [CommRing K]

/-- A coefficient row reproduced on the pivot columns by a combination of
pivot rows has zero residual wherever that combination is valid. -/
theorem eliminate [DecidableEq R] (D : Matrix H C K)
    (b : R → H) (p : R → C) (inv : Matrix R R K)
    (left : D.submatrix b p * inv = 1)
    (h : H) (j : C) (a : R → K)
    (pivot : (D.submatrix id p) h = a ᵥ* D.submatrix b p)
    (onCell : D h j = (a ᵥ* D.submatrix b id) j) :
    (D - D.submatrix id p * inv * D.submatrix b id) h j = 0 := by
  have first : (D.submatrix id p * inv) h = a := by
    change ((D.submatrix id p) h ᵥ* inv) = a
    rw [pivot, vecMul_vecMul, left, vecMul_one]
  change D h j - (((D.submatrix id p * inv) h ᵥ* D.submatrix b id) j) = 0
  rw [first, onCell, sub_self]

/-- The modified difference is realized by changing only the pivot cells.
The inclusion matrix J sends the correction to the chosen coordinates. -/
theorem realize [Fintype C] (D : Matrix H C K) (J : Matrix C R K)
    (A : Matrix R C K) (Y : C → K) :
    D *ᵥ (Y - J *ᵥ (A *ᵥ Y)) = (D - D * J * A) *ᵥ Y := by
  rw [mulVec_sub, sub_mulVec, mulVec_mulVec, mulVec_mulVec]

theorem ignored (J : Matrix C R K) (Y : C → K) (u : R → K)
    (i : C) (outside : ∀ r, J i r = 0) :
    (Y - J *ᵥ u) i = Y i := by
  simp [mulVec, dotProduct, outside]

#print axioms eliminate
#print axioms realize
#print axioms ignored

end DensePivot
