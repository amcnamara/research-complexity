import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

namespace IncidentPairs

open Module

variable {X Y U V : Type} [AddCommGroup X] [Module ℝ X]
    [AddCommGroup Y] [Module ℝ Y] [AddCommGroup U] [Module ℝ U]
    [AddCommGroup V] [Module ℝ V]

/-- U,V are the two disjoint physical blocks. A global section can mix
    them arbitrarily. Restrict on the graph of F and read the core. -/
theorem restrict_section (A : U →ₗ[ℝ] X) (B : V →ₗ[ℝ] Y) (F : X →ₗ[ℝ] Y)
    (S : (X × Y) →ₗ[ℝ] (U × V))
    (sec : ∀ p, (A (S p).1, B (S p).2) = p) :
    ∃ R : X →ₗ[ℝ] U, (∀ x, A (R x) = x) ∧
      ∀ x (u : U) (v : V), ((u,v) - S (x,F x)).1 = u - R x := by
  refine ⟨(LinearMap.fst ℝ U V).comp
    (S.comp ((LinearMap.id : X →ₗ[ℝ] X).prod F)), ?_, ?_⟩
  · intro x
    exact congrArg Prod.fst (sec (x, F x))
  · intros
    rfl

/-- A section for each block gives an exactly zero second correction
    whenever a chosen difference realizes that second section. -/
theorem product_section (A : U →ₗ[ℝ] X) (B : V →ₗ[ℝ] Y)
    (R : X →ₗ[ℝ] U) (T : Y →ₗ[ℝ] V)
    (h : ∀ x, A (R x) = x) (k : ∀ y, B (T y) = y) :
    ∃ S : (X × Y) →ₗ[ℝ] (U × V),
      (∀ p, (A (S p).1, B (S p).2) = p) ∧
      ∀ x y (u : U), (u,T y) - S (x,y) = (u - R x,0) := by
  refine ⟨R.prodMap T, ?_, ?_⟩
  · rintro ⟨x,y⟩
    exact Prod.ext (h x) (k y)
  · intro x y u
    apply Prod.ext
    · rfl
    · exact sub_self (T y)

/-- Rank cannot increase upon projecting a family of correction columns. -/
theorem project_rank [FiniteDimensional ℝ U] [FiniteDimensional ℝ V]
    (cols : Set (U × V)) :
    finrank ℝ (Submodule.span ℝ (Prod.fst '' cols)) ≤
      finrank ℝ (Submodule.span ℝ cols) := by
  let P := LinearMap.fst ℝ U V
  have eq : (Submodule.span ℝ cols).map P =
      Submodule.span ℝ (Prod.fst '' cols) := Submodule.map_span P cols
  rw [← eq]
  exact Submodule.finrank_map_le _ _

#print axioms restrict_section
#print axioms product_section
#print axioms project_rank
end IncidentPairs
