import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

/-! Two finite steps of the unweighted offset test. -/
namespace Offset

open Module

/-- Four values of one reading. The corresponding output values are 0, t, 0, 0. -/
theorem common (a b r s t f00 f10 f01 f11 : ℝ) (ht : 0 < t)
    (h0 : f10 - f00 = a * t + r) (h1 : f11 - f01 = r)
    (v0 : f01 - f00 = s) (v1 : f11 - f10 = b * (-t) + s) : a = b := by
  apply mul_right_cancel₀ ht.ne'
  linarith

/-- A visible direction in the child supplements all invisible parent directions.
The rank difference is expressed without truncated subtraction. -/
theorem charge {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    (W U : Submodule ℝ V) (c : V →ₗ[ℝ] ℝ) (incl : U ≤ W)
    (u : V) (hu : u ∈ U) (seen : c u ≠ 0) :
    let R := W ⊓ LinearMap.ker c
    finrank ℝ W + finrank ℝ ↥(R ⊓ U) = finrank ℝ R + finrank ℝ U := by
  intro R
  have full : R ⊔ U = W := by
    refine le_antisymm (sup_le inf_le_left incl) ?_
    intro x hx
    let t := c x / c u
    have small := U.smul_mem t hu
    apply Submodule.mem_sup.mpr
    refine ⟨x - t • u, ⟨W.sub_mem hx (incl small), ?_⟩, t • u, small, sub_add_cancel _ _⟩
    change c (x - (c x / c u) • u) = 0
    rw [map_sub, map_smul, smul_eq_mul, div_mul_cancel₀ _ seen, sub_self]
  have eq := Submodule.finrank_sup_add_finrank_inf_eq R U
  rw [full] at eq
  exact eq

end Offset

#print axioms Offset.common
#print axioms Offset.charge
