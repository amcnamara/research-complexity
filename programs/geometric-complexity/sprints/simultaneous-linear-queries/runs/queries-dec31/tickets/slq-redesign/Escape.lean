import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Matrix
namespace SpanEscape
variable {ι : Type} [Fintype ι]

/-- A positive sum of directions nearly invisible to a projector U
    cannot approximate a projector P containing its range. -/
theorem deficit (P U F : Matrix ι ι ℝ) (bound : ℝ)
    (p : P.transpose = P) (u : U.transpose = U) (f : F.transpose = F)
    (pu : P * U = U) (uu : U * U = U)
    (small : trace (U * F) ≤ bound) :
    trace U ≤ trace ((P - F) * (P - F)) + 2 * bound := by
  let X := P - F - U
  have symm : X.transpose = X := by
    unfold X
    rw [transpose_sub, transpose_sub, p, f, u]
  have h : 0 ≤ trace (X.transpose * X) := by
    unfold Matrix.trace
    apply Finset.sum_nonneg
    intro i _
    simp only [diag_apply, Matrix.mul_apply, transpose_apply]
    exact Finset.sum_nonneg fun j _ => mul_self_nonneg (X j i)
  rw [symm] at h
  unfold X at h
  simp only [sub_mul, mul_sub, trace_sub, pu, uu] at h ⊢
  rw [trace_mul_comm U P, pu, trace_mul_comm F U] at h
  linarith only [small, h]

#print axioms deficit
end SpanEscape
