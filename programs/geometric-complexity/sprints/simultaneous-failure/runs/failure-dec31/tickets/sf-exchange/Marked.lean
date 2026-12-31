import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing

/-! The local independence obstruction after the simultaneous rank choices.
    C is the active span, B i the span after removing selection i,
    d the detected selections and x the possible replacements. -/
namespace MarkedContact

open Module Submodule
variable {E ι : Type} [AddCommGroup E] [Module ℝ E]

theorem detected (C : Submodule ℝ E) (B : ι → Submodule ℝ E)
    (d x : ι → E) (f : E →ₗ[ℝ] ℝ)
    (ann : ∀ y ∈ C, f y = 0) (sees : ∀ i, f (x i) ≠ 0)
    (others : ∀ i j, j ≠ i → d j ∈ B i)
    (spans : ∀ i, C ≤ B i ⊔ ℝ ∙ d i)
    (maximal : ∀ i, ¬ C < B i ⊔ ℝ ∙ x i) : LinearIndependent ℝ d := by
  apply linearIndependent_iff_not_mem_span.mpr
  intro i dep
  have sub : span ℝ (d '' (Set.univ \ {i})) ≤ B i := by
    apply span_le.mpr
    rintro _ ⟨j, hj, rfl⟩
    exact others i j hj.2
  have contain : C ≤ B i :=
    (spans i).trans (sup_le le_rfl ((span_singleton_le_iff_mem _ _).mpr (sub dep)))
  apply maximal i
  refine lt_iff_le_not_le.mpr ⟨contain.trans le_sup_left, ?_⟩
  intro le
  have mem : x i ∈ (B i ⊔ ℝ ∙ x i) :=
    Submodule.mem_sup_right (mem_span_singleton_self _)
  exact sees i (ann _ (le mem))

theorem count [FiniteDimensional ℝ E] [Fintype ι] (d : ι → E) (f : E →ₗ[ℝ] ℝ)
    (ind : LinearIndependent ℝ d) (ann : ∀ i, f (d i) = 0)
    (sees : ∃ x, f x ≠ 0) : Fintype.card ι < finrank ℝ E := by
  have sub : span ℝ (Set.range d) ≤ LinearMap.ker f := by
    apply span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact ann i
  obtain ⟨x, hx⟩ := sees
  have small : span ℝ (Set.range d) < ⊤ := by
    refine lt_iff_le_not_le.mpr ⟨le_top, ?_⟩
    intro h
    exact hx (sub (h (Submodule.mem_top : x ∈ (⊤ : Submodule ℝ E))))
  have c := Submodule.finrank_lt_finrank_of_lt small
  rw [finrank_top] at c
  exact lt_of_eq_of_lt (linearIndependent_iff_card_eq_finrank_span.mp ind) c

#print axioms detected
#print axioms count
end MarkedContact
