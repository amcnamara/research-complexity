import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

open Matrix
namespace SpanFrame
variable {ι κ ν : Type} [Fintype ι] [Fintype κ] [Fintype ν]

/-- Right multiplication by an inverse Gram factor makes the frame operator
    an orthogonal projection fixing the original columns. -/
theorem whitening [DecidableEq κ] (A : Matrix ι κ ℝ) (C : Matrix κ ν ℝ)
    (h : C * C.transpose * (A.transpose * A) = 1) :
    let G := (A * C) * (A * C).transpose
    G.transpose = G ∧ G * A = A ∧ G * G = G := by
  let G := (A * C) * (A * C).transpose
  have fix : G * A = A := by
    unfold G
    rw [transpose_mul]
    have hh := congrArg (fun X => A * X) h
    simpa only [Matrix.mul_assoc, Matrix.mul_one] using hh
  exact ⟨by rw [transpose_mul, transpose_transpose], fix, by
    change G * ((A * C) * (A * C).transpose) = G
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, fix]⟩

/-- A squared frame error costs at most its trace times a spectral bound
    on the target. The two trace comparisons supply exactly these hypotheses. -/
theorem capture (A P F : Matrix ι ι ℝ) (err : ℝ)
    (pp : P * P = P) (pf : P * F = F) (fp : F * P = F)
    (nonneg : 0 ≤ trace (A * (F * F)))
    (small : trace (A * ((P - F) * (P - F))) ≤ err) :
    trace (A * P) ≤ 2 * trace (A * F) + err := by
  simp only [sub_mul, mul_sub, trace_sub, pp, pf, fp] at small
  linarith only [small, nonneg]

#print axioms whitening
#print axioms capture
end SpanFrame
