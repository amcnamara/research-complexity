import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith

/-! Algebra for the two-level test in the hour-one report. -/

namespace VariationAudit
open Finset
noncomputable section
variable {I J : Type} [Fintype I] [Fintype J]

/-- Every support price has the same difference across word columns in every group. -/
theorem center (u x y z w : I → ℝ) (a b c d : ℝ)
    (hx : ∑ i, u i * x i = a + c) (hy : ∑ i, u i * y i = b + c)
    (hz : ∑ i, u i * z i = a + d) (hw : ∑ i, u i * w i = b + d) :
    ∑ i, u i * (x i - y i - (z i - w i)) = 0 := by
  simp only [mul_sub, sum_sub_distrib]
  linarith

/-- A whole span of overlapping signed pieces makes zero payment at this cell. -/
theorem span_obstruction {V : Type} [AddCommGroup V] [Module ℝ V]
    (f : V →ₗ[ℝ] ℝ) (L : Set V) (u : V)
    (kill : ∀ v ∈ L, f v = 0) (mass : f u = 2) :
    u ∉ Submodule.span ℝ L := by
  have incl : Submodule.span ℝ L ≤ LinearMap.ker f :=
    Submodule.span_le.mpr (fun v hv => LinearMap.mem_ker.mpr (kill v hv))
  intro hu
  have zero := LinearMap.mem_ker.mp (incl hu)
  linarith

/-- If every residual against pivot coordinates vanishes at the cell, the
    true price relation would have zero value there. -/
theorem pivot_obstruction (u y : I → ℝ) (a : I → J → ℝ) (z : J → ℝ)
    (cancel : ∀ j, ∑ i, u i * a i j = 0)
    (mass : ∑ i, u i * y i = 2) :
    ¬ (∀ i, y i = ∑ j, a i j * z j) := by
  intro h
  have zero : ∑ i, u i * y i = 0 := by
    simp_rw [h, mul_sum, ← mul_assoc]
    rw [sum_comm]
    simp_rw [← sum_mul, cancel, zero_mul, sum_const_zero]
  linarith

#print axioms VariationAudit.center
#print axioms VariationAudit.span_obstruction
#print axioms VariationAudit.pivot_obstruction
end
end VariationAudit
