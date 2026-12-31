import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Quotient.Basic

open Module Submodule LinearMap
namespace SpanPacking

variable {V Z : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup Z] [Module ℝ Z] [FiniteDimensional ℝ Z]

/-- Recovers a lower bound on the output dimension given surviving readings R,
    an exceptional span C, and decoding on a restricted domain Z₀. -/
theorem residual (f : Z →ₗ[ℝ] V) (Z₀ : Submodule ℝ Z) (C R : Submodule ℝ V)
    (cover : ∀ z ∈ Z₀, f z ∈ C ⊔ R) :
    finrank ℝ Z₀ ≤ finrank ℝ C + finrank ℝ ↥(R.comap f) := by
  let g := R.mkQ.comp (f.comp Z₀.subtype)
  have hr : LinearMap.range g ≤ C.map R.mkQ := by
    rintro _ ⟨z, rfl⟩
    obtain ⟨c, hc, r, h, he⟩ := Submodule.mem_sup.mp (cover z z.property)
    refine ⟨c, hc, ?_⟩
    change R.mkQ c = R.mkQ (f z)
    have hz : R.mkQ r = 0 := (Submodule.Quotient.mk_eq_zero R).mpr h
    rw [← he, map_add, hz, add_zero]
  have h₁ := (Submodule.finrank_mono hr).trans (Submodule.finrank_map_le R.mkQ C)
  have hi : (LinearMap.ker g).map Z₀.subtype ≤ R.comap f := by
    rintro _ ⟨z, hz, rfl⟩
    exact (Submodule.Quotient.mk_eq_zero R).mp (LinearMap.mem_ker.mp hz)
  have h₂ := ((LinearMap.ker g).equivMapOfInjective Z₀.subtype
    Z₀.subtype_injective).finrank_eq.le.trans (Submodule.finrank_mono hi)
  exact (finrank_range_add_finrank_ker g).symm.le.trans (Nat.add_le_add h₁ h₂)

#print axioms residual
end SpanPacking
