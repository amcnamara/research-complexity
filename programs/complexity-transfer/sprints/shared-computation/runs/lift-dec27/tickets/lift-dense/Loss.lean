import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.Algebra.Field.ZMod

/-! A marking on a space restricts to a full marking of the lost
subspace on discarded edges. I indexes the original marked edges. -/
namespace DenseLoss
open Module Submodule

variable {V P : Type*} [AddCommGroup V] [Module (ZMod 2) V]
    [AddCommGroup P] [Module (ZMod 2) P]

theorem recover {I : Type} [Fintype I] (p : I → P) (q : I → Dual (ZMod 2) V)
    (hi : LinearIndependent (ZMod 2) p)
    (hs : span (ZMod 2) (Set.range q) = ⊤)
    (W : Subspace (ZMod 2) V) (lost : Set I)
    (zero : ∀ i ∉ lost, W.dualRestrict (q i) = 0) :
    ∃ (J : Type) (_ : Fintype J) (a : J → I), Function.Injective a ∧
      (∀ j, a j ∈ lost) ∧ Fintype.card J = finrank (ZMod 2) W ∧
      LinearIndependent (ZMod 2) (p ∘ a) ∧
      LinearIndependent (ZMod 2) ((W.dualRestrict ∘ q) ∘ a) := by
  classical
  have full : span (ZMod 2) (Set.range (W.dualRestrict ∘ q)) = ⊤ := by
    rw [Set.range_comp, ← Submodule.map_span, hs, Submodule.map_top]
    exact LinearMap.range_eq_top.mpr Subspace.dualRestrict_surjective
  obtain ⟨J, a, inj, same, indep⟩ :=
    exists_linearIndependent' (ZMod 2) (W.dualRestrict ∘ q)
  letI := Fintype.ofInjective a inj
  refine ⟨J, inferInstance, a, inj, ?_, ?_, hi.comp a inj, indep⟩
  · intro j
    exact by_contra fun bad => indep.ne_zero j (zero (a j) bad)
  · have card := linearIndependent_iff_card_eq_finrank_span.mp indep
    unfold Set.finrank at card
    rw [same, full, finrank_top, Subspace.dual_finrank_eq] at card
    exact card

/-- A new column that dies on projection must differ from an old vector
only on the dropped coordinates. -/
theorem failed {H : Type*} [DecidableEq H] (A S : Finset H)
    (D : H → ZMod 2) (old : Set (H → ZMod 2)) (r : ℕ)
    (far : ∀ v ∈ old, r ≤ (A.filter fun h => D h ≠ v h).card)
    (dies : ∃ v ∈ old, ∀ h ∈ A, h ∉ S → D h = v h) : r ≤ S.card := by
  obtain ⟨v, hv, agree⟩ := dies
  refine (far v hv).trans (Finset.card_le_card ?_)
  intro h hh
  obtain ⟨ha, diff⟩ := Finset.mem_filter.mp hh
  exact by_contra fun hn => diff (agree h ha hn)

#print axioms recover
#print axioms failed
end DenseLoss
