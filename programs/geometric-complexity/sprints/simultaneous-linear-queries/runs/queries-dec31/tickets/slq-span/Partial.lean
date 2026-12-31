import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Matrix
namespace SpanPartial
variable {ι κ : Type} [Fintype ι] [Fintype κ]

theorem square (D : Matrix ι ι ℝ) (symm : D.transpose = D) :
    0 ≤ trace (D * D) := by
  have h : 0 ≤ trace (D.transpose * D) := by
    unfold Matrix.trace
    apply Finset.sum_nonneg
    intro i _
    simp only [diag_apply, Matrix.mul_apply, transpose_apply]
    exact Finset.sum_nonneg fun j _ => mul_self_nonneg (D j i)
  rwa [symm] at h

/-- Square of the compression error on the retained right subspace. -/
theorem compression [DecidableEq κ] (Y : Matrix ι κ ℝ)
    (X : Matrix κ κ ℝ) (proj : X * X = X) :
    let A := Y * X * Y.transpose
    let D := X * (Y.transpose * Y - 1) * X
    trace (D * D) = trace X - 2 * trace A + trace (A * A) := by
  let B := X * Y.transpose
  let C := Y * X
  have bc : X * (Y.transpose * Y) * X = B * C := by
    simp only [B, C, Matrix.mul_assoc]
  have cb : C * B = Y * X * Y.transpose := by
    unfold C B
    rw [← Matrix.mul_assoc, Matrix.mul_assoc Y X X, proj]
  have t : trace (X * (Y.transpose * Y) * X) = trace (Y * X * Y.transpose) := by
    rw [bc, trace_mul_comm, cb]
  have u : trace (X * (Y.transpose * Y) * X * (X * (Y.transpose * Y) * X)) =
      trace (Y * X * Y.transpose * (Y * X * Y.transpose)) := by
    rw [bc, ← cb, Matrix.mul_assoc B C (B * C), trace_mul_comm B]
    simp only [Matrix.mul_assoc]
  dsimp only
  simp only [Matrix.mul_sub, Matrix.mul_one, Matrix.sub_mul, proj, trace_sub, u]
  rw [show X * (Y.transpose * Y) * X * X = X * (Y.transpose * Y) * X by
    rw [Matrix.mul_assoc _ X X, proj]]
  rw [show X * (X * (Y.transpose * Y) * X) = X * (Y.transpose * Y) * X by
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, proj]]
  rw [t]
  linarith only

/-- A partial target supported on the range of summands still charges
    overlap, up to the right Gram error and the loss from clipping. -/
theorem partialCharge [DecidableEq κ] (Y : Matrix ι κ ℝ)
    (X : Matrix κ κ ℝ) (x : X.transpose = X) (xx : X * X = X)
    (P G : Matrix ι ι ℝ) (m overlap loss : ℝ)
    (p : P.transpose = P) (g : G.transpose = G)
    (pp : P * P = P) (ap : Y * X * Y.transpose * P = Y * X * Y.transpose)
    (pg : P * G = G) (rank : trace P ≤ m) (reduction : trace G = m - loss)
    (budget : trace (G * G) ≤ m + overlap) :
    let D := X * (Y.transpose * Y - 1) * X
    trace X ≤ trace (D * D) + 2 * trace (Y * X * Y.transpose * G) + overlap + 2 * loss := by
  let A := Y * X * Y.transpose
  have a : A.transpose = A := by
    unfold A
    rw [transpose_mul, transpose_mul, transpose_transpose, x, Matrix.mul_assoc]
  have h := square (P - G - A) (by rw [transpose_sub, transpose_sub, p, g, a])
  have ap' : A * P = A := ap
  simp only [sub_mul, mul_sub, trace_sub, pp, ap', pg] at h
  rw [trace_mul_comm P A, ap', trace_mul_comm G A, trace_mul_comm G P, pg] at h
  dsimp only
  rw [compression Y X xx]
  change trace X ≤ trace X - 2 * trace A + trace (A * A) + 2 * trace (A * G) + overlap + 2 * loss
  linarith only [rank, reduction, budget, h]

#print axioms compression
#print axioms partialCharge
end SpanPartial
