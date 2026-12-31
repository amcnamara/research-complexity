import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

/-! Matrix identities in the second differential obstruction.
V is the graph basis and H its derivative. S, A, B are the value, first
and second derivatives of a symmetric witness. C and Y are derivatives
in a direction whose first derivative accounts for the second one. -/
open Matrix
namespace GridTangent

variable {n t : Type} [Fintype n]

theorem tangent_square
    (S A B C : Matrix n n ℝ) (V H Y : Matrix n t ℝ)
    (hs : Sᵀ = S) (ha : Aᵀ = A) (zero : S * V = 0)
    (first : A * V + S * H = 0)
    (second : B * V + A * H + A * H = C * V + S * Y) :
    Vᵀ * (B - C) * V = Hᵀ * S * H + Hᵀ * S * H := by
  have h₀ : Vᵀ * S = 0 := by
    simpa only [transpose_mul, hs, transpose_zero] using congrArg transpose zero
  have h₁ : Vᵀ * A = -(Hᵀ * S) := by
    simpa only [transpose_mul, ha, hs, transpose_neg] using
      congrArg transpose (eq_neg_of_add_eq_zero_left first)
  have h₂ := congrArg (fun M : Matrix n t ℝ => Vᵀ * M) second
  simp only [Matrix.mul_add, ← Matrix.mul_assoc, h₀, h₁, Matrix.zero_mul,
    Matrix.neg_mul, add_zero] at h₂
  rw [Matrix.mul_sub, Matrix.sub_mul]
  rw [← h₂]
  abel

/-- Polarization on three directions where the compressed squares are
annihilated by a scalar functional invariant under transposition. -/
theorem polarize (f : Matrix t t ℝ →ₗ[ℝ] ℝ)
    (symmetric : ∀ M, f Mᵀ = f M) (S : Matrix n n ℝ) (hs : Sᵀ = S)
    (H K : Matrix n t ℝ)
    (h : f (Hᵀ * S * H) = 0) (k : f (Kᵀ * S * K) = 0)
    (hk : f ((H + K)ᵀ * S * (H + K)) = 0) : f (Hᵀ * S * K) = 0 := by
  have he : f (Kᵀ * S * H) = f (Hᵀ * S * K) := by
    rw [← symmetric (Hᵀ * S * K), transpose_mul, transpose_mul, hs,
      transpose_transpose, ← Matrix.mul_assoc]
  simp only [transpose_add, Matrix.add_mul, Matrix.mul_add, map_add, he, h, k] at hk
  linarith

theorem tangent_codimension (r t m rankB rankForm c : ℕ)
    (high : t ≤ 2 * rankB) (hx : r ≤ m)
    (tensor : rankB * m = rankForm) (isotropic : rankForm ≤ 2*c) :
    r*t ≤ 4*c := by
  have h := Nat.mul_le_mul hx high
  nlinarith

theorem grid_exponent (r t q n l : ℝ) (hr : 1 ≤ r) (hl : 0 ≤ l)
    (wide : 320*l*t ≥ n) (large : 320*l ≤ n)
    (rank : r*t ≤ 4*q) : (4 - 56*q)*l ≤ -n*r/32 := by
  have h := mul_le_mul_of_nonneg_left (show n ≤ 320*l*t from wide) (by linarith : 0 ≤ r)
  have h' := mul_le_mul_of_nonneg_left rank hl
  have hn : 0 ≤ n := by linarith
  have h'' := mul_le_mul_of_nonneg_left hr hn
  linarith

#print axioms tangent_square
#print axioms polarize
#print axioms tangent_codimension
#print axioms grid_exponent
end GridTangent
