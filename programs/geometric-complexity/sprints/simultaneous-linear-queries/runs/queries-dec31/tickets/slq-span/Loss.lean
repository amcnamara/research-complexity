import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Quotient.Basic

open Module Submodule LinearMap
namespace SpanLoss

variable {V Z I : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup Z] [Module ℝ Z] [FiniteDimensional ℝ Z]

/-- Loss in a target after retaining the subspace R. -/
noncomputable def loss (E R : Submodule ℝ V) := finrank ℝ (E.map R.mkQ)

theorem account (E R : Submodule ℝ V) :
    loss E R + finrank ℝ ↥(E ⊓ R) = finrank ℝ E := by
  have h := finrank_range_add_finrank_ker (R.mkQ.comp E.subtype)
  rw [range_comp, range_subtype, ker_comp, ker_mkQ] at h
  have he := (R.comap E.subtype).equivMapOfInjective
    E.subtype E.subtype_injective
  have hd := he.finrank_eq
  rw [map_comap_eq, range_subtype] at hd
  rw [hd] at h
  exact h

omit [FiniteDimensional ℝ V] [FiniteDimensional ℝ Z] in
/-- After a common deletion, the quotient of the *whole* target family
    has exactly one copy of Z if all maps agree modulo the survivors
    and a single linear observation still separates that copy. -/
theorem sameTile [Nonempty I] (R : Submodule ℝ V)
    (f : I → Z →ₗ[ℝ] V) (g : Z →ₗ[ℝ] V) (p : V →ₗ[ℝ] V)
    (diff : ∀ i z, f i z - g z ∈ R)
    (kill : ∀ v ∈ R, p v = 0)
    (sep : Function.Injective (p.comp g)) :
    loss (⨆ i, LinearMap.range (f i)) R = finrank ℝ Z := by
  have eq : ∀ i, R.mkQ.comp (f i) = R.mkQ.comp g := by
    intro i
    ext z
    change R.mkQ (f i z) = R.mkQ (g z)
    rw [← sub_eq_zero, ← map_sub]
    exact (Submodule.Quotient.mk_eq_zero R).mpr (diff i z)
  have inj : Function.Injective (R.mkQ.comp g) := by
    intro x y h
    change R.mkQ (g x) = R.mkQ (g y) at h
    rw [← sub_eq_zero, ← map_sub] at h
    have k := kill _ ((Submodule.Quotient.mk_eq_zero R).mp h)
    rw [map_sub, sub_eq_zero] at k
    exact sep k
  unfold loss
  rw [Submodule.map_iSup]
  have heq (i : I) : (LinearMap.range (f i)).map R.mkQ = LinearMap.range (R.mkQ.comp g) := by
    rw [← eq i, LinearMap.range_comp]
  have hsup : (⨆ i, (LinearMap.range (f i)).map R.mkQ) = LinearMap.range (R.mkQ.comp g) := by
    exact (iSup_congr heq).trans iSup_const
  rw [hsup, LinearMap.finrank_range_of_inj inj]

#print axioms account
#print axioms sameTile
end SpanLoss
