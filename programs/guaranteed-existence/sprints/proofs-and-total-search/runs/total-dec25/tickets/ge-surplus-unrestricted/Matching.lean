import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Two reductions for the unrestricted support test. -/
namespace MatchingSupport
open Finset

variable {E V K : Type*}

/-- Evaluation on a downwards closed domain determines exactly the
coefficients indexed by the domain. Apply to the partial matchings. -/
theorem vanish [AddCommMonoid K] (ok : Finset E → Prop)
    (down : ∀ ⦃s t⦄, s ⊆ t → ok t → ok s)
    (a : Finset E → K)
    (eval : ∀ t, ok t → ∑ s ∈ t.powerset, a s = 0) :
    ∀ t, ok t → a t = 0 := by
  intro t
  induction t using Finset.strongInductionOn with
  | _ t ih =>
    intro ht
    have h := eval t ht
    rw [sum_eq_single_of_mem t (mem_powerset.mpr (Subset.refl t))] at h
    · exact h
    · intro s hs ne
      have sub := mem_powerset.mp hs
      exact ih s (Finset.ssubset_iff_subset_ne.mpr ⟨sub, ne⟩) (down sub ht)

/-- Deleting edges with labels in B from a matching loses at most |B|.
    The labels are the row endpoints or the hole endpoints. -/
theorem exchange [DecidableEq E] [DecidableEq V] (ok : Finset E → Prop)
    (down : ∀ ⦃s t⦄, s ⊆ t → ok t → ok s)
    (f : E → V) (m B : Finset E) (bad : Finset V)
    (hm : ok m) (inj : Set.InjOn f ↑m)
    (keep : ∀ e ∈ m, f e ∉ bad → e ∈ B) :
    ∃ t ⊆ B, ok t ∧ m.card ≤ t.card + bad.card := by
  let t := m.filter (fun e => f e ∉ bad)
  have sub : t ⊆ m := filter_subset _ _
  refine ⟨t, ?_, down sub hm, ?_⟩
  · intro e he
    exact keep e (mem_filter.mp he).1 (mem_filter.mp he).2
  have le : (m \ t).card ≤ bad.card := by
    have inj' : Set.InjOn f ↑(m \ t) := inj.mono (by
      intro e he
      exact (mem_sdiff.mp he).1)
    rw [← card_image_of_injOn inj']
    apply card_le_card
    intro y hy
    obtain ⟨e, he, rfl⟩ := mem_image.mp hy
    by_contra h
    exact (mem_sdiff.mp he).2 (mem_filter.mpr ⟨(mem_sdiff.mp he).1, h⟩)
  have h := card_sdiff_add_card_eq_card sub
  omega

#print axioms vanish
#print axioms exchange
end MatchingSupport
