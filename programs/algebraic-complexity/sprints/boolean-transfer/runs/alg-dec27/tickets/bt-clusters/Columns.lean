import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Dimension.DivisionRing

/-!
The span step after (9) of affine.md. In the application V is the real
vector space of rational functions and the linear maps multiply by fixed
ratios. The extracted generators are original polynomial columns.
-/

namespace ClusterColumns

open Submodule

theorem select_columns {K V I R B : Type} [Field K] [AddCommGroup V] [Module K V]
    [Fintype I] [Fintype R] [Fintype B] (c : B → V) (d : I → V)
    (T : R → V →ₗ[K] V)
    (h : ∀ i, ∃ r x, x ∈ span K (Set.range c) ∧ T r x = d i) :
    ∃ (J : Type) (a : J → I) (_ : Fintype J),
        Function.Injective a ∧ span K (Set.range (d ∘ a)) = span K (Set.range d) ∧
        Fintype.card J ≤ Fintype.card R * Fintype.card B := by
  classical
  let g := fun z : R × B => T z.1 (c z.2)
  have incl : span K (Set.range d) ≤ span K (Set.range g) := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    obtain ⟨r, x, hx, eq⟩ := h i
    rw [← eq]
    have smaller : span K (Set.range c) ≤ (span K (Set.range g)).comap (T r) := by
      apply span_le.mpr
      rintro _ ⟨j, rfl⟩
      exact subset_span (R := K) (s := Set.range g) ⟨(r, j), rfl⟩
    exact smaller hx
  obtain ⟨J, a, ha, heq, hind⟩ := exists_linearIndependent' K d
  letI : Fintype J := Fintype.ofInjective a ha
  refine ⟨J, a, inferInstance, ha, heq, ?_⟩
  rw [← finrank_span_eq_card hind, heq, ← Fintype.card_prod]
  letI := Module.Finite.span_of_finite K (Set.finite_range g)
  exact (Submodule.finrank_mono incl).trans (finrank_range_le_card g)

end ClusterColumns
