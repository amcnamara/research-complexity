import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Matrix
namespace SpanOverlap
variable {ι : Type} [Fintype ι]

theorem square (D : Matrix ι ι ℝ) (symm : D.transpose = D) :
    0 ≤ trace (D * D) := by
  have h : 0 ≤ trace (D.transpose * D) := by
    unfold Matrix.trace
    apply Finset.sum_nonneg
    intro i _
    simp only [diag_apply, Matrix.mul_apply, transpose_apply]
    exact Finset.sum_nonneg fun j _ => mul_self_nonneg (D j i)
  rwa [symm] at h

/-- Charge the part of a target covariance missed by the sum of clipped
    projectors. Only the displayed one-sided trace bounds are required. -/
theorem charge (A P G : Matrix ι ι ℝ) (m overlap loss : ℝ)
    (a : A.transpose = A) (p : P.transpose = P) (g : G.transpose = G)
    (pp : P * P = P) (ap : A * P = A) (pg : P * G = G)
    (rank : trace P ≤ m) (reduction : trace G = m - loss)
    (budget : trace (G * G) ≤ m + overlap) :
    6 * trace A ≤ 6 * trace (A * G) + trace (A * A) + 9 * (overlap + 2 * loss) := by
  have h := square (A - (3 : ℝ) • (P - G)) (by
    rw [transpose_sub, transpose_smul, transpose_sub, a, p, g])
  simp only [sub_mul, mul_sub, smul_mul_assoc, mul_smul_comm, trace_sub,
    trace_smul, smul_eq_mul, pp, ap, pg] at h
  rw [trace_mul_comm P A, ap, trace_mul_comm G A, trace_mul_comm G P, pg] at h
  linarith only [rank, reduction, budget, h]

#print axioms square
#print axioms charge
end SpanOverlap
