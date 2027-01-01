import Mathlib.Topology.Separation.Basic
import Mathlib.Topology.Compactness.Compact
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SquareSynthesis

/-- A nonzero matrix satisfying the quadratic minors is decomposable. -/
theorem decomposable {I J : Type} (M : I → J → ℝ) {i : I} {j : J}
    (h : M i j ≠ 0) (minors : ∀ a b, M a b * M i j = M a j * M i b) :
    ∃ u : I → ℝ, ∃ v : J → ℝ, ∀ a b, M a b = u a * v b := by
  refine ⟨fun a => M a j, fun b => M i b / M i j, fun a b => ?_⟩
  rw [← mul_div_assoc, ← minors, mul_div_cancel_right₀ _ h]

/-- Flip one exterior bit in the chosen Fourier label missing from a competitor. -/
theorem cancel {E : Type} [Fintype E] (flip : E ≃ E) (chi f : E → ℝ)
    (neg : ∀ e, chi (flip e) = -chi e) (inv : ∀ e, f (flip e) = f e) :
    ∑ e, chi e * f e = 0 := by
  have h := Equiv.sum_comp flip (fun e => chi e * f e)
  simp only [neg, inv, neg_mul, Finset.sum_neg_distrib] at h
  linarith

/-- The surviving block coefficients separate the global sum and the diagonal. -/
theorem aggregate {J : Type} [Fintype J] (a b : J → ℝ) :
    (∑ i, ∑ j, a i * b j) - (∑ i, a i * b i) =
    (∑ i, a i) * (∑ j, b j) - (∑ i, a i * b i) := by
  rw [Finset.sum_mul]
  simp only [Finset.mul_sum]

/-- Uniform absence of a witness persists near the given parameter when the
ambient witness space is fixed and compact. -/
theorem no_witness_open {X W : Type} [TopologicalSpace X] [TopologicalSpace W]
    [CompactSpace W] {I : Type} {Y : Type} [TopologicalSpace Y] [T1Space Y]
    (f : I → X × W → Y) (g : I → Y) (cont : ∀ i, Continuous (f i)) :
    IsOpen {x : X | ¬ ∃ w : W, ∀ i, f i (x,w) = g i} := by
  let bad := ⋂ i, (f i) ⁻¹' {g i}
  have hc : IsClosed bad :=
    isClosed_iInter fun i => isClosed_singleton.preimage (cont i)
  have hop := (isClosedMap_fst_of_compactSpace bad hc).isOpen_compl
  convert hop using 1
  ext x
  simp [bad]

#print axioms decomposable
#print axioms cancel
#print axioms aggregate
#print axioms no_witness_open
end SquareSynthesis
