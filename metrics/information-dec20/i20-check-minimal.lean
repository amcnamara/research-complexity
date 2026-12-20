import Mathlib.Data.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! Three real rank-one trace tests suffice for the full complex trace
of the Kraus extension at size two. The sum ranges across all letters. -/
noncomputable section
namespace MinimalReview
open Matrix
abbrev M := Matrix (Fin 2) (Fin 2) ℂ
variable {ι : Type} [Fintype ι]

def channel (K : ι → M) (Z : M) : M := ∑ i, K i * Z * (K i)ᴴ

theorem fullTrace (K : ι → M) (realK : ∀ i, (K i)ᴴ = (K i)ᵀ)
    (left : trace (channel K !![1,0;0,0]) = 1)
    (right : trace (channel K !![0,0;0,1]) = 1)
    (both : trace (channel K !![1,1;1,1]) = 2) (Z : M) :
    trace (channel K Z) = trace Z := by
  let G := ∑ i, (K i)ᵀ * K i
  have sym : Gᵀ = G := by simp only [G, transpose_sum, transpose_mul, transpose_transpose]
  have pair (X : M) : trace (channel K X) = trace (G * X) := by
    unfold channel
    unfold G
    rw [trace_sum, Matrix.sum_mul, trace_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [realK, trace_mul_comm, ← Matrix.mul_assoc]
  rw [pair] at left right both ⊢
  have rev : G 1 0 = G 0 1 := congrArg (fun A : M => A 0 1) sym
  simp [trace, Matrix.mul_apply, Fin.sum_univ_two] at left right both
  have van : G 0 1 = 0 := by
    linear_combination (both - left - right - rev) / 2
  have id : G = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.one_apply, rev, van, left, right]
  rw [id, one_mul]

#print axioms MinimalReview.fullTrace
end MinimalReview
