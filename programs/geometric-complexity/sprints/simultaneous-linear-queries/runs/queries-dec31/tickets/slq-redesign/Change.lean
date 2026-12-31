import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SpanChange
open Module Submodule LinearMap

variable {V C : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup C] [Module ℝ C] [FiniteDimensional ℝ C]

/-- On a subspace B of the decoding coefficients, the mask component f
    belongs to the sum S of the signal span and the common kernel. -/
theorem rankLoss (f : C →ₗ[ℝ] V) (B : Submodule ℝ C) (S M : Submodule ℝ V)
    (mask : LinearMap.range f ≤ M) (cancel : ∀ b ∈ B, f b ∈ S) :
    finrank ℝ (LinearMap.range f) + finrank ℝ B ≤
      finrank ℝ C + finrank ℝ ↥(M ⊓ S) := by
  have sub : LinearMap.range (f.comp B.subtype) ≤ M ⊓ S := by
    rintro _ ⟨b, rfl⟩
    exact ⟨mask ⟨b, rfl⟩, cancel b b.property⟩
  have hk : (LinearMap.ker (f.comp B.subtype)).map B.subtype ≤ LinearMap.ker f := by
    rintro _ ⟨b, hb, rfl⟩
    exact LinearMap.mem_ker.mpr (LinearMap.mem_ker.mp hb)
  have h := ((LinearMap.ker (f.comp B.subtype)).equivMapOfInjective B.subtype
    B.subtype_injective).finrank_eq.le.trans (Submodule.finrank_mono hk)
  have h' := Submodule.finrank_mono sub
  have tot := finrank_range_add_finrank_ker f
  have part := finrank_range_add_finrank_ker (f.comp B.subtype)
  omega

#print axioms rankLoss
end SpanChange

namespace SpanChange
open Matrix
variable {ι : Type} [Fintype ι]

/-- A projector P captures the frame G except for squared residual at most
    e. Its dimension deficit gives an ordered overlap lower bound. -/
theorem charge (G P : Matrix ι ι ℝ) (m overlap recovered allowance e : ℝ)
    (g : G.transpose = G) (p : P.transpose = P) (pp : P * P = P)
    (capture : m - e ≤ trace (P * G))
    (dim : trace P + recovered ≤ m + allowance)
    (gram : trace (G * G) ≤ m + overlap) :
    recovered ≤ overlap + allowance + 2 * e := by
  let A := G - P
  have h : 0 ≤ trace (A.transpose * A) := by
    unfold Matrix.trace
    apply Finset.sum_nonneg
    intro i _
    simp only [diag_apply, Matrix.mul_apply, transpose_apply]
    exact Finset.sum_nonneg fun j _ => mul_self_nonneg (A j i)
  unfold A at h
  rw [transpose_sub, g, p] at h
  simp only [sub_mul, mul_sub, trace_sub, pp] at h
  rw [trace_mul_comm G P] at h
  linarith only [capture, dim, gram, h]

#print axioms charge
end SpanChange
