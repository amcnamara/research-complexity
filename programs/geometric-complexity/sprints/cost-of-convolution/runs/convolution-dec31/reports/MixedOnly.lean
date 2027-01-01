import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Local steps for the mixed-only cut argument. -/
namespace MixedOnly
open Module LinearMap

variable {V U : Type*} [AddCommGroup V] [Module ℝ V]
  [AddCommGroup U] [Module ℝ U]

/-- Tight columns make a partial reading at the reference a mixed change. -/
theorem mixed (M : V →ₗ[ℝ] U) (x y z w : V) (hz : M z = 0) (hw : M w = 0) :
    M (x - y - (z - w)) = M (x - y) := by
  simp only [map_sub, hz, hw, sub_zero]

/-- Once a common quotient kills the readings on winners, the span of
    every earlier prefix is killed as well. -/
theorem prefix_span (T : V →ₗ[ℝ] U) (P F : Set V) (h : P ⊆ F)
    (z : ∀ x ∈ F, T x = 0) : Submodule.span ℝ P ≤ ker T := by
  apply Submodule.span_le.mpr
  intro x hx
  exact mem_ker.mpr (z x (h hx))

/-- Fresh samples missed even by the other whole rows are independent
    in the specified column. The ambient space is the column span. -/
theorem missed [FiniteDimensional ℝ V] {ι : Type*} [Fintype ι]
    (v : ι → V) (S : ι → Submodule ℝ V)
    (other : ∀ i j, i ≠ j → v j ∈ S i) (miss : ∀ i, v i ∉ S i) :
    Fintype.card ι ≤ finrank ℝ V := by
  have lin : LinearIndependent ℝ v := by
    apply linearIndependent_iff_not_mem_span.mpr
    intro i h
    apply miss i
    have sub : Submodule.span ℝ (v '' (Set.univ \ {i})) ≤ S i := by
      apply Submodule.span_le.mpr
      rintro _ ⟨j, hj, rfl⟩
      exact other i j (Ne.symm (show j ≠ i from hj.2))
    exact sub h
  exact lin.fintype_card_le_finrank

theorem light (m τ h u A : ℝ) (mp : 0 < m) (hp : 0 ≤ h) (tp : 0 ≤ τ)
    (up : 0 ≤ u) (ha : A*m ≤ 64*h*τ) (hu : u ≤ 1024*τ^2)
    (hh : 4194304*h*τ^3 ≤ m^2) : A*u ≤ m/64 := by
  apply le_of_mul_le_mul_right _ mp
  calc
    A*u*m = A*m*u := by ring
    _ ≤ 64*h*τ*(1024*τ^2) := mul_le_mul ha hu up
      (mul_nonneg (mul_nonneg (by norm_num) hp) tp)
    _ ≤ m/64*m := by linarith

theorem incompatible (m k r : ℝ) (mp : 0 < m) (hk : 3*m ≤ 8*k)
    (hr : r ≤ m^2/8) :
    r + m^2/64 + m^2/32 + k*(m/64) < 3*k*m/4 := by
  nlinarith [mul_le_mul_of_nonneg_right hk mp.le]

#print axioms mixed
#print axioms prefix_span
#print axioms missed
#print axioms light
#print axioms incompatible
end MixedOnly
