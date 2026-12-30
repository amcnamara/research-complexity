import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- A is reduced incidence.  Z contains real potentials.  W consists of the
   chosen forest rows of the inverse tree matrix, padded by zero. -/
namespace TreePathSlack

open Matrix Finset

variable {E V : Type} [Fintype E] [DecidableEq E] [Fintype V] [DecidableEq V]

/-- Trace identity for every right inverse. The matrix W * A is supported
    on the selected rows and reproduces the columns in S after applying A. -/
theorem balance (S : Finset E) (A : Matrix V E ℝ) (Z W : Matrix E V ℝ)
    (inverse : A * Z = 1)
    (spanS : ∀ f ∈ S, ∀ v, (A * (W * A)) v f = A v f)
    (outside : ∀ e ∉ S, ∀ f, (W * A) e f = 0) :
    trace (W * A) = ∑ f ∈ S, (Z * A) f f +
      ∑ f ∈ Sᶜ, ∑ e ∈ S, (Z * A) f e * (W * A) e f := by
  have split : trace (W * A) = trace ((Z * A) * (W * A)) := by
    rw [trace_mul_comm (Z * A), ← Matrix.mul_assoc, Matrix.mul_assoc W A Z,
      inverse, Matrix.mul_one]
  rw [split, Matrix.trace, ← Finset.sum_add_sum_compl S]
  apply congrArg₂ (· + ·)
  · apply Finset.sum_congr rfl
    intro f hf
    rw [diag_apply, Matrix.mul_assoc, Matrix.mul_apply, Matrix.mul_apply]
    exact Finset.sum_congr rfl fun v _ => by rw [spanS f hf v]
  · apply Finset.sum_congr rfl
    intro f _
    rw [diag_apply, Matrix.mul_apply]
    symm
    apply Finset.sum_subset (Finset.subset_univ S)
    intro e _ he
    rw [outside e he f, mul_zero]

variable {H D : Matrix E E ℝ} {t : E → E → ℝ} {S : Finset E}

/-- One nonnegative contribution for each crossing ordered pair. -/
theorem cross (bounded : ∀ f ∈ Sᶜ, ∀ e ∈ S, |H f e| ≤ t f e)
    (path : ∀ e ∈ S, ∀ f ∈ Sᶜ, |D e f| ≤ 1)
    (f : E) (hf : f ∈ Sᶜ) (e : E) (he : e ∈ S) :
    H f e * D e f ≤ t f e := by
  calc
    _ ≤ |H f e * D e f| := le_abs_self _
    _ = |H f e| * |D e f| := abs_mul _ _
    _ ≤ |H f e| * 1 := mul_le_mul_of_nonneg_left (path e he f hf) (abs_nonneg _)
    _ ≤ _ := by rw [mul_one]; exact bounded f hf e he

/-- The subset inequality and the rigidity of zero path entries at equality.
    Pass the preceding identity as h with H = Z * A and D = W * A. -/
theorem slack (h : trace D = ∑ f ∈ S, H f f +
      ∑ f ∈ Sᶜ, ∑ e ∈ S, H f e * D e f)
    (bounded : ∀ f ∈ Sᶜ, ∀ e ∈ S, |H f e| ≤ t f e)
    (path : ∀ e ∈ S, ∀ f ∈ Sᶜ, |D e f| ≤ 1) :
    trace D ≤ ∑ f ∈ S, H f f + ∑ f ∈ Sᶜ, ∑ e ∈ S, t f e ∧
    (trace D = ∑ f ∈ S, H f f + ∑ f ∈ Sᶜ, ∑ e ∈ S, t f e →
      ∀ f ∈ Sᶜ, ∀ e ∈ S, D e f = 0 → t f e = 0) := by
  have rows (f : E) (hf : f ∈ Sᶜ) :
      ∑ e ∈ S, H f e * D e f ≤ ∑ e ∈ S, t f e :=
    Finset.sum_le_sum (cross bounded path f hf)
  constructor
  · rw [h]
    exact add_le_add le_rfl (Finset.sum_le_sum rows)
  · intro eq f hf e he zero
    by_contra ne
    have strict : H f e * D e f < t f e := by
      apply lt_of_le_of_ne (cross bounded path f hf e he)
      rw [zero, mul_zero]
      exact Ne.symm ne
    have smaller := Finset.sum_lt_sum rows
      ⟨f, hf, Finset.sum_lt_sum (cross bounded path f hf) ⟨e, he, strict⟩⟩
    linarith

#print axioms balance
#print axioms cross
#print axioms slack

end TreePathSlack
