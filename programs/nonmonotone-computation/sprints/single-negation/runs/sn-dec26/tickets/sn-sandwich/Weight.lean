import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Mixed extension count. Records are finite sets of atoms. For the application
give a vertex weight q^(1/8) and a marker label weight q^(9/8), multiplying
over a set. The probabilistic implication from spread to closure is a premise.
-/
namespace Sandwich.Weight

variable {I : Type} [DecidableEq I]

def fiber (A : Finset (Finset I)) (D : Finset I) := A.filter (D ⊆ ·)

theorem mem_fiber {A : Finset (Finset I)} {D T : Finset I} :
    T ∈ fiber A D ↔ T ∈ A ∧ D ⊆ T := Finset.mem_filter

noncomputable def mass (w : Finset I → ℝ) (A : Finset (Finset I)) (D : Finset I) : ℝ :=
  ∑ T ∈ fiber A D, (w T)⁻¹

def spread (w : Finset I → ℝ) (A : Finset (Finset I)) (D : Finset I) : Prop :=
  ∀ E, Disjoint D E → w E * mass w A (D ∪ E) ≤ mass w A D

theorem maximal_spread (w : Finset I → ℝ)
    (pos : ∀ D, 0 < w D)
    (mul : ∀ D E, Disjoint D E → w (D ∪ E) = w D * w E)
    (A : Finset (Finset I)) (D : Finset I)
    (best : ∀ C, w C * mass w A C ≤ w D * mass w A D) :
    spread w A D := by
  intro E he
  have cmp := best (D ∪ E)
  rw [mul D E he, mul_assoc] at cmp
  exact le_of_mul_le_mul_left cmp (pos D)

/-- A bound on the whole weighted fiber at every core, with no restriction
to a specified number of vertices or markers. -/
theorem weighted_bound [Fintype I] (w : Finset I → ℝ)
    (pos : ∀ D, 0 < w D)
    (mul : ∀ D E, Disjoint D E → w (D ∪ E) = w D * w E)
    (A : Finset (Finset I))
    (minimal : ∀ U ∈ A, ∀ T ∈ A, U ⊆ T → U = T)
    (closed : ∀ D, (fiber A D).Nonempty → spread w A D → ∃ U ∈ A, U ⊆ D)
    (C : Finset I) : w C * mass w A C ≤ 1 := by
  obtain ⟨D, _, hmax⟩ := Finset.exists_max_image Finset.univ
    (fun Z => w Z * mass w A Z) Finset.univ_nonempty
  have best (Z : Finset I) : w Z * mass w A Z ≤ w D * mass w A D :=
    hmax Z (Finset.mem_univ Z)
  apply le_trans (best C)
  by_cases has : (fiber A D).Nonempty
  · obtain ⟨U, u, sub⟩ := closed D has (maximal_spread w pos mul A D best)
    have eq (T : Finset I) (ht : T ∈ fiber A D) : T = D := by
      obtain ⟨t, dt⟩ := mem_fiber.mp ht
      have ut := minimal U u T t (Finset.Subset.trans sub dt)
      exact Finset.Subset.antisymm (ut ▸ sub) dt
    have one : fiber A D = {D} := by
      obtain ⟨T, ht⟩ := has
      have hd : D ∈ fiber A D := eq T ht ▸ ht
      ext S
      rw [Finset.mem_singleton]
      exact ⟨eq S, fun h => h.symm ▸ hd⟩
    simp [mass, one, mul_inv_cancel₀ (pos D).ne']
  · have empty := Finset.not_nonempty_iff_eq_empty.mp has
    simp [mass, empty]

#print axioms maximal_spread
#print axioms weighted_bound

end Sandwich.Weight
