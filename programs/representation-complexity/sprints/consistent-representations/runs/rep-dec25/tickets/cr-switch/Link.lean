import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Real.Basic

/-! Cross products and the two excursions for a fixed positive link.
    The hypotheses are local matrix consequences in link.md. -/

namespace SwitchLink

open Matrix
variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℝ

/-- The mixed coefficient of the two outgoing rows is a right multiple
    of the incoming cross product, with no discarded path weights. -/
theorem carry (K G H : Mat) (s t : ℝ)
    (h : Kᵀ * G = -(Gᵀ * K)) (g : G * Gᵀ = 1) :
    s • K + t • (G * Kᵀ * Hᵀ) = K * (s • (1:Mat) - t • (Gᵀ * Hᵀ)) := by
  have h1 : G * Kᵀ = -(K * Gᵀ) := by
    have aux := congrArg (fun X => G * X * Gᵀ) h
    dsimp at aux
    rw [← mul_assoc G Kᵀ, mul_assoc (G * Kᵀ), g, mul_one, mul_neg,
        ← mul_assoc G Gᵀ, g, one_mul, neg_mul] at aux
    exact aux
  rw [h1, neg_mul, smul_neg, ← sub_eq_add_neg, mul_sub, Matrix.mul_smul, mul_one,
      Matrix.mul_smul, mul_assoc]

omit [DecidableEq ι] in
/-- Congruence for the cross comparison under the common right factor. -/
theorem keep (K L D : Mat) (h : Kᵀ * L = -(Lᵀ * K)) :
    (K * D)ᵀ * (L * D) = -((L * D)ᵀ * (K * D)) := by
  rw [transpose_mul, transpose_mul]
  rw [mul_assoc, mul_assoc, ← mul_assoc Kᵀ L D, h, neg_mul, mul_neg,
      mul_assoc Lᵀ K D]

/-- First entry X, second exit Y, third exit Z and second stay W.
    The second excursion need not be skew. -/
theorem triple (X Y Z W : Mat)
    (xx : Xᵀ = -X) (yy : Yᵀ = -Y) (zz : Zᵀ = -Z)
    (xx1 : X * X = -1)
    (yx : X * Y = -(Y * X)) (zx : X * Z = -(Z * X)) (zy : Y * Z = -(Z * Y))
    (wx : X * W = W * X) (wx' : X * Wᵀ = Wᵀ * X) (wz : Wᵀ * Z = Z * Wᵀ) (wy : Wᵀ * Y = Y * W) :
    (Y * X)ᵀ = -(Y * X) ∧ (Z * W * X)ᵀ = -(Z * Wᵀ * X) ∧
    (Y * X) * (Z * W * X) = (Z * W * X)ᵀ * (Y * X) := by
  have hb : (Z * W * X)ᵀ = -(Z * Wᵀ * X) := by
    rw [transpose_mul, transpose_mul, xx, zz, mul_neg, neg_mul_neg,
      wz, ← mul_assoc, zx, neg_mul, mul_assoc Z, wx', ← mul_assoc Z]
  refine ⟨?_, hb, ?_⟩
  · rw [transpose_mul, xx, yy, neg_mul_neg, yx]
  · rw [hb]
    calc
      _ = Y * ((X * Z) * (W * X)) := by simp only [mul_assoc]
      _ = -(Y * (Z * (W * (X * X)))) := by
        rw [zx, neg_mul, mul_neg, mul_assoc Z, ← mul_assoc X W X, wx, mul_assoc W]
      _ = -(Z * (Wᵀ * Y)) := by
        rw [xx1, mul_neg, mul_one, mul_neg, mul_neg, neg_neg, ← mul_assoc, zy, neg_mul,
          wy, mul_assoc Z]
      _ = -(Z * Wᵀ * X) * (Y * X) := by
        rw [neg_mul, mul_assoc (Z * Wᵀ), ← mul_assoc X Y X, yx, neg_mul, mul_assoc Y,
          xx1, mul_neg Y, mul_one, neg_neg, mul_assoc Z]

#print axioms carry
#print axioms keep
#print axioms triple

end SwitchLink
