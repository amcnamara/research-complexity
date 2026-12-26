import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Real.Basic

/- The two path operators at a split and at a merge are compared in
   different frames. This is the matrix step of the height argument. -/
namespace Transport
open Matrix
variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℝ

def Skew (A : Mat) : Prop := Aᵀ = -A

omit [DecidableEq ι] in
theorem congruence (A S : Mat) (h : Skew A) : Skew (Sᵀ * A * S) := by
  unfold Skew at *
  rw [transpose_mul, transpose_mul, transpose_transpose, h]
  simp [mul_assoc]

theorem reflect (A S : Mat) (hs : S * Sᵀ = 1) :
    Skew (Sᵀ * A * S) ↔ Skew A := by
  constructor
  · intro h
    have aux (B : Mat) : S * (Sᵀ * B) = B := by rw [← mul_assoc, hs, one_mul]
    have h' := congruence _ Sᵀ h
    simpa only [transpose_transpose, mul_assoc, hs, mul_one, aux] using h'
  · exact congruence A S

/-- The two alternatives have split operators S,T, then a common
    transport W and merge operators M,N. -/
theorem excursion (S T W M N : Mat) (hs : S * Sᵀ = 1) (ht : Sᵀ * S = 1) :
    Skew ((M * W * S)ᵀ * (N * W * T)) ↔
    Skew ((Wᵀ * (Nᵀ * M) * W)ᵀ * (T * Sᵀ)) := by
  rw [← reflect ((Wᵀ * (Nᵀ * M) * W)ᵀ * (T * Sᵀ)) S hs]
  simp only [transpose_mul, transpose_transpose, mul_assoc, ht, mul_one]

/-- A common intervening operator preserves a generator up to sign. -/
theorem conjugate (W A : Mat) (hw : Wᵀ * W = 1)
    (hc : A * W = W * A ∨ A * W = -(W * A)) :
    Wᵀ * A * W = A ∨ Wᵀ * A * W = -A := by
  rw [mul_assoc]
  rcases hc with h | h
  · left
    rw [h, ← mul_assoc, hw, one_mul]
  · right
    rw [h, mul_neg, ← mul_assoc, hw, one_mul]

/- Two factors each preserving the sign class still do so on composition. -/
omit [DecidableEq ι] in
theorem compose (A U V : Mat) (hu : Uᵀ * A * U = A ∨ Uᵀ * A * U = -A)
    (hv : Vᵀ * A * V = A ∨ Vᵀ * A * V = -A) :
    (U * V)ᵀ * A * (U * V) = A ∨ (U * V)ᵀ * A * (U * V) = -A := by
  have h : (U * V)ᵀ * A * (U * V) = Vᵀ * (Uᵀ * A * U) * V := by
    simp only [transpose_mul, mul_assoc]
  rw [h]
  rcases hu with h | h
  · rw [h]
    exact hv
  · rw [h, mul_neg, neg_mul]
    rcases hv with k | k
    · exact Or.inr (congrArg Neg.neg k)
    · left
      rw [k, neg_neg]

#print axioms excursion
#print axioms conjugate
#print axioms compose
end Transport
