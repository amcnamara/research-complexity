import Mathlib.Algebra.Module.Pi
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Logic.Relation

namespace Jumps

variable {V I : Type*} [AddCommGroup V] [Module ℝ V]

/-- Old and new are the spaces linear on the two consecutive mask fans.
A signed jump measures the coefficient of the current hinge on a cut cell.
Assume its kernel on the new fan is the old space and its values agree
along the stated links. The cut-cell set is allowed to be empty. -/
theorem collapse (old new : Submodule ℝ V) (y : V)
    (hy : y ∈ new) (J : V →ₗ[ℝ] (I → ℝ)) (unit : ∀ i, J y i = 1)
    (zero : ∀ f ∈ new, J f = 0 → f ∈ old)
    (link : I → I → Prop)
    (equal : ∀ f ∈ new, ∀ i j, link i j → J f i = J f j)
    (conn : ∀ i j, Relation.ReflTransGen link i j) :
    new ≤ old ⊔ ℝ ∙ y := by
  intro f hf
  have const : ∃ c : ℝ, ∀ j, J f j = c := by
    by_cases h : Nonempty I
    · obtain ⟨i⟩ := h
      refine ⟨J f i, fun j => ?_⟩
      have path := conn i j
      induction path with
      | refl => rfl
      | tail _ e ih => exact (equal f hf _ _ e).symm.trans ih
    · exact ⟨0, fun j => (h ⟨j⟩).elim⟩
  obtain ⟨c, hc⟩ := const
  have residual : f - c • y ∈ old := by
    apply zero _ (new.sub_mem hf (new.smul_mem c hy))
    ext i
    simp [unit, hc]
  have m : c • y ∈ ℝ ∙ y :=
    Submodule.smul_mem _ c (Submodule.mem_span_singleton_self y)
  exact Submodule.mem_sup.mpr ⟨f - c • y, residual, c • y, m, sub_add_cancel _ _⟩

#print axioms collapse
end Jumps
